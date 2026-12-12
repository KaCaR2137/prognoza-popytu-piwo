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

### A-002 | 2026-12-01 | Kacper | Claude
**Prompt (dokładnie):**
> stworz plik w ktorym po kazdej zmianie bedzie notatka z promptem ktory to robi, taka dokumentacja.
**Zmienione pliki:** .github/copilot-instructions.md, CLAUDE.md, docs/log_promptow.md
**Co zrobiono:** instrukcje dla Copilota i Claude, żeby po każdej zmianie same dopisywały wpis do tego logu (prompt dosłownie, pliki, wynik, weryfikacja). Dopisano wpis C-001 dla skryptu pobierającego dane.
**Wynik:** od teraz Copilot w VS Code czyta `.github/copilot-instructions.md` automatycznie przy każdym zapytaniu w czacie i w trybie Agent.
**Weryfikacja:** do sprawdzenia przy najbliższej zmianie przez Copilota: czy wpis C-002 pojawi się sam.

### C-001 | 2026-12-01 | Kacper | GitHub Copilot (Agent)
**Prompt (dokładnie):**
> Przeczytaj karty źródeł w folderze docs i README. Napisz w Pythonie skrypt src/pobierz_dane.py, który pobierze z API Eurostatu oba szeregi z kart (Niemcy piwo C11.05, Polska napoje C11), zapisze je jako CSV w data/raw i wypisze zakres dat oraz liczbę braków.
**Zmienione pliki:** src/pobierz_dane.py, data/raw/ (pliki CSV), README.md
**Co zrobiono:** skrypt pobiera z API Eurostatu dwa szeregi miesięczne (DE C11.05 piwo, PL C11 napoje) i zapisuje je do `data/raw`.
**Wynik:** DE 1991-01 do 2026-09, 429 miesięcy; PL 2000-01 do 2026-09, 321 miesięcy; 0 braków.
**Weryfikacja:** (uzupełnić: np. porównanie liczby miesięcy z zakresem dat w karcie źródła)
**Ocena przydatności (1-5):** (uzupełnić)
**Commit:** `187039b`

### C-002 | 2026-12-01 | Kacper | GitHub Copilot (Agent)
**Prompt (dokładnie):**
> Napisz skrypt src/analiza_eksploracyjna.py, który wczyta oba pliki CSV z data/raw i zapisze w folderze reports/figures: 1) wykres liniowy całego szeregu, 2) dekompozycję sezonową (statsmodels seasonal_decompose, okres 12), 3) wykres średniej wartości dla każdego miesiąca. Wypisz w terminalu, który miesiąc ma najwyższą i najniższą średnią oraz siłę sezonowości. Uruchom skrypt i sprawdź, czy wykresy się zapisały.
**Zmienione pliki:** src/analiza_eksploracyjna.py, requirements.txt, README.md, docs/log_promptow.md
**Co zrobiono:** Dodano skrypt tworzący trzy wykresy dla każdego szeregu, liczący średnie dla miesięcy i wypisujący siłę sezonowości. Dodano matplotlib jako bezpośrednią zależność do rysowania i instrukcję uruchomienia w README.
**Wynik:** Zapisano 6 wykresów. DE: lipiec 157.66, luty 107.89, siła sezonowości 0.838; PL: czerwiec 104.80, styczeń 61.81, siła sezonowości 0.856.
**Weryfikacja:** Uruchomiono skrypt w środowisku .venv; sprawdzono, że wszystkie 6 plików to poprawne obrazy PNG.
**Ocena przydatności (1-5):** (uzupełnić)
**Commit:** `9fda567`

