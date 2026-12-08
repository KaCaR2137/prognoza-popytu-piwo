"""Przekłada prognozę popytu na rekomendację planistyczną dla produkcji.

Fragment przygotowany przez Claude (wpis A-005 w docs/log_promptow.md).
Progi sygnałów to założenie własne Z-04 z docs/zalozenia.md, nie dane źródłowe.
"""

import pandas as pd


Z_BUFOR = 1.96  # jednostronnie ok. 97,5% poziomu obsługi przy normalnych błędach (jak w aplikacji)
PROG_SZCZYTU = 0.10  # +10% ponad poziom bazowy -> miesiąc szczytowy (Z-04)
PROG_DOLKA = 0.10  # -10% poniżej poziomu bazowego -> miesiąc niskiego popytu (Z-04)

SYGNAL_SZCZYT = "Szczyt: zwiększyć produkcję i obsadę zmian z wyprzedzeniem"
SYGNAL_DOLEK = "Dołek: okno na przeglądy linii i urlopy"
SYGNAL_STANDARD = "Standard: plan na poziomie bazowym"


def poziom_bazowy(history, months=12):
    """Średnia z ostatnich `months` miesięcy historii, czyli obecny poziom produkcji."""
    if len(history) < months:
        raise ValueError(f"Do poziomu bazowego potrzeba co najmniej {months} miesięcy historii.")
    return float(history.iloc[-months:].mean())


def plan_produkcji(history, forecast, rmse, z=Z_BUFOR):
    """Buduje tabelę planu: prognoza, bufor bezpieczeństwa, plan z buforem i sygnał.

    Bufor = z * RMSE metody z walidacji (uproszczenie: błędy normalne,
    bez czasu dostawy). Odchylenie liczone względem poziomu bazowego,
    czyli średniej z ostatnich 12 miesięcy historii.
    """
    if rmse < 0:
        raise ValueError("RMSE nie może być ujemne.")
    if forecast.empty:
        raise ValueError("Prognoza nie może być pusta.")
    baza = poziom_bazowy(history)
    if baza <= 0:
        raise ValueError("Poziom bazowy musi być dodatni.")

    bufor = z * rmse
    odchylenie = (forecast / baza - 1) * 100
    sygnal = odchylenie.map(_sygnal)
    return pd.DataFrame(
        {
            "Miesiąc": forecast.index,
            "Prognoza": forecast.to_numpy(),
            "Bufor": bufor,
            "Plan z buforem": forecast.to_numpy() + bufor,
            "Odchylenie od bazy [%]": odchylenie.to_numpy(),
            "Sygnał": sygnal.to_numpy(),
        }
    )


def _sygnal(odchylenie_proc):
    """Zamienia odchylenie od poziomu bazowego (w %) na sygnał planistyczny."""
    if odchylenie_proc >= PROG_SZCZYTU * 100:
        return SYGNAL_SZCZYT
    if odchylenie_proc <= -PROG_DOLKA * 100:
        return SYGNAL_DOLEK
    return SYGNAL_STANDARD


def podsumowanie(plan):
    """Krótki tekst rekomendacji: kiedy szczyt, ile miesięcy szczytu i dołka."""
    szczyt = plan.loc[plan["Prognoza"].idxmax()]
    liczba_szczytow = int((plan["Sygnał"] == SYGNAL_SZCZYT).sum())
    liczba_dolkow = int((plan["Sygnał"] == SYGNAL_DOLEK).sum())
    return (
        f"Najwyższy popyt w prognozie: {szczyt['Miesiąc']:%Y-%m} "
        f"({szczyt['Odchylenie od bazy [%]']:+.1f}% wobec średniej z ostatnich 12 miesięcy). "
        f"Miesięcy szczytowych: {liczba_szczytow}, miesięcy niskiego popytu: {liczba_dolkow}."
    )
