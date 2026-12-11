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

### C-005 | 2026-12-01 | Kacper | GitHub Copilot (Agent)
**Prompt (dokładnie):**
> Popraw app.py: 1) wyróżnienie najlepszej metody w tabeli ma być czytelne w trybie ciemnym i jasnym (np. pogrubienie i znacznik ✅ zamiast tła), 2) na wykresie prognozy pokaż tylko ostatnie 36 miesięcy historii plus prognozę, z przedziałem ±1,96·RMSE jako zacieniony obszar, 3) pod tytułem dodaj 3 kafelki st.metric: najlepsza metoda i jej MAPE, miesiąc szczytowy w prognozie z % względem średniej, zalecany zapas bezpieczeństwa w %. Sprawdź działanie przez AppTest.
**Zmienione pliki:** app.py, docs/log_promptow.md
**Co zrobiono:** Zmieniono wyróżnienie zwycięskiej metody na pogrubiony wiersz ze znacznikiem, dodano pasmo prognozy ±1,96·RMSE i trzy kafelki KPI pod tytułem.
**Wynik:** AppTest dla domyślnych danych DE pokazał 3 kafelki: SARIMA / MAPE 4,61%, lipiec 2027 / +23,3% vs średnia prognozy, zapas bezpieczeństwa 11,8%. Wykres prognozy pokazuje 36 miesięcy historii i zacieniony przedział ±1,96·RMSE.
**Weryfikacja:** AppTest bez wyjątków; sprawdzono 3 wartości `st.metric`, 36 punktów historii na wykresie prognozy, zacienione pasmo oraz znacznik ✅ i pogrubienie zwycięzcy bez stylowania tła.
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
**Plik / commit:** pełna odpowiedź w [docs/odpowiedzi_ai/chatgpt_holt_winters.md](odpowiedzi_ai/chatgpt_holt_winters.md); commit (uzupełnić).

### C-004 | 2026-12-01 | Kacper | GitHub Copilot (Agent)
**Prompt (dokładnie):**
> Napisz aplikację Streamlit app.py korzystającą z src/prognozy.py. Panel boczny: wybór szeregu (Niemcy piwo / Polska napoje) lub upload własnego CSV (kolumny data, wartość), wybór metod i horyzontu prognozy (6–24 mies.). Strona główna w jednej kolumnie (pod telefon): wykres historii, tabela MAE/MAPE na ostatnich 24 miesiącach z wyróżnioną najlepszą metodą, wykres prognozy najlepszej metody na przyszłość, i sekcja „Rekomendacja planistyczna”: miesiące szczytowe, % odchylenia od średniej i zapas bezpieczeństwa liczony z błędu prognozy. Domyślnie od razu ładuj dane niemieckie. Dodaj streamlit do requirements.txt i uruchom streamlit run app.py.
**Zmienione pliki:** app.py, README.md, docs/log_promptow.md
**Co zrobiono:** Dodano jednostronicową aplikację z domyślnymi danymi niemieckimi, uploadem własnego miesięcznego CSV, porównaniem wybranych modeli i rekomendacją. Streamlit było już obecne w requirements.txt, więc nie dodano zduplikowanej zależności.
**Wynik:** Aplikacja domyślnie pokazuje Niemcy; dla 3 metod zwraca tabelę walidacyjną, prognozę i rekomendację. Streamlit jest już wymieniony w requirements.txt.
**Weryfikacja:** Streamlit AppTest wykonał aplikację bez wyjątków (0), sprawdzono domyślny szereg niemiecki i tabele; serwer `streamlit run app.py` zwrócił health `ok`. Wczytanie lokalnego szeregu DE (429 miesięcy) i parsowanie przykładowego CSV `data,wartość` (48 miesięcy) przeszły test.
**Ocena przydatności (1-5):** (uzupełnić)
**Commit:** (uzupełnić)

### A-003 | 2026-12-08 | Kacper | Claude
**Polecenie (skrót):** prowadzić notatki do raportu i prezentacji na podstawie repozytorium.
**Zmienione pliki:** docs/notatki/README.md, docs/notatki/raport.md, docs/notatki/prezentacja.md, docs/notatki/dziennik.md, docs/notatki/do_uzupelnienia.md, docs/log_promptow.md
**Co zrobiono:** Claude założył notatki pod rozdziały raportu i slajdy prezentacji, dziennik decyzji z numerami commitów oraz listę luk i niespójności. Fakty oddzielone od założeń i opinii oznaczeniami [F]/[Z]/[O].
**Wynik:** 5 plików notatek; wykryte niespójności: okres testowy w kodzie inny niż w założeniu Z-02, zbłąkana linia `:q` w logu, brak ocen 1-5 i zrzutów Copilota.
**Weryfikacja:** ponowne uruchomienie `src/porownanie_metod.py` i `src/analiza_eksploracyjna.py` 8.12.2026 dało te same MAE/MAPE i statystyki sezonowości co w C-002/C-003 (Holt-Winters PL różni się na 4. miejscu po przecinku). Wygenerowanych plików nie commitowano.
**Ocena przydatności (1-5):** (uzupełnić)
**Commit:** (uzupełnić)

