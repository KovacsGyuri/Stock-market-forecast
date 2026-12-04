Stock Market Forecast – Funkcionális specifikáció

Dokumentumadat	Érték

Projekt	Stock Market Forecast (Tőzsdei előrejelző)

Tantárgy	Alkalmazásfejlesztési projektlabor (AFP); Rendszerfejlesztés technológiája (RFT)

Intézmény	Eszterházy Károly Katolikus Egyetem

Verzió	1.1 – egyeztetési tervezet

Dátum	2026. december 4.

Projektgazda	Stock Market Forecast projektcsapat

Kapcsolódó dokumentum	[Követelményspecifikáció](kovetelmeny_specifikacio.md), \[Rendszerterv](SYSTEM\_DESIGN.md)





1\. A dokumentum célja

A funkcionális specifikáció meghatározza, hogy a Stock Market Forecast alkalmazás hogyan viselkedjen a felhasználó műveleteire, milyen bemeneteket fogadjon, milyen eredményeket állítson elő, és miként kezelje a hibákat. A dokumentum a követelményspecifikáció FR-01–FR-13 és NFR-01–NFR-06 azonosítóival összhangban készült.



A specifikáció az elvárt működést rögzíti, nem a teljesítés igazolását. A program belső felépítését, a programozási technológiákat, az algoritmus implementációját és az API technikai szerződését a rendszerterv részletezi. A végrehajtott tesztek eredményei külön tesztjegyzőkönyvbe kerülnek.

2\. Szereplők, előfeltételek és hatókör

Szereplő	Feladat és jogosultság

Végfelhasználó	Instrumentum keresése, időszak és előrejelzési időtáv kiválasztása, eredmények értelmezése, új keresés indítása.

Külső árfolyam-adatforrás	A kiválasztott instrumentum elérhető historikus napi árfolyamadatait szolgáltatja.

Alkalmazás	A választások ellenőrzése, adatok lekérése, elemzés és megjelenítés, hibák kezelése.





A felhasználó számára nincs szükség regisztrációra, bejelentkezésre vagy külön jogosultságra az alapfunkciók használatához. Előfeltétel a futó alkalmazás, egy megfelelő böngésző és élő adatlekéréshez az adatforrás elérhetősége. A projekt nem foglal magában kereskedést, portfóliókezelést, személyes fiókokat vagy befektetési ajánlások előállítását.

3\. Funkcionális specifikáció – törzs

A következő 33 tétel alkotja a funkcionális specifikáció tömör törzsét. Az FS-azonosítók a funkciókra, az FR/NFR-azonosítók a követelményspecifikációban rögzített igényekre hivatkoznak.

Azonosító	Elvárt működés	Kapcsolódó követelmény

FS-01	A főoldal böngészőben megnyitható, és megjeleníti a keresőt, gyorsválasztókat, időszakválasztókat és az eredményterületet.	FR-01, NFR-01

FS-02	Első betöltéskor az AAPL instrumentum, a 6 hónapos múltbeli időszak és a jóváhagyott alapértelmezett előrejelzési időtáv kerül kiválasztásra.	FR-01, FR-05, FR-08

FS-03	A felhasználó ticker beírásával és a keresés indításával kérhet elemzést.	FR-02

FS-04	A rendszer a ticker elején és végén lévő felesleges szóközöket eltávolítja, a kis- és nagybetűs megadást azonos instrumentumként kezeli.	FR-02, NFR-01

FS-05	Üres vagy érvénytelen keresőkifejezésnél a program nem indít szükségtelen adatlekérést, hanem javításra kér.	FR-02, FR-12, NFR-04

FS-06	Gyorsválasztó aktiválásakor a hozzá tartozó ticker kerül kiválasztásra, és elindul annak elemzése az aktuális időszakokkal.	FR-03, FR-11

FS-07	A historikus időszak választható értékei: 3 hónap, 6 hónap, 1 év és 2 év.	FR-05

