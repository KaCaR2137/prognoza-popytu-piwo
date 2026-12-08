"""Jednostronicowa aplikacja Streamlit do prognozowania szeregu miesięcznego."""

import io
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st


ROOT_DIR = Path(__file__).resolve().parent
SRC_DIR = ROOT_DIR / "src"
RAW_DIR = ROOT_DIR / "data" / "raw"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from prognozy import (  # noqa: E402
    holt_winters_forecast,
    mae,
    mape,
    naive_seasonal_forecast,
    sarima_forecast,
)
from rekomendacja import plan_produkcji, podsumowanie  # noqa: E402


TEST_MONTHS = 24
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
SERIES_OPTIONS = {
    "Niemcy — piwo (C11.05)": (RAW_DIR / "eurostat_c1105_de.csv", "Niemcy — piwo C11.05"),
    "Polska — napoje (C11)": (RAW_DIR / "eurostat_c11_pl.csv", "Polska — napoje C11"),
}
METHODS = {
    "Naiwna sezonowa": naive_seasonal_forecast,
    "Holt-Winters": holt_winters_forecast,
    "SARIMA": sarima_forecast,
}

st.set_page_config(
    page_title="Prognoza popytu",
    page_icon="🍺",
    layout="centered",
)


DATE_FORMATS = ("%Y-%m", "%Y-%m-%d", "%d.%m.%Y", "%m.%Y", "%Y/%m/%d", "%d/%m/%Y")


def _parse_dates(raw_dates):
    """Rozpoznaje format dat; polski Excel zapisuje dd.mm.rrrr (R1 z przeglądu, A-005)."""
    text = raw_dates.astype(str).str.strip()
    for date_format in DATE_FORMATS:
        dates = pd.to_datetime(text, format=date_format, errors="coerce")
        if not dates.isna().any():
            return dates
    return pd.to_datetime(text, errors="coerce", dayfirst=True)


def parse_series_csv(file_bytes, file_name):
    """Wczytuje i waliduje miesięczny szereg z CSV."""
    # P2 z przeglądu (A-005): pliki z polskiego Excela mają często kodowanie
    # cp1250, separator ";" i przecinek dziesiętny.
    for encoding in ("utf-8-sig", "cp1250"):
        try:
            text = file_bytes.decode(encoding)
            break
        except UnicodeDecodeError:
            continue
    else:
        raise ValueError("Nie rozpoznano kodowania pliku (obsługiwane: UTF-8, Windows-1250).")
    data = pd.read_csv(io.StringIO(text), sep=None, engine="python")
    data.columns = [str(column).strip().lower() for column in data.columns]
    renamed_columns = {
        "data": "date",
        "wartość": "value",
        "wartosc": "value",
    }
    data = data.rename(columns=renamed_columns)
    if not {"date", "value"}.issubset(data.columns):
        raise ValueError(
            "CSV musi zawierać kolumny „data” i „wartość” "
            "(akceptowane są też „date” i „value”)."
        )
    if data.empty:
        raise ValueError("CSV nie zawiera żadnych obserwacji.")

    dates = _parse_dates(data["date"])
    raw_values = data["value"]
    if not pd.api.types.is_numeric_dtype(raw_values):
        raw_values = (
            raw_values.astype(str)
            .str.replace("\u00a0", "", regex=False)
            .str.replace(" ", "", regex=False)
            .str.replace(",", ".", regex=False)
        )
    values = pd.to_numeric(raw_values, errors="coerce")
    if dates.isna().any():
        raise ValueError("Kolumna dat zawiera puste lub nieprawidłowe daty.")
    if values.isna().any() or not np.isfinite(values.to_numpy(dtype=float)).all():
        raise ValueError("Kolumna wartości zawiera braki lub wartości nienumeryczne.")

    monthly_dates = dates.dt.to_period("M").dt.to_timestamp()
    if monthly_dates.duplicated().any():
        raise ValueError("CSV może zawierać tylko jedną obserwację na miesiąc.")
    series = pd.Series(
        values.to_numpy(dtype=float),
        index=pd.DatetimeIndex(monthly_dates),
        name="value",
    ).sort_index()
    series = series.asfreq("MS")
    if series.isna().any():
        raise ValueError("Szereg zawiera brakujące miesiące.")
    if len(series) < 2 * TEST_MONTHS:
        raise ValueError(
            "Potrzeba co najmniej 48 miesięcy danych: 24 do treningu "
            "i 24 do walidacji."
        )
    series.index.name = "date"
    return series, Path(file_name).stem


