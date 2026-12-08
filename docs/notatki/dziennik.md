# Dziennik projektu

Chronologicznie: co zrobiono, jakie decyzje i problemy. Każdy wpis z commitem lub wpisem w logu promptów.

## 2026-12-01

- **Decyzja: dane.** Eurostat `sts_inpr_m`: DE C11.05 (piwo) + PL C11 (napoje). Odrzucone: FRED (licencja zakazuje ML), TTB USA (artefakt kwartalny), GUS (brak potwierdzonych miesięcznych danych o piwie). Problem: C11.05 dla PL pusty → PL z agregatu C11. (A-001)
- **Decyzja: stos i forma.** Python + statsmodels + Streamlit; aplikacja publicznie na Streamlit Community Cloud, układ pod telefon, QR na prezentacji. (A-001)
- **Szkielet repo**: README, karty źródeł, log promptów, założenia, zasady pracy z AI. (`e14d493`)
- **Automatyczny log promptów**: `.github/copilot-instructions.md` każe Copilotowi dopisywać wpis C-xxx po każdej zmianie. (`ef26f85`, A-002) Zadziałało przy C-002 do C-005.
- **Pobieranie danych** z API Eurostatu: DE 429 mies., PL 321 mies., 0 braków. (`187039b`, C-001)
- **EDA**: 6 wykresów, sezonowość 0,838 DE / 0,856 PL. (`9fda567`, C-002)
- **Porównanie metod** na 24 mies.: DE SARIMA 4,61%, PL naiwna sezonowa 6,11%. (`9fda567`, C-003)
- **ChatGPT o przegranej Holt-Wintersa**: odpowiedź częściowo błędna (zakładała brak sezonowości i naiwną niesezonową), skorygowana na danych. (`56571ae`, P-001)
- **Aplikacja Streamlit**: wybór szeregu, upload CSV, metody, horyzont 6-24, tabela metryk, prognoza, rekomendacja. (`c46b579`, C-004)
- **Poprawki UI**: czytelność w trybie ciemnym, pasmo ±1,96·RMSE, 3 kafelki KPI. (`1dc9cfd`, C-005)

## 2026-12-08

- **Decyzja: podział pracy na 3 wątki Claude** (kod, weryfikacja i kontrola wymogów, notatki). Kluczowe fragmenty kodu nadal przez Copilota (wymóg zadania).
- **Notatki** w `docs/notatki/`; Claude ponownie uruchomił `porownanie_metod.py` i `analiza_eksploracyjna.py`: wyniki zgodne z zapisanymi. (A-003)
- **Przegląd kodu i wymogów** (wątek weryfikacji, PR #2): poprawione Z-02, usunięta linia `:q` z logu, dodana `docs/wymogi_checklista.md` (18 wymogów). Znalezione błędy: P1 zero w CSV → traceback, P2 CSV z polskiego Excela, P4 opis poziomu obsługi dla 1,96·RMSE.
- **Rekomendacja planistyczna i testy** (wątek kodu, PR #3, A-005): plan 12 mies. z buforem i sygnałem ±10% (Z-04), poprawki P1-P7, 24 testy pytest. Problem: SARIMA na gładkim sztucznym szeregu nie zbiega i daje ujemną prognozę. Numeracja logu ustalona: A-003 notatki, A-004 przegląd, A-005 kod.
- **Merge PR #1-#3 do main** (`92b1608`, za zgodą Kacpra). Liczby rekomendacji sprawdzone na main: DE szczyt 2027-07 +22,1%, PL 2027-07 +22,6%; 24 testy przechodzą. (A-007)
- **Wdrożenie** na Streamlit Community Cloud: https://prognoza-piwo.streamlit.app, kod QR `docs/qr_aplikacja.png`; Claude klikał w przeglądarce Kacpra, logowanie i zgodę GitHub zrobił Kacper. (A-008)