FS-08	Az előrejelzési időtáv választható értékei: 7 vagy 30 lépés.	FR-08

FS-09	Időszak vagy előrejelzési időtáv módosítása után az aktuális tickerhez tartozó elemzés frissül.	FR-05, FR-08, FR-11

FS-10	Feldolgozás alatt a felület jelzi, hogy adatlekérés vagy elemzés van folyamatban.	NFR-01, NFR-03

FS-11	A rendszer a kiválasztott tickerhez és időszakhoz tartozó historikus napi záróárakat szerzi be a külső adatforrásból.	FR-04

FS-12	Az elemzésből kimaradnak a hiányzó, nem véges és nem pozitív záróárértékek; ezek nem jelennek meg valós árfolyamként.	FR-04, NFR-02

FS-13	Előrejelzés legalább 30 érvényes, pozitív modellbemeneti záróár esetén készülhet.	FR-07, FR-12

FS-14	A modell a kiválasztott múltbeli időszakhoz rendelt adathalmaz időbeli trendjéből készít becslést.	FR-05, FR-07

FS-15	Az előrejelzés alapja az utolsó érvényes megfigyelt záróár; a rendszer a választott időtávnak megfelelő számú jövőbeli becslést készít.	FR-07, FR-08

FS-16	Minden előrejelzési ponthoz tartozik egy becsült árfolyam, egy alsó és egy felső predikciós határ.	FR-10

FS-17	Az előrejelzési és historikus pontok dátumai a tényleges megfigyelési időpontokat, illetve a modell időlépéseit tükrözik.	FR-06, FR-08, NFR-02

FS-18	Sikeres feldolgozáskor a felület az aktuális instrumentumhoz és választásokhoz tartozó eredményt jeleníti meg.	FR-06, FR-11

FS-19	A grafikon vízszintes tengelye az időt, függőleges tengelye az árfolyamot ábrázolja, értelmezhető skálával.	FR-06, NFR-01

FS-20	A megfigyelt záróárak és a becsült értékek közös grafikonon, eltérő vonalstílussal jelennek meg.	FR-09

FS-21	Az alsó és felső predikciós határ külön vonalként, a közöttük lévő tartomány áttetsző sávként látható.	FR-10

FS-22	A bizonytalansági sáv csak a jövőbeli becslés tartományában jelenik meg, és nem takarja el a becsült árfolyam vonalát.	FR-10, NFR-01

FS-23	A grafikon jelmagyarázata magyarul azonosítja a megfigyelt árfolyamot, az előrejelzést és a bizonytalansági tartományt.	FR-09, FR-10, NFR-01

FS-24	A felület egyértelműen megkülönbözteti a választott historikus elemzési időszakot és az esetleg ennél rövidebb megjelenített részhalmazt.	FR-05, FR-06, NFR-02

FS-25	A felület közli, hogy a 95%-osnak nevezett predikciós sáv közelítő, modellfüggő tartomány, és az eredmény nem garantált előrejelzés.	NFR-05

FS-26	Azonos feltételekkel ismételt kérésnél a rendszer az érvényes korábbi eredményt újra felhasználhatja, amennyiben az nem elavult.	NFR-03

FS-27	Párhuzamos vagy gyors egymást követő választásoknál csak a legutolsó kéréshez tartozó eredmény válhat aktuálissá.	FR-11, NFR-02

FS-28	Nem létező vagy adatokkal nem rendelkező instrumentumnál érthető hibaüzenet jelenik meg, és nem készül kitalált árfolyam.	FR-12, NFR-02

FS-29	Elégtelen érvényes adat esetén a rendszer jelzi, hogy az előrejelzés nem számítható ki.	FR-12

FS-30	Érvénytelen időszak, külső szolgáltatási hiba vagy feldolgozási hiba esetén a rendszer kezelhető hibaállapotba kerül, technikai részletek kiszivárgása nélkül.	FR-12, NFR-04

FS-31	Hiba után a felhasználó új keresést indíthat vagy ismét megpróbálhatja az adatlekérést az alkalmazás újraindítása nélkül.	FR-12, NFR-04

