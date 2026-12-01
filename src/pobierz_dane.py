"""Pobieranie miesięcznych szeregów produkcji z API Eurostatu."""

import csv
import json
import math
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import urlopen


API_URL = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/sts_inpr_m"
DATA_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"
SERIES = (
    {
        "name": "Niemcy — produkcja piwa (C11.05)",
        "geo": "DE",
        "nace_r2": "C1105",
        "filename": "eurostat_c1105_de.csv",
    },
    {
        "name": "Polska — produkcja napojów (C11)",
        "geo": "PL",
        "nace_r2": "C11",
        "filename": "eurostat_c11_pl.csv",
    },
)


def parse_jsonstat_series(dataset):
    """Rozwija odpowiedź JSON-Stat na (miesiąc, wartość), uwzględniając puste okresy."""
    dimension_ids = dataset["id"]
    sizes = dataset["size"]
    if len(dimension_ids) != len(sizes) or "time" not in dimension_ids:
        raise ValueError("Nieprawidłowa odpowiedź JSON-Stat: brak wymiaru czasu.")

    time_dimension = dataset["dimension"]["time"]
    category_index = time_dimension["category"]["index"]
    if isinstance(category_index, dict):
        periods = [
            period
            for period, _ in sorted(category_index.items(), key=lambda item: item[1])
        ]
    else:
        periods = list(category_index)

    time_position = dimension_ids.index("time")
    stride = math.prod(sizes[time_position + 1 :])
    raw_values = dataset.get("value", {})
    if isinstance(raw_values, list):
        get_value = lambda index: raw_values[index] if index < len(raw_values) else None
    else:
        get_value = lambda index: raw_values.get(str(index))

    values = [
        get_value(position * stride)
        for position in range(len(periods))
    ]
    observed_positions = [
        position for position, value in enumerate(values) if value is not None
    ]
    if not observed_positions:
        raise ValueError("Eurostat nie zwrócił żadnych wartości dla szeregu.")

    first_position = observed_positions[0]
    return list(zip(periods[first_position:], values[first_position:]))


def download_series(series):
    params = {
        "format": "JSON",
        "geo": series["geo"],
        "nace_r2": series["nace_r2"],
        "indic_bt": "PRD",
        "unit": "I21",
        "s_adj": "NSA",
        "lang": "EN",
    }
    url = f"{API_URL}?{urlencode(params)}"
    try:
        with urlopen(url, timeout=30) as response:
            dataset = json.load(response)
    except (HTTPError, URLError) as error:
        raise RuntimeError(f"Nie udało się pobrać danych Eurostatu ({url}): {error}") from error

    return parse_jsonstat_series(dataset)


def save_series(series, observations):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    output_path = DATA_DIR / series["filename"]
    with output_path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["date", "value"])
        writer.writerows(observations)

    missing_count = sum(value is None for _, value in observations)
    print(
        f'{series["name"]}: {observations[0][0]} – {observations[-1][0]}, '
        f"braki: {missing_count}, zapisano: {output_path}"
    )


def main():
    for series in SERIES:
        observations = download_series(series)
        save_series(series, observations)


if __name__ == "__main__":
    main()
