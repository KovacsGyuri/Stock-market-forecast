Stock Market Forecast – Követelményspecifikáció

Dokumentumadat	Érték

Projekt	Stock Market Forecast (Tőzsdei előrejelző)

Tantárgy	Alkalmazásfejlesztési projektlabor (AFP); Rendszerfejlesztés technológiája (RFT)

Intézmény	Eszterházy Károly Katolikus Egyetem

Verzió	1.1 – egyeztetési tervezet

Dátum	2026. december 4.

Projektgazda	Stock Market Forecast projektcsapat

Dokumentum célja	A megrendelői igények, a projekt hatókörének és az elfogadási feltételeknek a rögzítése





1\. A projekt célja és üzleti háttere

A megrendelő olyan webes alkalmazást szeretne, amely egy kiválasztott tőzsdei instrumentum múltbeli árfolyamának megismerését és rövid távú alakulásának becslését egyetlen, könnyen használható felületen teszi lehetővé. A felhasználónak ne kelljen külön adatforrásokat keresnie, kézzel adatokat gyűjtenie vagy statisztikai számításokat végeznie az alapvető árfolyamtrend megismeréséhez.



A rendszer a múltbeli piaci adatokból becslést készít, és vizuálisan elkülöníti a ténylegesen megfigyelt árfolyamokat a jövőre vonatkozó becslésektől. A megrendelő számára lényeges, hogy a becslés bizonytalansága is látható legyen, és a program ne keltsen garantált előrejelzésre vonatkozó benyomást.



A projekt oktatási és szemléltetési célú. Nem célja kereskedési döntések automatizálása vagy befektetési tanácsadás.

2\. Érintettek és célcsoport

Érintett	Igény vagy szerep

Megrendelő	Meghatározza az elvárt felhasználói képességeket, és elfogadja a kész terméket.

Végfelhasználó	Egyszerűen keres, időszakot választ, megtekinti és értelmezi az árfolyamokat és a becslést.

Fejlesztőcsapat	Megvalósítja és dokumentálja az egyeztetett követelményeket.

Tesztelő	Ellenőrzi a követelmények teljesülését normál és hibás bemenetek esetén.

Oktató	Értékeli a projektet, a dokumentációt és az egyéni hozzájárulásokat.

Külső adatforrás	A historikus árfolyamadatok szolgáltatója; rendelkezésre állása külső függőség.





3\. Hatókör

A projekt része: instrumentumkeresés ticker alapján; támogatott instrumentumok gyors kiválasztása; múltbeli árfolyamadatok lekérése; időszakválasztás; rövid távú előrejelzés; a megfigyelt és becsült értékek közös grafikonja; bizonytalansági sáv; érthető hibajelzések; magyar nyelvű webes felület; egykattintásos helyi indítás Windows alatt.



A projekt jelenlegi hatókörén kívül esik: valós pénzes kereskedés, brókerintegráció, automatikus vételi vagy eladási ajánlások, felhasználói fiókok és portfóliókezelés, fizetős szolgáltatás, tick-szintű valós idejű adatszolgáltatás, garantált előrejelzési pontosság, mobilalkalmazás. Ezek külön megrendelői igény és új feladatjegy alapján kerülhetnek később napirendre.

4\. Megrendelői követelmények

Az alábbi 19 tétel alkotja a követelményspecifikáció tömör, megrendelői nézőpontú törzsét. A számozás állandó azonosítóként használható a funkcionális specifikációban, a feladatjegyekben és a tesztjegyzőkönyvekben.

4.1. Funkcionális követelmények

\- FR-01 – Webes hozzáférés: A felhasználó böngészőből, külön kliensprogram telepítése nélkül használhassa az alkalmazást.

\- FR-02 – Instrumentumkeresés: A felhasználó szabadon megadhassa a keresett instrumentum tőzsdei azonosítóját (tickerét), amennyiben az az adatforrásban elérhető.

\- FR-03 – Gyorsválasztás: A gyakran vizsgált instrumentumokat előre megadott választási lehetőségekkel, egyetlen művelettel is el lehessen érni.

\- FR-04 – Historikus adatok: A rendszer automatikusan szerezze be a kiválasztott instrumentum múltbeli napi záróárfolyamait a külső piaci adatforrásból.

\- FR-05 – Múltbeli időszak: A felhasználó 3 hónapos, 6 hónapos, 1 éves vagy 2 éves historikus időszakot választhasson, amely az elemzés alapját meghatározza.

