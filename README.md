# Prognoza popytu: piwo (Niemcy) i napoje (Polska)

Projekt zaliczeniowy z przedmiotu „AI w logistyce” (UWSB Merito). Zespół: Kacper, Emil, Dominik.

**Problem logistyczny:** planowanie produkcji i obsady zmian w browarze przy silnie sezonowym popycie.
**Rozwiązanie:** aplikacja webowa (Streamlit), która wczytuje szereg miesięczny z pliku, porównuje metody prognozowania (naiwna sezonowa, Holt-Winters, SARIMA) miarami MAE i MAPE i przekłada najlepszą prognozę na rekomendację planistyczną.

## Dane

| Zbiór | Zakres | Karta źródła |
| --- | --- | --- |
| Eurostat `sts_inpr_m`, NACE C11.05 (produkcja piwa), Niemcy, indeks 2021=100, NSA | 1991-01 do 2026-09 | [docs/karty_zrodel/eurostat_c1105_de.md](docs/karty_zrodel/eurostat_c1105_de.md) |
| Eurostat `sts_inpr_m`, NACE C11 (produkcja napojów), Polska, indeks 2021=100, NSA | 2000-01 do 2026-09 | [docs/karty_zrodel/eurostat_c11_pl.md](docs/karty_zrodel/eurostat_c11_pl.md) |

Źródło: Eurostat. Ponowne wykorzystanie dozwolone pod warunkiem podania źródła ([copyright notice](https://ec.europa.eu/eurostat/en/help/copyright-notice)).

## Uruchomienie

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python src/pobierz_dane.py       # pobiera szeregi Eurostatu do data/raw/
python src/analiza_eksploracyjna.py  # zapisuje wykresy do reports/figures/
python src/porownanie_metod.py   # porównuje prognozy na ostatnich 24 miesiącach
streamlit run app.py             # uruchamia aplikację prognozowania
python -m pytest                 # testy metod, rekomendacji i aplikacji
```

Porównanie zapisuje metryki MAE/MAPE do `reports/wyniki_metod.csv` oraz wykres
prognoz dla każdego szeregu do `reports/figures/`.

## Struktura

```text
app.py                  # interfejs Streamlit
src/                    # wczytanie danych, metody, metryki, rekomendacja
data/raw/               # szeregi z API Eurostatu zapisane przez src/pobierz_dane.py jako date,value; nie edytować ręcznie
data/przyklad/          # przykładowy CSV w formacie polskiego Excela do wgrania w aplikacji
notebooks/              # analiza eksploracyjna
tests/                  # testy (pytest)
docs/log_promptow.md    # prompty i użycia Copilota, ChatGPT i Claude
docs/karty_zrodel/      # karta źródła dla każdego zbioru
docs/zalozenia.md       # własne założenia, oddzielone od danych źródłowych
docs/zasady_pracy_z_ai.md
docs/wdrozenie.md       # wdrożenie na Streamlit Community Cloud i kod QR
docs/zrzuty_copilot/    # zrzuty ekranu podpowiedzi Copilota do raportu i prezentacji
```

## Wykorzystanie narzędzi AI

Większość kodu (pobieranie danych, analiza, metody, aplikacja) powstała w VS Code z GitHub Copilot. ChatGPT pomógł w interpretacji wyników, a Claude w planie projektu, doborze źródeł danych, przeglądzie kodu, module rekomendacji i testach. Każde użycie jest zapisane w [docs/log_promptow.md](docs/log_promptow.md). Zasady: [docs/zasady_pracy_z_ai.md](docs/zasady_pracy_z_ai.md).