### C-003 | 2026-12-01 | Kacper | GitHub Copilot (Agent)
**Prompt (dokładnie):**
> Napisz moduł src/prognozy.py z funkcjami dla trzech metod: naiwna sezonowa, Holt-Winters (statsmodels ExponentialSmoothing, trend addytywny, sezonowość multiplikatywna, okres 12) i SARIMA (statsmodels SARIMAX, rząd (1,1,1)(1,1,1,12)). Dodaj funkcje liczące MAE i MAPE. Napisz skrypt src/porownanie_metod.py, który dla obu szeregów z data/raw odetnie ostatnie 24 miesiące jako zbiór testowy, wytrenuje każdą metodę na reszcie, policzy MAE i MAPE, zapisze tabelę do reports/wyniki_metod.csv i wykres prognoza vs rzeczywistość do reports/figures. Uruchom i pokaż tabelę wyników.
**Zmienione pliki:** src/prognozy.py, src/porownanie_metod.py, README.md, reports/wyniki_metod.csv, reports/figures/, docs/log_promptow.md
**Co zrobiono:** Dodano trzy metody prognozowania, miary MAE/MAPE oraz porównanie na ostatnich 24 miesiącach każdego szeregu. README zawiera instrukcję uruchomienia i lokalizacje raportów.
**Wynik:** DE — naiwna MAE 5.667 / MAPE 5.77%, Holt-Winters 5.746 / 5.85%, SARIMA 4.640 / 4.61%; PL — naiwna 6.450 / 6.11%, Holt-Winters 8.591 / 8.20%, SARIMA 7.457 / 7.41%.
**Weryfikacja:** Uruchomiono porównanie dla obu plików; wygenerowano tabelę CSV z 6 wierszami i po jednym wykresie PNG dla każdego szeregu.
**Ocena przydatności (1-5):** (uzupełnić)
**Commit:** `9fda567`

### P-001 | 2026-12-01 | Kacper | ChatGPT
**Etap:** wyniki / rekomendacja
**Cel:** wyjaśnić wynik Holt-Wintersa na tle metody naiwnej i wskazać konsekwencje dla planowania produkcji.
**Prompt (dokładnie):**
> Dlaczego Holt-Winters przegrał z metodą naiwną i co z tego wynika dla planowania produkcji?
**Odpowiedź (skrót w 5 punktach):**
1. Bardziej złożony model nie musi dawać trafniejszej prognozy; metodę naiwną warto zachować jako punkt odniesienia.
2. Możliwe przyczyny wyniku to niestabilny trend, zmienność losowa, niedopasowanie parametrów lub krótka historia, ale wymagają one sprawdzenia na danych.
3. W produkcji błędy prognozy mogą wpływać na wielkość partii, zapasy, zakupy, wykorzystanie mocy i harmonogramowanie.
4. Modele warto porównywać regularnie oraz uwzględniać koszty przeszacowania i niedoszacowania, nie tylko błąd statystyczny.
5. Metodę należy dobrać do szeregu i aktualizować po nowych obserwacjach; metody Crostona/TSB mają sens rozważać dla popytu przerywanego.
**Co wykorzystaliśmy:** podejście do porównywania modeli z naiwną sezonową jako bazową oraz zalecenie oceny wpływu błędów na planowanie i koszty. Wniosek o stabilnym wzorcu sezonowym wykorzystamy w rozdziale „problemy i rozwiązania”.
**Co odrzuciliśmy i dlaczego:** wyjaśnienia o braku stabilnej sezonowości jako przyczynie wyniku nie potwierdzają się w naszych szeregach; deklaracja o metodzie naiwnej opisuje wariant niesezonowy, a nie użyty model.
**Weryfikacja:** ChatGPT opisał naiwną zwykłą („ostatnia obserwacja”), podczas gdy w projekcie stosujemy naiwną sezonową („ten sam miesiąc rok temu”). Teza o braku sezonowości nie pasuje do naszych danych: siła sezonowości wynosi 0,838 dla DE i 0,856 dla PL. Trafniejsze wyjaśnienie to stabilny wzorzec sezonowy, dla którego kopia wartości z poprzedniego roku jest mocnym punktem odniesienia. Dla DE MAPE wynosi 5,77% dla naiwnej sezonowej i 5,85% dla Holt-Wintersa, czyli różnica to około 0,08 punktu procentowego (około 0,1 pp); sama różnica błędu nie dowodzi istotności statystycznej ani biznesowej. Dla PL różnica MAPE jest większa: 6,11% wobec 8,20%.
**Plik / commit:** pełna odpowiedź w [docs/odpowiedzi_ai/chatgpt_holt_winters.md](odpowiedzi_ai/chatgpt_holt_winters.md); commit `56571ae`.