FS-32	A rendszer fő funkciói és hibakezelési ágai kontrollált mintaadatokkal, ismételhető tesztekkel ellenőrizhetők.	NFR-06

FS-33	A Windows-indító a projekt gyökeréből, a helyi virtuális környezet Pythonjával indítja a szervert, majd az elérhető főoldalt az alapértelmezett böngészőben nyitja meg. Ismételt indításnál a futó alkalmazást használja. Az indítási hibákat magyarul jelzi, a szerver pedig a konzolból leállítható.	FR-13





4\. A felhasználói felület működése

Felületi elem	Bemenet vagy megjelenített információ	Művelet / eredmény

Ticker keresőmező	Szabad szöveg (pl. AAPL, OTP.BD, BTC-USD, ha elérhetők)	A megadott instrumentum kiválasztása.

Keresés gomb	A keresőmező aktuális értéke	Ellenőrzés és elemzés indítása.

Gyorsválasztók	Előre beállított instrumentumok	A ticker beállítása és elemzés indítása.

Historikus időszakválasztó	3 hónap / 6 hónap / 1 év / 2 év	A becslés alapjául szolgáló időszak módosítása.

Előrejelzési időtávválasztó	7 / 30 lépés	A jövőbeli becslés hosszának módosítása.

Státusz- és hibaüzenet	Betöltés, sikeres eredmény vagy hiba	Visszajelzés az aktuális feldolgozásról.

Árfolyamgrafikon	Dátumok, záróárak, becsült árfolyamok, predikciós határok	A tényadatok és becslések összehasonlítása.

Jelmagyarázat és tájékoztatás	Adatsorok neve, sáv értelmezése, becslés korlátai	A megjelenített eredmény értelmezésének segítése.





A felületi elemek pontos elrendezése, színezése és technikai megvalósítása a rendszertervhez tartozik. A jelenlegi grafikonfejlesztés lila, áttetsző sávot használ; funkcionális szempontból az elkülöníthetőség és olvashatóság a követelmény, nem egy konkrét szín.

5\. Használati esetek

UC-01 – Instrumentum keresése és elemzése

Szereplő: végfelhasználó. Előfeltétel: elérhető főoldal. Kapcsolódás: FS-01–FS-05, FS-10–FS-20.

1\. A felhasználó megadja a ticker azonosítót, és elindítja a keresést.

2\. A rendszer ellenőrzi a bemenetet, és rögzíti az aktuális historikus időszakot és előrejelzési időtávot.

3\. Az alkalmazás jelzi a feldolgozás állapotát, és beszerzi a szükséges árfolyamadatokat.

4\. Megfelelő adatmennyiség esetén kiszámítja az előrejelzést és annak predikciós határait.

5\. A felület megjeleníti az instrumentumhoz tartozó grafikus eredményt.

Alternatív folyamat: üres vagy hibás ticker, elégtelen adat vagy adatforráshiba esetén a 8. fejezet szerinti hibaállapot jön létre. Utófeltétel: sikeres eredmény vagy világos hibajelzés; a felhasználó új keresést indíthat.

UC-02 – Instrumentum gyorsválasztása

Szereplő: végfelhasználó. Előfeltétel: elérhető gyorsválasztók. Kapcsolódás: FS-06, FS-11, FS-18.

1\. A felhasználó kiválaszt egy előre beállított instrumentumot.

2\. A keresés az adott tickerre vált, a korábban kiválasztott időszakok megmaradnak.

3\. A rendszer az UC-01 feldolgozási folyamatát hajtja végre.

Utófeltétel: az új instrumentum eredménye vagy az arra vonatkozó hiba jelenik meg.

UC-03 – Historikus időszak vagy előrejelzési időtáv módosítása

Szereplő: végfelhasználó. Előfeltétel: kiválasztott ticker. Kapcsolódás: FS-07–FS-09, FS-14–FS-18, FS-27.