@st.cache_data(show_spinner=False)
def load_builtin_series(path):
    """Wczytuje zweryfikowany szereg Eurostatu z pliku CSV."""
    frame = pd.read_csv(path, parse_dates=["date"])
    series, _ = parse_series_csv(frame.to_csv(index=False).encode("utf-8"), path)
    return series


@st.cache_data(show_spinner=False)
def evaluate_method(values, dates, method_name):
    """Oblicza metryki metody na ostatnich 24 miesiącach i zwraca prognozę testową."""
    series = pd.Series(
        values,
        index=pd.DatetimeIndex(dates, freq="MS"),
        name="value",
    )
    train = series.iloc[:-TEST_MONTHS]
    test = series.iloc[-TEST_MONTHS:]
    forecast = METHODS[method_name](train, len(test))
    forecast.index = test.index
    errors = test.to_numpy() - forecast.to_numpy()
    return {
        "MAE": mae(test, forecast),
        "MAPE": mape(test, forecast),
        "RMSE": float(np.sqrt(np.mean(np.square(errors)))),
        "test": test,
        "forecast": forecast,
    }


@st.cache_data(show_spinner=False)
def forecast_future(values, dates, method_name, horizon):
    """Dopasowuje metodę do całej historii i prognozuje przyszły horyzont."""
    series = pd.Series(
        values,
        index=pd.DatetimeIndex(dates, freq="MS"),
        name="value",
    )
    return METHODS[method_name](series, horizon)


def format_metrics_table(metrics, best_method):
    """Buduje tabelę metryk z czytelnym oznaczeniem najlepszej metody."""
    rows = [
        {
            "Metoda": f"✅ {method_name}" if method_name == best_method else method_name,
            "MAE": result["MAE"],
            "MAPE": result["MAPE"],
        }
        for method_name, result in metrics.items()
    ]
    table = pd.DataFrame(rows).sort_values("MAPE").reset_index(drop=True)

    def highlight_best(row):
        if row["Metoda"].startswith("✅ "):
            return ["font-weight: bold"] * len(row)
        return [""] * len(row)

    return table.style.apply(highlight_best, axis=1).format(
        {"MAE": "{:.2f}", "MAPE": "{:.2f}%"}
    )


def render_history_chart(series, label):
    """Wyświetla kompletną historię szeregu."""
    figure = go.Figure()
    figure.add_trace(
        go.Scatter(
            x=series.index,
            y=series.values,
            mode="lines",
            name="Historia",
        )
    )
    figure.update_layout(
        title=f"Historia — {label}",
        xaxis_title="Data",
        yaxis_title="Indeks produkcji (2021=100)",
        margin={"l": 10, "r": 10, "t": 55, "b": 10},
    )
    st.plotly_chart(figure, width="stretch")


def render_future_chart(series, forecast, method_name, label, rmse):
    """Wyświetla 36 miesięcy historii, prognozę i pasmo ±1,96 RMSE."""
    recent_history = series.iloc[-36:]
    interval_width = 1.96 * rmse
    lower_bound = forecast - interval_width
    upper_bound = forecast + interval_width
    figure = go.Figure()
    figure.add_trace(
        go.Scatter(
            x=recent_history.index,
            y=recent_history.values,
            mode="lines",
            name="Historia",
        )
    )
    figure.add_trace(
        go.Scatter(
            x=lower_bound.index,
            y=lower_bound.values,
            mode="lines",
            line={"width": 0},
            showlegend=False,
            hoverinfo="skip",
        )
    )
    figure.add_trace(
        go.Scatter(
            x=upper_bound.index,
            y=upper_bound.values,
            mode="lines",
            line={"width": 0},
            fill="tonexty",
            fillcolor="rgba(31, 119, 180, 0.18)",
            name="Przedział ±1,96·RMSE",
            hovertemplate="Górna granica: %{y:.2f}<extra></extra>",
        )
    )
    figure.add_trace(
        go.Scatter(
            x=forecast.index,
            y=forecast.values,
            mode="lines+markers",
            name=f"Prognoza — {method_name}",
            line={"dash": "dash"},
        )
    )
    figure.update_layout(
        title=f"Prognoza — {label}",
        xaxis_title="Data",
        yaxis_title="Indeks produkcji (2021=100)",
        margin={"l": 10, "r": 10, "t": 55, "b": 10},
    )
    st.plotly_chart(figure, width="stretch")


