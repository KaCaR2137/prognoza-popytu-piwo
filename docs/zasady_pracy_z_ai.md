# Zasady pracy z narzędziami AI

W projekcie korzystamy z trzech narzędzi AI. Każde użycie zapisujemy w [log_promptow.md](log_promptow.md).

| Narzędzie | Do czego użyliśmy | Log |
| --- | --- | --- |
| GitHub Copilot (VS Code, Chat i tryb Agent) | Główna część kodu: pobieranie danych z API Eurostatu, analiza eksploracyjna, metody prognozowania i porównanie metod, aplikacja Streamlit wraz ze sprawdzeniem jej działania (AppTest) | wpisy `C-xxx`, zrzuty w `docs/zrzuty_copilot/` |
| ChatGPT | Interpretacja wyników i konsekwencje dla planowania produkcji | wpisy `P-xxx`, prompt dosłownie |
| Claude | Plan projektu, wyszukanie i weryfikacja źródeł danych i licencji, przegląd kodu, moduł rekomendacji planistycznej i testy automatyczne, instrukcja wdrożenia, korekta dokumentacji | wpisy `A-xxx` |

## Reguły

1. Kod, który nie powstał w Copilocie, jest oznaczony w komentarzu w pliku numerem wpisu z logu (np. „A-005”).
2. Wpis do logu dodajemy w tym samym commicie co zmiana. Prompty do Copilota i ChatGPT przepisujemy dosłownie.
3. Każdy wynik od AI sprawdzamy: z dokumentacją biblioteki, na danych albo ręcznie na małym przykładzie. Sposób sprawdzenia trafia do pola „Weryfikacja”.
4. Dane w `data/raw/` są tylko do odczytu. Własne założenia zapisujemy w [zalozenia.md](zalozenia.md).
