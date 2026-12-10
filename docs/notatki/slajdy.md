# Slajdy: treść i notatki dla mówiącego (ok. 8 min)

> Szkic z 8.12.2026. Liczby sprawdzone na `main` 8.12.2026. Kto mówi: propozycja w nawiasie, szczegóły w [instrukcja_prezentacji.md](instrukcja_prezentacji.md).

---

## Slajd 1. Prognoza popytu na piwo z AI (Kacper)

- Prognozowanie sezonowego popytu: piwo (Niemcy) i napoje (Polska)
- Kacper Barczak, Emil, Dominik · AI w logistyce, UWSB Merito
- **[KOD QR: `docs/qr_aplikacja.png`]** · https://prognoza-piwo.streamlit.app

*Mówi:* „Zeskanujcie kod, aplikację zobaczycie na telefonie w trakcie prezentacji.” (20 s)

---

## Slajd 2. Problem: lato kontra zima (Kacper)

- Browar planuje produkcję, surowce i zmiany z wyprzedzeniem
- Niemcy: lipiec 157,7 vs luty 107,9 pkt indeksu, **szczyt +46%**
- Polska (napoje): czerwiec vs styczeń, **+70%**
- Błąd w prognozie = braki latem albo koszty zapasu zimą

**[WYKRES: `reports/figures/eurostat_c1105_de_srednia_miesieczna.png`]**

*Mówi:* kontekst z pracy w branży, 1-2 zdania bez danych firmowych. (1 min)

---

## Slajd 3. Dane (Emil)

- Eurostat, indeks produkcji 2021 = 100
- Niemcy, piwo: 1991-2026, 429 miesięcy
- Polska, wszystkie napoje: 2000-2026, 321 miesięcy (dla samego piwa brak danych)
- 0 braków · licencja: wolne użycie z podaniem źródła
- Założenie: produkcja ≈ popyt

*Mówi:* dlaczego nie hektolitry i nie sprzedaż (brak otwartych danych). (40 s)

---

## Slajd 4. Trzy metody, jeden test (Kacper)

| | Niemcy MAPE | Polska MAPE |
| --- | --- | --- |
| Naiwna sezonowa | 5,77% | **6,11%** ✅ |
| Holt-Winters | 5,85% | 8,20% |
| SARIMA | **4,61%** ✅ | 7,41% |

- Test: ostatnie 24 miesiące (10.2024-09.2026)
- Wniosek: nie ma jednej najlepszej metody, a prosta „jak rok temu” jest trudna do pobicia

*Mówi:* MAE/MAPE w jednym zdaniu, potem wniosek. (1 min 20 s)

---

## Slajd 5. DEMO (Kacper mówi, Dominik obsługuje laptop)

1. Niemcy: kafelki (najlepsza metoda, szczyt, bufor)
2. Tabela metryk ✅
3. Wykres prognozy z pasmem błędu
4. Przełączenie na Polskę: wygrywa inna metoda
5. Wgranie własnego CSV
6. Rekomendacja: szczyt lipiec 2027, +22,1% (DE); plan 12 mies. z buforem

*Zapas:* zrzuty ekranu aplikacji na wypadek braku internetu. (2 min)

---

## Slajd 6. Gdzie jest AI (Emil)

- **Modele:** SARIMA, Holt-Winters, naiwna sezonowa (statsmodels)
- **Copilot:** cały kod z poleceń w języku naturalnym
- **ChatGPT/Gemini:** interpretacja wyników na każdym etapie
- **Claude:** plan, źródła danych, przegląd kodu
- Wszystko w logu: `docs/log_promptow.md`

(40 s)

---

## Slajd 7. Kod z Copilotem (Kacper)

- Lewa strona: prompt C-003 („Napisz moduł src/prognozy.py z funkcjami dla trzech metod…”)
- Prawa strona: wygenerowana funkcja `sarima_forecast`

**[ZRZUT: VS Code, Copilot Chat + kod]**

*Mówi:* precyzyjny prompt (biblioteka, parametry, ścieżki) = działający kod za pierwszym razem. (1 min)

---

## Slajd 8. Ocena Copilota i AI (Dominik)

- ✅ Szybkość: od promptu do działającego skryptu w minuty
- ✅ Sam testował (AppTest) i dopisywał log
- ⚠ Trzeba sprawdzać: ChatGPT błędnie uznał, że dane nie mają sezonowości (P-001)
- Ocena zespołu: **[x/5]** (z logu)

(40 s)

---

## Slajd 9. Wnioski (Dominik)

1. Sezonowość 46-70% → planowanie musi być sezonowe
2. Metodę dobieramy do szeregu, prosta metoda jako punkt odniesienia
3. AI przyspiesza pracę, ale wynik zawsze weryfikujemy na danych

*Mówi:* dalszy rozwój: hektolitry, dane sprzedażowe. (20 s)
