# Prognozowanie sezonowego popytu na piwo i napoje z wykorzystaniem narzędzi AI

**Przedmiot:** AI w logistyce, UWSB Merito
**Zespół:** Kacper Barczak, Emil (nazwisko), Dominik (nazwisko)
**Repozytorium:** https://github.com/KaCaR2137/prognoza-popytu-piwo
**Aplikacja:** https://prognoza-piwo.streamlit.app

> Szkic z 8.12.2026. Wszystkie liczby sprawdzone na `main` 8.12.2026. Miejsca `[ZRZUT]` i `[PROMPT]` do uzupełnienia. Docelowo 3-5 stron: przy wklejaniu do Worda skracać rozdział 5, jeśli wyjdzie za długo.

## 1. Problem logistyczny

Browar planuje produkcję, zakupy surowców i obsadę zmian z kilkumiesięcznym wyprzedzeniem, a popyt na piwo jest silnie sezonowy. Za mała moc w szczycie letnim oznacza braki w dostawach i utraconą sprzedaż, za duża zimą to koszty zapasu, nadgodzin i przestojów linii. Celem projektu jest narzędzie, które na podstawie historii miesięcznej prognozuje popyt na kolejne miesiące, ocenia trafność kilku metod i przekłada najlepszą prognozę na prostą rekomendację planistyczną: kiedy jest szczyt, o ile wyższy od normalnego poziomu i jaki bufor przyjąć na błąd prognozy.

Skalę sezonowości widać w danych. W Niemczech średnia produkcja piwa w lipcu wynosi 157,66 pkt indeksu, a w lutym 107,89 pkt, czyli szczyt jest o 46% wyższy od dołka. W Polsce dla całej branży napojów szczyt przypada na czerwiec (104,80), a dołek na styczeń (61,81), różnica 70%. Siła sezonowości z dekompozycji wynosi 0,838 dla Niemiec i 0,856 dla Polski.

[ZRZUT: `reports/figures/eurostat_c1105_de_srednia_miesieczna.png`]

## 2. Dane

| | Niemcy | Polska |
| --- | --- | --- |
| Źródło | Eurostat `sts_inpr_m` | Eurostat `sts_inpr_m` (dane GUS) |
| Kategoria | NACE C11.05, produkcja piwa | NACE C11, produkcja napojów |
| Miara | indeks wolumenu produkcji, 2021 = 100, bez korekty sezonowej | jak obok |
| Zakres | 1991-01 do 2026-09, 429 mies. | 2000-01 do 2026-09, 321 mies. |
| Braki | 0 | 0 |

Dla Polski Eurostat nie publikuje danych dla samego piwa (C11.05 zwraca pusty zbiór, sprawdzone 1.12.2026), dlatego użyliśmy agregatu wszystkich napojów. Dane pobiera skrypt `src/pobierz_dane.py` bezpośrednio z API Eurostatu. Licencja Eurostatu pozwala na ponowne wykorzystanie z podaniem źródła. Pełne opisy są w kartach źródeł (`docs/karty_zrodel/`).

**Oddzielenie danych od założeń.** Wszystko, czego nie ma w danych źródłowych, zapisaliśmy w `docs/zalozenia.md`:

- Z-01: indeks produkcji traktujemy jako przybliżenie popytu (brak publicznych miesięcznych danych o sprzedaży piwa z jasną licencją).
- Z-02: ostatnie 24 miesiące to zbiór testowy, domyślna prognoza na 12 miesięcy.
- Z-04: miesiąc prognozy co najmniej 10% powyżej średniej z ostatnich 12 miesięcy to „szczyt”, co najmniej 10% poniżej to „dołek”; próg przyjęty umownie.

**Ograniczenia danych:** to indeks, a nie hektolitry; produkcja, a nie sprzedaż; ostatnie miesiące mają status wstępny i mogą zostać zrewidowane; polski szereg obejmuje wszystkie napoje.

## 3. Rozwiązanie i technologie

Rozwiązanie składa się z trzech części:

1. **Skrypty analityczne** (`src/`): pobranie danych, analiza eksploracyjna (wykres szeregu, dekompozycja sezonowa, średnie miesięczne), porównanie metod.
2. **Metody prognozowania** (`src/prognozy.py`):
   - naiwna sezonowa: prognoza = wartość z tego samego miesiąca rok wcześniej (punkt odniesienia);
   - Holt-Winters: wygładzanie wykładnicze z trendem addytywnym i sezonowością multiplikatywną, okres 12;
   - SARIMA (1,1,1)(1,1,1,12).
