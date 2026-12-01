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