### A-004 | 2026-12-08 | Kacper | Claude
**Cel:** przegląd kodu i kontrola spełnienia wymogów zadania.
**Polecenie (skrót):** weryfikować kod piszącego, zapisywać co potrzebne i kontrolować spełnienie wymogów.
**Zmienione pliki:** docs/wymogi_checklista.md (nowy), docs/log_promptow.md
**Co wykorzystaliśmy:** checklista 18 wymogów ze statusem, 7 uwag do kodu (P1-P7) i przegląd PR #3 (uwagi R1-R4). Niezgodność Z-02 i linię `:q` poprawia PR #3.
**Weryfikacja:** `src/porownanie_metod.py` uruchomiony ponownie na czystym środowisku daje te same MAE/MAPE co `reports/wyniki_metod.csv` (różnica tylko HW PL w 4. miejscu po przecinku); aplikacja sprawdzona przez AppTest (DE, PL, horyzont 24) bez wyjątków; błędy P1 i P2 odtworzone na sztucznych plikach CSV.

### A-005 | 2026-12-08 | Kacper | Claude
**Polecenie (skrót):** napisać moduł rekomendacji planistycznej, testy i poprawki z przeglądu kodu.
**Zmienione pliki:** src/rekomendacja.py (nowy), tests/conftest.py, tests/test_prognozy.py, tests/test_rekomendacja.py, tests/test_app.py (nowe), app.py, requirements.txt, README.md, docs/zalozenia.md, docs/log_promptow.md
**Co zrobiono:** Claude napisał kod tego etapu (odstępstwo od reguły 1 w `docs/zasady_pracy_z_ai.md`, fragmenty oznaczone komentarzem „Claude, A-005”). Dodano moduł rekomendacji (plan produkcji na horyzont prognozy: prognoza, bufor 1,96·RMSE, plan z buforem, sygnał szczyt/dołek/standard) i jego tabelę w aplikacji, 23 testy pytest, zamieniono przestarzałe `use_container_width` na `width="stretch"`, przypięto wersje bibliotek pod Streamlit Community Cloud, poprawiono Z-02 (był niezgodny z kodem) i dodano Z-04. Naprawiono też uwagi z przeglądu kodu (docs/wymogi_checklista.md, PR #2): P1 błąd metody/MAPE przy zerze w walidacji pokazuje ostrzeżenie zamiast tracebacku; P2 wczytywanie CSV z polskiego Excela (`;`, przecinek dziesiętny, cp1250); P3; P4 podpis bufora poprawiony na jednostronne ok. 97,5%; P5 szczyty z ostatnich 5 lat; P6 `delta_color="off"`; P7 opis data/raw w README. Usunięto przypadkową linię „:q” z końca logu. Po drugim przeglądzie (A-004): R1 daty z polskiego Excela `dd.mm.rrrr` czytane jako dzień-miesiąc (jawne formaty), R3 podpis bufora i nazwa stałej `Z_BUFOR`. Dodano instrukcję wdrożenia `docs/wdrozenie.md` (Streamlit Community Cloud, udostępnienie, kod QR).
**Wynik:** `python -m pytest`: 24 passed (23 + test regresji R1). Plan dla DE (SARIMA, 12 mies.): szczyt 2027-07, +22,1% wobec średniej z ostatnich 12 miesięcy, 4 miesiące szczytowe, 5 miesięcy dołka. PL (naiwna sezonowa): szczyt 2027-07, +22,6%, 3 szczytowe, 2 dołka.
**Weryfikacja:** `streamlit run app.py` w trybie headless: health „ok”, strona w widoku telefonu (390 px) wyświetla się bez błędów; przypięte wersje mają gotowe paczki dla Pythona 3.12 i 3.13 (`pip download`). Testy MAE/MAPE i bufora liczone ręcznie na małych przykładach; AppTest dla DE i PL bez wyjątków; P2 sprawdzone na pliku PL zapisanym w cp1250 z `;` i przecinkiem (321 miesięcy, pierwsza wartość 49,8); P1 sprawdzone: zero w walidacji daje ValueError, który aplikacja teraz łapie. `src/porownanie_metod.py` odtworzył te same MAE/MAPE co w `reports/wyniki_metod.csv`. Przy pisaniu testu wyszło, że SARIMA na idealnie gładkim sztucznym szeregu (bez szumu) nie zbiega i daje prognozę ujemną, więc test używa szeregu z szumem; na danych Eurostatu problem nie występuje.
**Do przepuszczenia przez Copilota (wymóg kursu):** 1) w VS Code poproś Copilot Chat: „Dopisz w tests/test_rekomendacja.py test, który sprawdza, że miesiąc równo +10% od bazy dostaje sygnał szczytu” i zapisz jako C-006 ze zrzutem; 2) poproś Copilota o wyjaśnienie funkcji `plan_produkcji` w src/rekomendacja.py i zapisz jego ocenę; 3) poproś Copilota o test `parse_series_csv` z app.py dla pliku z brakującym miesiącem.