\- FR-06 – Árfolyamgrafikon: A felhasználó grafikonon követhesse a kiválasztott instrumentum megjelenített múltbeli árfolyamértékeinek időbeli változását.

\- FR-07 – Előrejelzés: A rendszer a rendelkezésre álló múltbeli árfolyamadatok alapján automatikusan készítsen rövid távú statisztikai árfolyambecslést.

\- FR-08 – Előrejelzési időtáv: A felhasználó 7 vagy 30 előrejelzési lépésből álló időtávot választhasson; a megjelenített dátumok feleljenek meg a modell időlépéseinek.

\- FR-09 – Összehasonlíthatóság: A megfigyelt és a becsült árfolyam ugyanazon a grafikonon, egymástól egyértelműen megkülönböztethető módon jelenjen meg.

\- FR-10 – Bizonytalanság: A becsült árfolyamhoz tartozó alsó és felső predikciós határ, valamint a közöttük lévő, névlegesen 95%-os közelítő bizonytalansági sáv legyen látható a becslés időszakában.

\- FR-11 – Az eredmények frissítése: Másik instrumentum vagy időtáv kiválasztásakor a megjelenített eredmény az új választásnak megfelelően frissüljön.

\- FR-12 – Hibajelzés: A nem létező ticker, a hiányos adatsor, az érvénytelen választás és az adatforrás hibája esetén a felhasználó kapjon érthető visszajelzést, ne megtévesztő árfolyamot vagy becslést.

\- FR-13 – Egykattintásos helyi indítás (TR_09): A felhasználó az első előkészítés után Windows alatt az indítófájlra duplán kattintva, parancsok beírása és rendszergazdai jogosultság nélkül indíthassa el az alkalmazást. A főoldal akkor nyíljon meg az alapértelmezett böngészőben, amikor már elérhető. Ismételt indításkor a meglévő példány nyíljon meg. Hiba esetén magyar tájékoztatás maradjon olvasható, a felhasználó pedig egyszerűen leállíthassa a szervert.

4.2. Nem funkcionális és minőségi követelmények

\- NFR-01 – Használhatóság: A felület legyen magyar nyelvű, áttekinthető, egyértelmű vezérlőelemekkel és grafikonjelmagyarázattal használható.

\- NFR-02 – Adatintegritás: A megjelenített értékek és dátumok a kiválasztott instrumentumhoz és időszakhoz tartozzanak; hiányzó vagy hibás adat ne jelenjen meg valós árfolyamként.

\- NFR-03 – Teljesítmény: Az alkalmazás észszerű válaszidőn belül adjon eredményt vagy tájékoztatást a lekérés állapotáról, és ne végezzen szükségtelenül ismételt külső adatlekérést.

\- NFR-04 – Megbízhatóság és biztonság: A hibás bemenet vagy külső szolgáltatási hiba ne okozzon kezeletlen hibát; a felhasználó számára ne jelenjenek meg érzékeny technikai adatok.

\- NFR-05 – Értelmezhetőség: A felület tegye világossá, hogy a becslés múltbeli adatokon alapul, bizonytalan, és nem garantált jövőbeli árfolyam vagy befektetési ajánlás.

\- NFR-06 – Tesztelhetőség és átadhatóság: A kész rendszer működése dokumentált, megismételhető tesztekkel legyen ellenőrizhető, és a projekt dokumentációja alapján helyi környezetben futtatható legyen.

5\. Prioritások és követelményállapot

A prioritások a jelen dokumentum tervezői javaslatai, nem külön tanári előírások. A megrendelői vagy csapatjóváhagyás után tekinthetők véglegesnek.

Prioritás	Követelmények

Must – az alapvető átadáshoz szükséges	FR-01, FR-02, FR-04–FR-13, NFR-01, NFR-02, NFR-04–NFR-06

Should – fontos, de egyeztethető	FR-03, NFR-03

Could – opcionális, további jóváhagyást igényel	A 8. fejezetben szereplő ötletek





A követelmény felvétele nem igazolja annak implementálását vagy sikeres tesztelését. A teljesülési állapotot a projekt feladatkövető rendszerében kell vezetni (tervezett, fejlesztés alatt, tesztelés alatt, elfogadott).

6\. Elfogadási kritériumok és visszakövethetőség

A következő feltételek az egyes igények ellenőrizhetőségét biztosítják. A tesztazonosítók javasolt hivatkozások, nem elvégzett tesztek vagy létező feladatjegyek. Az ellenőrzés részletes lépései, bemenetei, eredményei és bizonyítékai külön tesztdokumentációba kerülnek.

