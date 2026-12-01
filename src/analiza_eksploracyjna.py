"""Tworzy podstawowe wykresy eksploracyjne dla szeregów Eurostatu."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
from statsmodels.tsa.seasonal import seasonal_decompose


ROOT_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT_DIR / "data" / "raw"
FIGURES_DIR = ROOT_DIR / "reports" / "figures"
MONTH_NAMES = [
    "Styczeń",
    "Luty",
    "Marzec",
    "Kwiecień",
    "Maj",
    "Czerwiec",
    "Lipiec",
    "Sierpień",
    "Wrzesień",
    "Październik",
    "Listopad",
    "Grudzień",
]
SERIES = (
    ("eurostat_c1105_de", "Niemcy — produkcja piwa (C11.05)"),
    ("eurostat_c11_pl", "Polska — produkcja napojów (C11)"),
)


def load_series(path):
    """Wczytuje szereg miesięczny i sprawdza jego kompletność."""
    data = pd.read_csv(path, parse_dates=["date"])
    if not {"date", "value"}.issubset(data.columns):
        raise ValueError(f"Plik {path} musi zawierać kolumny date i value.")
    if data["date"].duplicated().any():
        raise ValueError(f"Plik {path} zawiera powtórzone daty.")

    data["value"] = pd.to_numeric(data["value"], errors="raise")
    series = data.set_index("date")["value"].sort_index().asfreq("MS")
    if series.isna().any():
        raise ValueError(
            f"Szereg w pliku {path} zawiera "
            f"{series.isna().sum()} brakujących miesięcy lub wartości."
        )
    if len(series) < 24:
        raise ValueError(
            f"Plik {path} musi zawierać co najmniej 24 miesięczne obserwacje."
        )
    return series


def save_line_plot(series, label, file_prefix):
    """Zapisuje wykres całego szeregu miesięcznego."""
    figure, axis = plt.subplots(figsize=(12, 5))
    axis.plot(series.index, series.values, linewidth=1)
    axis.set(title=label, xlabel="Data", ylabel="Indeks produkcji (2021=100)")
    axis.grid(True, alpha=0.3)
    figure.tight_layout()
    figure.savefig(FIGURES_DIR / f"{file_prefix}_szereg.png", dpi=150)
    plt.close(figure)


def save_decomposition_plot(series, label, file_prefix):
    """Zapisuje addytywną dekompozycję sezonową o okresie 12 miesięcy."""
    decomposition = seasonal_decompose(series, model="additive", period=12)
    figure = decomposition.plot()
    figure.set_size_inches(12, 8)
    figure.suptitle(f"Dekompozycja sezonowa — {label}", y=1.01)
    figure.tight_layout()
    figure.savefig(
        FIGURES_DIR / f"{file_prefix}_dekompozycja.png",
        dpi=150,
        bbox_inches="tight",
    )
    plt.close(figure)
    return decomposition


def save_monthly_means_plot(series, label, file_prefix):
    """Zapisuje wykres średniej wartości dla każdego miesiąca kalendarzowego."""
    monthly_means = series.groupby(series.index.month).mean().reindex(range(1, 13))
    figure, axis = plt.subplots(figsize=(10, 5))
    axis.bar(MONTH_NAMES, monthly_means.values)
    axis.set(
        title=f"Średnia wartość według miesiąca — {label}",
        ylabel="Średni indeks (2021=100)",
    )
    axis.tick_params(axis="x", rotation=35)
    axis.grid(axis="y", alpha=0.3)
    figure.tight_layout()
    figure.savefig(FIGURES_DIR / f"{file_prefix}_srednia_miesieczna.png", dpi=150)
    plt.close(figure)
    return monthly_means


def print_seasonality_summary(decomposition, monthly_means, label):
    """Wypisuje miesiące o skrajnych średnich i siłę sezonowości."""
    valid_components = pd.concat(
        [decomposition.seasonal, decomposition.resid], axis=1
    ).dropna()
    seasonal_plus_residual = valid_components.iloc[:, 0] + valid_components.iloc[:, 1]
    denominator = seasonal_plus_residual.var()
    if denominator == 0:
        raise ValueError(f"Nie można obliczyć siły sezonowości dla szeregu: {label}.")
    strength = 1 - valid_components.iloc[:, 1].var() / denominator

    highest_month = int(monthly_means.idxmax())
    lowest_month = int(monthly_means.idxmin())
    print(
        f"{label}: najwyższa średnia — {MONTH_NAMES[highest_month - 1]} "
        f"({monthly_means.loc[highest_month]:.2f}); najniższa — "
        f"{MONTH_NAMES[lowest_month - 1]} ({monthly_means.loc[lowest_month]:.2f}); "
        f"siła sezonowości — {strength:.3f} ({strength:.1%})."
    )


def main():
    """Generuje wykresy i podsumowanie dla obu szeregów."""
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    for file_prefix, label in SERIES:
        series = load_series(RAW_DIR / f"{file_prefix}.csv")
        save_line_plot(series, label, file_prefix)
        decomposition = save_decomposition_plot(series, label, file_prefix)
        monthly_means = save_monthly_means_plot(series, label, file_prefix)
        print_seasonality_summary(decomposition, monthly_means, label)


if __name__ == "__main__":
    main()
