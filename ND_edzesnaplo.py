import csv
from pathlib import Path
from datetime import date

ADATFAJL = Path(__file__).with_name("edzesek.csv")
MEZOK = ["datum", "gyakorlat", "sorozat", "ismetles", "suly", "ido"]


class ND_Edzes:
    def __init__(self, datum, gyakorlat, sorozat, ismetles, suly, ido):
        self.datum = datum
        self.gyakorlat = gyakorlat
        self.sorozat = int(sorozat)
        self.ismetles = int(ismetles)
        self.suly = float(suly)
        self.ido = int(ido)

    def sor(self):
        return [
            self.datum,
            self.gyakorlat,
            self.sorozat,
            self.ismetles,
            self.suly,
            self.ido,
        ]


def ND_edzes_rogzitese(edzes):
    uj_fajl = not ADATFAJL.exists()
    with ADATFAJL.open("a", newline="", encoding="utf-8") as fajl:
        iro = csv.writer(fajl)
        if uj_fajl:
            iro.writerow(MEZOK)
        iro.writerow(edzes.sor())


def edzesek_betoltese():
    if not ADATFAJL.exists():
        return []
    with ADATFAJL.open("r", newline="", encoding="utf-8") as fajl:
        olvaso = csv.DictReader(fajl)
        return [sor for sor in olvaso]


def edzes_torlese(index):
    edzesek = edzesek_betoltese()
    if 0 <= index < len(edzesek):
        del edzesek[index]
        with ADATFAJL.open("w", newline="", encoding="utf-8") as fajl:
            iro = csv.DictWriter(fajl, fieldnames=MEZOK)
            iro.writeheader()
            iro.writerows(edzesek)


def mai_datum():
    return date.today().isoformat()


def ND_edzes_frissitese(index, edzes):
    edzesek = edzesek_betoltese()
    if 0 <= index < len(edzesek):
        edzesek[index] = dict(zip(MEZOK, edzes.sor()))
        with ADATFAJL.open("w", newline="", encoding="utf-8") as fajl:
            iro = csv.DictWriter(fajl, fieldnames=MEZOK)
            iro.writeheader()
            iro.writerows(edzesek)
