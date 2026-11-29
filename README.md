# ND Edzésnapló

## Hallgató
Németh Dávid (ND)

## Feladat leírása
Grafikus edzésnapló alkalmazás edzések rögzítésére, korábbi adatok megtekintésére, szerkesztésére, gyakorlat szerinti szűrésére, törlésére és az edzésidő alakulásának diagramon történő megjelenítésére.

## Indítás
1. Python 3 telepítése szükséges.
2. Telepítsd a függőséget: `python -m pip install matplotlib`
3. Indítsd el a `main.py` fájlt.

## Modulok és függvények
- `tkinter`: grafikus felület és eseménykezelés.
- `matplotlib.pyplot`: `figure()`, `plot()`, `show()`, `title()`, `xlabel()`, `ylabel()`, `xticks()`, `grid()`, `tight_layout()`.
- `csv`: edzésadatok mentése és betöltése.
- `datetime`: dátum ellenőrzése.
- Saját modul: `ND_edzesnaplo.py`
  - `ND_edzes_rogzitese()`
  - `ND_edzes_frissitese()`
  - `edzesek_betoltese()`
  - `edzes_torlese()`
  - `mai_datum()`

## Saját osztály
- `ND_Edzes`: egy edzés adatainak tárolása.

## Megjegyzés
A `edzesek.csv` fájl az első mentéskor automatikusan létrejön.
