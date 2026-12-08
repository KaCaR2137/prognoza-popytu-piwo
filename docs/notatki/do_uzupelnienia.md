# Do uzupełnienia przed oddaniem

Stan na 8.12.2026 (commit `92b1608`). Odhaczać `[x]` po zrobieniu.

## Niespójności w repo

- [x] `docs/zalozenia.md` Z-02 mówi: trening do 2023-12, test 2024-01 do 2025-12, prognoza 12 mies. Kod (`src/porownanie_metod.py`) używa: trening do 2024-09, test 2024-10 do 2026-09 (ostatnie 24 mies.), a aplikacja horyzontu 6-24. Poprawić Z-02 albo kod.
- [x] `docs/log_promptow.md`: na końcu pliku zbłąkana linia `:q` (ślad po edytorze vim). Usunąć.
- [ ] `docs/log_promptow.md`: C-005 stoi przed C-003 (kolejność wpisów).
- [ ] Karty źródeł: „Data pobrania” i „Braki” DE wciąż „(uzupełnić)”; z C-001 wiadomo, że braków jest 0.

## Brakujące elementy wymogów

- [ ] Oceny przydatności 1-5 i numery commitów we wpisach C-001 do C-005.
- [ ] Zrzuty ekranu Copilota (`docs/zrzuty_copilot/` pusty).
- [ ] Prompty ChatGPT/Gemini: jest 1 (P-001, etap wyniki). Zasady wymagają min. 1 na każdym etapie (dane, EDA, metody, wyniki, rekomendacja) i min. 2 P na osobę.
- [ ] Wpisy Emila i Dominika (każdy min. 2 × P i 1 × C wg `docs/zasady_pracy_z_ai.md`).
- [x] Testy w `tests/`: 24 testy pytest, przechodzą.
- [x] Wdrożenie na Streamlit Community Cloud + kod QR (A-008).
- [ ] Z-03: przeliczenie indeksu na hektolitry (opcjonalne).
- [x] Liczby z C-005 (+23,3%, zapas 11,8%) nieaktualne po PR #3; w szkicu raportu są nowe, sprawdzone na main (DE +22,1%, PL +22,6%).

## Błędy w kodzie z przeglądu (PR #2, `docs/wymogi_checklista.md`)

- [x] P1: zero w wgranym CSV kończy się tracebackiem (MAPE dzieli przez wartość rzeczywistą).
- [x] P2: CSV z polskiego Excela (średnik, przecinek dziesiętny) nie wczytuje się.
- [x] P4: zapas 1,96 × RMSE opisany jako ok. 95%; jako bufor jednostronny odpowiada ok. 97,5% poziomu obsługi. Poprawić opis w aplikacji i w raporcie.

## Do sprawdzenia przy wymogu Copilota

- [ ] Kod w PR #3 (`src/rekomendacja.py`, testy) napisał Claude (A-005), nie Copilot. Kacper ma przepuścić kluczowe fragmenty przez Copilota i zalogować jako C-xxx.
