"""Test dymny aplikacji Streamlit: czy strona uruchamia się bez błędów.

Fragment przygotowany przez Claude (wpis A-005 w docs/log_promptow.md).
"""

from pathlib import Path

from streamlit.testing.v1 import AppTest

APP_PATH = str(Path(__file__).resolve().parents[1] / "app.py")


def test_aplikacja_startuje_na_danych_niemieckich():
    at = AppTest.from_file(APP_PATH, default_timeout=180).run()
    assert not at.exception
    assert len(at.metric) == 3
    assert at.metric[0].label == "Najlepsza metoda"


def test_aplikacja_przelacza_na_dane_polskie():
    at = AppTest.from_file(APP_PATH, default_timeout=180).run()
    at.sidebar.selectbox[0].select("Polska — napoje (C11)").run()
    assert not at.exception
    assert any("Plan na kolejne miesiące" in md.value for md in at.markdown)


def test_csv_z_polskiego_excela_z_datami_dd_mm_rrrr():
    """Regresja R1 z przeglądu: 01.02.2020 to luty, nie 2 stycznia."""
    import pandas as pd

    from app import parse_series_csv

    index = pd.date_range("2020-01-01", periods=60, freq="MS")
    lines = ["data;wartość"] + [
        f"{d:%d.%m.%Y};{100 + i % 12},5" for i, d in enumerate(index)
    ]
    series, _ = parse_series_csv("\r\n".join(lines).encode("cp1250"), "excel.csv")
    assert len(series) == 60
    assert series.index[1] == pd.Timestamp("2020-02-01")
    assert series.iloc[0] == 100.5
