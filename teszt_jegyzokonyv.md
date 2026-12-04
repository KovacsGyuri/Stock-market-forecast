# Stock Market Forecast – Tesztjegyzőkönyv

## AT-19 – Egykattintásos helyi indítás (TR_09)

**Dátum:** 2026. december 4.

**Kapcsolódás:** [FR-13](kovetelmeny_specifikacio.md), [FS-33 és UC-06](funkcionalis_specifikacio.md).

**Környezet:** Windows, Python 3.12.10, Uvicorn 0.28.0, alapértelmezett Microsoft Edge.

A Windows-próbák a `START.bat` fájlt `cmd.exe`-vel futtatták. A hibás telepítési állapotokat és a szóközös útvonalat elkülönített, ideiglenes másolatban vizsgáltuk. A grafikon tartalma nem része ennek az elfogadási tesztnek.

| Azonosító | Lépés | Elvárt eredmény | Tényleges eredmény |
| --- | --- | --- | --- |
| AT-19.01 | Futtasd a `START.bat` fájlt előkészített `.venv` környezettel, szabad 8000-es portnál. | Az Uvicorn elindul a `127.0.0.1:8000` címen, és a főoldal `200` választ ad. | Megfelelt. A saját főoldal `200` választ adott, az indító jelezte az elérhetőséget. |
| AT-19.02 | Normál indításkor figyeld az alapértelmezett böngészőt és a szerver konzolját. | A főoldal a sikeres HTTP-ellenőrzés után automatikusan megnyílik. | Megfelelt. A Windows elfogadta a megnyitást, és az Edge-ben megjelent a Tőzsdei Előrejelző lap. |
| AT-19.03 | Futtasd az indítót `.venv` nélküli másolatból. | Magyar útmutatás jelenik meg, és a konzol billentyűnyomást kér. | Megfelelt. A virtuális környezet hiányát jelző üzenet megjelent, a futás billentyűbemenet után `1` kóddal zárult. |
| AT-19.04 | Használj üres virtuális környezetet, amelybe a futtatási csomagokat még nem telepítetted. | Magyar hiba és telepítési útmutató jelenik meg. | Megfelelt. A konzol kiírta a `requirements.txt` szerinti telepítési parancsot, az indító `1` kóddal tért vissza. |
| AT-19.05 | Futtass eltérő HTTP-szolgáltatást a 8000-es porton, majd futtasd az indítót. | A portfoglalásról magyar hiba jelenik meg, a másik szolgáltatás fut tovább. | Megfelelt. A `200` választ adó idegen HTTP-szolgáltatás futva maradt, az indító foglalt portot jelzett és `1` kóddal tért vissza. |
| AT-19.06 | A Stock Market Forecast futása közben futtasd ismét az indítót. | A meglévő példány főoldala nyílik meg, új Uvicorn-példány indítása nélkül. | Megfelelt. Megjelent a „már fut” üzenet, az ismételt hívás sikerrel zárult, és az eredeti szerver továbbra is kiszolgálta a főoldalt. |
| AT-19.07 | Az ideiglenes másolat `main.py` fájlja dobjon kivételt betöltéskor. Futtasd az indítót. | Az indító magyar szerverhibát jelez, a diagnosztika olvasható marad. | Megfelelt. A szimulált kivétel és a magyar szerverhiba megjelent, a program `1` kóddal tért vissza. |
| AT-19.08 | Helyezd a tesztpéldányt szóközös útvonalra, és egy másik munkakönyvtárból futtasd az indítót. | Az indító megtalálja a saját `.venv` környezetét és a főoldal sablonját. | Megfelelt. Az eltérő munkakönyvtárból indított másolatban az alkalmazás elindult, a főoldal `200` választ adott. |
| AT-19.09 | Küldj `Ctrl+C`-t a szerverkonzolnak, szükség esetén erősítsd meg a megszakítást, majd futtasd újra az indítót. | Az Uvicorn szabályosan leáll, a port felszabadul, az alkalmazás újraindítható. | Megfelelt. A leállási üzenet megjelent, a helyi cím elérhetetlenné vált, majd ugyanabból a szóközös könyvtárból újra sikeres indítás történt. |
| AT-19.10 | Szimulálj olyan szervert, amelynél a főoldal a várakozási idő végéig elérhetetlen. | Magyar időtúllépési üzenet jelenik meg, az indító leállítást kér és nem nyit böngészőt. | Megfelelt szimulációban, rövidített időkorláttal. A teljes, 30 másodperces Windows-próbát nem végeztük el. |
| AT-19.11 | Kattints duplán a `START.bat` fájlra közvetlenül a Fájlkezelőben. | Ugyanaz a szerver- és böngészőindítás történik, mint a `cmd.exe`-s próbában. | Nem végrehajtott. A Windows-kötegelt fájl futását és a böngésző megnyitását az AT-19.01 és az AT-19.02 igazolta. |

## Automatizált regressziós tesztek

A meglévő modell- és API-tesztek futtatási parancsa a projekt gyökeréből az alábbi.

```powershell
.\.venv\Scripts\python.exe -B -m pytest -p no:cacheprovider
```

**Eredmény:** 17 sikeres teszt, 0 sikertelen, 9 elavulási figyelmeztetés a tesztfüggőségekből.
