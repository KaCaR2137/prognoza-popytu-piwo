# Instrukcje dla GitHub Copilot w tym repozytorium

Projekt zaliczeniowy „AI w logistyce”: prognoza popytu (piwo DE, napoje PL), Python, pandas, statsmodels, Streamlit. Odpowiadaj po polsku.

## Obowiązkowa dokumentacja każdej zmiany

Po KAŻDEJ zmianie w plikach repozytorium (nowy plik, edycja, usunięcie), w tej samej odpowiedzi, dopisz wpis na KOŃCU pliku `docs/log_promptow.md`, w sekcji „Wpisy”. Nie pytaj, czy dopisać. Nie zmieniaj ani nie usuwaj wcześniejszych wpisów.

Format wpisu:

```markdown
### C-NNN | RRRR-MM-DD | osoba | GitHub Copilot (Agent / Chat / inline)
**Prompt (dokładnie):**
> pełna treść polecenia użytkownika, słowo w słowo
**Zmienione pliki:** ścieżki plików utworzonych, zmienionych lub usuniętych
**Co zrobiono:** 1-3 zdania
**Wynik:** konkretne liczby lub efekt (np. liczba wierszy, zakres dat, wynik testów)
**Weryfikacja:** jak sprawdzono, że działa (uruchomienie, test, porównanie); jeśli nie sprawdzono, napisz „nie sprawdzono”
**Ocena przydatności (1-5):** zostaw do uzupełnienia przez osobę
**Commit:** zostaw do uzupełnienia
```

Zasady:
- `NNN` to kolejny numer: weź najwyższy numer `C-` w pliku i dodaj 1.
- Data to dzisiejsza data. Osoba: jeśli jej nie znasz, wpisz „(uzupełnić)”.
- Prompt przepisuj dosłownie, bez skracania i poprawiania.
- Nie wymyślaj wyników. Wpisuj tylko liczby, które faktycznie wyszły z uruchomienia kodu.
- Dane w `data/raw/` są tylko do odczytu. Własne założenia zapisuj w `docs/zalozenia.md`, nie w danych.

## Styl kodu

- Funkcje z docstringami po polsku, nazwy zmiennych po angielsku lub polsku, ale spójnie w pliku.
- Ścieżki względne od katalogu głównego repozytorium.
- Nowe zależności dopisuj do `requirements.txt`.
