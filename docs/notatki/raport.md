# Raport: punkty do rozdziałów

Układ zgodny z treścią zadania: problem, rozwiązanie AI, dane, technologie, przykłady Copilota, problemy, wnioski. Oznaczenia [F]/[Z]/[O] opisane w [README.md](README.md).

## 1. Problem logistyczny

- [O] Planowanie produkcji i obsady zmian w browarze przy silnie sezonowym popycie: za mało mocy latem to braki, za dużo zimą to koszty zapasu i przestoje.
- [F] Sezonowość jest silna w obu szeregach: siła sezonowości 0,838 (DE piwo) i 0,856 (PL napoje); szczyt DE lipiec (średnia 157,66), dołek luty (107,89); szczyt PL czerwiec (104,80), dołek styczeń (61,81). Źródło: `src/analiza_eksploracyjna.py`, wpis C-002 (sprawdzone 8.12.2026).
- [O] Kontekst praktyczny: Kacper pracuje w branży piwowarskiej; można dodać 1-2 zdania z perspektywy planisty (bez danych firmowych).

## 2. Rozwiązanie z wykorzystaniem AI

- [F] Aplikacja Streamlit (`app.py`): wybór szeregu (DE/PL) lub upload własnego CSV (data, wartość), wybór metod, horyzont 6-24 mies.; porównanie MAE/MAPE na ostatnich 24 mies., wykres prognozy najlepszej metody, rekomendacja planistyczna. Źródło: C-004, C-005.
- [F] (PR #3; sprawdzone na `main` 8.12.2026) Nowa rekomendacja w `src/rekomendacja.py`: plan na 12 mies. z buforem 1,96·RMSE i sygnałem szczyt/dołek/standard (±10% wobec średniej z ostatnich 12 mies., założenie Z-04). Wyniki wg PR #3: DE (SARIMA) szczyt 2027-07, +22,1%, 4 mies. szczytowe, 5 dołka; PL (naiwna sezonowa) szczyt 2027-07, +22,6%, 3 szczytowe, 2 dołka.
- [Z] Z-04: próg ±10% przyjęty umownie jako odchylenie wymagające zmiany obsady.
- [F] Wersja z 1.12 (przed PR #3): 3 miesiące szczytowe z % odchylenia od średniej + zapas bezpieczeństwa = 1,96 × RMSE najlepszej metody (w punktach indeksu, nie w hektolitrach). Źródło: `app.py`, funkcja `render_recommendation`.
- [Z] Zapas 1,96 × RMSE zakłada normalny rozkład błędów i pomija czas dostawy. Uwaga z przeglądu kodu (PR #2, P4): jako bufor jednostronny to ok. 97,5% poziomu obsługi, a nie 95%, jak podaje podpis w aplikacji.
- [F] Narzędzia AI w procesie: Copilot (Agent) pisał kod, ChatGPT interpretował wyniki (P-001), Claude zaplanował projekt, znalazł i zweryfikował źródła danych (A-001). Pełny log: [../log_promptow.md](../log_promptow.md).
- [O] Ważne do podkreślenia: „AI” w projekcie to dwie warstwy: (1) modele prognostyczne (statystyczne, nie uczenie głębokie) i (2) asystenci AI w procesie wytwarzania. Warto to nazwać wprost, żeby prowadzący nie szukał sieci neuronowej.

## 3. Dane

- [F] DE: Eurostat `sts_inpr_m`, NACE C11.05 (produkcja piwa), indeks 2021=100, NSA, 1991-01 do 2026-09, 429 mies., 0 braków. Karta: [../karty_zrodel/eurostat_c1105_de.md](../karty_zrodel/eurostat_c1105_de.md).
- [F] PL: Eurostat `sts_inpr_m`, NACE C11 (produkcja wszystkich napojów), indeks 2021=100, NSA, 2000-01 do 2026-09, 321 mies., 0 braków. Karta: [../karty_zrodel/eurostat_c11_pl.md](../karty_zrodel/eurostat_c11_pl.md).
- [F] Dla Polski C11.05 (samo piwo) w Eurostacie jest puste (sprawdzone 1.12.2026), stąd agregat C11.
- [F] Licencja: reuse dozwolony z podaniem źródła (Eurostat copyright notice).
- [Z] Z-01: indeks produkcji traktujemy jako miarę popytu.
- [F] Ograniczenia: indeks, nie hektolitry; produkcja, nie sprzedaż; ostatnie miesiące wstępne („p”); PL to wszystkie napoje, nie samo piwo.
- Wykresy do raportu: `reports/figures/*_szereg.png`, `*_dekompozycja.png`, `*_srednia_miesieczna.png`.

## 4. Technologie

- [F] Python, pandas, numpy, statsmodels, matplotlib, plotly, scikit-learn, Streamlit, pytest (`requirements.txt`).
- [F] Metody (`src/prognozy.py`): naiwna sezonowa (ten sam miesiąc rok wcześniej), Holt-Winters (ExponentialSmoothing, trend addytywny, sezonowość multiplikatywna, okres 12), SARIMA (1,1,1)(1,1,1,12).
- [F] Walidacja: ostatnie 24 mies. jako test (2024-10 do 2026-09), trening do 2024-09. Miary MAE i MAPE.
- [F] Narzędzia pracy: VS Code + GitHub Copilot (Agent), GitHub (repo prywatne), ChatGPT, Claude.
- [F] Hosting: Streamlit Community Cloud, https://prognoza-piwo.streamlit.app, aplikacja publiczna, Python 3.13; kod QR `docs/qr_aplikacja.png`. W chmurze te same liczby co lokalnie (A-008).

## 5. Wyniki (do rozdziału „rozwiązanie” lub osobno)

Źródło: `reports/wyniki_metod.csv`, C-003. Sprawdzone 8.12.2026 ponownym uruchomieniem `src/porownanie_metod.py`: te same wartości (Holt-Winters PL różni się dopiero na 4. miejscu po przecinku, efekt optymalizatora).

| Szereg | Metoda | MAE | MAPE |
| --- | --- | --- | --- |
| DE piwo | Naiwna sezonowa | 5,667 | 5,77% |
| DE piwo | Holt-Winters | 5,746 | 5,85% |
| DE piwo | **SARIMA** | **4,640** | **4,61%** |
| PL napoje | **Naiwna sezonowa** | **6,450** | **6,11%** |
| PL napoje | Holt-Winters | 8,591 | 8,20% |
| PL napoje | SARIMA | 7,457 | 7,41% |

- [F] DE: wygrywa SARIMA; PL: wygrywa metoda naiwna sezonowa.
- [F] Holt-Winters jest najsłabszy na obu szeregach (DE minimalnie: 5,85% vs 5,77%).
- [F] Aplikacja dla DE (AppTest, wg C-005): najlepsza SARIMA, MAPE 4,61%; szczyt prognozy lipiec 2027, +23,3% vs średnia prognozy; zapas bezpieczeństwa 11,8%. Liczby zgłoszone przez Copilota, Claude ich jeszcze nie odtworzył.
- [O] Interpretacja: przy silnej i stabilnej sezonowości „ten sam miesiąc rok temu” jest mocnym punktem odniesienia; bardziej złożony model wygrywa tylko na DE. Wniosek dla planisty: zawsze trzymać naiwną sezonową jako benchmark.
- [O] Jedno okno testowe (24 mies.) to mało, by twierdzić, że różnica 0,08 pp (DE naiwna vs HW) coś znaczy.

## 6. Przykłady użycia Copilota

Kandydaci na zrzuty ekranu / listingi (zrzuty w `docs/zrzuty_copilot/` jeszcze puste):

- C-001: jeden prompt → skrypt pobierający JSON-stat z API Eurostatu i zapis do CSV. Dobry przykład „z opisu w karcie źródła do działającego kodu”.
- C-003: prompt z dokładną specyfikacją modeli → `prognozy.py` + `porownanie_metod.py` + tabela wyników. Najlepszy przykład do prezentacji kodu.
- C-005: iteracja UI (tryb ciemny, pasmo ±1,96·RMSE, kafelki KPI) z samodzielną weryfikacją przez Streamlit AppTest.
- [F] Copilot sam dopisywał wpisy do logu dzięki `.github/copilot-instructions.md` (A-002) — mechanizm zadziałał (wpisy C-002 do C-005 powstały automatycznie).
- [F] 24 testy pytest w `tests/`, przechodzą (sprawdzone 8.12.2026 na `main`).
- [F] Copilot zauważył, że `streamlit` już jest w `requirements.txt`, i nie dodał duplikatu (C-004).
- Oceny przydatności 1-5 we wpisach C-001 do C-005: **do uzupełnienia przez Kacpra**.

## 7. Problemy i rozwiązania

- [F] Brak danych C11.05 dla PL (i CZ) w Eurostacie → wzięto agregat C11 (napoje) i opisano ograniczenie w karcie.
- [F] Odrzucone źródła: FRED (regulamin zakazuje użycia do ML), TTB USA (artefakt raportów kwartalnych), GUS (nie potwierdzono miesięcznych danych o piwie).
- [F] ChatGPT (P-001) wyjaśnił przegraną Holt-Wintersa „brakiem sezonowości” i opisał naiwną niesezonową; zweryfikowane na danych jako błędne (siła sezonowości 0,84-0,86). Dobry przykład krytycznej weryfikacji odpowiedzi AI.
- [F] SARIMA na idealnie gładkim sztucznym szeregu nie zbiega i daje ujemną prognozę; wyszło przy pisaniu testów (PR #3); test używa szeregu z szumem, na danych Eurostatu problem nie występuje. Wniosek: testy na danych syntetycznych ujawniają ograniczenia modeli.
- [F] Wyróżnienie najlepszej metody tłem było nieczytelne w trybie ciemnym → zamienione na pogrubienie i ✅ (C-005).
- [F] Założenie Z-02 (test 2024-01..2025-12) rozjechało się z kodem (ostatnie 24 mies.); przegląd poprawił Z-02 na „ostatnie 24 mies., domyślna prognoza 12 mies.” (PR #2).
- [F] Przegląd kodu (PR #2) znalazł: zero w wgranym CSV daje traceback (MAPE), CSV z polskiego Excela (średnik, przecinek) się nie wczytuje. Status poprawek: patrz [do_uzupelnienia.md](do_uzupelnienia.md).

## 8. Wnioski (szkic)

- [O] Nie ma jednej najlepszej metody: SARIMA dla DE, naiwna sezonowa dla PL. Aplikacja wybiera metodę per szereg na podstawie MAPE, co jest uzasadnione.
- [O] Dla planowania produkcji ważniejsze od wyboru modelu jest uchwycenie szczytu letniego (lipiec DE / czerwiec PL, średnia miesięczna szczytu wyższa od dołka o 46% w DE i 70% w PL, liczone ze średnich z C-002) i bufor na błąd prognozy.
- [O] Copilot przyspiesza pisanie kodu z dobrze opisanego polecenia; jakość zależy od precyzji promptu (konkretne biblioteki, parametry, ścieżki).
- [O] Odpowiedzi czatów AI trzeba weryfikować na danych (przykład P-001).
- [O] Dalszy rozwój: przeliczenie indeksu na hektolitry (Z-03), walidacja kroczącą (kilka okien), dane sprzedażowe zamiast produkcji.