1\. A felhasználó módosítja az egyik időszakválasztót.

2\. A program az új értéket a változatlan tickerrel és másik időszakkal együtt kezeli.

3\. A rendszer frissíti az elemzést és a grafikont; korábbi, később beérkező kérés nem írhatja felül az aktuális eredményt.

Utófeltétel: a kiválasztott időszakhoz és időtávhoz tartozó eredmény jelenik meg, illetve hiba esetén egyértelmű visszajelzés.

UC-04 – Előrejelzés és bizonytalansági tartomány értelmezése

Szereplő: végfelhasználó. Előfeltétel: sikeres elemzés. Kapcsolódás: FS-19–FS-25.

1\. A felhasználó megtekinti a múltbeli árfolyamvonalat és a jövőbeli becslést.

2\. Az alsó és felső határvonal, valamint a közöttük lévő sáv szemlélteti a becslés bizonytalanságát.

3\. A jelmagyarázat és a tájékoztató szöveg alapján a felhasználó megkülönböztetheti a megfigyelést, a becslést és annak tartományát.

Utófeltétel: a megjelenítés nem kelti garantált jövőbeli árfolyam vagy befektetési ajánlás benyomását.

UC-05 – Hibás vagy sikertelen keresés javítása

Szereplő: végfelhasználó. Előfeltétel: a rendszer hibát jelez. Kapcsolódás: FS-28–FS-31.

1\. A felhasználó elolvassa a hibaüzenetet.

2\. A hiba jellegétől függően módosítja a tickert vagy az időszakot, illetve újra megkísérli a keresést.

3\. A rendszer újraellenőrzi a bemenetet és új feldolgozást indít.

Utófeltétel: sikeres elemzés vagy az új kérésnek megfelelő hibaüzenet; az alkalmazás használható marad.

UC-06 – Helyi alkalmazás indítása Windows alatt (TR_09)

A végfelhasználó előkészített `.venv` környezettel, telepített futtatási függőségekkel és alapértelmezett böngészővel indít. Kapcsolódó követelmény és funkció FR-13, FS-33.

1\. A felhasználó duplán kattint a `START.bat` fájlra. Ez az indítás egyetlen bemenete, külön paraméter vagy rendszergazdai jogosultság nem szükséges.

2\. Az indító a projekt gyökerébe vált és ellenőrzi a `.venv` interpreterét. Ha a 8000-es porton a projekt főoldala már elérhető, a meglévő példányt nyitja meg. Foglalt porton más szolgáltatás esetén hibát jelez.

3\. Szabad portnál az indító betölti a futtatási függőségeket, majd elindítja az alkalmazást. Megvárja a főoldal sikeres válaszát és átadja a `http://127.0.0.1:8000/` címet az alapértelmezett böngészőnek.

4\. A sikeres indítás kimenete a főoldal és a nyitva maradó szerverkonzol. A felhasználó az eredeti indítóablakban `Ctrl+C`-vel állíthatja le a szervert, majd a fájlra ismét duplán kattintva újraindíthatja.

Sikertelen indításkor az indító magyar üzenetet ad, az ablak billentyűnyomásig nyitva marad. A főoldal elérhetőségére legfeljebb 30 másodpercet vár a függőség-ellenőrzés után. Ha csak a böngésző megnyitása sikertelen, az indító kiírja a kézzel megnyitható címet (ERR-08–ERR-12).

6\. Bemenetek, kimenetek és üzleti szabályok

6.1. Bemeneti adatok

Adat	Típus / értékkészlet	Ellenőrzés

Instrumentumazonosító	Nem üres szöveg	Szóközök kezelése, betűméret normalizálása; a szabály engedje a szolgáltató érvényes ponttal, kötőjellel vagy más támogatott jellel rendelkező tickerjeit.

Historikus időszak	3mo, 6mo, 1y, 2y	Csak támogatott érték fogadható el.

Előrejelzési időtáv	7 vagy 30	Csak támogatott egész érték fogadható el.

