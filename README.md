ND Edzésnapló

1. Hallgató

- Név: Németh Dávid
- Neptun-kód: IGBDNC
- Monogram: ND

2. Feladat leírása

Az ND Edzésnapló egy Python nyelven fejlesztett,
grafikus felülettel rendelkező alkalmazás, amely
lehetővé teszi az edzések adatainak rögzítését,
tárolását, módosítását és grafikus megjelenítését.

A program célja az edzések nyomon követése,
a sportteljesítmény fejlődésének vizsgálata,
valamint a korábbi edzésadatok egyszerű kezelése.

Az alkalmazás az adatokat CSV-fájlban tárolja,
így azok a program bezárását követően is
megmaradnak.

3. A program főbb funkciói

- Új edzés rögzítése.
- Korábbi edzések megjelenítése.
- Edzésadatok módosítása.
- Edzések törlése megerősítéssel.
- Gyakorlatok szerinti szűrés.
- Súly és ismétlésszám grafikus megjelenítése.
- Edzések számának összesítése.
- Összes edzésidő kiszámítása.
- Beviteli adatok ellenőrzése.
- Automatikus adatmentés és adatbetöltés.
- Dupla kattintással történő szerkesztés.

4. Felhasznált modulok

4.1. tkinter – grafikai modul

A grafikus felület létrehozásáért és az
események kezeléséért felelős modul.

Felhasznált osztályok és elemek:

- Tk()
- Frame()
- StringVar()
- ttk.Frame()
- ttk.LabelFrame()
- ttk.Label()
- ttk.Entry()
- ttk.Button()
- ttk.Combobox()
- ttk.Treeview()
- ttk.Scrollbar()
- ttk.Style()

Felhasznált függvények és metódusok:

- pack() – grafikus elemek elhelyezése.
- grid() – táblázatos elrendezés.
- bind() – események hozzárendelése.
- configure() – megjelenés beállítása.
- insert() – adatok beszúrása.
- delete() – listaelemek eltávolítása.
- selection() – kijelölt elemek lekérdezése.
- get() – érték lekérdezése.
- set() – érték beállítása.
- mainloop() – eseménykezelő ciklus.

Üzenetablakok:

- messagebox.showinfo()
- messagebox.showerror()
- messagebox.askyesno()

4.2. matplotlib.pyplot – bemutatandó modul

A Matplotlib modul az edzésadatok grafikus
megjelenítését biztosítja.

A program két függőleges tengellyel rendelkező
vonaldiagramon jeleníti meg a súly és az
ismétlésszám időbeli változását.

4.3. csv – fájlkezelési modul

Az edzésadatok CSV-formátumban történő
tárolását és visszaolvasását biztosítja.


4.4. datetime – dátumkezelési modul

A dátumok kezelésére és ellenőrzésére szolgál.


4.5. pathlib – elérési utak kezelése

Az edzésadatokat tartalmazó fájl elérési
útvonalának meghatározását biztosítja.


5. Saját függvények

ND_edzes_rogzitese()

Új edzés adatainak mentése a CSV-fájlba.

ND_edzes_frissitese()

Egy korábban rögzített edzés adatainak
módosítása és mentése.

edzesek_betoltese()

A CSV-fájlban tárolt edzésadatok beolvasása.

edzes_torlese()

A kiválasztott edzés eltávolítása az
adatállományból.

mai_datum()

Az aktuális dátum visszaadása ISO-formátumban.

6. Saját osztályok

6.1. ND_Edzes

Az osztály egy edzésrekord adatainak
tárolására szolgál.

Attribútumai:

- datum
- gyakorlat
- sorozat
- ismetles
- suly
- ido

Metódusai:

- __init__() – az objektum inicializálása.
- sor() – az edzésadatok listába rendezése.

6.2. ND_EdzesnaploApp

A grafikus alkalmazás működését és a
felhasználói események kezelését biztosító
saját osztály.

Metódusai:

- __init__() – az alkalmazás inicializálása.
- ND_stilus_beallitasa() – vizuális stílus.
- felulet() – grafikus felület kialakítása.
- ND_mentes() – edzésadatok mentése.
- ND_lista_frissitese() – edzéslista frissítése.
- ND_szerkesztes() – edzésadatok módosítása.
- ND_szerkesztes_megszakitasa() – szerkesztés
  megszakítása.
- ND_torles() – kiválasztott edzés törlése.
- ND_diagram() – fejlődési diagram létrehozása.

Mindkét saját osztály neve tartalmazza
a monogramot

7. Eseménykezelés

A program eseményvezérelt működésű.

A felhasználó különböző műveleteket indíthat
el a grafikus felületen keresztül.

Kezelt események:

- Mentés gombra kattintás.
- Szerkesztés gombra kattintás.
- Törlés gombra kattintás.
- Diagram gombra kattintás.
- Szerkesztés megszakítása.
- Dupla kattintás az edzéslistában.
- Gyakorlat kiválasztása a szűrőmezőben.

Az események kezelése a command paraméter
és a bind() metódus segítségével történik.

8. Fájlkezelés

Az alkalmazás az edzesek.csv fájlban
tárolja az edzésadatokat.

A fájl a következő mezőket tartalmazza:

- datum – az edzés dátuma.
- gyakorlat – a gyakorlat megnevezése.
- sorozat – sorozatok száma.
- ismetles – ismétlések száma sorozatonként.
- suly – alkalmazott súly kilogrammban.
- ido – edzés időtartama percben.

Amennyiben az adatfájl nem létezik, a
program az első mentéskor létrehozza.

9. A projekt felépítése

    IGBDNC_Projekt/
    ├── main.py
    ├── ND_edzesnaplo.py
    ├── edzesek.csv
    └── README.md

- main.py – a program indítófájlja.
- ND_edzesnaplo.py – saját modul.
- edzesek.csv – edzésadatok tárolása.
- README.md – projektdokumentáció.


10. Rendszerkövetelmények

- Python 
- Tkinter
- Matplotlib
- CSV modul
- Datetime modul
- Pathlib modul

A csv, datetime és pathlib a Python
standard könyvtárának részei.

A Tkinter a szokásos Windows Python-
telepítés részeként érhető el.

A Matplotlib külön telepítést igényel.

11. Telepítés és indítás

A projekt letöltése:

    git clone https://github.com/nemethd313-code/IGBDNC_Projekt.git

Belépés a projekt mappájába:

    cd IGBDNC_Projekt

A szükséges külső modul telepítése:

    python -m pip install matplotlib

A program indítása:

    python main.py

12. Összefoglalás

A projekt bemutatja a Python nyelv
grafikus felületkezelési, eseménykezelési,
objektumorientált programozási,
fájlkezelési és adatvizualizációs
lehetőségeit.

Az alkalmazás egy gyakorlati felhasználásra
alkalmas edzésnapló, amely lehetőséget
biztosít az edzésadatok rendszerezett
tárolására és a fejlődés nyomon követésére.

