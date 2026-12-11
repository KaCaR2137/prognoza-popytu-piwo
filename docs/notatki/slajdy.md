# Slajdy: treść i notatki dla mówiącego (ok. 8 min)

---

## Slajd 1. Prognoza popytu na piwo z AI (Kacper)

- Prognozowanie sezonowego popytu: piwo (Niemcy) i napoje (Polska)
- Kacper Barczak, Emil (nazwisko), Dominik (nazwisko)
- AI w logistyce, UWSB Merito
- **[KOD QR: `docs/qr_aplikacja.png`]**, pod nim adres https://prognoza-piwo.streamlit.app

*Mówi:* „Zeskanujcie kod, aplikację zobaczycie na telefonie w trakcie prezentacji.” (20 s)

---

## Slajd 2. Problem: sezonowy popyt (Kacper)

- Browar planuje produkcję, surowce i zmiany z wyprzedzeniem
- Niemcy: lipiec 157,7, luty 107,9 pkt indeksu, czyli **szczyt o 46% wyżej**
- Polska (napoje): czerwiec o **70%** wyżej niż styczeń
- Zła prognoza to braki latem albo za duży zapas zimą

**[WYKRES: `reports/figures/eurostat_c1105_de_srednia_miesieczna.png`]**

*Mówi:* kontekst z pracy w branży, 1-2 zdania bez danych firmowych. (1 min)

---

## Slajd 3. Dane (Emil)

- Eurostat, indeks produkcji 2021 = 100
- Niemcy, piwo: 1991-2026, 429 miesięcy
- Polska, wszystkie napoje: 2000-2026, 321 miesięcy (dla samego piwa brak danych)
- Brak luk w danych
- Licencja Eurostatu: można używać, podając źródło
- Zakładamy, że produkcja odpowiada popytowi

*Mówi:* dlaczego nie hektolitry i nie sprzedaż (brak otwartych danych). (40 s)

---

## Slajd 4. Metody i wyniki (Kacper)

| | Niemcy MAPE | Polska MAPE |
| --- | --- | --- |
| Naiwna sezonowa | 5,77% | **6,11%** |
| Holt-Winters | 5,85% | 8,20% |
| SARIMA | **4,61%** | 7,41% |

- Test: ostatnie 24 miesiące (10.2024-09.2026)
- Wniosek: nie ma jednej najlepszej metody, a prosta metoda naiwna sezonowa wypada bardzo dobrze

*Mówi:* MAE/MAPE w jednym zdaniu, potem wniosek. (1 min 20 s)

---

## Slajd 5. Demo aplikacji (Kacper mówi, Dominik obsługuje laptop)

1. Niemcy: kafelki na górze (najlepsza metoda, szczyt, zapas)
2. Tabela błędów, najlepsza metoda wyróżniona
3. Wykres prognozy z pasmem błędu
4. Przełączenie na Polskę: wygrywa inna metoda
5. Wgranie własnego pliku CSV
6. Plan produkcji: szczyt w lipcu 2027, plan na 12 miesięcy z buforem

*Zapas:* nagranie demo, a jeśli go nie ma, zrzuty ekranu aplikacji (jak w instrukcji). (2 min)

---

## Slajd 6. Gdzie jest AI (Emil)

- **Modele:** SARIMA, Holt-Winters, naiwna sezonowa (statsmodels)
- **Copilot:** większość kodu (pobieranie danych, metody, aplikacja) z poleceń w języku naturalnym
- **ChatGPT:** interpretacja wyników
- **Claude:** plan, źródła danych, przegląd kodu, moduł rekomendacji i testy
- Każde użycie AI zapisaliśmy w logu promptów (`docs/log_promptow.md`)

(40 s)

---

## Slajd 7. Kod z Copilotem (Kacper)

- Lewa strona: prompt C-003 z logu („Napisz moduł src/prognozy.py z funkcjami dla trzech metod…”)
- Prawa strona: wygenerowana funkcja `sarima_forecast` w `src/prognozy.py`

**[ZRZUT: VS Code, wpis C-003 i `src/prognozy.py` obok siebie]**

*Mówi:* jak w poleceniu podamy bibliotekę, parametry i ścieżki plików, kod zwykle działa od razu. (1 min)

---

## Slajd 8. Ocena Copilota i AI (Dominik)

**Plusy**
- Proste skrypty powstawały szybko
- Copilot sam sprawdzał aplikację (AppTest) i dopisywał wpisy do logu

**Minusy**
- Wyniki trzeba sprawdzać: ChatGPT tłumaczył wynik słabą sezonowością, a nasze dane mają ją silną (P-001)

Ocena zespołu: **[x/5]** (z logu)

(40 s)

---

## Slajd 9. Wnioski (Dominik)

Latem popyt jest o 46-70% wyższy niż zimą, więc plan produkcji musi to uwzględniać, a metodę prognozy trzeba dobrać do konkretnego szeregu. Narzędzia AI przyspieszyły nam pracę, ale ich wyniki sprawdzaliśmy na danych.

*Mówi:* dalszy rozwój: hektolitry, dane sprzedażowe. (20 s)
