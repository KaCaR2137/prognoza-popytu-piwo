# Karta źródła: Eurostat, produkcja piwa, Niemcy

| Pole | Wartość |
| --- | --- |
| Nazwa zbioru | Production in industry - monthly data (`sts_inpr_m`) |
| Wydawca | Eurostat |
| Link (API) | https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/sts_inpr_m?format=JSON&geo=DE&nace_r2=C1105&lang=EN |
| Data pobrania | 2026-12-01 (skrypt `src/pobierz_dane.py`, commit `187039b`) |
| Zakres | Niemcy (DE), miesięcznie, 1991-01 do 2026-09 (stan 1.12.2026) |
| Kluczowe zmienne | NACE C11.05 „Manufacture of beer”; wskaźnik PRD (wolumen produkcji); jednostka I21 = indeks 2021=100; korekta NSA (bez wyrównania) - tej używamy, bo prognozujemy sezonowość |
| Braki | 0 pustych miesięcy w zakresie 1991-01 do 2026-09 (429 obserwacji, sprawdzone 8.12.2026) |
| Wartości wstępne | Ostatnie miesiące mają status „p” (provisional), mogą zostać zrewidowane |
| Licencja | „Reuse of statistical data, metadata, publications, and other dissemination tools published on this website for commercial or non-commercial purposes is authorised provided the source is acknowledged.” - https://ec.europa.eu/eurostat/en/help/copyright-notice ; cytować DOI zbioru + datę dostępu |
| Ograniczenia | Indeks, nie hektolitry; produkcja, nie sprzedaż; rynek niemiecki, nie polski; zmiany metodologiczne i bazy indeksu w czasie |
| Przydatność | Wysoka: 35 lat danych, wyraźna sezonowość letnia, czysta kategoria „piwo”. Dobra do porównania metod sezonowych |