Historikus adatok	Dátum és napi záróár	Érvényes dátum, véges pozitív szám, időrendi sorrend; legalább 30 érvényes modellbemeneti pont.





6.2. Kimeneti adatok

Adat	Tartalom

Kiválasztott instrumentum	Az elemzés tárgyát képező ticker.

Historikus értékek	A megjelenített napi záróárak és a hozzájuk tartozó tényleges dátumok.

Előrejelzett értékek	Pontosan 7 vagy 30 becsült árfolyam és a hozzájuk tartozó modelldátum.

Predikciós határok	A becsült árfolyamokhoz időpont szerint rendelt alsó és felső értékek.

Grafikus megjelenítés	A múltbeli és becsült értékek közös grafikona, a predikciós sávval és a jelmagyarázattal.

Hiba esetén	Felhasználó számára értelmezhető hibaüzenet; érvénytelen új eredmény nem jelenhet meg.





A modell által esetleg előállított további statisztikai mutatók technikai átadása nem jelent automatikusan külön felületi követelményt. Ezek részletes definícióját a rendszerterv, esetleges megjelenítésüket külön jóváhagyott követelmény rögzíti.

6.3. Historikus időszak és a modell kapcsolata

A december 1-jei projektanalízis szerint a modell a következő legnagyobb adatszámokkal dolgozott. Ezek ismert működési paraméterek, nem külön megrendelői előírások; változásuk esetén a rendszertervet és a specifikációt össze kell hangolni.

Választott historikus időszak	Modellben használt záróárak felső korlátja

3 hónap	45

6 hónap	60

1 év	120

2 év	250





A ténylegesen felhasznált adatszám az elérhető és érvényes megfigyelések számától függ. A korábbi projektállapotban a grafikon tíz historikus értéket jelenített meg; amennyiben ez a korlát megmarad, a felületnek nem szabad azt sugallnia, hogy a teljes választott időszak látható.

6.4. Számítási és megjelenítési szabályok

\- BR-01: Az elemzés napi záróárakra és az azokból számolt trendre épül; a modell nem valós idejű kereskedési jeleket állít elő.

\- BR-02: A becslés alapértéke az utolsó érvényes záróár. A jövőbeli pontok száma az előrejelzési időtávval egyezik meg.

\- BR-03: Minden jövőbeli időpontra teljesül: alsó predikciós határ ≤ becsült árfolyam ≤ felső predikciós határ. A három adatsor dátumai és elemszámai egyeznek.

\- BR-04: Múltbeli és jövőbeli adatok nem cserélhetők fel. A sáv nem nyúlhat vissza a historikus szakaszra.

\- BR-05: A napi időlépés kezelése nem azonos automatikusan a naptári napokkal. A korábban vizsgált modell hétköznapokra készített becsléseket; az ünnepnapok és a folyamatosan kereskedett instrumentumok naptára külön egyeztetendő. A felületen a ténylegesen alkalmazott időlépések jelenjenek meg, ne a böngésző által kitalált dátumok.

\- BR-06: A névlegesen 95%-os sáv közelítő, modellfüggő predikciós tartomány. Visszatesztelés nélkül nem igazolt a tényleges 95%-os lefedettség. A konkrét számítási módszert a rendszerterv rögzíti a megvalósítással összhangban.

\- BR-07: Az új kéréshez tartozó eredmény csak akkor jeleníthető meg aktuálisként, ha az az érvényes felhasználói választásokkal egyezik.

\- BR-08: Gyorsítótárazott adatok újrafelhasználása nem változtathatja meg az instrumentumot vagy az időszakokat. Az adatok elfogadható frissessége külön egyeztetendő.

7\. A felület állapotai és átmenetei

Állapot	Felhasználó által látható viselkedés	Következő állapot

Kezdőállapot	A kezelőelemek megjelennek az alapértelmezett értékekkel.	Feldolgozás vagy hiba

