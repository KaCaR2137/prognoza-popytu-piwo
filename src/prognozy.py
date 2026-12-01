"""Metody prognozowania i miary błędu dla szeregów miesięcznych."""

import numpy as np
import pandas as pd
from statsmodels.tsa.holtwinters import ExponentialSmoothing
from statsmodels.tsa.statespace.sarimax import SARIMAX


SEASONAL_PERIOD = 12


def _validate_forecast_inputs(train, steps):
    """Sprawdza dane wejściowe modeli i liczbę prognozowanych okresów."""
    if not isinstance(train, pd.Series):
        raise TypeError("Dane treningowe muszą być obiektem pandas.Series.")
    if train.isna().any():
        raise ValueError("Dane treningowe nie mogą zawierać braków.")
    if steps < 1:
        raise ValueError("Liczba prognozowanych okresów musi być dodatnia.")
    if len(train) < 2 * SEASONAL_PERIOD:
        raise ValueError("Do prognozowania potrzeba co najmniej 24 obserwacji.")


def _forecast_index(train, steps):
    """Tworzy miesięczny indeks dat dla prognozy po końcu szeregu treningowego."""
    if isinstance(train.index, pd.DatetimeIndex):
        frequency = train.index.freq or pd.infer_freq(train.index)
        if frequency is None:
            raise ValueError("Indeks szeregu musi mieć regularną częstotliwość.")
        return pd.date_range(
            start=train.index[-1], periods=steps + 1, freq=frequency
        )[1:]
    return pd.RangeIndex(start=len(train), stop=len(train) + steps)


def naive_seasonal_forecast(train, steps, seasonal_period=SEASONAL_PERIOD):
    """Powtarza ostatni pełny sezon jako prognozę sezonową naiwną."""
    _validate_forecast_inputs(train, steps)
    if seasonal_period < 1 or len(train) < seasonal_period:
        raise ValueError("Długość sezonu musi być dodatnia i nie większa od szeregu.")
    last_season = train.iloc[-seasonal_period:].to_numpy()
    values = np.resize(last_season, steps)
    return pd.Series(values, index=_forecast_index(train, steps), name="naive_seasonal")


def holt_winters_forecast(train, steps):
    """Dopasowuje addytywny trend i multiplikatywną sezonowość Holt-Wintersa."""
    _validate_forecast_inputs(train, steps)
    if (train <= 0).any():
        raise ValueError("Holt-Winters z sezonowością multiplikatywną wymaga wartości dodatnich.")
    model = ExponentialSmoothing(
        train,
        trend="add",
        seasonal="mul",
        seasonal_periods=SEASONAL_PERIOD,
        initialization_method="estimated",
    )
    fitted_model = model.fit(optimized=True)
    forecast = fitted_model.forecast(steps)
    forecast.index = _forecast_index(train, steps)
    forecast.name = "holt_winters"
    return forecast


def sarima_forecast(train, steps):
    """Dopasowuje SARIMA(1,1,1)(1,1,1,12) i zwraca prognozę."""
    _validate_forecast_inputs(train, steps)
    model = SARIMAX(
        train,
        order=(1, 1, 1),
        seasonal_order=(1, 1, 1, SEASONAL_PERIOD),
        enforce_stationarity=False,
        enforce_invertibility=False,
    )
    fitted_model = model.fit(disp=False)
    forecast = fitted_model.forecast(steps=steps)
    forecast.index = _forecast_index(train, steps)
    forecast.name = "sarima"
    return forecast


def mae(actual, predicted):
    """Oblicza średni błąd bezwzględny (MAE)."""
    actual_values = np.asarray(actual, dtype=float)
    predicted_values = np.asarray(predicted, dtype=float)
    if actual_values.shape != predicted_values.shape or actual_values.size == 0:
        raise ValueError("Rzeczywiste i prognozowane wartości muszą mieć ten sam niepusty rozmiar.")
    return float(np.mean(np.abs(actual_values - predicted_values)))


def mape(actual, predicted):
    """Oblicza średni bezwzględny błąd procentowy (MAPE) w procentach."""
    actual_values = np.asarray(actual, dtype=float)
    predicted_values = np.asarray(predicted, dtype=float)
    if actual_values.shape != predicted_values.shape or actual_values.size == 0:
        raise ValueError("Rzeczywiste i prognozowane wartości muszą mieć ten sam niepusty rozmiar.")
    if np.any(actual_values == 0):
        raise ValueError("MAPE nie jest zdefiniowane dla rzeczywistych wartości równych zero.")
    return float(np.mean(np.abs((actual_values - predicted_values) / actual_values)) * 100)
