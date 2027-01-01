#!/usr/bin/env python3
"""Sannolikhetstabeller för tärnings- och kortspel.

Räknar fram exakta sannolikheter för:
  * summor med två sexsidiga tärningar
  * kombinationer i ett kast med fem tärningar (Yatzy)
  * femkortshänder ur en lek med 52 kort
  * träffchanser i Backgammon på avstånd 1-12

Användning:
  python3 sannolikheter.py          skriver ut tabellerna
  python3 sannolikheter.py --csv    skriver tabellerna till mappen tabeller/

Emma Louise Aspmark. Licens: CC BY 4.0.
"""

import csv
import os
import sys
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb

HAR = os.path.dirname(os.path.abspath(__file__))
TABELLER = os.path.join(HAR, "tabeller")


def procent(x):
    p = float(x) * 100
    # Små sannolikheter visas med tre decimaler, övriga med två.
    return round(p, 3) if p < 0.1 else round(p, 2)


def tva_tarningar():
    """Summor 2-12 med två tärningar."""
    rakning = Counter(a + b for a, b in product(range(1, 7), repeat=2))
    return [(s, rakning[s], Fraction(rakning[s], 36)) for s in range(2, 13)]


def yatzy_monster(kast):
    """Klassificerar ett kast med fem tärningar efter mönster."""
    antal = sorted(Counter(kast).values(), reverse=True)
    varden = set(kast)
    if antal == [5]:
        return "Yatzy"
    if antal == [4, 1]:
        return "Fyrtal"
    if antal == [3, 2]:
        return "Kåk"
    if antal == [3, 1, 1]:
        return "Tretal"
    if antal == [2, 2, 1]:
        return "Två par"
    if antal == [2, 1, 1, 1]:
        return "Ett par"
    return "Alla olika"


def yatzy_ett_kast():
    """Fördelning av mönster i ett kast med fem tärningar, plus stegar."""
    total = 6 ** 5
    rakning = Counter()
    liten = stor = 0
    for kast in product(range(1, 7), repeat=5):
        rakning[yatzy_monster(kast)] += 1
        v = set(kast)
        if v == {1, 2, 3, 4, 5}:
            liten += 1
        if v == {2, 3, 4, 5, 6}:
            stor += 1
    ordning = ["Ett par", "Två par", "Tretal", "Alla olika", "Kåk", "Fyrtal", "Yatzy"]
    rader = [(namn, rakning[namn], Fraction(rakning[namn], total)) for namn in ordning]
    rader.append(("Liten stege (1-2-3-4-5)", liten, Fraction(liten, total)))
    rader.append(("Stor stege (2-3-4-5-6)", stor, Fraction(stor, total)))
    assert sum(rakning.values()) == total
    return rader


def femkortshand(hand):
    """Klassificerar en femkortshand enligt pokerordningen."""
    valorer = Counter(k % 13 for k in hand)
    farger = Counter(k // 13 for k in hand)
    antal = sorted(valorer.values(), reverse=True)
    samma_farg = len(farger) == 1
    unika = sorted(valorer)
    stege = False
    if len(unika) == 5:
        if unika[-1] - unika[0] == 4:
            stege = True
        elif unika == [0, 1, 2, 3, 12]:  # ess, 2, 3, 4, 5
            stege = True
    if stege and samma_farg:
        return "Färgstege"
    if antal == [4, 1]:
        return "Fyrtal"
    if antal == [3, 2]:
        return "Kåk"
    if samma_farg:
        return "Färg"
    if stege:
        return "Stege"
    if antal == [3, 1, 1]:
        return "Triss"
    if antal == [2, 2, 1]:
        return "Två par"
    if antal == [2, 1, 1, 1]:
        return "Ett par"
    return "Högt kort"


def femkortshander():
    total = comb(52, 5)
    rakning = Counter(femkortshand(h) for h in combinations(range(52), 5))
    ordning = ["Färgstege", "Fyrtal", "Kåk", "Färg", "Stege", "Triss", "Två par", "Ett par", "Högt kort"]
    assert sum(rakning.values()) == total
    return [(namn, rakning[namn], Fraction(rakning[namn], total)) for namn in ordning]


def backgammon_traff():
    """Chans att träffa en ensam bricka på avstånd d med två tärningar.

    En bricka kan flyttas tärningarnas värden i följd. Vid dubbelkast
    spelas samma värde fyra gånger, så dubbel-etta når 1-4, dubbel-tvåa
    når 2, 4, 6 och 8, och så vidare. Tabellen förutsätter att inga
    mellanliggande punkter är spärrade.
    """
    rader = []
    for d in range(1, 13):
        traff = 0
        for a, b in product(range(1, 7), repeat=2):
            if a == b:
                nar = {a * k for k in range(1, 5)}
            else:
                nar = {a, b, a + b}
            if d in nar:
                traff += 1
        rader.append((d, traff, Fraction(traff, 36)))
    return rader


TABELLER_DEF = [
    ("tva-tarningar.csv", ["summa", "antal_satt", "andel", "procent"], tva_tarningar),
    ("yatzy-ett-kast.csv", ["kombination", "antal_utfall", "andel", "procent"], yatzy_ett_kast),
    ("femkortshander.csv", ["hand", "antal_hander", "andel", "procent"], femkortshander),
    ("backgammon-traff.csv", ["avstand", "antal_kast", "andel", "procent"], backgammon_traff),
]


def skriv_ut():
    for filnamn, rubrik, funktion in TABELLER_DEF:
        print("\n" + filnamn)
        print("  " + " | ".join(rubrik))
        for nyckel, antal, andel in funktion():
            print(f"  {nyckel} | {antal} | {andel.numerator}/{andel.denominator} | {procent(andel)}")


def skriv_csv():
    os.makedirs(TABELLER, exist_ok=True)
    for filnamn, rubrik, funktion in TABELLER_DEF:
        with open(os.path.join(TABELLER, filnamn), "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(rubrik)
            for nyckel, antal, andel in funktion():
                w.writerow([nyckel, antal, f"{andel.numerator}/{andel.denominator}", procent(andel)])
        print("skrev", os.path.join("tabeller", filnamn))


if __name__ == "__main__":
    if "--csv" in sys.argv:
        skriv_csv()
    else:
        skriv_ut()