3. **Aplikacja webowa Streamlit** (`app.py`), dostosowana do telefonu: wybór szeregu (Niemcy, Polska) albo wgranie własnego pliku CSV, wybór metod i horyzontu (6-24 mies.), tabela błędów z wyróżnioną najlepszą metodą, wykres prognozy z pasmem błędu i rekomendacja planistyczna.

**Technologie:** Python, pandas, statsmodels, plotly, matplotlib, Streamlit, pytest (24 testy automatyczne); VS Code z GitHub Copilot, GitHub, Streamlit Community Cloud.

[ZRZUT: aplikacja na telefonie, ekran z kafelkami i wykresem prognozy]

## 4. Wyniki

Każda metoda była trenowana na danych do 2024-09 i oceniana na 24 miesiącach od 2024-10 do 2026-09. Miary: MAE (średni błąd bezwzględny, w punktach indeksu) i MAPE (średni błąd procentowy).

| Szereg | Metoda | MAE | MAPE |
| --- | --- | --- | --- |
| Niemcy, piwo | Naiwna sezonowa | 5,667 | 5,77% |
| Niemcy, piwo | Holt-Winters | 5,746 | 5,85% |
| Niemcy, piwo | **SARIMA** | **4,640** | **4,61%** |
| Polska, napoje | **Naiwna sezonowa** | **6,450** | **6,11%** |
| Polska, napoje | Holt-Winters | 8,591 | 8,20% |
| Polska, napoje | SARIMA | 7,457 | 7,41% |

Wyniki odtworzyliśmy ponownym uruchomieniem `src/porownanie_metod.py` (8.12.2026).

Nie ma jednej najlepszej metody. Dla Niemiec wygrywa SARIMA, dla Polski prosta metoda naiwna sezonowa. Holt-Winters jest najsłabszy na obu szeregach, choć w Niemczech różnica do metody naiwnej to tylko 0,08 pkt proc. MAPE. Przy tak silnej i stabilnej sezonowości „ten sam miesiąc rok temu” okazuje się mocnym punktem odniesienia, który złożony model musi dopiero pobić.

[ZRZUT: `reports/figures/eurostat_c1105_de_prognoza_vs_rzeczywistosc.png`]

**Rekomendacja planistyczna.** Aplikacja wybiera metodę z najniższym MAPE i dla każdego z 12 przyszłych miesięcy podaje prognozę, bufor bezpieczeństwa 1,96 × RMSE i sygnał szczyt/dołek/standard. Bufor 1,96 × RMSE przy normalnym rozkładzie błędów odpowiada ok. 97,5% poziomu obsługi (bufor jednostronny).

- Niemcy (SARIMA): szczyt w lipcu 2027, +22,1% wobec średniej z ostatnich 12 mies.; 4 miesiące szczytowe, 5 miesięcy dołka.
- Polska (naiwna sezonowa): szczyt w lipcu 2027, +22,6%; 3 miesiące szczytowe, 2 miesiące dołka.

W praktyce oznacza to, że planista powinien zaplanować dodatkowe zmiany i zapas surowców na miesiące oznaczone jako szczyt, a przestoje konserwacyjne i urlopy na miesiące dołka.

## 5. Wykorzystanie narzędzi AI

Każde użycie AI zapisaliśmy w `docs/log_promptow.md` (C-xxx Copilot, P-xxx ChatGPT/Gemini, A-xxx Claude), z promptem, wynikiem i sposobem weryfikacji.

**GitHub Copilot (VS Code, tryb Agent)** napisał kod projektu na podstawie poleceń w języku naturalnym. Najważniejsze przykłady:

- C-001: skrypt pobierający dane z API Eurostatu w formacie JSON-stat i zapisujący je do CSV, z jednego polecenia opartego na karcie źródła.
- C-003: moduł trzech metod prognozowania, metryki i skrypt porównujący. Polecenie zawierało konkretne biblioteki, parametry modeli i ścieżki plików, dzięki czemu kod działał od razu.

  [PROMPT: treść C-003 z logu]
  [ZRZUT: VS Code, Copilot Chat z poleceniem C-003 i wygenerowanym `src/prognozy.py`]
- C-005: poprawki interfejsu (czytelność w trybie ciemnym, pasmo błędu, kafelki KPI); Copilot sam sprawdził zmiany narzędziem Streamlit AppTest.
- Copilot sam dopisywał wpisy do logu promptów, bo w repozytorium jest plik `.github/copilot-instructions.md` z taką instrukcją.

