# Instrukcja prezentacji (cel: 8 min + pytania)

Treść slajdów: [slajdy.md](slajdy.md). Odpowiedzi na pytania: [pytania_i_odpowiedzi.md](pytania_i_odpowiedzi.md).

## 1. Przed prezentacją (dzień wcześniej)

- [ ] **Zrzut ekranu z VS Code** (opcjonalnie: na slajdzie 7 w PowerPoincie jest już prompt C-003 i kod; prawdziwy zrzut z edytora wygląda wiarygodniej, a folder `docs/zrzuty_copilot/` jest pusty):
  1. VS Code → otwórz `docs/log_promptow.md` i przewiń do wpisu C-003.
  2. Obok (Cmd+\, podział edytora) otwórz `src/prognozy.py` na funkcji `sarima_forecast`.
  3. Zrób zrzut: Cmd+Shift+4, zaznacz oba panele. Zapisz jako `docs/zrzuty_copilot/C-003.png` i wklej na slajd 7 zamiast ciemnej ramki z kodem.
  4. Nic nie trzeba uruchamiać ani dopisywać do logu: to zrzut istniejącego wpisu i kodu.
- [ ] **Ocena Copilota 1-5** we wpisach C-001 do C-005 i w kółku „?/5” na slajdzie 8. Propozycja do decyzji zespołu: C-001 i C-003 wysoko (działały od razu), C-005 trochę niżej (wymagał iteracji UI).
- [ ] **Nagranie demo** (plan B): QuickTime → Plik → Nowe nagranie ekranu, 60-90 s przejścia przez aplikację wg scenariusza z punktu 4. Zapisać na laptopie, nie tylko w chmurze.
- [x] **Zrzuty aplikacji** (plan C): są na ukrytym slajdzie 10 w PowerPoincie (widok na telefonie i tabela planu).
- [ ] **Plik do wgrania**: [demo_upload.csv](demo_upload.csv) skopiować na pulpit (60 mies. polskich danych w formacie polskiego Excela: `;`, przecinek, daty `01.10.2021`).
- [ ] **Kod QR** z `docs/qr_aplikacja.png` na slajdzie 1, sprawdzić aparatem telefonu, że otwiera https://prognoza-piwo.streamlit.app.
- [ ] Wpisać nazwiska Emila i Dominika na slajdzie 1.
- [ ] Przećwiczyć całość raz na głos ze stoperem. Kwestie dla każdej osoby są w notatkach prelegenta pod slajdami.

## 2. W dniu prezentacji (10 min przed)

1. Otworzyć https://prognoza-piwo.streamlit.app na laptopie i telefonie. Darmowe aplikacje Streamlit Cloud usypiają po okresie bez ruchu; jeśli widać przycisk wybudzenia, kliknąć go i poczekać, aż się załaduje. Pierwsze obliczenia SARIMA trwają kilka sekund.
2. Mieć otwarte w kartach: aplikację, repo na GitHubie (`docs/log_promptow.md`), VS Code z `src/prognozy.py`.
3. Nagranie demo i `demo_upload.csv` na pulpicie.

## 3. Slajdy, czas i kto mówi

Podział mówiących to propozycja: zmieńcie wg potrzeb, ale każdy powinien mówić (prowadzący zwykle to ocenia).

