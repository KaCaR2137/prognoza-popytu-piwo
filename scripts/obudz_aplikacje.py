"""Otwiera publiczną aplikację w przeglądarce, budzi ją z uśpienia i sprawdza, czy się wczytała.

Uruchamiane przez .github/workflows/obudz_aplikacje.yml (Claude, A-012).
Streamlit Community Cloud usypia aplikację po 12 h bez ruchu; zwykłe zapytanie HTTP
nie liczy się jako ruch, dlatego potrzebna jest prawdziwa przeglądarka.
"""

import os
import sys

from playwright.sync_api import sync_playwright

URL = os.environ.get("APP_URL", "https://prognoza-piwo.streamlit.app/")
TEKST = "Prognoza popytu"


def main() -> int:
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(URL, timeout=60_000)
        page.wait_for_timeout(5_000)
        przycisk = page.get_by_role("button", name="Yes, get this app back up!")
        if przycisk.count() > 0:
            print("Aplikacja spała, budzę.")
            przycisk.first.click()
        for _ in range(36):  # do 3 minut
            for frame in page.frames:
                try:
                    if TEKST in frame.inner_text("body", timeout=2_000):
                        print("Aplikacja działa.")
                        browser.close()
                        return 0
                except Exception:
                    pass
            page.wait_for_timeout(5_000)
        page.screenshot(path="zrzut_bledu.png", full_page=True)
        browser.close()
    print("Aplikacja nie wczytała się w 3 minuty.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