**ChatGPT / Gemini** służył jako asystent analityczny. Przykład P-001: zapytaliśmy, dlaczego Holt-Winters przegrał z metodą naiwną. ChatGPT wskazał jako główną przyczynę brak stabilnej sezonowości i opisał metodę naiwną niesezonową. Na naszych danych to się nie potwierdziło: siła sezonowości wynosi 0,84-0,86, a my stosujemy naiwną sezonową. Z odpowiedzi wykorzystaliśmy zalecenie, by trzymać prostą metodę jako punkt odniesienia i oceniać koszty błędów, a nie tylko sam błąd.

[PROMPT: P-002 i kolejne, po jednym na etap: dane, EDA, metody, rekomendacja]

**Claude** posłużył do zaplanowania projektu, wyszukania i sprawdzenia źródeł danych i licencji, przeglądu kodu, napisania modułu rekomendacji i testów automatycznych (fragmenty oznaczone w kodzie komentarzem) oraz dokumentacji i wdrożenia (wpisy A-001 do A-009).

**Ocena Copilota.** [do uzupełnienia przez zespół: oceny 1-5 z logu i 2-3 zdania. Propozycja: Copilot bardzo przyspiesza pisanie kodu, gdy polecenie jest precyzyjne (biblioteka, parametry, ścieżki); przy ogólnych poleceniach trzeba więcej poprawek; wymaga sprawdzania wyników, bo sam nie oceni, czy model ma sens.]

## 6. Problemy i rozwiązania

| Problem | Rozwiązanie |
| --- | --- |
| Brak danych dla samego piwa w Polsce (Eurostat C11.05 pusty) | Agregat napojów C11, ograniczenie opisane w karcie źródła |
| Odrzucone źródła: FRED (licencja zakazuje uczenia maszynowego), TTB USA (zniekształcenia przez raporty kwartalne) | Wybór Eurostatu z jasną licencją |
| Błędne wyjaśnienie ChatGPT (P-001) | Weryfikacja na danych (siła sezonowości) i odrzucenie błędnej tezy |
| Założenie o okresie testowym rozjechało się z kodem | Ujednolicenie założenia Z-02 |
| Wgranie pliku z zerem przerywało aplikację (MAPE dzieli przez wartość rzeczywistą); pliki CSV z polskiego Excela (średnik, przecinek dziesiętny) się nie wczytywały | Aplikacja czyta CSV z dowolnym separatorem i polskim przecinkiem, a przy zerze w okresie walidacji pokazuje komunikat zamiast błędu; pokryte testami |
| SARIMA na idealnie gładkim sztucznym szeregu nie zbiega i daje ujemną prognozę (wyszło przy pisaniu testów) | Test używa szeregu z niewielkim losowym szumem; na danych Eurostatu problem nie występuje. Wniosek: model trzeba sprawdzać na danych podobnych do rzeczywistych |
| Wyróżnienie tłem nieczytelne w trybie ciemnym | Pogrubienie i znacznik ✅ |

## 7. Wnioski

1. Popyt na piwo i napoje jest silnie sezonowy (szczyt o 46-70% wyższy od dołka), więc planowanie produkcji musi opierać się na prognozie sezonowej, a nie na średniej.
2. Nie ma uniwersalnie najlepszej metody: SARIMA wygrała dla Niemiec (MAPE 4,61%), metoda naiwna sezonowa dla Polski (6,11%). Narzędzie powinno porównywać metody dla każdego szeregu osobno, i nasza aplikacja tak robi.
3. Prosta metoda naiwna sezonowa jest konieczna jako punkt odniesienia; bardziej złożony model ma sens tylko wtedy, gdy ją pokonuje.
4. Copilot znacząco skrócił czas pisania kodu, a ChatGPT pomógł w interpretacji, ale obu trzeba było weryfikować na danych.
5. Ograniczenia i dalszy rozwój: indeks zamiast hektolitrów i produkcja zamiast sprzedaży; walidacja tylko na jednym oknie 24 mies. Kolejne kroki to przeliczenie na jednostki operacyjne browaru, walidacja w kilku oknach czasowych i użycie danych sprzedażowych.

## Źródła

- Eurostat, Production in industry - monthly data (`sts_inpr_m`), dostęp 1.12.2026, API: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/sts_inpr_m (DOI zbioru dopisać z karty źródła)
- Eurostat, Copyright notice: https://ec.europa.eu/eurostat/en/help/copyright-notice
- Dokumentacja biblioteki statsmodels (moduł analizy szeregów czasowych; link dopisać po sprawdzeniu)
