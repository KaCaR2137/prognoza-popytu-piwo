# Instrukcja prezentacji (cel: 8 min + pytania)

Treść slajdów: [slajdy.md](slajdy.md). Odpowiedzi na pytania: [pytania_i_odpowiedzi.md](pytania_i_odpowiedzi.md). Liczby sprawdzone na `main` (10.12.2026).

## 1. Przed prezentacją (dzień wcześniej)

- [ ] **Zrzut ekranu Copilota na slajd 7** (folder `docs/zrzuty_copilot/` jest pusty, a zadanie wymaga pokazania kodu z Copilotem):
  1. VS Code → otwórz `src/prognozy.py` → otwórz Copilot Chat (ikona czatu po prawej, albo Cmd+Ctrl+I).
  2. Wpisz: `Wyjaśnij krok po kroku funkcję sarima_forecast w src/prognozy.py i zaproponuj test, który ją sprawdzi.`
  3. Gdy Copilot odpowie, zrób zrzut: Cmd+Shift+4, zaznacz okno z kodem i czatem. Zapisz jako `docs/zrzuty_copilot/C-006.png`.
  4. Wpis C-006 do `docs/log_promptow.md` (Copilot dopisze go sam, jeśli poprosisz go o zmianę w pliku; jeśli tylko odpowiadał w czacie, dopisz wpis ręcznie wg szablonu).
- [ ] **Ocena Copilota 1-5** we wpisach C-001 do C-005 (slajd 8 to cytuje). Propozycja do decyzji zespołu: C-001 i C-003 wysoko (działały od razu), C-005 trochę niżej (wymagał iteracji UI).
- [ ] **Nagranie demo** (plan B): QuickTime → Plik → Nowe nagranie ekranu, 60-90 s przejścia przez aplikację wg scenariusza z punktu 4. Zapisać na laptopie, nie tylko w chmurze.
- [ ] **Zrzuty aplikacji** (plan C): 4 zrzuty: kafelki, tabela walidacji, wykres prognozy, plan produkcji. Wkleić na ukryty slajd na końcu.
- [ ] **Plik do uploadu**: [demo_upload.csv](demo_upload.csv) skopiować na pulpit (60 mies. polskich danych w formacie polskiego Excela: `;`, przecinek, daty `01.10.2021`).
- [ ] **Kod QR** z `docs/qr_aplikacja.png` na slajdzie 1, sprawdzić aparatem telefonu, że otwiera https://prognoza-piwo.streamlit.app.
- [ ] Przećwiczyć całość raz na głos ze stoperem.

## 2. W dniu prezentacji (10 min przed)

1. Otworzyć https://prognoza-piwo.streamlit.app na laptopie i telefonie. Darmowe aplikacje Streamlit Cloud usypiają po okresie bez ruchu; jeśli widać przycisk wybudzenia, kliknąć go i poczekać, aż się załaduje. Pierwsze obliczenia SARIMA trwają kilka sekund.
2. Mieć otwarte w kartach: aplikację, repo na GitHubie (`docs/log_promptow.md`), VS Code z `src/prognozy.py`.
3. Nagranie demo i `demo_upload.csv` na pulpicie.

## 3. Slajdy, czas i kto mówi

Podział mówiących to propozycja: zmieńcie wg potrzeb, ale każdy powinien mówić (prowadzący zwykle to ocenia).

