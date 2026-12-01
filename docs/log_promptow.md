# Log użycia narzędzi AI

Numeracja: `P-xxx` ChatGPT/Gemini, `C-xxx` GitHub Copilot, `A-xxx` Claude. ID wpisu podajemy w opisie commita.

## Szablony (skopiuj, nie usuwaj)

### P-000 | RRRR-MM-DD | osoba | ChatGPT / Gemini (model)
**Etap:** dane / EDA / metody / wyniki / rekomendacja / raport
**Cel:**
**Prompt (dokładnie):**
> 
**Odpowiedź (skrót 2-3 zdania, pełna w linku lub załączniku):**
**Co wykorzystaliśmy:**
**Co odrzuciliśmy i dlaczego:**
**Weryfikacja:**
**Plik / commit:**

### C-000 | RRRR-MM-DD | osoba | GitHub Copilot (inline / Chat)
**Komentarz lub polecenie:**
**Co wygenerował:**
**Poprawki ręczne:**
**Ocena przydatności (1-5) i dlaczego:**
**Zrzut ekranu:** docs/zrzuty_copilot/C-000.png
**Plik / commit:**

### A-000 | RRRR-MM-DD | osoba | Claude
**Cel:**
**Polecenie (skrót):**
**Co wykorzystaliśmy:**
**Weryfikacja:**

---

## Wpisy

### A-001 | 2026-12-01 | Kacper | Claude
**Cel:** plan projektu, wyszukanie publicznych zbiorów danych i sprawdzenie licencji.
**Polecenie (skrót):** propozycje zbiorów danych (min. 3-4 lata historii), plan na 3 osoby, stos technologiczny, struktura repo, szablon logu promptów.
**Co wykorzystaliśmy:** wybór zbiorów Eurostat C11.05 (DE) i C11 (PL), stos Python/Streamlit/statsmodels, ta struktura repo.
**Weryfikacja:** zakresy danych sprawdzone w API Eurostatu 1.12.2026; Eurostat C11.05 dla Polski zwraca puste dane, dlatego dla PL bierzemy C11.

### C-001 | 2026-12-01 | Kacper | GitHub Copilot (Agent)
**Prompt (dokładnie):**
> (uzupełnić: wklej dokładny prompt z Copilot Chat)
**Zmienione pliki:** src/pobierz_dane.py, data/raw/ (pliki CSV), README.md
**Co zrobiono:** skrypt pobiera z API Eurostatu dwa szeregi miesięczne (DE C11.05 piwo, PL C11 napoje) i zapisuje je do `data/raw`.
**Wynik:** DE 1991-01 do 2026-09, 429 miesięcy; PL 2000-01 do 2026-09, 321 miesięcy; 0 braków.
**Weryfikacja:** (uzupełnić: np. porównanie liczby miesięcy z zakresem dat w karcie źródła)
**Ocena przydatności (1-5):** (uzupełnić)
**Commit:** (uzupełnić)

### A-002 | 2026-12-01 | Kacper | Claude
**Prompt (dokładnie):**
> stworz plik w ktorym po kazdej zmianie bedzie notatka z promptem ktory to robi, taka dokumentacja.
**Zmienione pliki:** .github/copilot-instructions.md, CLAUDE.md, docs/log_promptow.md
**Co zrobiono:** instrukcje dla Copilota i Claude, żeby po każdej zmianie same dopisywały wpis do tego logu (prompt dosłownie, pliki, wynik, weryfikacja). Dopisano wpis C-001 dla skryptu pobierającego dane.
**Wynik:** od teraz Copilot w VS Code czyta `.github/copilot-instructions.md` automatycznie przy każdym zapytaniu w czacie i w trybie Agent.
**Weryfikacja:** do sprawdzenia przy najbliższej zmianie przez Copilota: czy wpis C-002 pojawi się sam.
