# Założenia własne

Wszystko, czego nie ma w danych źródłowych, zapisujemy tutaj i oznaczamy w aplikacji i raporcie jako założenie.

| ID | Założenie | Uzasadnienie | Gdzie użyte |
| --- | --- | --- | --- |
| Z-01 | Indeks produkcji traktujemy jako miarę popytu (produkcja nadąża za sprzedażą w skali miesiąca) | Brak publicznych miesięcznych danych o sprzedaży piwa z jasną licencją | cały projekt |
| Z-02 | Podział: test = ostatnie 24 miesiące szeregu (obecnie 2024-10 do 2026-09), trening = wszystko wcześniej; prognoza domyślnie 12 miesięcy (w aplikacji 6-24) | Test obejmuje 2 pełne sezony; tak liczy `src/porownanie_metod.py` i `app.py` (poprawione 2026-12-08, wcześniej wpisany był podział do 2023-12, niezgodny z kodem) | modele, wyniki |
| Z-03 | (do ustalenia) Scenariusz przeliczenia indeksu na hektolitry dla przykładowego browaru | Rekomendacja planistyczna w jednostkach z hali produkcyjnej | rekomendacja |
| Z-04 | Sygnał planistyczny: miesiąc prognozy ≥ +10% wobec średniej z ostatnich 12 miesięcy = szczyt, ≤ −10% = dołek, reszta = standard; bufor = 1,96 × RMSE z walidacji | Próg 10% przyjęty umownie jako odchylenie wymagające zmiany obsady; bufor jednostronny: 1,96 to ok. 97,5% poziomu obsługi przy normalnych błędach (95% = 1,645) | `src/rekomendacja.py`, aplikacja |
