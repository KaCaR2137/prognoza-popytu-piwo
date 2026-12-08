# Checklista wymogów i przegląd kodu

Prowadzi: Claude (recenzent). Stan na **2026-12-08**, commit `1dc9cfd` na `main` (sekcje 1-4) i PR #3 (sekcja 5). **Termin oddania: 12.12.2026 (sobota).** Zostały 4 dni.
Legenda: ✅ spełnione · 🟡 częściowo · ❌ brak. Każdy status poparty tym, co faktycznie sprawdzono.

## 1. Wymogi zadania

| # | Wymóg | Status | Dowód / co brakuje |
| --- | --- | --- | --- |
| W1 | Zespół 2-3 osoby | ✅ | Kacper, Emil, Dominik (README) |
| W2 | Min. 2 metody prognozy | ✅ | 3 metody w `src/prognozy.py`: naiwna sezonowa, Holt-Winters, SARIMA |
| W3 | Miary MAE i MAPE | ✅ | `mae()`, `mape()` w `src/prognozy.py`; sprawdzone ręcznie na [100,200] vs [110,190]: MAE 10, MAPE 7,5% |
| W4 | Rekomendacja planistyczna | 🟡 | Jest w aplikacji (miesiące szczytowe, zapas 1,96·RMSE), ale tylko w punktach indeksu. Brak przeliczenia na jednostki operacyjne (Z-03 „do ustalenia”) |
| W5 | Aplikacja z UI i danymi z pliku | 🟡 | `app.py` działa (AppTest: DE i PL, horyzont 12 i 24, bez wyjątków). Upload CSV jest, ale nie przyjmuje CSV z polskiego Excela (średnik, przecinek dziesiętny) i wywala się przy zerze w danych (patrz P1, P2) |
| W6 | Aplikacja publicznie, mobilnie, kod QR | ✅ | Wdrożona 8.12 na https://prognoza-piwo.streamlit.app (publiczna), QR w `docs/qr_aplikacja.png`. Widok ~400 px sprawdzony. Przed prezentacją sprawdzić QR telefonem bez logowania |
| W7 | Repo GitHub | ✅ | `KaCaR2137/prognoza-popytu-piwo` |
| W8 | Copilot przy **projektowaniu** | 🟡 | Brak wpisu C-xxx z etapu projektowania (np. prośba o strukturę modułów); do dopisania przy kolejnej zmianie |
| W9 | Copilot przy **implementacji** | ✅ | C-001…C-005 w `docs/log_promptow.md` |
| W10 | Copilot przy **testowaniu** | ❌ | Folder `tests/` pusty. Potrzebne testy pytest pisane z Copilotem (patrz sekcja 3) |
| W11 | Zrzuty ekranu Copilota | ❌ | `docs/zrzuty_copilot/` pusty. Potrzebne min. 3-5 zrzutów do raportu i prezentacji |
| W12 | Prompty ChatGPT/Gemini na każdym etapie | ❌ | Jest tylko P-001 (etap: wyniki). Brakuje: dane, EDA, metody, rekomendacja, raport |
| W13 | Każda osoba w logu (min. 2×P, 1×C, wg `zasady_pracy_z_ai.md`) | ❌ | Wszystkie wpisy są Kacpra. Emil i Dominik: 0 wpisów |
| W14 | Karta źródła dla każdego zbioru | 🟡 | Są obie karty. Do uzupełnienia: „Data pobrania” (obie) i „Braki” (DE). Fakty z repo: pliki zapisane w commicie `187039b` 2026-12-01, 0 braków w obu szeregach (DE 429, PL 321 mies.) |
| W15 | Oddzielenie danych źródłowych od założeń | 🟡 | `docs/zalozenia.md` istnieje. Z-02 był sprzeczny z kodem (test 2024-01..2025-12 zamiast ostatnich 24 mies.), poprawia PR #3. Z-03 otwarte. Aplikacja nie oznacza jeszcze, co jest założeniem (np. Z-01 „produkcja = popyt”) |
| W16 | Raport 3-5 stron | ❌ | Brak. Sekcje: problem, rozwiązanie AI, dane, technologie, przykłady Copilota, problemy, wnioski |
| W17 | Prezentacja 5-10 min | ❌ | Brak. Elementy: problem, demo, funkcje AI, kod z Copilotem, ocena Copilota |
| W18 | Oceny przydatności i commity w logu Copilota | 🟡 | We wszystkich wpisach C-001…C-005 pola „Ocena (1-5)” i „Commit” = „(uzupełnić)”. Wpisy C są nie po kolei (C-005 przed C-003). Zbłąkana linia `:q` na końcu logu, usuwa ją PR #3 |