Feldolgozás	Az aktuális kérés feldolgozása folyamatban van; státuszjelzés látható.	Sikeres eredmény, hiba vagy újabb feldolgozás

Sikeres eredmény	Az aktuális ticker és időszakok grafikonja, valamint a becslés látható.	Újabb feldolgozás vagy bemeneti hiba

Hiba	Érthető hibaüzenet; a korábbi eredmény nem jelenhet meg az új kérés eredményeként.	Újabb feldolgozás vagy hiba





Ha korábbi sikeres grafikon marad a képernyőn betöltés vagy hiba során, egyértelműen jelölni kell, hogy az előző kéréshez tartozik. Az eltávolítás is elfogadható. A státuszjelzésnek a kérés befejezésekor meg kell szűnnie.

8\. Hibakezelési specifikáció

A megadott üzenetek javasolt magyar szövegek; a követelmény az egyértelmű jelentés, nem feltétlenül a szó szerinti megfogalmazás.

Hibaazonosító	Kiváltó ok	Elvárt viselkedés / üzenet

ERR-01	Üres ticker	Nincs lekérés. „Adja meg az instrumentum azonosítóját!”

ERR-02	Hibás formátum vagy nem támogatott időszak/időtáv	A kérés elutasítása. „Érvénytelen keresési paraméter. Ellenőrizze a megadott értékeket!”

ERR-03	Nem létező ticker vagy a szolgáltató nem ad adatot	„Nem található árfolyamadat a megadott instrumentumhoz.” Nem állítható bizonyosan, hogy a ticker nem létezik, ha csak az adat hiánya ismert.

ERR-04	30-nál kevesebb érvényes modellbemeneti adatpont	„Nincs elegendő historikus adat az előrejelzéshez. Próbáljon hosszabb időszakot választani!”

ERR-05	Adatforrás vagy hálózat hibája	„Az árfolyamadatok jelenleg nem érhetők el. Próbálja újra később!”

ERR-06	Számítási hiba vagy érvénytelen modellkimenet	„Az előrejelzés nem készíthető el.” Hibás vagy hiányos becslés nem jelenhet meg sikeres eredményként.

ERR-07	Grafikon megjelenítési hibája	„Az eredmény grafikus megjelenítése sikertelen.” A kezelőelemek maradjanak használhatók, amennyiben lehetséges.

ERR-08	Hiányzó vagy hiányos virtuális környezet	Az indító a README első indítási lépéseire irányít. A szerver nem indul el.

ERR-09	Hiányzó vagy nem betölthető függőség	Az indító megadja a függőségek telepítési parancsát. A szerver nem indul el.

ERR-10	A 8000-es portot más szolgáltatás foglalja	Az indító a port felszabadítását kéri. A másik szolgáltatás fut tovább.

ERR-11	Szerverindítási hiba vagy elérhetőségi időtúllépés	Az indító magyar üzenetet ad és megőrzi az Uvicorn konzolkimenetét. Időtúllépésnél leállítja a saját szerverét.

ERR-12	Sikertelen automatikus böngészőmegnyitás	A helyi cím megjelenik a konzolon. A már futó szerver a címen továbbra is elérhető.





A felület nem jeleníthet meg veremkiírást, belső elérési útvonalat, hitelesítési adatot vagy más érzékeny technikai részletet. A technikai hiba naplózása és a HTTP-válaszkódok meghatározása a rendszerterv feladata.

9\. Nem funkcionális követelmények működési leképezése

Követelmény	Megfigyelhető működés

NFR-01 – Használhatóság	Magyar feliratok, egyértelmű választások, olvasható grafikon és jelmagyarázat.

NFR-02 – Adatintegritás	Helyes ticker, időszak és dátumok; érvénytelen adatok kizárása; aktuális kérés eredményének megjelenítése.

NFR-03 – Teljesítmény	Betöltési visszajelzés, szükségtelen ismételt adatlekérés elkerülése; mérhető válaszidőcél még egyeztetendő.

