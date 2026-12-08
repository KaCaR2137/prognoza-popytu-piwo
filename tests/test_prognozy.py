"""Testy metod prognozowania i miar błędu z src/prognozy.py.

Fragment przygotowany przez Claude (wpis A-005 w docs/log_promptow.md).
"""

import numpy as np
import pandas as pd
import pytest

from prognozy import (
    holt_winters_forecast,
    mae,
    mape,
    naive_seasonal_forecast,
    sarima_forecast,
)


def seasonal_series(years=4, start="2020-01-01"):
    """Sztuczny szereg miesięczny: lekki trend, stały wzorzec sezonowy i mały szum.

    Szum jest potrzebny: na idealnie gładkim szeregu SARIMA nie zbiega
    i daje prognozę bez sensu (sprawdzone przy pisaniu testu).
    """
    months = 12 * years
    index = pd.date_range(start, periods=months, freq="MS")
    pattern = np.array([80, 85, 95, 100, 110, 125, 140, 135, 110, 100, 90, 95], dtype=float)
    noise = np.random.default_rng(seed=42).normal(0, 2, months)
    values = np.tile(pattern, years) + np.arange(months) * 0.1 + noise
    return pd.Series(values, index=index, name="value")


# --- MAE i MAPE: wyniki policzone ręcznie na małym przykładzie ---

def test_mae_reczny_przyklad():
    # |100-110| + |200-190| + |300-300| = 20, średnio 20/3
    assert mae([100, 200, 300], [110, 190, 300]) == pytest.approx(20 / 3)


def test_mape_reczny_przyklad():
    # 10/100 = 10%, 10/200 = 5%, 0% -> średnio 5%
    assert mape([100, 200, 300], [110, 190, 300]) == pytest.approx(5.0)


def test_mape_odrzuca_zero_w_danych_rzeczywistych():
    with pytest.raises(ValueError):
        mape([0, 100], [10, 100])


def test_metryki_odrzucaja_rozne_dlugosci():
    with pytest.raises(ValueError):
        mae([1, 2, 3], [1, 2])


# --- Naiwna sezonowa ---

def test_naiwna_sezonowa_powtarza_ostatni_rok():
    series = seasonal_series()
    forecast = naive_seasonal_forecast(series, 12)
    np.testing.assert_allclose(forecast.to_numpy(), series.iloc[-12:].to_numpy())


def test_naiwna_sezonowa_dluzszy_horyzont_zawija_sezon():
    series = seasonal_series()
    forecast = naive_seasonal_forecast(series, 18)
    np.testing.assert_allclose(forecast.iloc[12:].to_numpy(), series.iloc[-12:-6].to_numpy())


def test_indeks_prognozy_zaczyna_sie_miesiac_po_koncu_danych():
    series = seasonal_series()
    forecast = naive_seasonal_forecast(series, 6)
    assert forecast.index[0] == pd.Timestamp("2024-01-01")
    assert len(forecast) == 6


# --- Walidacja danych wejściowych ---

def test_za_krotki_szereg_jest_odrzucany():
    with pytest.raises(ValueError):
        naive_seasonal_forecast(seasonal_series().iloc[:20], 6)


def test_braki_w_danych_sa_odrzucane():
    series = seasonal_series()
    series.iloc[5] = np.nan
    with pytest.raises(ValueError):
        naive_seasonal_forecast(series, 6)


def test_holt_winters_odrzuca_wartosci_niedodatnie():
    series = seasonal_series()
    series.iloc[3] = 0
    with pytest.raises(ValueError):
        holt_winters_forecast(series, 6)


# --- Modele statsmodels: kształt wyniku i sensowność na czystym wzorcu ---

@pytest.mark.parametrize("method", [holt_winters_forecast, sarima_forecast])
def test_modele_zwracaja_prognoze_o_dobrej_dlugosci(method):
    series = seasonal_series(years=5)
    forecast = method(series, 12)
    assert len(forecast) == 12
    assert not forecast.isna().any()
    assert forecast.index[0] == series.index[-1] + pd.offsets.MonthBegin(1)


@pytest.mark.parametrize("method", [holt_winters_forecast, sarima_forecast])
def test_modele_odtwarzaja_szczyt_lata(method):
    # Wzorzec ma szczyt w lipcu, więc prognoza też powinna mieć szczyt latem.
    series = seasonal_series(years=5)
    forecast = method(series, 12)
    assert forecast.idxmax().month in (6, 7, 8)