## 2. Przegląd kodu (stan `1dc9cfd`)

**Odtworzenie wyników:** `python src/porownanie_metod.py` na czystym środowisku (pandas 3.1.2, statsmodels 0.15.0, streamlit 1.68.0) daje te same MAE/MAPE co `reports/wyniki_metod.csv`; jedyna różnica to Holt-Winters PL w 4. miejscu po przecinku (8,5909 vs 8,5911), co wynika z optymalizatora. Wyniki są powtarzalne.

**Sensowność wyników:** test 2024-10…2026-09 (24 mies.). DE: wygrywa SARIMA (MAPE 4,61%), PL: wygrywa naiwna sezonowa (6,11%). Prognoza naiwna sprawdzona ręcznie: pierwszy miesiąc testu = wartość sprzed 12 miesięcy (96,0). MAPE 4-8% przy silnej sezonowości to realny poziom, bez śladów przecieku danych testowych do treningu.

### Do poprawy (przez Copilota)

| ID | Waga | Problem | Gdzie | Propozycja |
| --- | --- | --- | --- | --- |
| P1 | wysoka | Zero w okresie walidacji z wgranego CSV: `mape()` rzuca `ValueError`, którego `main()` nie łapie, więc aplikacja pokazuje traceback (sprawdzone) | `app.py`, pętla `evaluate_method` | Złapać błąd i pokazać `st.error`, albo odrzucać wartości ≤ 0 już w `parse_series_csv` |
| P2 | wysoka (demo) | CSV z polskiego Excela (`;` i przecinek dziesiętny) daje błąd „brak kolumn”; plik w cp1250 daje surowy komunikat `UnicodeDecodeError` (sprawdzone) | `parse_series_csv` | `pd.read_csv(..., sep=None, engine="python")`, zamiana `,`→`.` w wartościach, próba kodowania `cp1250` |
| P3 | średnia | `use_container_width` jest wycofane w Streamlit 1.68 (ostrzeżenie przy każdym wykresie); nieprzypięte wersje w `requirements.txt` grożą awarią na Streamlit Cloud | `app.py` (2× `st.plotly_chart`), `requirements.txt` | `width="stretch"`; przypiąć wersje (`pip freeze` dla 7-8 bibliotek) |
| P4 | średnia | Zapas `1,96·RMSE` opisany jako „±95%”. Zapas jest jednostronny, więc 1,96 odpowiada poziomowi obsługi ok. 97,5%; dla 95% byłoby 1,645 | `render_recommendation`, `render_metric_tiles` | Poprawić podpis albo dodać suwak poziomu obsługi (90/95/97,5%) |
| P5 | niska | Miesiące szczytowe liczone ze średniej z całej historii (DE od 1991), a kafelek „Szczyt prognozy” z prognozy; mogą się różnić | `render_recommendation` | Liczyć szczyty z ostatnich np. 5 lat albo z prognozy i napisać to w podpisie |
| P6 | niska | `st.metric(delta=...)` z tekstem pokazuje zieloną strzałkę w górę przy MAPE i zapasie, co sugeruje „dobrze/rośnie” | `render_metric_tiles` | `delta_color="off"` |
| P7 | niska | README opisuje `data/raw` jako „pliki jak pobrane”, a są tam już przetworzone CSV `date,value` | README | Doprecyzować opis albo przenieść do `data/processed` |

## 3. Testy do napisania z Copilotem (W10)

Propozycja zakresu `tests/test_prognozy.py` (polecenie dla Copilota, kod pisze Copilot):

1. `mae` i `mape` na małym ręcznym przykładzie (np. wyżej: 10 i 7,5%), błąd przy zerze i przy różnych długościach.
2. `naive_seasonal_forecast`: pierwsza prognoza = wartość sprzed 12 mies., długość = `steps`, indeks zaczyna się miesiąc po końcu treningu.
3. `holt_winters_forecast` i `sarima_forecast` na sztucznym szeregu sinus + trend (48 mies.): długość, brak NaN, MAPE poniżej progu.
4. `_validate_forecast_inputs`: < 24 obserwacji, braki, `steps < 1` dają `ValueError`.
5. `app.parse_series_csv`: poprawny CSV, brak kolumn, zdublowany miesiąc, luka w miesiącach, < 48 mies.
6. Test aplikacji przez `streamlit.testing.v1.AppTest`: start bez wyjątków, 3 kafelki.