def render_metric_tiles(best_method, metrics, forecast):
    """Wyświetla trzy najważniejsze wskaźniki prognozy."""
    forecast_mean = float(forecast.mean())
    peak_date = forecast.idxmax()
    peak_month = MONTH_NAMES[peak_date.month - 1]
    peak_deviation = (float(forecast.max()) / forecast_mean - 1) * 100
    rmse = metrics[best_method]["RMSE"]

    if forecast_mean > 0:
        safety_stock_percent = 1.96 * rmse / forecast_mean * 100
        safety_value = f"{safety_stock_percent:.1f}%"
        safety_delta = "1,96 × RMSE / średnia, poziom obsługi ok. 97,5%"
    else:
        safety_value = "N/D"
        safety_delta = "średnia prognozy musi być dodatnia"

    method_column, peak_column, safety_column = st.columns(3)
    method_column.metric(
        "Najlepsza metoda",
        best_method,
        delta=f"MAPE {metrics[best_method]['MAPE']:.2f}%",
        delta_color="off",
    )
    peak_column.metric(
        "Szczyt prognozy",
        f"{peak_month} {peak_date.year}",
        delta=f"{peak_deviation:+.1f}% vs średnia prognozy",
    )
    safety_column.metric(
        "Zapas bezpieczeństwa",
        safety_value,
        delta=safety_delta,
        delta_color="off",
    )


def render_recommendation(series, metrics, best_method, forecast):
    """Pokazuje szczytowe miesiące, ich odchylenie i uproszczony zapas bezpieczeństwa."""
    # P5 z przeglądu (A-005): szczyty z ostatnich 5 lat, a nie od 1991.
    recent = series.iloc[-60:]
    monthly_means = recent.groupby(recent.index.month).mean()
    overall_mean = recent.mean()
    peak_months = (
        monthly_means.sort_values(ascending=False)
        .head(3)
        .rename_axis("Miesiąc")
        .reset_index(name="Średnia")
    )
    peak_months["Miesiąc"] = peak_months["Miesiąc"].map(
        lambda month: MONTH_NAMES[month - 1]
    )
    peak_months["Odchylenie od średniej"] = (
        (peak_months["Średnia"] / overall_mean - 1) * 100
    )

    safety_stock = 1.96 * metrics[best_method]["RMSE"]
    st.markdown("### Rekomendacja planistyczna")
    st.write(
        "Szczytowe miesiące wyznaczono ze średniej wartości każdego miesiąca "
        "kalendarzowego w ostatnich 5 latach historii."
    )
    st.dataframe(
        peak_months.style.format(
            {
                "Średnia": "{:.2f}",
                "Odchylenie od średniej": "{:+.1f}%",
            }
        ),
        hide_index=True,
        width="stretch",
    )
    st.write(
        f"**Zapas bezpieczeństwa:** {safety_stock:.2f} punktu indeksu "
        f"(1,96 × RMSE metody {best_method} na zbiorze walidacyjnym)."
    )
    render_production_plan(series, forecast, metrics[best_method]["RMSE"])
    st.caption(
        "To uproszczony, jednostronny bufor: przy normalnym rozkładzie błędów "
        "pokrywa popyt w ok. 97,5% miesięcy (dla 95% byłoby 1,645 × RMSE). "
        "Podany w punktach indeksu, nie w hektolitrach. "
        "Do decyzji produkcyjnych należy przeliczyć go na jednostki operacyjne "
        "i uwzględnić rzeczywisty czas dostawy."
    )


def render_production_plan(series, forecast, rmse):
    """Pokazuje plan produkcji na horyzont prognozy (fragment od Claude, A-005)."""
    plan = plan_produkcji(series, forecast, rmse)
    st.markdown("#### Plan na kolejne miesiące")
    st.write(podsumowanie(plan))
    plan["Miesiąc"] = plan["Miesiąc"].dt.strftime("%Y-%m")
    st.dataframe(
        plan.style.format(
            {
                "Prognoza": "{:.1f}",
                "Bufor": "{:.1f}",
                "Plan z buforem": "{:.1f}",
                "Odchylenie od bazy [%]": "{:+.1f}%",
            }
        ),
        hide_index=True,
        width="stretch",
    )
    st.caption(
        "Sygnał: szczyt przy co najmniej +10%, dołek przy co najmniej −10% "
        "wobec średniej z ostatnich 12 miesięcy (założenie własne Z-04)."
    )