NFR-04 – Megbízhatóság és biztonság	Kezelt hibák, újrapróbálkozás, belső technikai részletek elrejtése.

NFR-05 – Értelmezhetőség	A tényadatok, becslések és predikciós határok egyértelmű elkülönítése, a becslés korlátainak közlése.

NFR-06 – Tesztelhetőség és átadhatóság	Dokumentált futtatás és mintaadatokkal ismételhető ellenőrzés; az eredmények külön tesztjegyzőkönyvben rögzíthetők.





10\. Követelmények visszakövethetősége és elfogadási feltételek

Az AT-azonosítók megegyeznek a követelményspecifikációban javasolt tesztesetekkel. A mátrix ellenőrzési célokat rögzít; nem igazolja a tesztek végrehajtását vagy sikerességét.

Teszt	Követelmény	Funkciók	Elvárt ellenőrzési eredmény

AT-01	FR-01	FS-01–FS-02	A főoldal megnyitható és az alapértelmezett választások betöltődnek.

AT-02	FR-02	FS-03–FS-05	Érvényes ticker megfelelő eredményt ad; üres bemenet kezelve.

AT-03	FR-03	FS-06	A gyorsválasztó a hozzá tartozó instrumentumot aktiválja.

AT-04	FR-04	FS-11–FS-13	Kontrollált adatokból a megfelelő érvényes záróárak kerülnek feldolgozásra.

AT-05	FR-05	FS-07, FS-09, FS-14, FS-24	Mind a négy múltbeli időszak helyesen módosítja az elemzés alapját.

AT-06	FR-06	FS-17–FS-19, FS-24	A múltbeli grafikon értékei és dátumai megfelelnek a megjelenített mintaadatoknak.

AT-07	FR-07	FS-13–FS-15	Elegendő érvényes adat esetén véges, értelmezhető becslés készül.

AT-08	FR-08	FS-08–FS-09, FS-15, FS-17	A 7 és 30 lépéses becslés pontosan a kért számú jövőbeli pontot tartalmazza.

AT-09	FR-09	FS-20, FS-23	Tényadat és becslés közös grafikonon, jól megkülönböztetve jelenik meg.

AT-10	FR-10	FS-16, FS-21–FS-23	Minden jövőbeli ponthoz rendezett határok tartoznak; a sáv csak a becslési szakaszon látható.

AT-11	FR-11	FS-06, FS-09, FS-18, FS-27	Választásváltáskor a legutolsó kéréshez tartozó eredmény marad aktuális.

AT-12	FR-12	FS-05, FS-28–FS-31	Hibás vagy nem elérhető adatoknál megfelelő hibaüzenet jelenik meg.

AT-13	NFR-01	FS-01, FS-04, FS-10, FS-19, FS-22–FS-23	A vezérlők, visszajelzések és jelmagyarázat magyarul értelmezhetők.

AT-14	NFR-02	FS-12, FS-17, FS-24, FS-27–FS-28	Hibás adatok, hamis dátumok és korábbi kérések nem torzítják az eredményt.

AT-15	NFR-03	FS-10, FS-26	Feldolgozási állapot látható, az érvényes gyorsítótárazott eredmény újrahasznosítható.

AT-16	NFR-04	FS-05, FS-30–FS-31	A hibák kezeltek, a felület nem szivárogtat technikai részleteket, új keresés indítható.

AT-17	NFR-05	FS-25	A predikciós sáv közelítő jellege és a becslés korlátai egyértelműek.

AT-18	NFR-06	FS-32	A futtatási útmutató követhető, a tesztek kontrollált adatokkal megismételhetők.

AT-19	FR-13	FS-33	A START.bat a főoldal elérhetősége után megnyitja a böngészőt. A futó példány felismerése, a hibaüzenetek, a szóközös útvonal, a leállítás és az újraindítás a tesztjegyzőkönyv szerint ellenőrizhető.





