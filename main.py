import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date

import matplotlib.pyplot as plt

from ND_edzesnaplo import (
    ND_Edzes,
    ND_edzes_rogzitese,
    ND_edzes_frissitese,
    edzesek_betoltese,
    edzes_torlese,
    mai_datum,
)


class ND_EdzesnaploApp:
    HATTER = "#F3F6FA"
    SOTET = "#172B4D"
    KIEMELT = "#2563EB"
    FEHER = "#FFFFFF"

    def __init__(self, root):
        self.root = root
        self.root.title("ND Edzésnapló")
        self.root.geometry("1050x720")
        self.root.minsize(850, 620)
        self.root.configure(bg=self.HATTER)

        self.valtozok = {}
        self.szerkesztett_index = None
        self.szuro = tk.StringVar(value="Mindegyik gyakorlat")
        self.ND_stilus_beallitasa()
        self.felulet()
        self.ND_lista_frissitese()

    def ND_stilus_beallitasa(self):
        stilus = ttk.Style()
        stilus.theme_use("clam")
        stilus.configure("TFrame", background=self.HATTER)
        stilus.configure("TLabel", background=self.HATTER, foreground=self.SOTET, font=("Arial", 10))
        stilus.configure("Cim.TLabel", background=self.SOTET, foreground=self.FEHER, font=("Arial", 20, "bold"))
        stilus.configure("Alcim.TLabel", background=self.SOTET, foreground="#DCE7F7", font=("Arial", 10))
        stilus.configure("Kartya.TLabelframe", background=self.FEHER, borderwidth=1, relief="solid")
        stilus.configure("Kartya.TLabelframe.Label", background=self.FEHER, foreground=self.SOTET, font=("Arial", 11, "bold"))
        stilus.configure("TEntry", padding=7, fieldbackground=self.FEHER)
        stilus.configure("TButton", padding=(12, 8), font=("Arial", 10, "bold"))
        stilus.configure("Accent.TButton", background=self.KIEMELT, foreground=self.FEHER)
        stilus.map("Accent.TButton", background=[("active", "#1D4ED8")])
        stilus.configure(
            "Treeview",
            background=self.FEHER,
            fieldbackground=self.FEHER,
            foreground=self.SOTET,
            rowheight=30,
            font=("Arial", 10),
        )
        stilus.configure(
            "Treeview.Heading",
            background="#E7EEF8",
            foreground=self.SOTET,
            font=("Arial", 10, "bold"),
            padding=8,
        )
        stilus.map("Treeview", background=[("selected", "#DBEAFE")], foreground=[("selected", self.SOTET)])

    def felulet(self):
        fo = ttk.Frame(self.root, padding=18)
        fo.pack(fill="both", expand=True)

        fejlec = tk.Frame(fo, bg=self.SOTET, padx=22, pady=18)
        fejlec.pack(fill="x", pady=(0, 16))
        ttk.Label(fejlec, text="ND EDZÉSNAPLÓ", style="Cim.TLabel").pack(anchor="w")
        ttk.Label(
            fejlec,
            text="Edzések rögzítése és a fejlődés nyomon követése",
            style="Alcim.TLabel",
        ).pack(anchor="w", pady=(4, 0))

        adatkeret = ttk.LabelFrame(fo, text="  Új edzés rögzítése  ", style="Kartya.TLabelframe", padding=14)
        adatkeret.pack(fill="x", pady=(0, 14))

        mezok = [
            ("Dátum (ÉÉÉÉ-HH-NN)", "datum", mai_datum()),
            ("Gyakorlat", "gyakorlat", ""),
            ("Sorozat", "sorozat", "3"),
            ("Ismétlés / sorozat", "ismetles", "10"),
            ("Súly (kg)", "suly", "0"),
            ("Időtartam (perc)", "ido", "30"),
        ]

        for oszlop, (felirat, kulcs, alap) in enumerate(mezok):
            cella = ttk.Frame(adatkeret)
            cella.grid(row=0, column=oszlop, padx=5, pady=4, sticky="ew")
            ttk.Label(cella, text=felirat).pack(anchor="w", pady=(0, 5))
            valtozo = tk.StringVar(value=alap)
            self.valtozok[kulcs] = valtozo
            ttk.Entry(cella, textvariable=valtozo, width=16).pack(fill="x")
            adatkeret.columnconfigure(oszlop, weight=1)

        gombok = ttk.Frame(adatkeret)
        gombok.grid(row=1, column=0, columnspan=6, sticky="w", pady=(12, 0))
        ttk.Button(gombok, text="＋  Edzés mentése", style="Accent.TButton", command=self.ND_mentes).pack(side="left", padx=(0, 8))
        ttk.Button(gombok, text="Kijelölt szerkesztése", command=self.ND_szerkesztes).pack(side="left", padx=4)
        ttk.Button(gombok, text="Szerkesztés megszakítása", command=self.ND_szerkesztes_megszakitasa).pack(side="left", padx=4)
        ttk.Button(gombok, text="Kijelölt törlése", command=self.ND_torles).pack(side="left", padx=4)
        ttk.Button(gombok, text="Fejlődési diagram", command=self.ND_diagram).pack(side="left", padx=4)

        lista_keret = ttk.LabelFrame(fo, text="  Edzéselőzmények  ", style="Kartya.TLabelframe", padding=12)
        lista_keret.pack(fill="both", expand=True)

        szurokeret = ttk.Frame(lista_keret)
        szurokeret.pack(fill="x", pady=(0, 10))
        ttk.Label(szurokeret, text="Gyakorlat szűrése:").pack(side="left", padx=(0, 8))
        self.szuro_valaszto = ttk.Combobox(szurokeret, textvariable=self.szuro, state="readonly", width=28)
        self.szuro_valaszto.pack(side="left")
        self.szuro_valaszto.bind("<<ComboboxSelected>>", lambda esemeny: self.ND_lista_frissitese())

        oszlopok = ("datum", "gyakorlat", "sorozat", "ismetles", "suly", "ido")
        self.lista = ttk.Treeview(lista_keret, columns=oszlopok, show="headings", height=12)
        fejlecek = {
            "datum": "Dátum",
            "gyakorlat": "Gyakorlat",
            "sorozat": "Sorozat",
            "ismetles": "Ismétlés / sorozat",
            "suly": "Súly (kg)",
            "ido": "Időtartam (perc)",
        }
        szelessegek = {"datum": 125, "gyakorlat": 260, "sorozat": 100, "ismetles": 150, "suly": 120, "ido": 160}
        for oszlop in oszlopok:
            self.lista.heading(oszlop, text=fejlecek[oszlop])
            self.lista.column(oszlop, width=szelessegek[oszlop], anchor="center")
        gorgeto = ttk.Scrollbar(lista_keret, orient="vertical", command=self.lista.yview)
        self.lista.configure(yscrollcommand=gorgeto.set)
        self.lista.pack(side="left", fill="both", expand=True)
        gorgeto.pack(side="right", fill="y")
        self.lista.bind("<Double-1>", lambda esemeny: self.ND_szerkesztes())

        also = tk.Frame(fo, bg=self.HATTER)
        also.pack(fill="x", pady=(14, 0))
        self.edzes_db = tk.StringVar(value="Edzések: 0")
        self.ossz_ido = tk.StringVar(value="Összes edzésidő: 0 perc")
        self.allapot = tk.StringVar(value="Készen áll az edzések rögzítésére.")
        ttk.Label(also, textvariable=self.edzes_db, font=("Arial", 11, "bold")).pack(side="left", padx=(2, 20))
        ttk.Label(also, textvariable=self.ossz_ido, font=("Arial", 11, "bold")).pack(side="left")
        ttk.Label(also, textvariable=self.allapot, foreground="#39704A").pack(side="right")

    def ND_mentes(self):
        try:
            datum = self.valtozok["datum"].get().strip()
            date.fromisoformat(datum)
            gyakorlat = self.valtozok["gyakorlat"].get().strip()
            sorozat = int(self.valtozok["sorozat"].get())
            ismetles = int(self.valtozok["ismetles"].get())
            suly = float(self.valtozok["suly"].get().replace(",", "."))
            ido = int(self.valtozok["ido"].get())

            if not gyakorlat:
                raise ValueError("Add meg a gyakorlat nevét.")
            if sorozat < 1 or ismetles < 1 or suly < 0 or ido < 0:
                raise ValueError("A sorozat és ismétlés legalább 1, a súly és idő legalább 0 legyen.")

            edzes = ND_Edzes(datum, gyakorlat, sorozat, ismetles, suly, ido)
            if self.szerkesztett_index is None:
                ND_edzes_rogzitese(edzes)
                self.allapot.set("Az edzés mentése sikerült.")
            else:
                ND_edzes_frissitese(self.szerkesztett_index, edzes)
                self.szerkesztett_index = None
                self.allapot.set("A módosítások mentése sikerült.")
            self.ND_lista_frissitese()
            self.valtozok["gyakorlat"].set("")
        except ValueError as hiba:
            messagebox.showerror("Hibás adat", str(hiba))
        except OSError as hiba:
            messagebox.showerror("Fájlhiba", f"Az edzés mentése nem sikerült: {hiba}")

    def ND_lista_frissitese(self):
        for elem in self.lista.get_children():
            self.lista.delete(elem)
        edzesek = edzesek_betoltese()
        gyakorlatok = sorted({edzes["gyakorlat"] for edzes in edzesek}, key=str.casefold)
        szuroertekek = ["Mindegyik gyakorlat"] + gyakorlatok
        self.szuro_valaszto["values"] = szuroertekek
        if self.szuro.get() not in szuroertekek:
            self.szuro.set("Mindegyik gyakorlat")
        for index, edzes in enumerate(edzesek):
            if self.szuro.get() != "Mindegyik gyakorlat" and edzes["gyakorlat"] != self.szuro.get():
                continue
            self.lista.insert(
                "",
                "end",
                iid=str(index),
                values=(
                    edzes["datum"],
                    edzes["gyakorlat"],
                    edzes["sorozat"],
                    edzes["ismetles"],
                    edzes["suly"],
                    edzes["ido"],
                ),
            )
        ossz_ido = sum(int(edzes["ido"]) for edzes in edzesek)
        self.edzes_db.set(f"Edzések: {len(edzesek)}")
        self.ossz_ido.set(f"Összes edzésidő: {ossz_ido} perc")

    def ND_szerkesztes(self):
        kijeloltek = self.lista.selection()
        if not kijeloltek:
            messagebox.showinfo("Szerkesztés", "Először jelölj ki egy edzést.")
            return
        index = int(kijeloltek[0])
        edzesek = edzesek_betoltese()
        if not 0 <= index < len(edzesek):
            return
        edzes = edzesek[index]
        for kulcs in self.valtozok:
            self.valtozok[kulcs].set(str(edzes[kulcs]))
        self.szerkesztett_index = index
        self.allapot.set("Szerkesztési mód: módosítsd az adatokat, majd mentsd el.")

    def ND_szerkesztes_megszakitasa(self):
        self.szerkesztett_index = None
        self.allapot.set("A szerkesztés megszakítva.")

    def ND_torles(self):
        kijeloltek = self.lista.selection()
        if not kijeloltek:
            messagebox.showinfo("Törlés", "Először jelölj ki egy edzést.")
            return
        index = int(kijeloltek[0])
        if messagebox.askyesno("Megerősítés", "Biztosan törlöd a kijelölt edzést?"):
            edzes_torlese(index)
            self.ND_lista_frissitese()
            self.allapot.set("A kijelölt edzés törölve.")

    def ND_diagram(self):
        edzesek = edzesek_betoltese()
        if self.szuro.get() != "Mindegyik gyakorlat":
            edzesek = [edzes for edzes in edzesek if edzes["gyakorlat"] == self.szuro.get()]
        if not edzesek:
            messagebox.showinfo("Diagram", "A diagramhoz először rögzíts legalább egy edzést a kiválasztott gyakorlatból.")
            return

        edzesek.sort(key=lambda edzes: edzes["datum"])
        cimkek = [f"{edzes['datum']}\n{edzes['gyakorlat']}" for edzes in edzesek]
        sulyok = [float(edzes["suly"]) for edzes in edzesek]
        ismetlesek = [int(edzes["ismetles"]) for edzes in edzesek]
        poziciok = list(range(len(edzesek)))

        abra, tengely_suly = plt.subplots(figsize=(10, 5))
        tengely_ismetles = tengely_suly.twinx()
        suly_vonal, = tengely_suly.plot(poziciok, sulyok, marker="o", label="Súly (kg)")
        ismetles_vonal, = tengely_ismetles.plot(poziciok, ismetlesek, marker="s", label="Ismétlés / sorozat")
        tengely_suly.set_title("Súly és ismétlésszám alakulása")
        tengely_suly.set_xlabel("Edzés dátuma és gyakorlata")
        tengely_suly.set_ylabel("Súly (kg)")
        tengely_ismetles.set_ylabel("Ismétlés / sorozat")
        tengely_suly.set_xticks(poziciok)
        tengely_suly.set_xticklabels(cimkek, rotation=35, ha="right")
        tengely_suly.grid(True, alpha=0.3)
        tengely_suly.legend([suly_vonal, ismetles_vonal], ["Súly (kg)", "Ismétlés / sorozat"], loc="upper left")
        abra.tight_layout()
        plt.show()


if __name__ == "__main__":
    root = tk.Tk()
    app = ND_EdzesnaploApp(root)
    root.mainloop()
