# Wdrożenie aplikacji na Streamlit Community Cloud

**Stan 8.12.2026: wdrożone.** Adres: https://prognoza-piwo.streamlit.app (repo `main`, `app.py`, Python 3.13, aplikacja ustawiona jako publiczna). Kod QR: [`qr_aplikacja.png`](qr_aplikacja.png). Każdy push do `main` sam aktualizuje aplikację.

Instrukcja krok po kroku (sprawdzona z dokumentacją Streamlit 8.12.2026). Robi to Kacper, bo potrzebne jest jego konto GitHub.

## Przed wdrożeniem

1. PR z kodem (#3) jest zmergowany do `main`.
2. `requirements.txt` ma przypięte wersje; sprawdzone, że instalują się na Pythonie 3.12 i 3.13, testy przechodzą na 3.13.

## Kroki

1. Wejdź na https://share.streamlit.io i zaloguj się przez GitHub (konto `KaCaR2137`). Przy pierwszym logowaniu GitHub zapyta o uprawnienia: zgódź się też na dostęp do prywatnych repozytoriów, bo nasze repo jest prywatne.
2. Kliknij **Create app** (prawy górny róg), potem **Yup, I have an app**.
3. Wypełnij:
   - **Repository:** `KaCaR2137/prognoza-popytu-piwo`
   - **Branch:** `main`
   - **Main file path:** `app.py`
   - **App URL:** krótka nazwa, np. `prognoza-piwo` (łatwiej w kodzie QR).
4. **Advanced settings** → **Python version:** wybierz **3.13** (na tej wersji przechodzą testy; domyślne 3.12 też powinno zadziałać). **Secrets** zostaw puste. Kliknij **Save**.
5. Kliknij **Deploy**. Pierwsze uruchomienie trwa kilka minut (instalacja bibliotek). Logi widać po prawej stronie.
6. Sprawdź na telefonie: domyślnie otwierają się dane z Niemiec, 3 kafelki u góry, na dole „Plan na kolejne miesiące”. Pierwsze otwarcie liczy SARIMA kilka sekund.

## Udostępnienie (przed prezentacją)

Aplikacja z prywatnego repo jest domyślnie prywatna, a na darmowym koncie można mieć tylko jedną taką aplikację. Żeby zadziałał kod QR dla prowadzącego i grupy:

- **App settings** → **Sharing** → „Who can view this app” → **This app is public and searchable**,
- albo w aplikacji: **Share** (prawy górny róg) → **Make this app public**.

Kod repozytorium zostaje prywatny, publiczna jest tylko aplikacja.

## Kod QR

Gotowy adres aplikacji (np. `https://prognoza-piwo.streamlit.app`) wklej w dowolny generator kodów QR albo w PowerPoincie/Canvie. Sprawdź QR telefonem przed prezentacją, po przełączeniu na publiczną.

## Ochrona przed usypianiem

Aplikacja usypia po 12 h bez ruchu. Przebieg GitHub Actions „Obudź aplikację” (`.github/workflows/obudz_aplikacje.yml`) otwiera ją co 6 h. Ręcznie: zakładka **Actions** → **Obudź aplikację** → **Run workflow**. Gdy aplikacja zawiesi się na ładowaniu: share.streamlit.io → **⋮** przy aplikacji → **Reboot**.

## Gdy coś nie działa

- **Błąd instalacji bibliotek:** zmień Python version na 3.13 w App settings i uruchom ponownie (Reboot).
- **Aplikacja „śpi”:** darmowe aplikacje usypiają po dłuższym braku ruchu. Otwórz ją kilka minut przed prezentacją i kliknij przycisk wybudzenia.

Źródła: [Deploy your app](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy), [Share your app](https://docs.streamlit.io/deploy/streamlit-community-cloud/share-your-app).
