Stock Market Forecast (Tőzsdei Előrejelző)

Egy 5 fős egyetemi projekt keretében készült webes alkalmazás, amely kiválasztott cégek tőzsdei részvényeit jeleníti meg és elemzi/jelezi előre.

## 🛠️ Tech Stack (Technológiák)
* **Backend:** Python, FastAPI, Uvicorn, Jinja2
* **Frontend:** HTML5, CSS3, JavaScript, Chart.js
* **Adatkezelés / API:** (Külső tőzsdei API-k integrációja folyamatban)

---

## 🚀 Telepítés és Helyi Futtatás

### Első indítás előtt

A helyi futtatáshoz Windows, Python (ajánlott a 3.12-es verzió) és egy alapértelmezett webböngésző szükséges. Klónozd a repositoryt, majd nyiss PowerShellt a projekt gyökérkönyvtárában. Az alábbi lépéseket az első indítás előtt kell elvégezni.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r .\requirements.txt
```

A telepítéshez hozzáférés kell a Python-csomagtárhoz. A grafikon és az élő árfolyamok betöltéséhez internetkapcsolat szükséges.

### Egykattintásos indítás Windows alatt

Kattints duplán a projekt gyökerében lévő `START.bat` fájlra. Az indító megvárja a helyi főoldal válaszát, majd megnyitja a webalkalmazást az alapértelmezett böngészőben. Ha az alkalmazás már fut, a meglévő példány főoldalát nyitja meg.

Leállításhoz nyomj `Ctrl+C`-t a szervert futtató konzolablakban. Ha a Windows a kötegelt fájl megszakításának megerősítését kéri, válaszolj igennel.

### Manuális indítás

A projekt gyökerében továbbra is közvetlenül indítható az Uvicorn.

```powershell
.\.venv\Scripts\python.exe -m uvicorn main:app --host 127.0.0.1 --port 8000
```

A webalkalmazás címe [http://127.0.0.1:8000/](http://127.0.0.1:8000/).

### Gyakori indítási hibák

| Hiba | Teendő |
| --- | --- |
| Hiányzó vagy hiányos `.venv` | Hozd létre a virtuális környezetet az első indítási lépések szerint. |
| Hiányzó vagy nem betölthető függőség | Futtasd újra a fenti telepítési parancsot a `.venv` Pythonjával. |
| Foglalt a 8000-es port | Állítsd le az azt használó másik szolgáltatást, majd próbáld újra. |
| Szerverindítási hiba vagy időtúllépés | Olvasd el a konzolon megjelenő Uvicorn-üzeneteket, majd a hiba javítása után indítsd újra az alkalmazást. |
| A böngésző nem nyílik meg | Állíts be alapértelmezett webböngészőt, vagy nyisd meg kézzel a fenti helyi címet, amíg a szerver fut. |