Azonosító	Elfogadási feltétel	Javasolt teszt

FR-01	A telepített és elindított alkalmazás főoldala támogatott böngészőben megnyitható.	AT-01

FR-02	Elérhető ticker (pl. AAPL) megadásakor a megfelelő instrumentum adatai jelennek meg.	AT-02

FR-03	Gyorsválasztó elem aktiválása a hozzá tartozó instrumentumot választja ki.	AT-03

FR-04	Ellenőrzött mintaadatokból a megfelelő napi záróárak kerülnek az elemzésbe.	AT-04

FR-05	Mind a négy időszak kiválasztható; az elemzés az ahhoz rendelt adathalmazt használja. A megjelenített részhalmaz nem állítható be teljes historikus időszakként, ha nem az.	AT-05

FR-06	A grafikon megjelenik, idő- és árértékei értelmezhetők és a mintával egyeznek.	AT-06

FR-07	Elegendő érvényes adatból a modell véges, értelmezhető becsléseket állít elő.	AT-07

FR-08	7 és 30 lépés választásakor pontosan a kért számú előrejelzési pont készül, a modellnek megfelelő dátumokkal.	AT-08

FR-09	Egy grafikonon láthatók a történeti és becsült értékek, eltérő vizuális jelöléssel.	AT-09

FR-10	Minden előrejelzési ponthoz tartozik alsó és felső határ; az alsó határ nem nagyobb a becslésnél, a felső nem kisebb annál. A sáv csak a becslés szakaszán jelenik meg és egyértelműen jelölt.	AT-10

FR-11	Ticker, historikus időszak vagy előrejelzési időtáv váltása után az aktuális választáshoz tartozó eredmény jelenik meg, nem egy korábbi kérés eredménye.	AT-11

FR-12	Nem létező ticker, elégtelen adat, érvénytelen paraméter és szimulált adatforráshiba esetén világos hibajelzés jelenik meg, hamis eredmény nélkül.	AT-12

FR-13	Előkészített Windows-környezetben a START.bat dupla kattintással elindítja a szervert és az elérhető főoldalt megnyitja a http://127.0.0.1:8000/ címen. Szóközös útvonalról is működik, ismételt indításkor a futó példányt használja, a szerver pedig leállítható és újraindítható. Hiányzó környezetnél vagy függőségnél, foglalt portnál és indítási hibánál olvasható magyar üzenet jelenik meg.	AT-19

NFR-01	A fő kezelőelemek és a grafikon jelmagyarázata magyarul, egyértelműen elérhetők.	AT-13

NFR-02	A mintaadatok értékei és dátumai visszaellenőrizhetők; hiányzó vagy érvénytelen adat kezelése nem torzítja megtévesztően a megjelenítést.	AT-14

NFR-03	Azonos feltételekkel ismételt kéréseknél ellenőrizhető a felesleges lekérések elkerülése; lassú adatforrásnál a felhasználó tájékoztatást kap. A számszerű válaszidőcél külön egyeztetendő.	AT-15

NFR-04	Hibás bemenetek és szolgáltatáshibák nem eredményeznek érzékeny adatot tartalmazó hibajelzést; a felület használható marad.	AT-16

NFR-05	A becsült és tényadatok eltérése, a becslés kockázata és a 95%-os sáv közelítő jellege egyértelműen értelmezhető.	AT-17

NFR-06	A dokumentált telepítési és indítási lépések követhetők, az automatizált tesztek kontrollált mintaadatokkal megismételhetők.	AT-18





7\. Függőségek, korlátozások és feltételezések

\- Adatforrás: a projekt jelenlegi adatforrása a Yahoo Finance. Az elérhetőség, az adatfrissítés, az instrumentumok köre és az adatok pontossága részben a külső szolgáltatótól függ. A felhasználási feltételek betartandók; élő kereskedési adat nem garantált.

\- Adatigény: a korábban vizsgált modell legalább 30 érvényes, pozitív záróárat igényel. Ennél kevesebb adat esetén nem készíthető megbízhatónak feltüntetett becslés. A pontos modellparamétereket a funkcionális specifikáció és a rendszerterv rögzíti.

\- Időszakok: a historikus időszak és az előrejelzési időtáv külön fogalom. A 7/30 lépés nem feltétlenül 7/30 naptári nap. A tőzsdei kereskedési naptár, ünnepnapok és az eltérő instrumentumtípusok (például kriptoeszközök) kezelése külön egyeztetendő; a valós dátumok megjelenítése követelmény.

