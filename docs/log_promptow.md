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
> Przeczytaj karty źródeł w folderze docs i README. Napisz w Pythonie skrypt src/pobierz_dane.py, który pobierze z API Eurostatu oba szeregi z kart (Niemcy piwo C11.05, Polska napoje C11), zapisze je jako CSV w data/raw i wypisze zakres dat oraz liczbę braków.
**Zmienione pliki:** src/pobierz_dane.py, data/raw/ (pliki CSV), README.md
**Co zrobiono:** skrypt pobiera z API Eurostatu dwa szeregi miesięczne (DE C11.05 piwo, PL C11 napoje) i zapisuje je do `data/raw`.
**Wynik:** DE 1991-01 do 2026-09, 429 miesięcy; PL 2000-01 do 2026-09, 321 miesięcy; 0 braków.
**Weryfikacja:** (uzupełnić: np. porównanie liczby miesięcy z zakresem dat w karcie źródła)
**Ocena przydatności (1-5):** (uzupełnić)
**Commit:** (uzupełnić)

### C-003 | 2026-12-01 | Kacper | GitHub Copilot (Agent)
**Prompt (dokładnie):**
> Napisz moduł src/prognozy.py z funkcjami dla trzech metod: naiwna sezonowa, Holt-Winters (statsmodels ExponentialSmoothing, trend addytywny, sezonowość multiplikatywna, okres 12) i SARIMA (statsmodels SARIMAX, rząd (1,1,1)(1,1,1,12)). Dodaj funkcje liczące MAE i MAPE. Napisz skrypt src/porownanie_metod.py, który dla obu szeregów z data/raw odetnie ostatnie 24 miesiące jako zbiór testowy, wytrenuje każdą metodę na reszcie, policzy MAE i MAPE, zapisze tabelę do reports/wyniki_metod.csv i wykres prognoza vs rzeczywistość do reports/figures. Uruchom i pokaż tabelę wyników.
**Zmienione pliki:** src/prognozy.py, src/porownanie_metod.py, README.md, reports/wyniki_metod.csv, reports/figures/, docs/log_promptow.md
**Co zrobiono:** Dodano trzy metody prognozowania, miary MAE/MAPE oraz porównanie na ostatnich 24 miesiącach każdego szeregu. README zawiera instrukcję uruchomienia i lokalizacje raportów.
**Wynik:** DE — naiwna MAE 5.667 / MAPE 5.77%, Holt-Winters 5.746 / 5.85%, SARIMA 4.640 / 4.61%; PL — naiwna 6.450 / 6.11%, Holt-Winters 8.591 / 8.20%, SARIMA 7.457 / 7.41%.
**Weryfikacja:** Uruchomiono porównanie dla obu plików; wygenerowano tabelę CSV z 6 wierszami i po jednym wykresie PNG dla każdego szeregu.
**Ocena przydatności (1-5):** (uzupełnić)
**Commit:** (uzupełnić)

### A-002 | 2026-12-01 | Kacper | Claude
**Prompt (dokładnie):**
> stworz plik w ktorym po kazdej zmianie bedzie notatka z promptem ktory to robi, taka dokumentacja.
**Zmienione pliki:** .github/copilot-instructions.md, CLAUDE.md, docs/log_promptow.md
**Co zrobiono:** instrukcje dla Copilota i Claude, żeby po każdej zmianie same dopisywały wpis do tego logu (prompt dosłownie, pliki, wynik, weryfikacja). Dopisano wpis C-001 dla skryptu pobierającego dane.
**Wynik:** od teraz Copilot w VS Code czyta `.github/copilot-instructions.md` automatycznie przy każdym zapytaniu w czacie i w trybie Agent.
**Weryfikacja:** do sprawdzenia przy najbliższej zmianie przez Copilota: czy wpis C-002 pojawi się sam.

### C-002 | 2026-12-01 | Kacper | GitHub Copilot (Agent)
**Prompt (dokładnie):**
> Napisz skrypt src/analiza_eksploracyjna.py, który wczyta oba pliki CSV z data/raw i zapisze w folderze reports/figures: 1) wykres liniowy całego szeregu, 2) dekompozycję sezonową (statsmodels seasonal_decompose, okres 12), 3) wykres średniej wartości dla każdego miesiąca. Wypisz w terminalu, który miesiąc ma najwyższą i najniższą średnią oraz siłę sezonowości. Uruchom skrypt i sprawdź, czy wykresy się zapisały.
**Zmienione pliki:** src/analiza_eksploracyjna.py, requirements.txt, README.md, docs/log_promptow.md
**Co zrobiono:** Dodano skrypt tworzący trzy wykresy dla każdego szeregu, liczący średnie dla miesięcy i wypisujący siłę sezonowości. Dodano matplotlib jako bezpośrednią zależność do rysowania i instrukcję uruchomienia w README.
**Wynik:** Zapisano 6 wykresów. DE: lipiec 157.66, luty 107.89, siła sezonowości 0.838; PL: czerwiec 104.80, styczeń 61.81, siła sezonowości 0.856.
**Weryfikacja:** Uruchomiono skrypt w środowisku .venv; sprawdzono, że wszystkie 6 plików to poprawne obrazy PNG.
**Ocena przydatności (1-5):** (uzupełnić)
**Commit:** (uzupełnić)