| # | Slajd | Kto | Czas | Najważniejsze zdanie |
| --- | --- | --- | --- | --- |
| 1 | Tytuł + QR | Kacper | 0:20 | „Zeskanujcie kod, aplikacja działa na telefonie.” |
| 2 | Problem | Kacper | 1:00 | „W Niemczech w lipcu produkuje się średnio o 46% więcej niż w lutym i plan produkcji musi to uwzględniać.” |
| 3 | Dane | Emil | 0:40 | „Mamy dane z Eurostatu: dla Niemiec od 1991 roku, dla Polski od 2000. To indeks produkcji, nie sprzedaż, ale traktujemy go jako popyt.” |
| 4 | Metody i wyniki | Kacper | 1:20 | „W Niemczech wygrała SARIMA, a w Polsce najprostsza metoda naiwna sezonowa.” |
| 5 | Demo | Kacper mówi, Dominik obsługuje laptop | 2:00 | scenariusz niżej |
| 6 | Gdzie jest AI | Emil | 0:40 | „AI jest u nas w dwóch miejscach: same modele prognozy i narzędzia, którymi pisaliśmy projekt.” |
| 7 | Kod z Copilotem | Kacper | 1:00 | „Jak w poleceniu podamy bibliotekę, parametry i ścieżki plików, kod zwykle działa od razu.” |
| 8 | Ocena Copilota | Dominik | 0:40 | „Copilot przyspieszył pracę, ale wyniki AI sprawdzaliśmy na danych.” |
| 9 | Wnioski | Dominik | 0:20 | wnioski ze slajdu |

Razem ok. 8 min, zapas 2 min do limitu 10 min.

## 4. Scenariusz demo (2 min)

| Krok | Co kliknąć | Co powiedzieć |
| --- | --- | --- |
| 1 | Aplikacja otwarta, domyślnie „Niemcy” | „Aplikacja od razu ładuje niemieckie dane piwa.” |
| 2 | Pokazać 3 kafelki na górze | „Na górze widać, że najlepiej wypada SARIMA, a szczyt będzie w lipcu 2027.” Liczb z kafelków nie czytać: liczą procenty inaczej niż tabela planu (+23,3% i 11,8% wobec +22,1% i 11,85 pkt w planie). |
| 3 | Przewinąć do „Walidacja na ostatnich 24 miesiącach” | „Każdą metodę testujemy na ostatnich 24 miesiącach, których model nie widział. Wygrywa najniższe MAPE, oznaczone zielonym znaczkiem.” |
| 4 | Wykres prognozy | „36 miesięcy historii, prognoza na 12 miesięcy i zacienione pasmo błędu.” |
| 5 | Przewinąć do planu produkcji | „Tu jest plan na każdy miesiąc: ile produkować, jaki zapas i czy to szczyt, czy dołek.” (Liczby tylko na pytanie: bufor 11,85 pkt, 4 miesiące szczytu, 5 dołka.) |
| 6 | Panel boczny → „Polska” | „Dla Polski wygrywa najprostsza metoda, naiwna sezonowa.” |
| 7 | Panel boczny → „Własny CSV” → wgrać `demo_upload.csv` | „Można też wgrać własny plik, nawet prosto z Excela. Przy krótszej historii wygrywa tu Holt-Winters.” (Na pytanie: Holt-Winters 5,76%, SARIMA 11,06%.) |
| 8 | (opcjonalnie) suwak horyzontu 6-24 | „Horyzont planowania można zmienić.” |

Panel boczny na telefonie chowa się pod strzałką `>` w lewym górnym rogu; na prezentacji lepiej obsługiwać demo z laptopa.

## 5. Plan B i C

| Sytuacja | Co robimy |
| --- | --- |
| Aplikacja ładuje się długo | Mówić dalej o slajdzie 4, wrócić do demo po chwili. |
| Aplikacja nie działa / brak internetu | Puścić nagranie demo z pulpitu i komentować na żywo jak wyżej. |
| Nie ma nagrania | Ukryty slajd ze zrzutami aplikacji. |
| Laptop z repo pod ręką | Uruchomić lokalnie w terminalu: `cd prognoza-popytu-piwo`, `source .venv/bin/activate`, `streamlit run app.py` (otwiera się w przeglądarce, działa bez internetu). Sprawdzić to wcześniej. |
| Wgrany plik daje błąd | Nie poprawiać na żywo: „W pliku musi być min. 48 miesięcy bez luk”, i wrócić do Niemiec. |