\- Becslés: a névlegesen 95%-os sáv modellfüggő közelítés, nem garantált statisztikai lefedettség. A tényleges lefedettséget csak megfelelő visszatesztelés igazolhatja. Előrejelzési pontosságra nem vállalható nem igazolt ígéret.

\- Használati környezet: internetkapcsolat szükséges az élő adatlekéréshez és a jelenlegi külső grafikonkönyvtár betöltéséhez. Az offline automatizált tesztelés nem azonos a teljes webalkalmazás offline használatával.

\- Projektkorlát: egyetemi demonstrációs alkalmazás, ezért az üzemi rendelkezésre állásra, korlátlan terhelésre és kereskedelmi szolgáltatási szintre vonatkozó vállalások nem részei a jelenlegi hatókörnek.

8\. Javasolt, külön jóváhagyandó továbbfejlesztések

Ezek nem kötelező átadási feltételek és nem igazolt megrendelői igények:

\- A grafikonon megjelenített teljes historikus időszak, illetve opcionális nagyítás és szűrés.

\- Árfolyam pénznemének és az utolsó adat időpontjának egyértelmű feltüntetése, amennyiben az adatforrás ezt támogatja.

\- Reszponzív és billentyűzettel is jól használható felület; célböngészők és felbontások egyeztetése.

\- CSV-export, több instrumentum összehasonlítása, további előrejelzési modellek és dokumentált visszatesztelés.

\- Adatlekérési időkorlát, mérhető teljesítménycélok és hosszabb távú üzemi monitoring, amennyiben az alkalmazás később szélesebb körben használatba kerül.

9\. Átadás, változáskezelés és dokumentáció

A projekt átadásakor a csapatnak be kell mutatnia a fő felhasználói folyamatokat, a követelmények teljesülését, az ismert korlátozásokat és a teszteredményeket. A Must prioritású követelmények teljesülését vagy az elfogadott eltéréseket dokumentálni kell. Az átadandó csomag részei: verziókövetett forráskód, követelményspecifikáció, funkcionális specifikáció, rendszerterv, futtatási útmutató, valamint tesztdokumentáció.



Új igény vagy módosítás esetén a követelmény azonosítóját, a módosítás indokát, prioritását és a kapcsolódó feladatjegyet rögzíteni kell. A módosítást a csapat egyezteti; a jóváhagyott változásokhoz hozzá kell igazítani a funkcionális specifikációt, a rendszertervet és a teszteket. A változások Gitben követhetők. Az egyéni hozzájárulásokat és a feladatok teljesülését a commitok, pull requestek és Kanban-feladatjegyek dokumentálják.

10\. Kapcsolódó dokumentumok és egyeztetési alap

\- A projekt GitHub repositoryja.

\- A repositoryban található Üzleti igény.pdf (megrendelői igény; a korábbi projektanalízis összefoglalása alapján).

\- README.md – projektbemutatás és futtatás.

\- SYSTEM\_DESIGN.md – rendszerterv és műszaki elfogadási feltételek.

\- AFP/RFT tantárgyi útmutató – a korábban összegzett oktatói elvárások alapján; a dokumentum összeállításakor közvetlenül nem volt elérhető.

\-

&#x20; 2026. december 1-jei projektanalízis, valamint az előrejelzési sáv megjelenítésére vonatkozó későbbi fejlesztési beszámoló.

Egyeztetési megjegyzés: A törzs az ismert projektcélokra épül. A minőségi követelmények részletezése, prioritásai és az elfogadási kritériumok javasolt konkretizálások; nem a megrendelő már jóváhagyott döntéseinek vagy a legfrissebb forráskód teljes körű auditjának állításai. Különösen a dátumkezelés, a sáv statisztikai értelmezése, a megjelenített historikus időszak és a teljesítménycélok egyeztetendők. A dokumentum nem helyettesíti a külön funkcionális specifikációt, rendszertervet vagy tesztjegyzőkönyvet.

11\. Verziótörténet

Verzió	Dátum	Változás

1.0	2026-12-04	A projekt megrendelői igényeinek, hatókörének, minőségi elvárásainak és javasolt elfogadási feltételeinek egységes rögzítése.

1.1	2026-12-04	Az egykattintásos helyi indítás FR-13 követelménye és AT-19 elfogadási feltételei (TR_09).

