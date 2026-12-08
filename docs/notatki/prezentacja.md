# Prezentacja: plan slajdów (cel 8 min)

Wymagane elementy z zadania: problem, demo, funkcje AI, kod z Copilotem, ocena Copilota.

| # | Slajd | Treść | Czas |
| --- | --- | --- | --- |
| 1 | Tytuł | Prognoza popytu: piwo DE i napoje PL; zespół; kod QR do aplikacji | 0:20 |
| 2 | Problem | Sezonowy popyt w browarze → planowanie produkcji i zmian. Wykres średniej miesięcznej DE (`reports/figures/eurostat_c1105_de_srednia_miesieczna.png`): lipiec 157,66 vs luty 107,89 | 1:00 |
| 3 | Dane | 2 szeregi Eurostatu, 429 i 321 miesięcy, 0 braków; indeks, nie hektolitry (założenie Z-01) | 0:40 |
| 4 | Metody i wyniki | 3 metody, test na 24 mies.; tabela MAE/MAPE: DE wygrywa SARIMA (4,61%), PL naiwna sezonowa (6,11%) | 1:20 |
| 5 | Demo | Na żywo w aplikacji (scenariusz niżej) | 2:00 |
| 6 | Funkcje AI | Modele prognostyczne + asystenci AI w procesie (Copilot, ChatGPT, Claude); log promptów | 0:40 |
| 7 | Kod z Copilotem | Prompt C-003 obok wygenerowanego `src/prognozy.py` (zrzut ekranu z VS Code) | 1:00 |
| 8 | Ocena Copilota | Co działało, co trzeba było poprawiać; oceny 1-5 z logu; przykład weryfikacji ChatGPT (P-001) | 0:40 |
| 9 | Wnioski | 3 zdania z raportu, rozdz. 8 | 0:20 |

## Scenariusz demo

1. Otworzyć aplikację z telefonu przez QR (lub laptop jako zapas).
2. Domyślnie Niemcy: pokazać kafelki KPI (najlepsza metoda, szczyt prognozy, zapas).
3. Tabela MAE/MAPE z wyróżnioną metodą ✅.
4. Wykres prognozy: 36 mies. historii + pasmo ±1,96·RMSE.
5. Przełączyć na Polskę: pokazać, że wygrywa inna metoda.
6. Upload własnego CSV (przygotować mały plik `data,wartość` przed prezentacją).
7. Sekcja „Rekomendacja planistyczna”.

## Do przygotowania

- [x] Wdrożenie: https://prognoza-piwo.streamlit.app, kod QR w `docs/qr_aplikacja.png` (A-008).
- Zrzuty ekranu Copilota do `docs/zrzuty_copilot/` (folder pusty).
- Plik CSV do demo uploadu.
- Podział mówienia: kto prowadzi które slajdy (Kacper / Emil / Dominik).
