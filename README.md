# Sannolikhetstabeller för tärnings- och kortspel

Tabeller och ett litet Python-skript som räknar fram sannolikheter i några vanliga sällskapsspel: summor med två tärningar, kombinationer i Yatzy med fem tärningar, femkortshänder ur en lek med 52 kort och träffchanser i Backgammon.

Alla siffror är exakta bråk som räknas fram genom att gå igenom samtliga utfall eller med binomialkoefficienter. Procenttalen är avrundade.

## Innehåll

| Fil | Innehåll |
|---|---|
| `tabeller/tva-tarningar.csv` | Antal sätt och sannolikhet för varje summa 2–12 med två tärningar |
| `tabeller/yatzy-ett-kast.csv` | Kombinationer i ett kast med fem tärningar (7 776 utfall) |
| `tabeller/femkortshander.csv` | Alla 2 598 960 femkortshänder fördelade på pokerkombinationer |
| `tabeller/backgammon-traff.csv` | Chansen att träffa en ensam bricka på avstånd 1–12 |
| `sannolikheter.py` | Skriptet som räknar fram tabellerna |

## Köra skriptet

Kräver Python 3.8 eller senare och inga extra paket.

```bash
python3 sannolikheter.py            # skriver ut alla tabeller
python3 sannolikheter.py --csv      # skriver om CSV-filerna i tabeller/
```

## Några resultat

- Två tärningar ger summan 7 på 6 av 36 sätt (16,67 procent). Summorna 2 och 12 kommer bara på ett sätt vardera.
- En Yatzy i första kastet kommer på 6 av 7 776 sätt, ungefär 0,077 procent.
- Av femkortshänderna är 1 098 240 ett par (42,26 procent) och 5 108 en färg (0,20 procent).
- I Backgammon är chansen att träffa en bricka 6 steg bort 17 av 36 (47,2 procent), men bara 6 av 36 (16,7 procent) på 7 steg.

## Licens

CC BY 4.0. Ange Emma Louise Aspmark som upphovsperson vid återanvändning.