def main():
    """Wyświetla panel wyboru danych i jednostronicowy widok prognozy."""
    st.title("Prognoza popytu i planowanie produkcji")
    st.write(
        "Porównaj metody prognozowania miesięcznego indeksu produkcji "
        "i sprawdź rekomendację planistyczną."
    )

    with st.sidebar:
        st.header("Ustawienia")
        selected_source = st.selectbox(
            "Szereg danych",
            [*SERIES_OPTIONS, "Własny CSV"],
            index=0,
        )
        uploaded_file = None
        if selected_source == "Własny CSV":
            uploaded_file = st.file_uploader(
                "CSV z kolumnami data, wartość",
                type=["csv"],
                help="Wymagany jest miesięczny szereg bez brakujących obserwacji.",
            )
        horizon = st.slider(
            "Horyzont prognozy (miesiące)",
            min_value=6,
            max_value=24,
            value=12,
        )

    if selected_source == "Własny CSV":
        if uploaded_file is None:
            st.info("Wgraj CSV, aby rozpocząć analizę. Wymagane są co najmniej 48 miesięcy.")
            return
        try:
            series, label = parse_series_csv(
                uploaded_file.getvalue(),
                uploaded_file.name,
            )
        except (ValueError, pd.errors.ParserError, UnicodeDecodeError) as error:
            st.error(f"Nie można wczytać pliku CSV: {error}")
            return
    else:
        path, label = SERIES_OPTIONS[selected_source]
        if not path.is_file():
            st.error(f"Nie znaleziono pliku danych: {path}")
            return
        try:
            series = load_builtin_series(str(path))
        except (ValueError, pd.errors.ParserError, UnicodeDecodeError) as error:
            st.error(f"Nie można wczytać danych: {error}")
            return

    available_methods = list(METHODS)
    if (series <= 0).any():
        available_methods.remove("Holt-Winters")
        st.warning(
            "Holt-Winters wymaga dodatnich wartości (sezonowość multiplikatywna), "
            "dlatego nie jest dostępny dla tego szeregu."
        )
    with st.sidebar:
        selected_methods = st.multiselect(
            "Metody prognozowania",
            options=available_methods,
            default=available_methods,
        )
    if not selected_methods:
        st.warning("Wybierz co najmniej jedną metodę prognozowania.")
        return

    if len(series) < 2 * TEST_MONTHS:
        st.error("Do walidacji potrzeba co najmniej 48 miesięcy danych.")
        return

    values = tuple(float(value) for value in series.to_numpy())
    dates = tuple(date.isoformat() for date in series.index)
    metrics = {}
    with st.spinner("Porównuję metody na ostatnich 24 miesiącach…"):
        for method_name in selected_methods:
            try:
                metrics[method_name] = evaluate_method(values, dates, method_name)
            except ValueError as error:
                # P1 z przeglądu (A-005): np. zero w okresie walidacji psuje MAPE.
                st.warning(f"Metoda {method_name} pominięta: {error}")
    if not metrics:
        st.error("Żadna metoda nie dała wyniku dla tego szeregu.")
        return

    best_method = min(metrics, key=lambda method: metrics[method]["MAPE"])
    with st.spinner(f"Tworzę prognozę na {horizon} miesięcy metodą {best_method}…"):
        future_forecast = forecast_future(
            values,
            dates,
            best_method,
            horizon,
        )

    render_metric_tiles(best_method, metrics, future_forecast)

    st.subheader(label)
    st.caption(
        f"Zakres: {series.index[0]:%Y-%m} – {series.index[-1]:%Y-%m} "
        f"({len(series)} miesięcy)"
    )
    render_history_chart(series, label)

    st.markdown("### Walidacja na ostatnich 24 miesiącach")
    st.caption(
        f"Najlepszą metodę wybieram według najniższego MAPE; "
        f"zwycięzca: {best_method}."
    )
    st.dataframe(
        format_metrics_table(metrics, best_method),
        hide_index=True,
        width="stretch",
    )

    render_future_chart(
        series,
        future_forecast,
        best_method,
        label,
        metrics[best_method]["RMSE"],
    )
    render_recommendation(series, metrics, best_method, future_forecast)


if __name__ == "__main__":
    main()
