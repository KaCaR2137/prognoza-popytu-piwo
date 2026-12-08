"""Testy rekomendacji planistycznej z src/rekomendacja.py.

Fragment przygotowany przez Claude (wpis A-005 w docs/log_promptow.md).
"""

import pandas as pd
import pytest

from rekomendacja import (
    SYGNAL_DOLEK,
    SYGNAL_STANDARD,
    SYGNAL_SZCZYT,
    plan_produkcji,
    podsumowanie,
    poziom_bazowy,
)


def history_flat(level=100.0, months=24):
    index = pd.date_range("2024-01-01", periods=months, freq="MS")
    return pd.Series(level, index=index)


def forecast_from(values, start="2026-01-01"):
    return pd.Series(values, index=pd.date_range(start, periods=len(values), freq="MS"))


def test_poziom_bazowy_to_srednia_z_ostatnich_12_miesiecy():
    history = pd.Series(range(1, 25), index=pd.date_range("2024-01-01", periods=24, freq="MS"))
    # ostatnie 12 wartości to 13..24, średnia 18.5
    assert poziom_bazowy(history) == pytest.approx(18.5)


def test_bufor_i_plan_liczone_z_rmse():
    plan = plan_produkcji(history_flat(), forecast_from([100.0]), rmse=5.0)
    assert plan["Bufor"].iloc[0] == pytest.approx(9.8)  # 1,96 * 5
    assert plan["Plan z buforem"].iloc[0] == pytest.approx(109.8)


def test_sygnaly_szczyt_dolek_standard():
    plan = plan_produkcji(history_flat(), forecast_from([115.0, 85.0, 105.0]), rmse=1.0)
    assert plan["Sygnał"].tolist() == [SYGNAL_SZCZYT, SYGNAL_DOLEK, SYGNAL_STANDARD]


def test_odchylenie_w_procentach():
    plan = plan_produkcji(history_flat(), forecast_from([120.0]), rmse=1.0)
    assert plan["Odchylenie od bazy [%]"].iloc[0] == pytest.approx(20.0)


def test_podsumowanie_wskazuje_miesiac_szczytu():
    plan = plan_produkcji(history_flat(), forecast_from([100.0, 130.0, 90.0]), rmse=1.0)
    tekst = podsumowanie(plan)
    assert "2026-02" in tekst
    assert "+30.0%" in tekst


def test_ujemne_rmse_jest_odrzucane():
    with pytest.raises(ValueError):
        plan_produkcji(history_flat(), forecast_from([100.0]), rmse=-1.0)


def test_za_krotka_historia_jest_odrzucana():
    with pytest.raises(ValueError):
        plan_produkcji(history_flat(months=6), forecast_from([100.0]), rmse=1.0)
