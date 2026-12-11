# Pytania prowadzącego: gotowe odpowiedzi

Odpowiadamy krótko. Jeśli nie znasz odpowiedzi, lepiej powiedzieć „tego nie sprawdzaliśmy” niż zgadywać.

## Problem i dane

**1. Dlaczego Niemcy, a nie Polska, skoro piszecie o polskim browarze?**
Eurostat nie publikuje miesięcznych danych o produkcji samego piwa dla Polski (kategoria C11.05 jest pusta, sprawdzone 1.12.2026). Dlatego piwo bierzemy z Niemiec, a dla Polski agregat wszystkich napojów C11, żeby sprawdzić, czy wnioski się przenoszą.

**2. To produkcja, a nie popyt. Czy to nie błąd?**
Tak założyliśmy (Z-01 w `docs/zalozenia.md`). Publicznych miesięcznych danych o sprzedaży piwa z jasną licencją nie ma, a w skali miesiąca produkcja browaru nadąża za sprzedażą. W raporcie opisujemy to jako ograniczenie.

**3. Co to jest indeks 2021 = 100?**
Wolumen produkcji przeliczony tak, że średnia z 2021 roku to 100. Wartość 120 oznacza produkcję o 20% wyższą niż średnio w 2021. To nie są hektolitry.

**4. Jakie są licencje danych?**
Można ich używać, także komercyjnie, jeśli podamy źródło (karty źródeł w `docs/karty_zrodel/`).

**5. Czy w danych były braki albo błędy?**
Braków nie ma: 429 miesięcy dla Niemiec (1991-01 do 2026-09) i 321 dla Polski (2000-01 do 2026-09). Ostatnie miesiące mają status wstępny i Eurostat może je jeszcze skorygować.

**6. Czy dane w aplikacji aktualizują się same?**
Nie. Aplikacja czyta pliki zapisane w repozytorium. Skrypt `src/pobierz_dane.py` pobiera nowe dane z API Eurostatu jednym poleceniem; potem wystarczy wypchnąć je do repo.

**7. Skąd wiecie, że sezonowość jest silna?**
Z dekompozycji sezonowej: siła sezonowości wynosi 0,838 dla Niemiec i 0,856 dla Polski (skala 0-1). Lipiec w Niemczech ma średnio 157,66 pkt, luty 107,89, czyli 46% różnicy.

## Metody

**8. Dlaczego te trzy metody?**
Naiwna sezonowa („ten sam miesiąc rok temu”) to punkt odniesienia, który każdy model musi pobić. Holt-Winters i SARIMA to standardowe metody dla szeregów miesięcznych z trendem i sezonowością.

**9. Dlaczego nie sieci neuronowe / uczenie maszynowe?**
Mamy 321-429 obserwacji miesięcznych, to raczej za mało dla sieci neuronowych. Przy tak regularnej sezonowości metody statystyczne wystarczają i łatwiej je wyjaśnić planiście.

**10. Jak dobraliście parametry SARIMA (1,1,1)(1,1,1,12)?**
To typowy, z góry ustalony rząd modelu dla miesięcznych danych sezonowych. Nie szukaliśmy parametrów automatycznie, np. po kryterium AIC; to byśmy dodali w następnej wersji.

**11. Czemu Holt-Winters ma sezonowość multiplikatywną?**
Zakładamy, że wahania sezonowe rosną i maleją razem z poziomem produkcji (procentowo, a nie o stałą liczbę). Dlatego aplikacja wyłącza Holt-Wintersa, gdy w pliku są zera albo wartości ujemne.

**12. Dlaczego w Polsce wygrała najprostsza metoda?**
Przy stabilnym wzorcu sezonowym kopia wartości sprzed roku jest bardzo dobrą prognozą. Polski szereg to agregat wielu napojów, więc model z trendem mógł dopasować się do zmian, które się nie powtórzyły. To wniosek z wyników, nie udowodniona przyczyna.

**13. Różnica między naiwną a Holt-Wintersem w Niemczech to 0,08 pkt proc. Czy to coś znaczy?**
Raczej nie: przy jednym okresie testowym tak mała różnica może być przypadkowa. Wyraźna jest przewaga SARIMA (4,61% wobec 5,77%).

## Walidacja i metryki

**14. Jak testowaliście modele?**
Ostatnie 24 miesiące (2024-10 do 2026-09) odcinamy jako test. Model uczy się na danych do 2024-09, prognozuje 24 miesiące i porównujemy to z rzeczywistością. 24 miesiące to dwa pełne sezony.

**15. Czym się różni MAE od MAPE?**
MAE to średni błąd w punktach indeksu, a MAPE w procentach, więc MAPE pozwala porównać Niemcy z Polską. Najlepszą metodę aplikacja wybiera po MAPE.