### A-006 | 2026-12-08 | Kacper | Claude
**Polecenie (skrót):** złożyć z notatek szkic raportu i treść slajdów.
**Zmienione pliki:** docs/notatki/szkic_raportu.md, docs/notatki/slajdy.md, docs/notatki/README.md, docs/log_promptow.md
**Co zrobiono:** Claude złożył z notatek szkic raportu (7 rozdziałów wg treści zadania) i treść 9 slajdów z notatkami dla mówiącego; miejsca na zrzuty Copilota i prompty ChatGPT/Gemini oznaczone `[ZRZUT]` i `[PROMPT]`.
**Wynik:** 2 nowe pliki; liczby z niezmergowanego PR #3 oznaczone ⚠.
**Weryfikacja:** liczby MAE/MAPE i sezonowości z ponownego uruchomienia skryptów (A-003); obliczenia +46% (157,66/107,89) i +70% (104,80/61,81) policzone ręcznie. Linków statsmodels i Eurostat databrowser nie udało się sprawdzić (brak dostępu z sesji), więc ich nie wpisano.
**Ocena przydatności (1-5):** (uzupełnić)
**Commit:** (uzupełnić)

### A-007 | 2026-12-08 | Kacper | Claude
**Prompt (dokładnie):**
> (bez nowego promptu; aktualizacja notatek po merge PR #1-#3 do main)
**Zmienione pliki:** docs/notatki/README.md, docs/notatki/raport.md, docs/notatki/szkic_raportu.md, docs/notatki/slajdy.md, docs/notatki/dziennik.md, docs/notatki/do_uzupelnienia.md, docs/log_promptow.md
**Co zrobiono:** Usunięto oznaczenia ⚠ (liczby z PR #3) po sprawdzeniu ich na main, opisano rozwiązania problemów P1, P2 i SARIMA na gładkim szeregu, oznaczono zamknięte pozycje w liście luk.
**Wynik:** rekomendacja DE (SARIMA): szczyt 2027-07, +22,1%, 4 mies. szczytowe, 5 dołka; PL (naiwna sezonowa): 2027-07, +22,6%, 3 i 2; testy: 24 passed.
**Weryfikacja:** `plan_produkcji` i `podsumowanie` z `src/rekomendacja.py` uruchomione na obu szeregach z `data/raw/`; `pytest -q` na main `92b1608`.
**Ocena przydatności (1-5):** (uzupełnić)
**Commit:** (uzupełnić)

### A-008 | 2026-12-08 | Kacper | Claude
**Polecenie (skrót):** wdrożyć aplikację na Streamlit Community Cloud i przygotować kod QR.
**Zmienione pliki:** docs/qr_aplikacja.png (nowy), docs/wdrozenie.md, docs/wymogi_checklista.md, docs/log_promptow.md
**Co zrobiono:** Claude wdrożył aplikację na Streamlit Community Cloud przez przeglądarkę Kacpra wg `docs/wdrozenie.md` (logowanie i zgodę GitHub na prywatne repo kliknął Kacper). Ustawienia: repo `main`, `app.py`, Python 3.13, adres https://prognoza-piwo.streamlit.app, aplikacja przełączona na publiczną. Kod QR wygenerowany biblioteką `qrcode` (korekcja błędów M).
**Wynik:** aplikacja działa w chmurze; dla DE: najlepsza SARIMA (MAPE 4,61%), szczyt prognozy lipiec 2027, bufor 11,85 pkt, te same liczby co lokalnie.
**Weryfikacja:** przed wdrożeniem 24 testy pytest i `streamlit run` lokalnie na Pythonie 3.13; po wdrożeniu strona obejrzana w oknie ~400 px (kafelki, wykresy, tabela walidacji, plan) bez błędów; QR odczytany z PNG przez OpenCV daje dokładnie adres aplikacji.
**Ocena przydatności (1-5):** (uzupełnić)
**Commit:** (uzupełnić)

### A-009 | 2026-12-08 | Kacper | Claude
**Prompt (dokładnie):**
> (bez nowego promptu; aktualizacja notatek po wdrożeniu aplikacji, A-008)
**Zmienione pliki:** docs/notatki/szkic_raportu.md, docs/notatki/slajdy.md, docs/notatki/prezentacja.md, docs/notatki/raport.md, docs/notatki/dziennik.md, docs/notatki/do_uzupelnienia.md, docs/notatki/README.md, docs/log_promptow.md
**Co zrobiono:** Dopisano adres aplikacji i ścieżkę kodu QR do szkicu raportu i slajdów, oznaczono wdrożenie jako zrobione. Wpisy A-003, A-005, A-006 i A-008 opisane rzeczowo skrótem polecenia zamiast cytatu z czatu (prośba Kacpra); z notatek usunięto opisy organizacji pracy.
**Wynik:** notatki zgodne z main `e00babd`.
**Weryfikacja:** adres i ścieżka przepisane z wpisu A-008 i `docs/qr_aplikacja.png` w repo; strony aplikacji nie otwierano z tej sesji.
**Ocena przydatności (1-5):** (uzupełnić)
**Commit:** (uzupełnić)

### A-010 | 2026-12-10 | Kacper | Claude
**Polecenie (skrót):** dokładna instrukcja do prezentacji i odpowiedzi na potencjalne pytania.
**Zmienione pliki:** docs/notatki/instrukcja_prezentacji.md, docs/notatki/pytania_i_odpowiedzi.md, docs/notatki/demo_upload.csv (nowe), docs/notatki/slajdy.md, docs/notatki/README.md, docs/log_promptow.md
**Co zrobiono:** Instrukcja prezentacji (przygotowanie, podział slajdów między osoby, scenariusz demo krok po kroku, plan B), 30 pytań z odpowiedziami oraz plik CSV do pokazania uploadu (ostatnie 60 mies. szeregu PL z `data/raw/`, zapisane w formacie polskiego Excela).
**Wynik:** dla `demo_upload.csv` aplikacja wybiera Holt-Wintersa (MAPE 5,76%; naiwna sezonowa 6,11%, SARIMA 11,06%). Bufor 1,96·RMSE: DE 11,85 pkt, PL 15,52 pkt.
**Weryfikacja:** `parse_series_csv` z `app.py` wczytuje plik demo (60 mies., 2021-10 do 2026-09); metryki z `evaluate_method` na `main` `079d80d`. Odpowiedzi oparte na kodzie i wpisach w logu; aplikacji w chmurze z tej sesji nie otwierano.
**Ocena przydatności (1-5):** (uzupełnić)
**Commit:** (uzupełnić)

### A-011 | 2026-12-11 | Kacper | Claude
**Polecenie (skrót):** przegląd tekstów prezentacji pod kątem stylu i spójności liczb, potem naniesienie zaakceptowanych poprawek i przygotowanie prezentacji PowerPoint.
**Zmienione pliki:** docs/notatki/slajdy.md, docs/notatki/pytania_i_odpowiedzi.md, docs/notatki/instrukcja_prezentacji.md, docs/log_promptow.md
**Co zrobiono:** Poprawki zaakceptowane przez Kacpra: rola Copilota („większość kodu”, nie „cały kod”), usunięty Gemini i „na każdym etapie”, bez ikonek i symboli na slajdach, krótsze kwestie do powiedzenia na głos, ostrzeżenie, że kafelki w aplikacji liczą procenty inaczej niż tabela planu. Prezentacja .pptx (10 slajdów, ostatni ukryty) poza repo, w plikach projektu.
**Wynik:** liczby w plikach bez zmian; kafelki aplikacji dla DE: +23,3% i zapas 11,8% (wobec średniej prognozy), tabela planu: +22,1% i bufor 11,85 pkt.
**Weryfikacja:** liczby porównane z `reports/wyniki_metod.csv`; kafelki i plan odczytane z aplikacji uruchomionej lokalnie na `main` `da7380f`; plik .pptx sprawdzony walidatorem i podglądem slajdów.
**Ocena przydatności (1-5):** (uzupełnić)
**Commit:** (uzupełnić)
