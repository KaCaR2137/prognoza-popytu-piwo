# Zasady pracy z narzędziami AI

Treść zadania wymaga: kodu pisanego z GitHub Copilot, ChatGPT/Gemini na każdym etapie, udokumentowania promptów i weryfikacji wyników. Używamy też Claude, więc ustalamy jasny podział.

| Narzędzie | Do czego | Log |
| --- | --- | --- |
| GitHub Copilot (VS Code) | Pisanie kodu w `app.py`, `src/`, `tests/`: podpowiedzi inline i Copilot Chat | wpisy `C-xxx` + zrzut ekranu do `docs/zrzuty_copilot/` dla ciekawszych |
| ChatGPT / Gemini | Asystent analityczny: dobór metod, interpretacja wykresów i wyników, formuły, rekomendacja | wpisy `P-xxx`, prompt dosłownie |
| Claude | Plan projektu, wyszukanie i weryfikacja źródeł danych, przegląd kodu, pomoc przy błędach | wpisy `A-xxx` |

## Reguły

1. Kod wpisujemy w edytorze z włączonym Copilotem. Claude może kod przejrzeć, wyjaśnić albo wskazać błąd, ale nie wklejamy od niego całych plików. Jeśli jakiś fragment pochodzi od Claude, oznaczamy go w logu (`A-xxx`) i w komentarzu w kodzie.
2. Na każdym etapie (dane, EDA, metody, wyniki, rekomendacja) jest co najmniej jeden prawdziwy prompt do ChatGPT lub Gemini.
3. Wpis do logu dodajemy od razu, w tym samym commicie co zmiana. Nie odtwarzamy promptów z pamięci po fakcie i nie piszemy wpisów „na zapas”.
4. Każdy wynik od AI sprawdzamy: z dokumentacją biblioteki, na danych, albo liczymy ręcznie na małym przykładzie. Sposób sprawdzenia trafia do pola „Weryfikacja”.
5. Każda osoba w zespole ma własne wpisy w logu (min. 2 × P i 1 × C).
