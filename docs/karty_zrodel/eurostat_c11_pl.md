# Karta źródła: Eurostat, produkcja napojów, Polska

| Pole | Wartość |
| --- | --- |
| Nazwa zbioru | Production in industry - monthly data (`sts_inpr_m`) |
| Wydawca | Eurostat (dane przekazane przez GUS) |
| Link (API) | https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/sts_inpr_m?format=JSON&geo=PL&nace_r2=C11&s_adj=NSA&unit=I21&lang=EN |
| Data pobrania | 2026-12-01 (skrypt `src/pobierz_dane.py`, commit `187039b`) |
| Zakres | Polska (PL), miesięcznie, 2000-01 do 2026-09, 321 obserwacji bez luk (stan 1.12.2026) |
| Kluczowe zmienne | NACE C11 „Manufacture of beverages”; wskaźnik PRD; jednostka I21 = indeks 2021=100; NSA |
| Braki | Brak danych przed 2000-01; w zakresie 2000-01 do 2026-09 brak luk (321 obserwacji, sprawdzone 8.12.2026) |
| Wartości wstępne | Status „p” (provisional) |
| Licencja | Jak w karcie DE: ponowne wykorzystanie dozwolone pod warunkiem podania źródła - https://ec.europa.eu/eurostat/en/help/copyright-notice |
| Ograniczenia | Agregat wszystkich napojów (piwo, wódka, wino, napoje bezalkoholowe, woda), nie samo piwo. Dla piwa w Polsce Eurostat C11.05 nie ma danych (sprawdzone 1.12.2026) |
| Przydatność | Średnio-wysoka: polski rynek, 26 lat, sezonowość. Pokazuje, czy wnioski z DE przenoszą się na polskie dane |
