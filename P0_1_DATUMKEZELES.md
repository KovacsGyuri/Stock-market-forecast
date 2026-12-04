# P0.1 – Valós dátumok és instrumentumfüggő kereskedési naptár

## Módosítások

- A backend a Yahoo Finance historikus adatsorának indexéből adja át a tényleges historikus dátumokat (`history_dates`).
- Az előrejelzési dátumok a modellből érkeznek (`prediction_dates`); a frontend többé nem generál dátumokat a böngésző mai dátumából.
- Kriptovalutáknál 24/7 naptár készül, így a hétvégék is szerepelnek az előrejelzésben.
- Részvényeknél a Yahoo Finance instrumentum- és tőzsdei metaadata alapján választunk naptárat. Az ismert tőzsdéknél az `exchange_calendars` figyelembe veszi a hétvégéket és az ünnepnapokat.
- Ha a Yahoo nem ad felismerhető tőzsdekódot, a rendszer hétköznapi fallback naptárat használ. Ezt az API `calendar_type` mezője jelzi.

## API mezők

- `history_dates`: a `prices` elemeivel pozíciónként egyező ISO dátumok.
- `prediction_dates`: a `prediction`, `prediction_lower` és `prediction_upper` elemeivel pozíciónként egyező ISO dátumok.
- `calendar_type`: `24/7`, ismert tőzsdei naptárkód (például `XNYS`, `XBUD`) vagy `weekday_fallback`.

## Ellenőrzés

A forecast tesztek 11/11 sikeresek, beleértve a kriptó hétvégi napjait és az NYSE karácsonyi zárvatartását ellenőrző tesztet. A teljes API tesztcsomag ebben a környezetben nem futtatható, mert a `yfinance` csomag nincs telepítve.

## Korlát

A tőzsdei naptár csak a kódban feltérképezett Yahoo Finance exchange kódokra használható. Ismeretlen kód esetén a rendszer hétköznapi fallbacket alkalmaz, amely az adott tőzsde rendkívüli zárvatartásait nem feltétlenül ismeri.