### C-004 | 2026-12-01 | Kacper | GitHub Copilot (Agent)
**Prompt (dokładnie):**
> Napisz aplikację Streamlit app.py korzystającą z src/prognozy.py. Panel boczny: wybór szeregu (Niemcy piwo / Polska napoje) lub upload własnego CSV (kolumny data, wartość), wybór metod i horyzontu prognozy (6–24 mies.). Strona główna w jednej kolumnie (pod telefon): wykres historii, tabela MAE/MAPE na ostatnich 24 miesiącach z wyróżnioną najlepszą metodą, wykres prognozy najlepszej metody na przyszłość, i sekcja „Rekomendacja planistyczna”: miesiące szczytowe, % odchylenia od średniej i zapas bezpieczeństwa liczony z błędu prognozy. Domyślnie od razu ładuj dane niemieckie. Dodaj streamlit do requirements.txt i uruchom streamlit run app.py.
**Zmienione pliki:** app.py, README.md, docs/log_promptow.md
**Co zrobiono:** Dodano jednostronicową aplikację z domyślnymi danymi niemieckimi, uploadem własnego miesięcznego CSV, porównaniem wybranych modeli i rekomendacją. Streamlit było już obecne w requirements.txt, więc nie dodano zduplikowanej zależności.
**Wynik:** Aplikacja domyślnie pokazuje Niemcy; dla 3 metod zwraca tabelę walidacyjną, prognozę i rekomendację. Streamlit jest już wymieniony w requirements.txt.
**Weryfikacja:** Streamlit AppTest wykonał aplikację bez wyjątków (0), sprawdzono domyślny szereg niemiecki i tabele; serwer `streamlit run app.py` zwrócił health `ok`. Wczytanie lokalnego szeregu DE (429 miesięcy) i parsowanie przykładowego CSV `data,wartość` (48 miesięcy) przeszły test.
**Ocena przydatności (1-5):** (uzupełnić)
**Commit:** `c46b579`

### C-005 | 2026-12-01 | Kacper | GitHub Copilot (Agent)
**Prompt (dokładnie):**
> Popraw app.py: 1) wyróżnienie najlepszej metody w tabeli ma być czytelne w trybie ciemnym i jasnym (np. pogrubienie i znacznik ✅ zamiast tła), 2) na wykresie prognozy pokaż tylko ostatnie 36 miesięcy historii plus prognozę, z przedziałem ±1,96·RMSE jako zacieniony obszar, 3) pod tytułem dodaj 3 kafelki st.metric: najlepsza metoda i jej MAPE, miesiąc szczytowy w prognozie z % względem średniej, zalecany zapas bezpieczeństwa w %. Sprawdź działanie przez AppTest.
**Zmienione pliki:** app.py, docs/log_promptow.md
**Co zrobiono:** Zmieniono wyróżnienie zwycięskiej metody na pogrubiony wiersz ze znacznikiem, dodano pasmo prognozy ±1,96·RMSE i trzy kafelki KPI pod tytułem.
**Wynik:** AppTest dla domyślnych danych DE pokazał 3 kafelki: SARIMA / MAPE 4,61%, lipiec 2027 / +23,3% vs średnia prognozy, zapas bezpieczeństwa 11,8%. Wykres prognozy pokazuje 36 miesięcy historii i zacieniony przedział ±1,96·RMSE.
**Weryfikacja:** AppTest bez wyjątków; sprawdzono 3 wartości `st.metric`, 36 punktów historii na wykresie prognozy, zacienione pasmo oraz znacznik ✅ i pogrubienie zwycięzcy bez stylowania tła.
**Ocena przydatności (1-5):** (uzupełnić)
**Commit:** `1dc9cfd`