| # | Slajd | Kto | Czas | Najważniejsze zdanie |
| --- | --- | --- | --- | --- |
| 1 | Tytuł + QR | Kacper | 0:20 | „Zeskanujcie kod, aplikacja działa na telefonie.” |
| 2 | Problem | Kacper | 1:00 | „W Niemczech lipiec jest średnio o 46% wyższy od lutego; plan produkcji musi to uwzględniać.” |
| 3 | Dane | Emil | 0:40 | „Dwa szeregi Eurostatu, 429 i 321 miesięcy, bez braków; to indeks produkcji, który traktujemy jako przybliżenie popytu.” |
| 4 | Metody i wyniki | Kacper | 1:20 | „Nie ma jednej najlepszej metody: SARIMA wygrywa w Niemczech, prosta naiwna sezonowa w Polsce.” |
| 5 | Demo | Kacper mówi, Dominik obsługuje laptop | 2:00 | scenariusz niżej |
| 6 | Gdzie jest AI | Emil | 0:40 | „Modele prognostyczne plus asystenci AI w całym procesie, wszystko zapisane w logu promptów.” |
| 7 | Kod z Copilotem | Kacper | 1:00 | „Precyzyjny prompt: biblioteka, parametry, ścieżki, i kod działa za pierwszym razem.” |
| 8 | Ocena Copilota | Dominik | 0:40 | „Copilot przyspiesza, ale wyniki AI zawsze sprawdzamy na danych.” |
| 9 | Wnioski | Dominik | 0:20 | trzy wnioski ze slajdu |

Razem ok. 8 min, zapas 2 min do limitu 10 min.

## 4. Scenariusz demo (2 min)

| Krok | Co kliknąć | Co powiedzieć |
| --- | --- | --- |
| 1 | Aplikacja otwarta, domyślnie „Niemcy” | „Aplikacja od razu ładuje niemieckie dane piwa.” |
| 2 | Pokazać 3 kafelki na górze | „Najlepsza metoda to SARIMA z MAPE 4,61%; szczyt prognozy w lipcu 2027; obok bufor bezpieczeństwa.” |
| 3 | Przewinąć do „Walidacja na ostatnich 24 miesiącach” | „Każdą metodę testujemy na ostatnich 24 miesiącach, których model nie widział. Wygrywa najniższe MAPE, oznaczone ✅.” |
| 4 | Wykres prognozy | „36 miesięcy historii, prognoza na 12 miesięcy i zacienione pasmo błędu.” |
| 5 | Przewinąć do planu produkcji | „Dla każdego miesiąca: prognoza, bufor 1,96 × RMSE, czyli 11,85 pkt indeksu, i sygnał: szczyt, dołek albo standard. W Niemczech 4 miesiące szczytu i 5 dołka.” |
| 6 | Panel boczny → „Polska” | „Dla Polski wygrywa metoda naiwna sezonowa, 6,11%. Złożony model nie zawsze jest lepszy.” |
| 7 | Panel boczny → „Własny CSV” → wgrać `demo_upload.csv` | „Planista może wgrać własny plik, nawet prosto z polskiego Excela, ze średnikiem i przecinkiem.” Tu przy 60 miesiącach wygrywa Holt-Winters (MAPE 5,76%), a SARIMA ma 11,06%: „przy krótkiej historii SARIMA wypada słabo, dlatego porównujemy metody za każdym razem.” |
| 8 | (opcjonalnie) suwak horyzontu 6-24 | „Horyzont planowania można zmienić.” |

Panel boczny na telefonie chowa się pod strzałką `>` w lewym górnym rogu; na prezentacji lepiej obsługiwać demo z laptopa.

## 5. Plan B i C

| Sytuacja | Co robimy |
| --- | --- |
| Aplikacja ładuje się długo | Mówić dalej o slajdzie 4, wrócić do demo po chwili. |
| Aplikacja nie działa / brak internetu | Puścić nagranie demo z pulpitu i komentować na żywo jak wyżej. |
| Nie ma nagrania | Ukryty slajd ze zrzutami aplikacji. |
| Laptop z repo pod ręką | Uruchomić lokalnie w terminalu: `cd prognoza-popytu-piwo`, `source .venv/bin/activate`, `streamlit run app.py` (otwiera się w przeglądarce, działa bez internetu). Sprawdzić to wcześniej. |
| Upload CSV zwraca błąd | Nie debugować na żywo: „W pliku musi być min. 48 miesięcy bez luk”, i wrócić do Niemiec. |