## 4. Kolejność prac pod termin 12.12

Zasada: najpierw to, bez czego projekt nie przejdzie (wymogi ❌), potem szlify. Po merge PR #3 statusy W4, W5 i P1-P7 przechodzą na ✅/🟡.

| Dzień | Co | Kto | Wymóg |
| --- | --- | --- | --- |
| **wt 8.12 (dziś)** | Merge PR #3, potem #2 i #1 (konflikt w logu: zostawić wszystkie wpisy) | Kacper | — |
| **śr 9.12** | Wdrożenie na Streamlit Community Cloud + kod QR (bez tego nie ma demo na telefonie) | Kacper | W6 |
| śr 9.12 | 3 zadania z Copilotem z wpisu A-005 (testy + wyjaśnienie `plan_produkcji`), każde jako C-xxx ze zrzutem; 1 wpis z etapu projektowania (np. „zaproponuj strukturę modułów”) | Kacper | W8, W10, W11 |
| śr 9.12 | Prompty ChatGPT/Gemini dla brakujących etapów: dane, EDA, metody, rekomendacja (po 1, dosłownie w logu) | Kacper | W12 |
| śr-czw | Emil i Dominik: każdy 2 × P (ChatGPT) i 1 × C (Copilot, np. prosty test), wpisy w logu | Emil, Dominik | W13 |
| **czw 10.12** | Raport 3-5 stron z notatek (`docs/notatki/`) | Kacper + wątek notatek | W16 |
| czw 10.12 | Uzupełnić karty źródeł (data pobrania, braki) i oceny 1-5 w C-001…C-005 | Kacper / Emil | W14, W18 |
| **pt 11.12** | Prezentacja 5-10 min + próba demo na telefonie przez QR | Kacper, Dominik (slajdy) | W17 |
| sob 12.12 | Oddanie; aplikacja przełączona na publiczną | Kacper | — |

Do odpuszczenia, jeśli zabraknie czasu: Z-03 (przeliczenie na hektolitry). Wystarczy opisać to w raporcie jako ograniczenie.

## 5. Przegląd PR #3 (wątek kodu, commity `100a505` i `6b70d3a`)

**Sprawdzone:** `python -m pytest` na czystym venv z przypiętymi wersjami: 23 passed (2 ostrzeżenia zbieżności SARIMA na sztucznym szeregu, nie błąd). AppTest DE: bez wyjątków, 3 kafelki (SARIMA, lipiec 2027, 11,8%), 3 tabele. P1-P7 rozwiązane zgodnie z opisem; CSV z `;`, przecinkiem i cp1250 przy datach `RRRR-MM` wczytuje się poprawnie.

| ID | Status | Uwaga |
| --- | --- | --- |
| R1 | ✅ poprawione w `6b70d3a` (sprawdzone: plik dd.mm.rrrr, cp1250, `;` wczytuje się, 60 mies.; 24 passed) | Daty z polskiego Excela `dd.mm.rrrr` (np. `01.02.2020`) są czytane jako miesiąc-dzień, więc plik odpada z mylącym komunikatem „tylko jedna obserwacja na miesiąc” (sprawdzone na 60-miesięcznym pliku). Poprawka: `pd.to_datetime(..., dayfirst=True)` albo jawne formaty `%Y-%m`, `%Y-%m-%d`, `%d.%m.%Y` |
| R2 | otwarte (wymóg) | Kod i 23 testy napisał Claude, nie Copilot. Log A-005 to uczciwie opisuje, ale wymóg W10 („Copilot przy testowaniu”) nadal wymaga własnych testów Copilota (C-xxx + zrzuty). Lista 3 zadań dla Copilota jest w A-005 |
| R3 | ✅ poprawione w `6b70d3a` | Podpis pod zapasem: „...byłoby 1,645 × RMSE), Podany w punktach...”: duża litera po przecinku; stała `Z_95` w `src/rekomendacja.py` oznacza w praktyce 97,5% (nazwa myląca) |
| R4 | proces | PR #1, #2 i #3 dopisują na końcu `docs/log_promptow.md`, więc drugi i trzeci merge da konflikt: zostawić wszystkie wpisy (A-003 notatki, A-004 przegląd, A-005 kod) |