Az elfogadás során a követelményspecifikáció Must prioritású tételeit ellenőrizni kell, vagy a csapatnak dokumentálnia kell az egyeztetett eltérést. A fenti 19 ellenőrzési cél nem helyettesíti a tanár által elvárt, személyenként jegyzőkönyvezett tesztlépéseket.

11\. Nyitott kérdések és ismert eltérések

Azonosító	Téma	Egyeztetendő vagy ellenőrizendő pont

OPEN-01	Alapértelmezett előrejelzési időtáv	A 7 vagy 30 lépés közül a tényleges alapérték ellenőrzése a legfrissebb felületen.

OPEN-02	Historikus grafikon	A tíz korábbi adatpont megjelenítési korlátjának megtartása vagy bővítése; megfelelő felületi jelölés.

OPEN-03	Dátumkezelés	Tényleges historikus dátumok használata, modell által számolt jövőbeli dátumok megjelenítése, tőzsdei és kriptovaluta-naptár egyeztetése.

OPEN-04	Predikciós sáv	A rendszerterv és a megvalósított statisztikai módszer összehangolása, a 95%-os megnevezés szakmai pontosítása.

OPEN-05	Gyorsítótár és teljesítmény	Adatfrissességi szabály, időkorlát és számszerű válaszidőcél meghatározása.

OPEN-06	Felületi robusztusság	Betöltési állapot, párhuzamos kérések és külső grafikonkönyvtár hibájának tényleges kezelése ellenőrizendő.

OPEN-07	Grafikonfejlesztés	Az alsó/felső határvonal és áttetsző sáv a későbbi fejlesztési beszámoló szerint elkészült; a közös ág állapotát és a végső integrációt ellenőrizni kell.

OPEN-08	Tickerellenőrzés és hibaüzenetek	A normalizálás, támogatott speciális karakterek és a magyar hibaüzenetek összevetése a legfrissebb kóddal.





A projektanalízis és a későbbi grafikonfejlesztési beszámoló alapján készült dokumentum nem állítja, hogy minden FS-tétel már implementált. A betöltési visszajelzés, az egymást felülíró kérések kezelése, a részletes hibaágak és a felületi tájékoztatás a jóváhagyandó működés konkretizálásai. Ha bármelyik módosítja a korábban egyeztetett hatókört, azt külön feladatjegyben és a követelményspecifikációban kell rögzíteni.

12\. Kapcsolódó dokumentumok és változáskezelés

\- [Követelményspecifikáció](kovetelmeny_specifikacio.md) – megrendelői igények, FR/NFR-azonosítók, prioritások, elfogadási feltételek.

\- \[SYSTEM\_DESIGN.md](SYSTEM\_DESIGN.md) – műszaki felépítés, adatfeldolgozás, algoritmusok, interfészek és tesztelési megoldások.

\- \[README.md](README.md) – a projekt bemutatása, telepítése és futtatása.

\- Tesztjegyzőkönyvek – végrehajtott tesztek, bemenetek, elvárt és tényleges eredmények, bizonyítékok.

\- Projekt repository – forráskód és verziókövetés.

\- AFP/RFT tantárgyi útmutató – a korábban összegzett oktatói elvárások alapján; a miniprojekt funkcionális specifikációjának irányadó terjedelme 20–40 sor/fő, a nagyprojektre külön ilyen terjedelmi minimum nem ismert.

A dokumentum módosításakor meg kell őrizni az FS-azonosítók visszakövethetőségét, és aktualizálni kell a kapcsolódó FR/NFR-követelményeket, teszteket és rendszertervet. A módosítás indoka, kapcsolódó feladatjegye és elfogadása a csapat verziókövetési és feladatkezelési folyamatában rögzítendő.

13\. Verziótörténet

Verzió	Dátum	Változás

1.0	2026-12-04	A funkcionális működés, felhasználói folyamatok, üzleti szabályok, hibakezelés és visszakövethetőség első egységes specifikációja.

1.1	2026-12-04	Az egykattintásos helyi indítás működése, hibakezelése és visszakövethetősége (TR_09, FR-13).