### A-003 | 2026-12-08 | Kacper | Claude
**Cel:** materiał roboczy do raportu i prezentacji.
**Polecenie (skrót):** zebrać z repozytorium notatki pod rozdziały raportu i slajdy, z oddzieleniem faktów od założeń.
**Co wykorzystaliśmy:** notatki do raportu i prezentacji (później złożone w szkic raportu, A-006).
**Weryfikacja:** ponowne uruchomienie `src/porownanie_metod.py` i `src/analiza_eksploracyjna.py` dało te same MAE/MAPE i statystyki sezonowości co w C-002/C-003 (Holt-Winters PL różni się na 4. miejscu po przecinku).

### A-004 | 2026-12-08 | Kacper | Claude
**Cel:** przegląd kodu aplikacji i metod.
**Polecenie (skrót):** sprawdzić poprawność kodu, odtworzyć wyniki i wskazać błędy.
**Co wykorzystaliśmy:** lista błędów do poprawy: zero w wgranym CSV kończyło się błędem (MAPE), CSV z polskiego Excela (średnik, przecinek dziesiętny, daty dd.mm.rrrr) się nie wczytywał, opis zapasu bezpieczeństwa podawał 95% zamiast ok. 97,5%, przestarzały parametr `use_container_width`. Wykryta niezgodność założenia Z-02 z kodem.
**Weryfikacja:** `src/porownanie_metod.py` na czystym środowisku daje te same MAE/MAPE co `reports/wyniki_metod.csv`; aplikacja sprawdzona przez Streamlit AppTest (DE, PL, horyzont 24); błędy odtworzone na przykładowych plikach CSV.

### A-005 | 2026-12-08 | Kacper | Claude
**Cel:** rekomendacja planistyczna, testy automatyczne i poprawki błędów z przeglądu (A-004).
**Polecenie (skrót):** napisać moduł przekładający prognozę na plan produkcji, testy jednostkowe i poprawki wczytywania CSV.
**Zmienione pliki:** src/rekomendacja.py (nowy), tests/ (nowe), app.py, requirements.txt, README.md, docs/zalozenia.md
**Co wykorzystaliśmy:** moduł `src/rekomendacja.py` (prognoza, bufor 1,96·RMSE, plan z buforem, sygnał szczyt/dołek/standard wg Z-04) z tabelą w aplikacji; 24 testy pytest; wczytywanie CSV z polskiego Excela; komunikat zamiast błędu przy zerze; przypięte wersje bibliotek. Kod od Claude jest oznaczony komentarzem „A-005” w plikach.
**Weryfikacja:** `python -m pytest`: 24 passed; testy metryk i bufora liczone ręcznie na małych przykładach; AppTest dla DE i PL bez wyjątków; plik PL zapisany w cp1250 ze średnikiem, przecinkiem i datami dd.mm.rrrr wczytuje się poprawnie (321 mies.). Przy pisaniu testów okazało się, że SARIMA na idealnie gładkim sztucznym szeregu nie zbiega, więc test używa szeregu z szumem; na danych Eurostatu problem nie występuje.

### A-006 | 2026-12-08 | Kacper | Claude
**Cel:** szkic raportu i treść slajdów.
**Polecenie (skrót):** złożyć z notatek szkic raportu (7 rozdziałów wg treści zadania) i treść slajdów z notatkami dla mówiącego.
**Co wykorzystaliśmy:** szkic raportu i treść slajdów (poza repozytorium); zespół poprawiał i skracał teksty.
**Weryfikacja:** liczby przepisane z `reports/wyniki_metod.csv` i wyników A-005; +46% (157,66/107,89) i +70% (104,80/61,81) policzone ręcznie.

### A-007 | 2026-12-08 | Kacper | Claude
**Cel:** instrukcja wdrożenia aplikacji.
**Polecenie (skrót):** opisać krok po kroku wdrożenie na Streamlit Community Cloud i przygotować kod QR do prezentacji.
**Co wykorzystaliśmy:** `docs/wdrozenie.md`, kod QR `docs/qr_aplikacja.png`.
**Weryfikacja:** kroki porównane z dokumentacją Streamlit; QR odczytany z pliku PNG daje dokładnie adres aplikacji.

