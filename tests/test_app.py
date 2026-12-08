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
