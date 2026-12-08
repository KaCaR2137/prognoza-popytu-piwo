# Założenia własne

Wszystko, czego nie ma w danych źródłowych, zapisujemy tutaj i oznaczamy w aplikacji i raporcie jako założenie.

| ID | Założenie | Uzasadnienie | Gdzie użyte |
| --- | --- | --- | --- |
| Z-01 | Indeks produkcji traktujemy jako miarę popytu (produkcja nadąża za sprzedażą w skali miesiąca) | Brak publicznych miesięcznych danych o sprzedaży piwa z jasną licencją | cały projekt |
| Z-02 | Podział: test = ostatnie 24 miesiące szeregu (przy danych do 2026-09: trening do 2024-09, test 2024-10 do 2026-09), domyślna prognoza 12 miesięcy | Test obejmuje 2 pełne sezony; tak liczy kod (`TEST_MONTHS = 24` w `src/porownanie_metod.py` i `app.py`) | modele, wyniki |
| Z-03 | (do ustalenia) Scenariusz przeliczenia indeksu na hektolitry dla przykładowego browaru | Rekomendacja planistyczna w jednostkach z hali produkcyjnej | rekomendacja |
