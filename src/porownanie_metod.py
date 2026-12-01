"""Porównuje metody prognozowania na ostatnich 24 miesiącach danych."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd

from prognozy import (
    holt_winters_forecast,
    mae,
    mape,
    naive_seasonal_forecast,
    sarima_forecast,
)


ROOT_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT_DIR / "data" / "raw"
REPORTS_DIR = ROOT_DIR / "reports"
FIGURES_DIR = REPORTS_DIR / "figures"
TEST_MONTHS = 24
SERIES = (
    ("eurostat_c1105_de", "Niemcy — piwo C11.05"),
    ("eurostat_c11_pl", "Polska — napoje C11"),
)
METHODS = (
    ("Naiwna sezonowa", naive_seasonal_forecast),
    ("Holt-Winters", holt_winters_forecast),
    ("SARIMA", sarima_forecast),
)


def load_series(path):
    """Wczytuje i waliduje miesięczny szereg z pliku CSV."""
    data = pd.read_csv(path, parse_dates=["date"])
    if not {"date", "value"}.issubset(data.columns):
        raise ValueError(f"Plik {path} musi zawierać kolumny date i value.")
    if data["date"].duplicated().any():
        raise ValueError(f"Plik {path} zawiera powtórzone daty.")
    data["value"] = pd.to_numeric(data["value"], errors="raise")
    series = data.set_index("date")["value"].sort_index().asfreq("MS")
    if series.isna().any():
        raise ValueError(f"Szereg w pliku {path} zawiera braki lub nieciągłe miesiące.")
    if len(series) <= TEST_MONTHS:
        raise ValueError(f"Plik {path} musi zawierać więcej niż {TEST_MONTHS} obserwacji.")
    return series


def save_forecast_plot(actual, forecasts, label, file_prefix):
    """Zapisuje wykres testowych wartości rzeczywistych i prognoz."""
    figure, axis = plt.subplots(figsize=(12, 6))
    axis.plot(actual.index, actual, label="Rzeczywistość", color="black", linewidth=2)
    for method_name, forecast in forecasts.items():
        axis.plot(forecast.index, forecast, label=method_name, linewidth=1.5)
    axis.set(
        title=f"Prognoza vs rzeczywistość — {label}",
        xlabel="Data",
        ylabel="Indeks produkcji (2021=100)",
    )
    axis.grid(True, alpha=0.3)
    axis.legend()
    figure.tight_layout()
    figure.savefig(FIGURES_DIR / f"{file_prefix}_prognoza_vs_rzeczywistosc.png", dpi=150)
    plt.close(figure)


def compare_series(file_prefix, label):
    """Trenuje każdą metodę i zwraca wyniki oraz prognozy dla jednego szeregu."""
    series = load_series(RAW_DIR / f"{file_prefix}.csv")
    train = series.iloc[:-TEST_MONTHS]
    test = series.iloc[-TEST_MONTHS:]
    result_rows = []
    forecasts = {}

    for method_name, forecast_function in METHODS:
        forecast = forecast_function(train, len(test))
        forecast.index = test.index
        forecasts[method_name] = forecast
        result_rows.append(
            {
                "szereg": label,
                "metoda": method_name,
                "train_end": train.index[-1].strftime("%Y-%m"),
                "test_start": test.index[0].strftime("%Y-%m"),
                "test_end": test.index[-1].strftime("%Y-%m"),
                "MAE": mae(test, forecast),
                "MAPE": mape(test, forecast),
            }
        )

    save_forecast_plot(test, forecasts, label, file_prefix)
    return result_rows


def main():
    """Uruchamia porównanie, zapisuje tabelę wyników i drukuje ją w terminalu."""
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    rows = []
    for file_prefix, label in SERIES:
        rows.extend(compare_series(file_prefix, label))

    results = pd.DataFrame(rows)
    output_path = REPORTS_DIR / "wyniki_metod.csv"
    results.to_csv(output_path, index=False, float_format="%.4f")
    print(
        results.to_string(
            index=False,
            formatters={"MAE": "{:.3f}".format, "MAPE": "{:.2f}%".format},
        )
    )
    print(f"\nZapisano tabelę: {output_path}")
    print(f"Wykresy zapisano w: {FIGURES_DIR}")


if __name__ == "__main__":
    main()