### A-008 | 2026-12-08 | Kacper | Claude
**Cel:** uruchomienie aplikacji w chmurze.
**Polecenie (skrót):** pomoc przy wdrożeniu aplikacji wg `docs/wdrozenie.md`.
**Co wykorzystaliśmy:** aplikacja działa pod adresem https://prognoza-piwo.streamlit.app (gałąź `main`, `app.py`, Python 3.13, dostęp publiczny).
**Weryfikacja:** w aplikacji w chmurze dla DE te same liczby co lokalnie (SARIMA, MAPE 4,61%, szczyt lipiec 2027); widok sprawdzony w oknie o szerokości telefonu.

### A-009 | 2026-12-10 | Kacper | Claude
**Cel:** przygotowanie do prezentacji.
**Polecenie (skrót):** scenariusz prezentacji z podziałem na osoby, możliwe pytania prowadzącego i przykładowy plik CSV do pokazania wgrywania danych.
**Co wykorzystaliśmy:** scenariusz i pytania (poza repozytorium) oraz plik `data/przyklad/demo_upload.csv` (ostatnie 60 mies. szeregu PL zapisane w formacie polskiego Excela).
**Weryfikacja:** plik demo wczytuje się w aplikacji (60 mies., 2021-10 do 2026-09); aplikacja wybiera dla niego Holt-Wintersa (MAPE 5,76%).

### A-010 | 2026-12-11 | Kacper | Claude
**Cel:** korekta tekstów prezentacji.
**Polecenie (skrót):** sprawdzić teksty slajdów pod kątem spójności liczb z repozytorium i długości kwestii do powiedzenia.
**Co wykorzystaliśmy:** krótsze kwestie na slajdach, uwaga, że kafelki aplikacji liczą procent wobec średniej prognozy, a tabela planu wobec średniej z ostatnich 12 miesięcy.
**Weryfikacja:** liczby porównane z `reports/wyniki_metod.csv` i aplikacją uruchomioną lokalnie.

### A-011 | 2026-12-12 | Kacper | Claude
**Cel:** uporządkowanie dokumentacji przed oddaniem.
**Polecenie (skrót):** ujednolicić log, zasady pracy z AI i README ze stanem faktycznym, usunąć robocze notatki z repozytorium, złożyć raport.
**Zmienione pliki:** docs/log_promptow.md, docs/zasady_pracy_z_ai.md, README.md, CLAUDE.md, docs/karty_zrodel/ (data pobrania, braki); usunięte docs/notatki/ i docs/wymogi_checklista.md; plik demo przeniesiony do data/przyklad/
**Co wykorzystaliśmy:** wpisy w kolejności chronologicznej; opis podziału pracy między narzędzia zgodny z tym, co faktycznie powstało.
**Weryfikacja:** `python -m pytest`: 24 passed; linki w README sprawdzone.

### A-012 | 2026-12-12 | Kacper | Claude
**Cel:** stała dostępność publicznej aplikacji po wysłaniu linku prowadzącemu.
**Polecenie (skrót):** sprawdzić, czy aplikacja działa bez logowania, i zabezpieczyć ją przed usypianiem.
**Zmienione pliki:** .github/workflows/obudz_aplikacje.yml, scripts/obudz_aplikacje.py (nowe), docs/wdrozenie.md, docs/log_promptow.md
**Co wykorzystaliśmy:** Streamlit Community Cloud usypia aplikację po 12 h bez ruchu (dokumentacja „Manage your app”). Zaplanowany przebieg GitHub Actions co 6 h otwiera aplikację w przeglądarce Chromium, w razie potrzeby klika przycisk wybudzenia i sprawdza, czy strona się wczytała; gdy nie, przebieg kończy się błędem, a GitHub wysyła e-mail.
**Weryfikacja:** skrypt uruchomiony na lokalnej aplikacji (`streamlit run`) zwrócił „Aplikacja działa.”; aplikacja w chmurze sprawdzona w przeglądarce 12.12, ustawienie „Make this app public” włączone.