**16. Wady MAPE?**
Nie działa, gdy w danych jest zero (dzielenie przez zero); aplikacja wtedy pokazuje ostrzeżenie zamiast się wysypać. Mocniej karze błędy przy małych wartościach.

**17. Czy jeden okres testowy wystarcza?**
To uproszczenie. Lepsza byłaby walidacja krocząca, czyli kilka okien testowych po kolei.

## Rekomendacja planistyczna

**18. Skąd 1,96 × RMSE w buforze?**
RMSE to typowy błąd prognozy z okresu testowego. Przy założeniu normalnych błędów bufor 1,96 × RMSE pokrywa ok. 97,5% przypadków, gdy popyt okaże się wyższy niż prognoza (bufor jednostronny; dla 95% byłoby 1,645). Dla Niemiec to 11,85 pkt indeksu, dla Polski 15,52 pkt.

**19. Skąd próg ±10% dla szczytu i dołka?**
To założenie Z-04, przyjęte umownie jako odchylenie od średniej z ostatnich 12 miesięcy, które uzasadnia zmianę obsady zmian. W praktyce browar ustawiłby próg wg własnych kosztów.

**20. Co konkretnie z tego ma planista?**
Dla każdego z 12 miesięcy: ile produkować, z jakim zapasem i czy to szczyt (dodatkowe zmiany, surowce z wyprzedzeniem), czy dołek (przeglądy linii, urlopy). Dla Niemiec szczyt prognozy to lipiec 2027, +22,1% wobec średniej z ostatnich 12 miesięcy.

**21. Czy bufor uwzględnia czas dostawy surowców?**
Nie, aplikacja to zaznacza pod tabelą.

## Narzędzia AI

**22. Co dokładnie zrobiło AI, a co wy?**
Copilot w VS Code napisał większość kodu z naszych poleceń: pobieranie danych, analizę, metody i aplikację (wpisy C-001 do C-005). Claude pomógł zaplanować projekt, sprawdzić źródła i licencje, przejrzeć kod oraz napisał moduł rekomendacji i testy (oznaczone w kodzie). ChatGPT pomógł zinterpretować wyniki (P-001). My ustalaliśmy założenia, pisaliśmy polecenia i sprawdzaliśmy wyniki. Każde użycie jest w `docs/log_promptow.md`.

**23. Jak sprawdzaliście, że AI się nie myli?**
Wyniki MAE/MAPE odtworzyliśmy ponownym uruchomieniem skryptu. 24 testy automatyczne sprawdzają metryki i rekomendację na przykładach policzonych ręcznie. Przykład błędu AI: ChatGPT (P-001) tłumaczył wynik słabą sezonowością, a nasze dane mają sezonowość 0,84-0,86, więc tę tezę odrzuciliśmy.

**24. Jak oceniacie Copilota?**
[Ocena zespołu 1-5 z logu.] Jak w poleceniu podamy bibliotekę, parametry i ścieżki, kod zwykle działa od razu, a Copilot sam sprawdzał aplikację i dopisywał wpisy do logu. Przy ogólnym poleceniu trzeba więcej poprawiać i nie oceni sam, czy wynik ma sens dla planisty.

**25. Pokażcie, gdzie w kodzie jest Copilot.**
Otworzyć `docs/log_promptow.md` (wpis C-003: dokładny prompt) i obok `src/prognozy.py` (wygenerowane funkcje), tak jak na slajdzie 7.

**26. Co znaczy „AI” w waszym projekcie, skoro modele są statystyczne?**
AI jest u nas w dwóch miejscach: modele prognozy uczą się na danych historycznych, a Copilot, ChatGPT i Claude pomagały nam przy danych, kodzie, wynikach i testach.

## Aplikacja

**27. Dlaczego Streamlit?**
Cała analiza jest w Pythonie, a Streamlit robi z niej stronę bez pisania osobnego interfejsu. Do tego darmowy hosting i działa na telefonie.

**28. Jaki plik można wgrać?**
CSV z kolumnami data i wartość, miesięczny, bez luk, minimum 48 miesięcy. Działa też plik z polskiego Excela (średnik, przecinek dziesiętny, daty `dd.mm.rrrr`).

**29. Dlaczego przy wgranym pliku wygrała inna metoda?**
Plik demo ma tylko 60 miesięcy, więc model uczy się na 36. Przy krótkiej historii SARIMA wypada słabo (MAPE 11,06%), a Holt-Winters wygrywa (5,76%). Dlatego aplikacja porównuje metody za każdym razem, zamiast na sztywno używać jednej.

**30. Co byście rozwinęli?**
Przeliczenie na hektolitry dla konkretnego browaru, dane sprzedażowe zamiast produkcji, walidacja krocząca, automatyczny dobór parametrów SARIMA, czynniki zewnętrzne (pogoda, święta).
