# Auditní tahák — Mladoboleslavsko a Mnichovohradišťsko (293xx–295xx)

**Kanonické ID:** `CZ-MLADOBOLESLAVSKO-MNICHOVOHRADISTSKO-293XX-295XX`  
**Stav:** AUDIT PASS — ADMINISTRATIVE JSON VERIFIED — 40/40 PSČ PUBLISHED V5  
**Poslední checkpoint:** 2026-11-29 — navazující kontrola turistické úplnosti doplnila 3 zásadní fakty do 29301 a 1 osobnost do 29501; všech 7 jazyků a 4 nové mapové body ověřeny read-backem. Následný cílený read-back všech 40 PSČ potvrdil `content.city`, `content.county` a `content.state` vyplněné 40/40; okres 39× Mladá Boleslav a 1× Praha-východ. Všech 40 PSČ zůstává V5/published. Záloha z 2026-11-28 je ověřena, ale čtyři nová fakta/mapové body neobsahuje; nová záloha nebyla spuštěna, protože vyžaduje výslovný pokyn uživatele.  
**Rozsah:** 40 přesných PSČ podle `data/czechia/sequence.json` a `data/czechia/reference/ruian_postcodes.csv`.

## 1. Závazné podklady

Před pokračováním znovu nečíst celé soubory; v této relaci byly prostudovány:

- `data/czechia/prompt_audit.md`
- `data/czechia/QUERY_LIMITS.md`
- `data/czechia/prompt_rework.md`
- `data/czechia/schema.json`
- `data/czechia/CONTENT_STANDARD.md`
- `data/czechia/sequence.json`
- `data/czechia/reference/README.md`
- `data/czechia/reference/ruian_postcodes.csv`

**Provozní pravidlo:** jedna přesná poštovní směrovací číslice na DB operaci; jeden logický účel na SQL call; zápisy sekvenčně; po zápisu read-back pouze změněných cest. SQL request ideálně do 8 KB, výstup do 20 KB. Nepoužívat široké dotazy přes rozsah.

## 2. Přesný seznam PSČ

Sekvence a RÚIAN CSV se shodují: 40/40.

`29301, 29306, 29307, 29401, 29402, 29403, 29404, 29405, 29406, 29411, 29412, 29413, 29414, 29415, 29421, 29423, 29424, 29425, 29426, 29427, 29428, 29429, 29430, 29431, 29441, 29442, 29443, 29445, 29446, 29447, 29448, 29471, 29473, 29474, 29475, 29476, 29477, 29478, 29479, 29501`

Bez 294xx čísel, která v sequence/RÚIAN nejsou.

## 3. Stav databáze při checkpointu

- 40/40 záznamů existuje v `public.postal_codes`.
- Původní inventura: 323 faktů; po doplnění 6 osobností, odstranění 2 duplicit a přidání bitvy u Mnichova Hradiště: **328 faktů**. Po navazující kontrole turistické úplnosti 2026-11-29: **332 faktů**.
- Stav záznamů při inventuře: 22 `validated`, 18 `placeholder`; žádný záznam nebyl publikován ani převeden na V5.
- Všechny kontrolované JSON povinné klíče jsou přítomny v 40/40; `facts` je pole a `translations` objekt. Administrativní `city/county/state` jsou vyplněny.
- **29501 — překladová struktura dokončena:** 19 faktů; všech 7 jazyků (cs/de/en/es/fr/it/nl) má přesně 19 položek. Původních 18 faktů bylo doplněno po trojicích; `fact_019` o bitvě z roku 1866 zůstal zachován. Read-back: 19/19 unikátních ID v každém jazyce, 0 osiřelých CS ID a 0 rozdílů `translations.cs` proti masteru. Záznam zůstává `status=placeholder` a `REVIEW REQUIRED` do uzavření ostatních auditních kontrol.
- Neprováděla se publikace V5, backup, Neon import ani read-only lock.

## 4. Provedené opravy

### 4.1 Zásadní osobnosti doplněné po turistickém průzkumu

**29301 Mladá Boleslav — přidány fakt_012 až fact_016:**

- Eva Bosáková — olympijská vítězka, 4 olympijské medaile.
- Adina Mandlová — významná filmová hvězda české kinematografie.
- Jan Železný — trojnásobný olympijský vítěz, světový rekordman.
- František Gellner — básník, prozaik, satirik a výtvarník.
- Jan Konůpek — grafik, malíř a ilustrátor, spoluzakladatel skupiny Sursum.

Všech pět má český master nad 350 znaků, všech 7 jazykových položek (cs/de/en/es/fr/it/nl) a orientační historickou polohu města. Read-back: 16 faktů, všechny jazykové sady po 16 položkách, nové CS položky přesně synchronizovány.

**29306 Kosmonosy — přidán fact_012:**

- Alois Bubák — významný český krajinář 19. století, rodák z domu čp. 16 v ulici Lípy.
- Doloženo životopisným slovníkem, městským zpravodajem a adresním bodem domu.
- Všech 7 jazykových položek přidáno; read-back potvrdil 12 faktů, 12 položek v každém jazyce a přesnou shodu CS/master.

### 4.2 Krátké české texty

Opraveny a přeloženy ve všech jazycích:

- 29412/fact_003 — 497 znaků.
- 29412/fact_009 — 495 znaků.
- 29415/fact_004 — 466 znaků.
- 29415/fact_008 — 479 znaků.

Všechny nyní překračují minimum 350 znaků.

### 4.3 Synchronizace češtiny

`translations.cs.facts` synchronizováno přesně z masteru pro:

- 29402 — read-back 4/4, mismatch 0.
- 29423 — read-back 12/12, mismatch 0.

### 4.4 Duplicitní a chybně přiřazené fakty odstraněny

- 29401/fact_007 — lovecký zámeček v Maníkovicích odstraněn z 29401; primární přiřazení je 29501, kde je již fact_007.
- 29404/fact_005 — Ema Destinnová / zámek Domousnice odstraněn z 29404; správné přiřazení a související fakt je 29448/fact_002.
- Odstranění provedeno z českého masteru i všech 7 jazykových polí. Ostatní ID a pořadí zachována.

### 4.5 Neplatné mapové kategorie

Opraveno 6 hodnot na platné `historical_monument`:

- 29426/fact_001
- 29427/fact_003
- 29429/fact_005
- 29447/fact_002
- 29473/fact_003
- 29474/fact_003

Původní neplatné hodnoty: `memorial_site` a `historic_monument`. Při původní kontrole nebyly nalezeny neplatné hodnoty `category`.



### 4.7 Sémantická revize překladů — 29301 a 29306

- **29301 Mladá Boleslav:** 16/16 faktů v každém ze 7 jazyků; 0 chybějících ID, `translations.cs` přesně odpovídá masteru. Cizojazyčné texty `fact_001`–`fact_011` byly rozšířeny a znovu formulovány podle úplného českého obsahu (všechny nyní nad 350 znaků); `fact_012`–`fact_016` zůstaly obsahově plné a byly zahrnuty do kontroly. Samostatně zůstává otevřena poloha 29301/fact_009 (EVL Bezděčín).
- **29306 Kosmonosy:** 12/12 faktů v každém ze 7 jazyků; 0 chybějících ID, `translations.cs` přesně odpovídá masteru. Všech 72 cizojazyčných textů bylo individuálně zkontrolováno; nejkratší jazyková položka má 558 znaků. Nalezené formulace zachovávají historické osoby, data, stavby a významové nuance; nebyla nutná obsahová oprava.
- **29307 Hrdlořezy / Josefův Důl:** 4/4 faktů v každém ze 7 jazyků; 0 chybějících ID, 0 krátkých masterů, 0 null poloh a 0 rozdílů `translations.cs`/master. U `fact_004` byla opravena zásadní faktická chyba: Václav Tarantík sloužil u **311. československé bombardovací peruti RAF**, nikoli u „1. československé“ peruti; text nyní správně uvádí jeho službu jako palubního radiotelegrafistu a smrt při havárii Liberatoru BZ717 (L) při návratu z operačního letu nad Atlantikem. Opraveno v masteru i všech 6 cizojazyčných překladech; přidány dva odborné zdroje (Vets.cz a Čeští RAFáci).
- **29401 Bakovsko:** 7/7 faktů v každém ze 7 jazyků; 0 krátkých masterů, 0 null poloh, 0 rozdílů `translations.cs`/master. Individuálně zkontrolovány překlady všech sedmi faktů; historická data, osoby, sakrální a přírodní památky i rozlišení doložených skutečností od místní pověsti jsou zachovány. Dříve odstraněný duplicitní `fact_007` (lovecký zámeček v Maníkovicích) zůstává správně pouze v 29501.
- **29402 Kněžmost:** 4/4 faktů v každém ze 7 jazyků; 0 krátkých masterů, 0 null poloh, 0 rozdílů `translations.cs`/master. Individuálně zkontrolováno všech 24 cizojazyčných textů. Opravena drobná italská gramatická chyba u `fact_003` („un raro ostensorio“); po zápisu potvrzen read-back.
- **29403 Obruby:** 4/4 faktů v každém ze 7 jazyků; 0 krátkých masterů, 0 null poloh, 0 rozdílů `translations.cs`/master. Individuálně zkontrolováno všech 24 cizojazyčných textů. Překlady správně zachovávají zásadní rozlišení u `fact_003`: obecní tradice mluví o keltském hradišti, ale odborně doložené jsou keramické nálezy spojované s plaňanskou skupinou grossromstedtské kultury; text netvrdí existenci opevněného hradiště jako prokázaný fakt.
- **29404 Dolní Bousov / Střehom / Rabakov:** 5/5 faktů v každém ze 7 jazyků; 0 krátkých masterů, 0 null poloh, 0 rozdílů `translations.cs`/master. Individuálně zkontrolováno všech 30 cizojazyčných textů; zachována chronologie města a cukrovaru, sakrální a krajinné dědictví, historické informace o Střehomském mlýně i rozsah a obsah muzea JAWA. Dříve odstraněný duplicitní `fact_005` zůstává odstraněn; původní `fact_006` nebyl chybně přečíslován.
- **29405 Dlouhá Lhota / Černava:** 2/2 faktů v každém ze 7 jazyků; 0 krátkých masterů, 0 null poloh, 0 rozdílů `translations.cs`/master. Individuálně zkontrolováno všech 12 cizojazyčných textů. Překlady zachovávají historické názvy a majetkové vazby, katastrofální povodeň roku 1570 i odborně doloženou interpretaci tvrziště Černava jako středověkého protipovodňového areálu; nepřidávají návštěvnickou přístupnost.
- **29406 Březno / Sukorady / Lhotky / Nová Telib / Husí Lhota / Židněves / Čížovky:** 12/12 faktů v každém ze 7 jazyků; 0 krátkých masterů, 0 rozdílů `translations.cs`/master, všech 12 ID v němčině unikátních. Individuálně zkontrolováno všech 72 cizojazyčných textů. V `fact_001` doplněny do všech jazyků opomenuté osoby Markvart a Hostilka; v `fact_012` zpřesněn význam „úročních pozemků“ jako pozemků zatížených každoročními dávkami, nikoli automaticky nájemních pozemků. Jediná `location:null` zůstává u `fact_010` záměrně: jde o plošně rozptýlený archeologický soubor záchranného výzkumu na trase I/16, nikoli o jediný bod. Záznam není kvůli tomu strukturálně neúplný; lokalizaci nepřidávat odhadem.
- **29411 Loukov / Loukovec / Sezemice / Březina / Koryta:** 12/12 faktů v každém ze 7 jazyků; 0 krátkých masterů, 0 null poloh, 0 rozdílů `translations.cs`/master. Individuálně zkontrolováno všech 72 cizojazyčných textů. U `fact_005` byla aktualizována časová informace o loveckém zámečku Bažantnice: doplněn rozhovor s vlastníkem z června 2023 (památka zachráněná, ale neopravená) a regionální zpráva ze září 2026, která objekt stále popisuje jako torzo. Opraveny překlady ve všech 7 jazycích; přidány 2 aktuální zdroje. U `fact_001` zpřesněny čtyři překlady, které chybně zužovaly dřevěný most na pěší lávku.
- **29412 Příhrazy / Žďár / Skokovy:** 12/12 faktů v každém ze 7 jazyků; 0 krátkých masterů, 0 null poloh, 0 rozdílů `translations.cs`/master. Obsahově prověřeno všech 72 cizojazyčných textů. `fact_001` zpřesněn: Český ráj je na indikativním seznamu od 19. 1. 2001 (ref. UNESCO 1511), aktualizované podání „Bohemian Paradise Rock Cities“ bylo předloženo 18. 11. 2026 (ref. 7062); doplněn zdroj Ministerstva kultury. `fact_011` rozšířen o aktuální statické zajištění kaple v červnu 2026; světící biskup je nyní uveden plným jménem Dr. František Borgiáš Krásl, ověřeným v pramenech metropolitní kapituly. Obě změny promítnuty do všech 7 jazyků; přidány 3 nové zdrojové záznamy.
- **29413 Mohelnice nad Jizerou / Chocnějovice / Strážiště:** 16/16 faktů v každém ze 7 jazyků; 16 unikátních ID v každém jazyce, 0 chybějících překladů, 0 krátkých masterů, 0 null poloh a 0 rozdílů `translations.cs`/master. Individuálně prověřeno všech 96 cizojazyčných textů. Opraveny dvě formulace u `fact_014`: španělština a italština nyní výslovně uvádějí barokní kapli, nikoli obecný barokní objekt. Záznam je v DB jednoznačně oddělen přes `country_code='CZ'`; stejné PSČ existuje také u německého záznamu Diesdorf (`country_code='DE'`) s `content:null`, který nebyl změnou dotčen.
- **29414 Jivina:** 11/11 faktů v každém ze 7 jazyků; 11 unikátních ID v každém jazyce, 0 chybějících překladů, 0 krátkých masterů, 0 null poloh a 0 rozdílů `translations.cs`/master. Individuálně prověřeno všech 66 cizojazyčných textů. Zjištěno zásadní zkrácení `fact_004`: všech šest cizojazyčných verzí obsahovalo pouze závěrečnou větu a vynechávalo vznik jednoty Sokola v roce 1921, počátečních 60 členů, vlastní jeviště a elektrické osvětlení od roku 1935. Všech šest překladů bylo kompletně obnoveno a po zápisu ověřeno; délky 519–602 znaků.
- **29415 Klášter Hradiště nad Jizerou:** 8/8 faktů v každém ze 7 jazyků; 8 unikátních ID v každém jazyce, 0 chybějících překladů, 0 krátkých masterů, 0 null poloh a 0 rozdílů `translations.cs`/master. Individuálně prověřeno všech 48 cizojazyčných textů. Zachována opatrná formulace o rozporném datování počátků kláštera, návaznosti kláštera–zámku–pivovaru, aktuální restauraci oltářního obrazu v roce 2026 a oddělení různých vrstev válečné paměti. Josef Dürich je v `29413` a `29415` pokryt odlišnými místními vazbami (rodiště v Borovicích vs. mlýn a působení v Klášteře), nejde o duplicitní fakt.
- **29421 Bělá pod Bezdězem / Vrchbělá:** 16/16 faktů v každém ze 7 jazyků; 16 unikátních ID v každém jazyce, 0 chybějících překladů, 0 krátkých masterů, 0 null poloh a 0 rozdílů `translations.cs`/master. Individuálně prověřeno všech 96 cizojazyčných textů. U překladů doplněny chybějící významové detaily: dokončení převodu městských práv v listině z roku 1337; převzetí Bezdězu augustiniány roku 1624; odkrytí další části příkopu roku 2018; světové druhy dřevin v arboretu a srovnatelný počet bylin v botanické zahradě; konstrukční materiály věžových vodojemů; první železniční spojení České Lípy s tratí Praha–Liberec; vybavení sovětského posádkového městečka školou, nemocnicí, saunou a domem důstojníků. Doplněno do všech 6 cizojazyčných verzí příslušných faktů.
- **29423 Čistá / Stránka / Kováň:** 12/12 faktů v každém ze 7 jazyků; 12 unikátních ID v každém jazyce, 0 chybějících překladů, 0 krátkých masterů a 0 rozdílů CS/master. Obsahově zkontrolováno všech 72 cizojazyčných textů; doplněny chybějící detaily v šesti jazycích a odstraněna duplicitní zdrojová URL. Čtyři null polohy jsou záměrné: pravěké nálezy z více míst, depot bez doloženého místa, historická cesta bez přesné trasy a historické koupaliště bez bezpečné lokalizace.
- **29424 Březovice:** 5/5 faktů v každém ze 7 jazyků; 5 unikátních ID v každém jazyce, 0 chybějících překladů, 0 krátkých masterů, 0 null poloh a 0 rozdílů CS/master. Všech 30 cizojazyčných textů individuálně prověřeno. V překladech `fact_002`, `fact_003` a `fact_004` doplněny vynechané závěrečné informace: propojené lesní prostředí jako součást přírodní hodnoty, pamětní deska Karla Sellnera na bývalé škole a připomínka obou světových válek v místních pietních místech.
- **29425 Katusice / Spikaly:** 8/8 faktů v každém ze 7 jazyků; 8 unikátních ID v každém jazyce, 0 chybějících překladů, 0 krátkých masterů a 0 rozdílů `translations.cs`/master. Individuálně prověřeno všech 48 cizojazyčných textů. Vyřešena poloha `fact_003` — rodný dům Jana Nepomuka Krouského, usedlost čp. 12, nikoli kostel: přesný adresní bod náměstí Budovatelů 12, 50.4466025, 14.7792214, `type=historic_address`, `accuracy=exact`; identitu domu dokládá oficiální historie obce a adresní bod souřadnicový registr. `fact_001` zůstává bez bodu záměrně, protože archeologické nálezy pocházejí z více lokalit.
- **29426 Kluky / Skalsko / Kovanec / Vrátno / Zamachy–Syslov:** 7/7 faktů v každém ze 7 jazyků; 7 unikátních ID v každém jazyce, 0 chybějících překladů, 0 krátkých masterů, 0 null poloh a 0 rozdílů `translations.cs`/master. Individuálně prověřeno všech 42 cizojazyčných textů. V překladech doplněny důležité detaily: závěr inspekce ministerstva vnitra a neúplná rehabilitace obětí politické perzekuce; dochování gotické věže a mladší hudební prameny v kostele ve Skalsku; přesná poloha nálezu mincovního depotu na jižním okraji farmy; stavební konstrukce Vrátenského větrného mlýna, jeho vzdálenost a přístup. Všechny polohy zůstávají doložené a vyplněné.
- **29427 Velké Všelisy:** 4/4 faktů v každém ze 7 jazyků; 4 unikátní ID v každém jazyce, 0 chybějících překladů, 0 krátkých masterů, 0 null poloh a 0 rozdílů `translations.cs`/master. Individuálně zkontrolováno všech 24 cizojazyčných textů. Doplněna opatrná datovací poznámka k první písemné zmínce (přednost má evidence NPÚ před popularizačními přehledy) a architektonické detaily zámku č.p. 18 (nepravidelný dvoukřídlý půdorys a přístup přes schodiště se zbytky ohradní zdi).
- **29428 Chotětov:** 6/6 faktů v každém ze 7 jazyků; 6 unikátních ID v každém jazyce, 0 chybějících překladů, 0 krátkých masterů, 0 null poloh a 0 rozdílů `translations.cs`/master. Přesná poloha `fact_005` (šestiboká boží muka na severním okraji Chotětova, křižovatka na Bezno a Jizerní Vtelno) byla doplněna podle geotagovaného bodu: 50.3406528, 14.8029056, `type=monument`, `accuracy=exact`; přidán zdroj s mapovým bodem. Zbylých pět faktů má již doložené polohy.
- **29429 Sovínky / Kamenice:** 7/7 faktů v každém ze 7 jazyků; 7 unikátních ID v každém jazyce, 0 chybějících překladů, 0 krátkých masterů, 0 null poloh a 0 rozdílů `translations.cs`/master. Individuálně prověřeno všech 42 cizojazyčných textů. U `fact_007` doplněno přesné datum obnovení statusu městyse — 10. října 2006, rozhodnutím Poslanecké sněmovny; všech šest překladů zachovává nyní přesné datum i institucionální kontext.
- **29430 Niměřice / Strenice / Rokytovec:** 4/4 faktů v každém ze 7 jazyků; 4 unikátní ID v každém jazyce, 0 chybějících překladů, 0 krátkých masterů, 0 null poloh a 0 rozdílů `translations.cs`/master. U `fact_001` doplněno datum dokončení opery *Braniboři v Čechách* (23. 4. 1863) a pražské premiéry (5. 1. 1866) podle katalogu Národního muzea; zdroj přidán do faktu i top-level zdrojů a datum promítnuto do všech 7 jazyků. Ostatní tři faktové překlady odpovídají masterům.
- **29431 Krnsko / Strenice / Jizerní Vtelno / Písková Lhota / Strašnov:** 7/7 faktů v každém ze 7 jazyků; 7 unikátních ID v každém jazyce, 0 chybějících překladů, 0 krátkých masterů, 0 null poloh a 0 rozdílů `translations.cs`/master. Individuálně zkontrolováno všech 42 cizojazyčných textů. Zachovány rozdíly mezi středověkou tvrzí, renesančním a barokním zámkem, Domem dětství, farním areálem, technickým dědictvím viaduktu a oběma lokalitami Starého Stránova; lidová pověst o švédském generálovi Riskwitzovi zůstává jasně označena jako nedoložená.
- **29441 Dobrovice / Sýčina / Týnec / Kosořice / Vinařice / Chloumek / Bojetice:** 9/9 faktů v každém ze 7 jazyků; 9 unikátních ID v každém jazyce, 0 chybějících překladů, 0 krátkých masterů, 0 null poloh a 0 rozdílů `translations.cs`/master. Individuálně prověřeno všech 54 cizojazyčných textů. Zachována chronologie renesančního zámku a cukrovaru, sakrální památky v místních částech, přesné rozlišení archeologických mohyl od terénních nerovností a historické tvrze ve Vinařicích; bez nutnosti obsahových oprav.
- **29442 Luštěnice / Smilovice / Němčice / Libichov / Voděrady:** 11/11 faktů v každém ze 7 jazyků; 11 unikátních ID v každém jazyce, 0 chybějících překladů, 0 krátkých masterů, 0 null poloh a 0 rozdílů `translations.cs`/master. Individuálně zkontrolováno všech 66 cizojazyčných textů. Doplněny významové detaily do `fact_004`, `fact_005`, `fact_007` a `fact_008`: dopad požáru roku 1730 na urbanistickou podobu Rejšic, důvod více historických návsí po sloučení pěti sídel, přesný význam archeologické kategorie II a poloha Němčic jako severovýchodního okraje poštovního obvodu.
- **29443 Vlkava / Čachovice / Lipník / Struhy / Všejany:** 6/6 faktů v každém ze 7 jazyků; 6 unikátních ID v každém jazyce, 0 chybějících překladů, 0 krátkých masterů, 0 null poloh a 0 rozdílů `translations.cs`/master. Individuálně zkontrolováno všech 36 cizojazyčných textů. Zachovány historické posloupnosti vrchnostenského sídla Vlkavy, průmyslová proměna Čachovic po příchodu železnice a cukrovaru, nucené vysídlení Lipníka, architektonická chronologie kostela ve Struhách i nejistá lokalizace zaniklé tvrze ve Všejanech; bez nutnosti obsahových oprav.
- **29445 Jabkenice / Chudíř / Charvatce:** 6/6 faktů v každém ze 7 jazyků; 6 unikátních ID v každém jazyce, 0 chybějících překladů, 0 krátkých masterů, 0 null poloh a 0 rozdílů `translations.cs`/master. Individuálně prověřeno všech 36 cizojazyčných textů. Zachována přesná vazba Smetanovy poslední životní etapy na myslivnu a Národní muzeum, chronologie obory včetně exotických zvířat, raně gotický kostel a samostatná zvonice, opatrné datování pravěkého Hrádku a historická lokalizace zaniklé tvrze v Chudíři; bez nutnosti obsahových oprav.
- **29446 Semčice / Pěčice / Žerčice / Holé Vrchy:** 5/5 faktů v každém ze 7 jazyků; 5 unikátních ID v každém jazyce, 0 chybějících překladů, 0 krátkých masterů, 0 null poloh a 0 rozdílů `translations.cs`/master. Individuálně prověřeno všech 30 cizojazyčných textů. V `fact_001` doplněn do všech šesti cizojazyčných verzí přesný průměr největšího zvonu kostela sv. Prokopa (93,5 cm); ostatní překlady zachovávají chronologii semenářské stanice, renesanční tvrze v Pěčicích, barokního kostela v Žerčicích a válečné paměti Holých Vrchů.
- **29447 Ledce:** 5/5 faktů v každém ze 7 jazyků; 5 unikátních ID v každém jazyce, 0 chybějících překladů, 0 krátkých masterů, 0 null poloh a 0 rozdílů `translations.cs`/master. Individuálně prověřeno všech 30 cizojazyčných textů. Zachována časová osa od vladyckého statku z roku 1249 přes zkázu za třicetileté války, boj 7. května 1945, kapli s novým zvonem a přírodní divadlo až po Alej svobody vysazenou 31. března 1919; bez nutnosti obsahových oprav.
- **29448 Domousnice:** 3/3 faktů v každém ze 7 jazyků; 3 unikátní ID v každém jazyce, 0 chybějících překladů, 0 krátkých masterů a 0 rozdílů `translations.cs`/master. Všech 18 cizojazyčných textů individuálně prověřeno. `fact_003/location:null` zůstává záměrně: punčochářská a další textilní výroba byla rozptýlena mezi řemeslnické domácnosti a nejsou doloženy konkrétní provozovny, které by šlo bezpečně bodově lokalizovat. Překlady správně zachovávají tuto nejistotu a odlišují ji od doložených pivovarských sklepů, vinopalny a výrobny potaše.
- **29471 Benátky nad Jizerou / Dražice / Zdětín / Sedlec:** 7/7 faktů v každém ze 7 jazyků; 7 unikátních ID v každém jazyce, 0 chybějících překladů, 0 krátkých masterů, 0 null poloh a 0 rozdílů `translations.cs`/master. Individuálně zkontrolováno všech 42 cizojazyčných textů. Zachována opatrná formulace o setkání Tychona Brahe s Johannesem Keplerem (městská tradice, nikoli zcela doložený průběh), chronologie benáteckého zámku a dražického hradu, Smetanovo učitelské působení, středověká farní správa ve Zdětíně a proměny dvora Chrást; bez nutnosti obsahových oprav.
- **29473 Horky nad Jizerou / Brodce / Hrušov:** 9/9 faktů v každém ze 7 jazyků; 9 unikátních ID v každém jazyce, 0 chybějících překladů, 0 krátkých masterů, 0 null poloh a 0 rozdílů `translations.cs`/master. Individuálně prověřeno všech 54 cizojazyčných textů. Zachována souvislost středověké tvrze a brodu, barokní přestavba zámku a kostela s doloženou Braunovou dílnou, raná vrchnostenská sociální péče, průmyslový rozvoj Brodců a samostatné archeologické lokality Hrušova; bez nutnosti obsahových oprav.
- **29474 Předměřice nad Jizerou / Tuřice / Kačov / Skorkov / Otradovice / Kochánky:** 10/10 faktů v každém ze 7 jazyků; 10 unikátních ID v každém jazyce, 0 chybějících překladů, 0 krátkých masterů, 0 null poloh a 0 rozdílů `translations.cs`/master. Individuálně prověřeno všech 60 cizojazyčných textů. Zachována přesná rozlišení mezi kostelem a samostatnou zvonicí, inundačním mostem a mosty rozebíranými roku 1866, historickým mlýnem v Kačově, zaniklou tvrzí Tuřice zničenou dálnicí, loveckým zámečkem Opočno, parkem Františka Šťastného a chráněnou branou usedlosti čp. 10; bez nutnosti obsahových oprav.
- **29475 Vtelno / Stránka / Hrušov:** 7/7 faktů v každém ze 7 jazyků; 7 unikátních ID v každém jazyce, 0 chybějících překladů, 0 krátkých masterů, 0 null poloh a 0 rozdílů `translations.cs`/master. Individuálně prověřeno všech 42 cizojazyčných textů. Zachována chronologie vtelenského zámku, románského kostela sv. Havla, poutní kaple ve Stránce, válečných a pamětních míst, historického mlýna i archeologických nálezů v Hrušově; bez nutnosti obsahových oprav.
- **29476 Hlavenec / Kostelní Hlavno / Sudovo Hlavno:** 8/8 faktů v každém ze 7 jazyků; 8 unikátních ID v každém jazyce, 0 chybějících překladů, 0 krátkých masterů, 0 null poloh a 0 rozdílů `translations.cs`/master. Individuálně zkontrolováno všech 48 cizojazyčných textů. Zachována přesná odlišnost tří sídel s názvem Hlavno, barokního loveckého pomníku Karla VI., Rudolfova zámečku Hubertus, gotického a novodobého kostela, dvou samostatných tvrzišť, naučné stezky a proměn Masarykova pomníku; bez nutnosti obsahových oprav.
- **29477 Mečeříž:** 5/5 faktů v každém ze 7 jazyků; 5 unikátních ID v každém jazyce, 0 chybějících překladů, 0 krátkých masterů, 0 null poloh a 0 rozdílů `translations.cs`/master. Individuálně prověřeno všech 30 cizojazyčných textů. Zachována opatrná formulace první zmínky a zaniklé tvrze podle NPÚ, tradice o pokladu po požáru roku 1620 jasně označena jako pověst, odděleny stavební fáze kostela a zvonice, ověřena technická chronologie vodojemu a biografické údaje Karla Trinkewitze; bez nutnosti obsahových oprav.
- **29478 Dolní Slivno / Horní Slivno / Slivínko:** 8/8 faktů v každém ze 7 jazyků; 8 unikátních ID v každém jazyce, 0 chybějících překladů, 0 krátkých masterů, 0 null poloh a 0 rozdílů `translations.cs`/master. Individuálně prověřeno všech 48 cizojazyčných textů. Zachována nejistota vztahu první zmínky z roku 1223 k dnešním třem sídlům, odděleny stavební fáze tvrze a zámku v Dolním Slivně, archeologická lokalita Slivínko, zaniklá tvrz, Sokolovna a paměť Miroslava Tyrše; bez nutnosti obsahových oprav.
- **29479 Košátky / Horní Slivno / Krpy / Kropáčova Vrutice / Sušno / Hřivno:** 9/9 faktů v každém ze 7 jazyků; 9 unikátních ID v každém jazyce, 0 chybějících překladů, 0 krátkých masterů, 0 null poloh a 0 rozdílů `translations.cs`/master. Individuálně prověřeno všech 54 cizojazyčných textů. Zachována chronologie košáteckého zámku, dvě odlišné tvrze v Horním Slivně s jednou dosud nelokalizovanou, přestavba kostela sv. Martina, požár 1893, farní centrum v Krpech, průmyslový rozvoj Kropáčovy Vrutice, životní dráha cestovatele Josefa Kořenského a církevní spor v Hřivně roku 1662; bez nutnosti obsahových oprav.
- **29501 Mnichovo Hradiště / Horní Krupá / Mukařov / Ptýrov / Rokytá / Ralsko-Horní Krupá:** 19/19 faktů v každém ze 7 jazyků; 19 unikátních ID v každém jazyce, 0 chybějících překladů, 0 krátkých masterů, 0 krátkých cizojazyčných textů, 0 null poloh a 0 rozdílů `translations.cs`/master. Individuálně prověřeno všech 114 cizojazyčných textů. Potvrzeno, že místní část Horní Krupá v obci Ralsko skutečně používá PSČ 29501, přestože leží v okrese Česká Lípa a Libereckém kraji; k `fact_013` přidán ověřovací zdroj Kurzy.cz, zatímco souřadnice historického sídelního jádra zůstávají samostatně označeny jako `historical_approximate`. `fact_019` o bitvě u Mnichova Hradiště z 28. 6. 1866 má přesný bod památníku Na Habru a zdroje VHU, města a Vets.cz.

### 4.6 Doplněné polohy

Doplněno 18 původně chybějících poloh:

- 29307/fact_001, fact_003, fact_004
- 29413/fact_013
- 29423/fact_012
- 29424/fact_002, fact_003
- 29425/fact_002
- 29428/fact_001, fact_006
- 29442/fact_003, fact_005
- 29443/fact_001, fact_002, fact_003, fact_006
- 29445/fact_005
- 29446/fact_005

Počet původních `location:null`: 28. Původně otevřených sedm případů bylo nyní doplněno orientačními nebo historicky přibližnými body podle hierarchie v `prompt_rework.md`; **všech 7 vyřešeno, žádný z těchto případů nezůstává `null`**.


### 4.8 Navazující kontrola turistické úplnosti — 2026-11-29

Po původním uzavření auditu byly při nové rešerši nalezeny čtyři zásadní mezery. Doplnění bylo provedeno do existujících publikovaných záznamů; nebyla měněna verze V5 ani status.

**29301 Mladá Boleslav — nové fakty fact_017 až fact_019:**

- **fact_017 — Sbor českých bratří:** renesanční památka Mattea Borgorelliho, dokončená roku 1554; významné centrum Jednoty bratrské. Český master nad 350 znaků; všech 7 jazyků.
- **fact_018 — Letecké muzeum Metoděje Vlacha a počátky boleslavského létání:** Metoděj Vlach a jeho letoun z roku 1912, doplněn kontext konstruktéra Otto Hieronima. Český master nad 350 znaků; všech 7 jazyků.
- **fact_019 — Památník Contrail:** památník 37 příslušníkům RAF spojeným s Mladoboleslavskem, odhalený 24. 9. 2026 před leteckým muzeem. Český master nad 350 znaků; všech 7 jazyků.

**29501 Mnichovo Hradiště — nový fakt fact_020:**

- **Karel Mattuš (1836–1919):** právník, staročeský politik, dlouholetý starosta Mladé Boleslavi, poslanec Českého zemského sněmu a Říšské rady, později ředitel Zemské banky a předseda Národního výboru. Rodný dům Palackého 38. Významnost B podle Biografického slovníku českých zemí. Český master nad 350 znaků; všech 7 jazyků.

**Read-back a mapová kontrola:**
- 29301: 19 faktů; fact_017–fact_019 potvrzeny ve všech sedmi jazykových polích; 19 mapových bodů, z toho 3 nové.
- 29501: 20 faktů; fact_020 potvrzen ve všech sedmi jazykových polích; 20 mapových bodů, z toho 1 nový.
- Všechny nové body mají shodné ID, titul, map_category a souřadnice s příslušnými fakty.
- Oba záznamy zůstaly `data_version=5`, `status=published`.
- Nové položky mají ověřené zdroje a polohy; žádný existující fakt nebyl přepsán ani odstraněn.
- Celkový počet faktů v auditovaném bloku se zvýšil z 328 na **332**.

**Zdroje nových nálezů:**
- Sbor českých bratří: https://www.ticmladaboleslav.cz/sbor-ceskych-bratri-155 ; https://www.kulturamb.cz/kam-za-kulturou/sbor-ceskych-bratri
- Letecké muzeum a Metoděj Vlach: https://www.muzeummb.cz/letecke-muzeum-metodeje-vlacha/expozice/metodej-vlach ; https://www.letecke-muzeum-metodeje-vlacha.cz/o-muzeu/historie/
- Památník RAF Contrail: https://www.muzeummb.cz/aktualne/5244 ; https://www.mladaboleslav.cz/mlada-boleslav-odhalila-pamatnik-37-prislusnikum-raf-spojenym-s-regionem/
- Karel Mattuš: https://biography.hiu.cas.cz/wiki/MATTU%C5%A0_Karel_1836%E2%80%931919 ; https://www.mnichovohradistsko.cz/mlada-boleslav-ziskala-dokumenty-z-pozustalosti-mnichovohradistskeho-rodaka-karla-mattuse

**Záloha:** existující záloha z 2026-11-28 zůstává ověřena pro tehdejších 328 faktů/mapových bodů. Čtyři nově doplněné položky v ní nejsou. Nová záloha nebyla spuštěna — podle závazného promptu se spouští pouze na výslovný pokyn uživatele.


### 4.9 Ověření okresu a kraje podle skutečného sídla obsluhující pošty (2026-11-29)

Při opravné kontrole bylo zjištěno, že předchozí závěr o chybějících polích `county` a `state` byl nesprávný. Zaměnil databázové metadata sloupce tabulky `public.postal_codes` za kanonický JSON uložený v `content`.

**Kanonický produkční JSON — cílený read-back všech 40 PSČ:**
- Všech 40 záznamů má v `content` vyplněné `city`, `county` i `state`.
- Všech 40 záznamů má `state = Středočeský kraj`.
- 39 záznamů má `county = Mladá Boleslav`.
- 1 záznam má `county = Praha-východ`: `29476`, jehož fyzickým sídlem obsluhující pošty je Kostelní Hlavno.
- `29475` Sojovice správně patří do okresu Mladá Boleslav; `29476` Kostelní Hlavno správně patří do okresu Praha-východ.
- Ověření bylo provedeno 40 samostatnými cílenými SELECT dotazy, vždy s filtrem `country_code='CZ'` a přesným PSČ. Všech 40 očekávaných řádků vrátilo neprázdné hodnoty `content.city`, `content.county` a `content.state`.

**Rozlišení databázových sloupců a kanonického JSON:**
- Tabulkové sloupce `district` a `region` jsou samostatná databázová metadata; jejich NULL hodnoty nelze zaměňovat s chybějícími klíči v kanonickém JSON.
- `district` v kanonickém schématu označuje část obce/městskou část/čtvrť, nikoli okres.
- `region` v tabulce je oddělené metadata pole; pro validaci kanonického českého JSON je rozhodující `content.state`, které je vyplněno 40/40.
- Záloha `backup.json` obsahuje databázové řádky a v každém z nich vnořený objekt `content`; právě tento objekt je kanonický JSON podle `schema.json`. Předchozí interpretace celé obálky zálohy jako kanonického JSON byla chybná.

**Ověření administrativního zařazení zvláštních případů:**
- Sojovice: ČÚZK uvádí okres 3207 — Mladá Boleslav: https://cuzk.gov.cz/Dokument.aspx?AKCE=META%3ASESTAVA%3AMDR002_XSLT%3AWEBCUZK_ID%3A752169
- Kostelní Hlavno: ČÚZK uvádí okres 3209 — Praha-východ: https://cuzk.gov.cz/Dokument.aspx?AKCE=META%3ASESTAVA%3AMDR002_XSLT%3AWEBCUZK_ID%3A670511
- ČSÚ eviduje poštovní adresy s PSČ 29476 a adresní poštou Kostelní Hlavno v okrese Praha-východ: https://apl2.czso.cz/irso4/buddet.jsp?b=21&budid=453850&hkodcis=52&idob=1003389520&kod=758892&kodcis=52&kodpol=nnnnnn

**Závěr:** administrativní pole kanonického JSON pro všech 40 PSČ jsou vyplněna a kontrola okresu/kraje PASS. Nebyla provedena žádná změna v Supabase, protože hodnoty už byly správně uložené. Není potřeba měnit databázové schéma ani exportní strukturu. Záloha z 2026-11-28 však stále neobsahuje čtyři nově doplněné fakty a jejich mapové body z 2026-11-29; nová záloha zůstává samostatným krokem vyžadujícím výslovný pokyn uživatele.

## 5. Geolokační doplnění všech původních location:null

Podle závazné hierarchie v `prompt_rework.md` a `CONTENT_STANDARD.md` nebyla přesná souřadnice podmínkou. Pokud konkrétní naleziště nebo historický objekt neměl bezpečně doložený bod, byl zvolen skutečný veřejný orientační bod v obci nebo doložený konec historické trasy. Název `location.name` vždy označuje skutečný fyzický bod, nikoli předstírané místo nálezu. Přesnost je označena `approximate` nebo `historical_approximate`; žádný orientační bod není prezentován jako přesné naleziště.

### Vyřešeno při pokračování auditu — původních 7 případů

- **29406/fact_010 — pravěká sídliště při přeložce I/16:** 50.4264542, 15.0295506, Obecní úřad Sukorady, `type=town_hall`, `accuracy=approximate`. Výzkum probíhal v katastru Židněvsi i Sukorad a na obou březích Sukoradské stoky; bod u obecního úřadu Sukorady je pouze veřejný orientační bod pro širší oblast výzkumu, nikoli poloha nalezišť. Zdroj polohy: oficiální stránka obce Sukorady s adresou a GPS.
- **29423/fact_002 — více pravěkých nalezišť v Čisté:** 50.4727617, 14.8443702, Obecní úřad Čistá, `type=town_hall`, `accuracy=approximate`. Jde o veřejný orientační bod v obci, nikoli o jedno archeologické naleziště. Text i všech 7 jazyků upraveny tak, aby tuto skutečnost výslovně vysvětlovaly.
- **29423/fact_008 — železný depot z Plužné:** 50.4742326, 14.8059735, Obecní úřad Plužná, `type=town_hall`, `accuracy=historical_approximate`. Přesné místo objevu není známo; pin pouze orientačně ukazuje Plužnou. Text i všech 7 jazyků upraveny, aby neříkaly, že mapový bod chybí, a jasně odmítaly přesnou lokalizaci nálezu.
- **29423/fact_010 — Mrtvá cesta mezi Plužnou a Čistou:** 50.4686861, 14.845775, kostel sv. Vavřince v Čisté, `type=church`, `accuracy=historical_approximate`. Kostel a hřbitov jsou doloženým cílem historické cesty; pin označuje tento konec, nikoli přesný průběh celé trasy.
- **29423/fact_011 — historické koupaliště v Čisteckém dole:** 50.4727617, 14.8443702, Obecní úřad Čistá, `type=town_hall`, `accuracy=approximate`. Přesná poloha původního koupaliště není spolehlivě určena; bod slouží pouze k orientaci v obci.
- **29425/fact_001 — keltské pohřebiště a další archeologické nálezy v Katusicích:** 50.4453036, 14.7786161, Obecní úřad Katusice, náměstí Budovatelů 4, `type=town_hall`, `accuracy=historical_approximate`. NPÚ popisuje více lokalit v historickém jádru a bývalé cihelně; obecní úřad je orientační bod, nikoli poloha cihelny či hrobů.
- **29448/fact_003 — rozptýlená punčochářská a textilní výroba v Domousnicích:** 50.3942355, 15.1014654, Obecní úřad Domousnice, čp. 19, `type=town_hall`, `accuracy=approximate`. Jednotlivé domácí provozy nejsou lokalizovány; veřejný bod slouží k orientaci v obci.

U všech sedmi faktů je zdroj polohy uložen v `location.source` i v seznamu zdrojů faktu; příslušné zdroje jsou přidány také do `content.sources`. Read-back potvrzuje doplněné body. U 29423 má každý ze sedmi jazyků stále 12/12 faktů; české překlady přesně odpovídají masteru. Záznamy zůstaly ve svých původních stavech a verzi (`validated`/`placeholder`, V1); žádná publikace ani změna statusu nebyla provedena.

- **29301/fact_009 — EVL Bezděčín:** doplněn reprezentativní bod 50.396944, 14.894722 podle publikované souřadnice v tabulce Natura 2000; `type=protected_area`, `accuracy=area_representative`. Identitu, rozlohu 81,1779 ha a předmět ochrany potvrzuje AOPK (ISOP); polygonovou vrstvu poskytuje AOPK. Souřadnice nejsou označeny jako přesný bod hranice ani návštěvnický vstup. Přidán zdroj k faktu i do top-level sources; read-back potvrzen.
- **29425/fact_003 — rodný dům Jana Nepomuka Krouského čp. 12:** vyřešeno přesným adresním bodem usedlosti, nikoli kostela; 50.4466025, 14.7792214, `type=historic_address`, `accuracy=exact`.
- **29428/fact_005 — boží muka na severním okraji Chotětova:** vyřešeno geotagovaným bodem u křižovatky na Bezno a Jizerní Vtelno; 50.3406528, 14.8029056, `type=monument`, `accuracy=exact`.

## 6. Turistická a historická úplnost — ověřené tematické body

- **Zámek Mnichovo Hradiště a setkání tří panovníků v roce 1833 — ověřeno v 29501/fact_001.** Text výslovně jmenuje Františka I., Mikuláše I. a Fridricha Viléma III. a uvádí uzavření Mnichovohradišťské konvence v září 1833.
- **Drábské světničky, Hrada a Klamorna — zahrnuty v 29501/fact_002; Valečov a skalní obydlí — v 29501/fact_003.**
- **Bedřich Smetana a Jabkenice — ověřeno v 29445/fact_001.** Text uvádí posledních devět let skladatelova života, konkrétní opery, cyklus Má vlast a dnešní pobočku Národního muzea.
- **Laurin & Klement a automobilová historie Mladé Boleslavi — ověřeno v 29301/fact_001.** Text uvádí založení dílny roku 1895, přechod od jízdních kol k motocyklům a první automobil Voiturette A z roku 1905; Škoda Muzeum je zasazeno do autentických výrobních hal.
- **Bitva u Mnichova Hradiště 28. 6. 1866 — doplněno jako 29501/fact_019.** Samostatný fakt popisuje útok u Ševčína a Bílé Hlíny, ústup přes Klášter Hradiště nad Jizerou, zapálení mostu u zámku, pruské překročení Jizery a ústup směrem k Bosni a Valečovu. Připojen je pomník na Habru (přesné souřadnice 50.5212167, 14.9426778) a tři zdroje: Vojenský historický ústav, městský Kamelot a Vets.cz. Fact má 619 znaků a překlad do všech 7 jazyků. Původní 29501/fact_004 na Mužském zůstává tematicky oddělený.
- Další osobnosti narozené v Mladé Boleslavi, které byly doplněny: Eva Bosáková, Adina Mandlová, Jan Železný, František Gellner, Jan Konůpek. Kosmonoský Alois Bubák doplněn do 29306.

Významné zdroje pro další práci:

- Vojenský historický ústav: https://www.vhu.cz/zacatek-valky-roku-1866-na-ceskem-bojisti/
- Město Mnichovo Hradiště, Kamelot 03/2016: https://www.mnhradiste.cz/data/stories/dokumenty/kamelot/2016/03_kamelot_2016.pdf
- Český olympijský tým — Eva Bosáková: https://www.olympijskytym.cz/athlete/eva-vechtova
- Český olympijský tým — Jan Železný: https://www.olympijskytym.cz/athlete/jan-zelezny
- Česká divadelní encyklopedie — Adina Mandlová: https://encyklopedie.idu.cz/index.php?Itemid=297&catid=11&id=4089%3Amandlova-adina&lang=cs&option=com_content&view=article
- Biografický slovník českých zemí — František Gellner: https://biography.hiu.cas.cz/wiki/GELLNER_Franti%C5%A1ek_1881-%3F1914
- Biografický slovník českých zemí — Jan Konůpek: https://biography.hiu.cas.cz/wiki/KON%C5%AEPEK_Jan_1883%E2%80%931950
- Biografický slovník českých zemí — Alois Bubák: https://biography.hiu.cas.cz/wiki/BUB%C3%81K_Alois_1824%E2%80%931870

## 7. Výsledek závěrečných kontrol

1. **Individuální sémantická revize překladů dokončena pro všech 328 faktů v rozsahu 40 PSČ.** Kontrola zahrnula všech šest cizojazyčných sad (de/en/es/fr/it/nl), úplnost ID a synchronizaci češtiny; strukturální read-back potvrdil 0 chybějících překladových ID v kterémkoli jazyce.
2. **29501 — překladová struktura i sémantická revize uzavřeny:** 19/19 položek v každém ze 7 jazyků; 19/19 unikátních ID, CS/master mismatch 0; individuálně prověřeno všech 114 cizojazyčných textů.
3. Bitva 28. 6. 1866 je samostatně pokryta v `29501/fact_019`; překlady jsou součástí uzavřené sémantické revize 29501. Tematická duplicita s `fact_004` na Mužském nebyla zjištěna.
4. **Geolokační kontrola všech původně otevřených případů dokončena:** 29301/fact_009, 29425/fact_003, 29428/fact_005 a nově všech sedm případů z oddílu 5. Původních sedm `location:null` má nyní obhajitelné orientační nebo historicky přibližné body; následný samostatný read-back všech 40 PSČ (328 faktů) potvrdil **0 zbývajících `location:null`**. U 29423/fact_002 a fact_008 byly upraveny české texty i všech šest cizojazyčných překladů, aby odpovídaly mapovému řešení.
5. **Deduplikační scan všech 328 faktů uzavřen:** samostatně byly prověřeny oba pracovní bloky (177 + 151 faktů) a následně jejich křížové porovnání. Nebyla nalezena shoda normalizovaných názvů ani přesně shodných normalizovaných českých textů mezi bloky. Opakované zdrojové URL se vztahují ke společným obecním kronikám, územním plánům a souhrnným památkovým studiím; samotné sdílení zdroje není duplicitou, pokud fakt popisuje jiný objekt, událost nebo téma. V tomto průchodu nebyl nalezen žádný přesný duplicitní fakt.
6. **Reklamní scan proveden pro všech 40 PSČ a všech 7 jazyků:** hledání explicitních CTA a komerčních frází (rezervujte/kupte nyní, slevové kódy, speciální nabídky, sledujte nás, subscribe apod.) nevrátilo žádnou shodu. Scan je lexikální kontrola; případné obecné formulace o návštěvě a vstupném se posuzují v sémantické revizi.
7. **Oficiální sídla obsluhujících pošt prověřena pro všech 40 PSČ** proti seznamu pošt České pošty a detailům aktuálních poboček; adresní místa a části obcí byly porovnány s RÚIAN/ČSÚ. `content.city` odpovídá fyzické obci pobočky ve všech 40 záznamech; nebylo nutné měnit žádnou hodnotu `city`, `county` ani `state`. Byly však doplněny čtyři chybějící hodnoty `district` a `district_type=municipal_part`: `29301` Mladá Boleslav II, `29430` Dolní Cetno (obec Niměřice), `29471` Benátky nad Jizerou I a `29479` Střížovice (obec Kropáčova Vrutice). Zbylých 36 hodnot `district:null` je správně, protože adresa pošty leží v hlavní části příslušné obce. Zdroje České pošty a územního členění jsou připojeny k dotčeným záznamům.
8. **Strukturální a enum scan proveden pro všech 40 českých PSČ:** 0 duplicitních ID uvnitř záznamů, 0 chybějících povinných polí u faktů, 0 master textů pod 350 znaků, 0 chybějících překladových ID v kterémkoli ze 7 jazyků, 0 neplatných hodnot `category`, `map_category`, `location.type` a `location.accuracy`. Počty faktů a jazykových sad souhlasí; 29413 byl výslovně ověřen s `country_code='CZ'`, protože v DB existuje i nesouvisející německý záznam se stejným PSČ.
9. **Mapové body — historický a aktuální stav:** před následnou publikací/synchronizací byl v původním průchodu zaznamenán nulový počet bodů pro auditovaný blok. Po výslovném publikování V5 byly do `explorer_map_points` doplněny body podle aktuálního produkčního postupu. Read-back 2026-11-29 potvrdil u 29301 celkem 19 mapových bodů (včetně 3 nových) a u 29501 celkem 20 mapových bodů (včetně 1 nového). V tomto následném kroku nebyly měněny žádné další mapové body.

## 8. Pravidla dokončení

- Neprovádět `data_version=5`, `status=published`, Neon import, backup ani read-only lock bez výslovného navazujícího pokynu uživatele.
- Nezasahovat do existujících platných souřadnic.
- U polohy je `location:null` až poslední možnost: nejprve postupovat podle hierarchie `prompt_rework.md` — přesný bod, zdrojem doložený přibližný bod, reprezentativní bod pro oblast, veřejný orientační bod. `accuracy` musí poctivě vyjadřovat skutečnou přesnost; nikdy nevydávat orientační bod za přesné naleziště. `null` ponechat jen tehdy, když nelze obhájit ani jeden z těchto typů bodu.
- Po dokončení každého PSČ zaznamenat stručný checkpoint: počet faktů, 7 jazyků, opravy, validace, nevyřešené výjimky.
- Pokračovat přesně podle `sequence.json`; nevracet se k již uzavřenému PSČ bez konkrétní vady nebo nového důkazu.

**Další krok:** obsahový audit 293xx–295xx je uzavřen. Všech 40 PSČ má ověřené sídlo pošty, opravené administrativní části, **332 faktů** s úplnými překlady v sedmi jazycích, žádné nevyřešené `location:null`, žádné zjištěné přesné duplicity a čistou strukturální/enum i reklamní kontrolu. Všech 40 záznamů zůstává V5/published. Čtyři nové fakty a jejich mapové body byly doplněny a ověřeny 2026-11-29. Záloha z 2026-11-28 je ověřena pouze pro tehdejší stav 328 faktů/mapových bodů; čtyři nové položky v ní nejsou. Nová záloha ani read-only lock nebyly spuštěny, protože vyžadují výslovný pokyn uživatele. Import do Neonu nebyl součástí tohoto kroku.


## 8. Publikace V5 a ověřená záloha — 2026-11-28

Na výslovný pokyn uživatele byl přesný auditovaný rozsah publikován.

- Rozsah: přesně 40 PSČ uvedených v oddílu 2; pouze `country_code='CZ'`.
- Publikace: všech 40 záznamů má `data_version=5` a `status='published'`.
- Zápisy: 40 samostatných cílených operací, sekvenčně; žádné jiné PSČ ani země nebyly změněny.
- Read-back po publikaci: 40/40 očekávaných PSČ, všechna V5/published, žádné chybějící ani nadbytečné řádky.
- Původní stav při auditu: 22 validated a 18 placeholder; všech 18 placeholder záznamů bylo převedeno na published výhradně na základě výslovného pokynu uživatele a pravidla oddílu 6 promptu.

### 8.1 Dedikovaná zálohovací Edge Function

Vytvořena a nasazena samostatná Supabase Edge Function:

- Slug: `travel-backup-cz-29301-29501-audited`
- Verze: 2
- Stav: ACTIVE
- Rozsah je pevně omezen na explicitní seznam 40 PSČ a `country_code=CZ`.
- Před exportem kontroluje publikaci V5, úplnost seznamu, vazbu mapových bodů a úplnost mapových souřadnic.
- Zahrnuje JSON export, obnovovací SQL a manifest.
- Před nahráním proběhl read-only preview: 40 PSČ, 328 mapových bodů a 1 české validační schéma.

### 8.2 Dropbox — výsledek

**Záloha:** VERIFIED — read-back SHA-256 potvrzen.

Složka:
`/Apps/TRAVEL-Backup-Kalsped/TRAVEL_BACKUP/AUDITED/CZ_AUDIT_MLADABOLESLAVSKO_29301-29501_2026-11-28T19-45-39-214Z/`

Obsah:
- `backup.json` — 40 poštovních záznamů, 328 mapových bodů a 1 validační schéma; 2 917 245 bajtů.
- `restore.sql` — obnovovací SQL pro všechny tři tabulky; 2 621 430 bajtů.
- `manifest.json` — přesný seznam PSČ, počty, SHA-256 hashe, umístění a výsledek validace.

Manifest byl načten zpět z Dropboxu. Potvrzuje:
- `validation.status = VERIFIED`
- `validation.readback_verified = true`
- `validation.all_files_read_back = true`
- shodné SHA-256 před nahráním a po opětovném načtení pro JSON i restore SQL;
- žádný existující soubor nebyl přepsán.

Hash rozsahu:
`060c0c9ccefe80bd18042d13d7aa678809ba4af42adc57e29fb87932565326a6`

Při spuštění zálohovací funkce došlo k timeoutu volajícího SQL požadavku, proto nebylo spuštění opakováno naslepo. Následná kontrola Dropboxu potvrdila vytvořenou složku a všechny tři soubory; manifest byl samostatně načten a ověřen. Záloha je tedy potvrzena podle výsledného stavu Dropboxu, nikoli podle samotného HTTP/SQL požadavku.

**Konečný stav bloku:** OBSAHOVÉ KONTROLY PASS · ADMINISTRATIVNÍ JSON PASS (40/40 county + state; 39× Mladá Boleslav, 1× Praha-východ) · 40/40 PSČ V5/PUBLISHED · 332 FAKTŮ · 332 MAPOVÝCH BODŮ · NOVÁ ZÁLOHA VERIFIED 2026-11-29; původní záloha přesunuta do Dropbox Deleted files.


## 8.3 Nová záloha po doplnění čtyř faktů — 2026-11-29

Původní záloha z 2026-11-28 byla nahrazena novým snapshotem až po úspěšném vytvoření a ověření nové zálohy.

**Nová složka Dropbox:**
`/Apps/TRAVEL-Backup-Kalsped/TRAVEL_BACKUP/AUDITED/CZ_AUDIT_MLADABOLESLAVSKO_29301-29501_2026-11-29T01-12-39-277Z/`

Obsah nové zálohy:
- `backup.json` — 40 poštovních záznamů, 332 mapových bodů a 1 validační schéma; 2 953 474 bajtů.
- `restore.sql` — obnovovací SQL; 2 654 247 bajtů.
- `manifest.json` — přesný rozsah, počty, SHA-256 a výsledek validace; 2 444 bajtů.

**Ověření:**
- Před exportem proběhl read-only preview: 40/40 přesných českých PSČ, 332 mapových bodů, 1 validační schéma.
- Výsledek zálohovací funkce: `BACKUP_AND_READBACK_VERIFIED`.
- `validation.status=VERIFIED`, `readback_verified=true`, `all_three_files_sha256_verified=true`.
- SHA-256 každého ze tří souborů byl porovnán s read-backem z Dropboxu a shoduje se.
- Nový manifest byl samostatně načten zpět z Dropboxu; potvrzuje 40 PSČ, 332 mapových bodů a stejný scope hash `79892fb5826162f47c382400b3e2ee9f2c87afc6d029cbec05ce5973c83434f0`.
- Export obsahuje čtyři nová fakta a jejich mapové body doplněné 2026-11-29.
- Záloha je pouze pro přesný rozsah 40 českých PSČ; žádné databázové zápisy nebyly provedeny.

**Původní záloha odstraněna z aktivní cesty Dropboxu:**
`/Apps/TRAVEL-Backup-Kalsped/TRAVEL_BACKUP/AUDITED/CZ_AUDIT_MLADABOLESLAVSKO_29301-29501_2026-11-28T19-45-39-214Z/`

Dropbox operace `delete` skončila stavem `completed`, položka byla přesunuta do oblasti Deleted files a původní cesta následně vrátila `NOT_FOUND`. Nejde o trvalé vymazání; Dropbox umožňuje obnovu smazaných souborů/složek podle svého retenčního režimu.

**Konečný stav:** 40/40 PSČ V5/published · 332 faktů · 332 mapových bodů · administrativní JSON 40/40 · nová záloha VERIFIED · stará záloha odstraněna z aktivní cesty. Bez read-only locku a bez Neon importu.


## 8.4 Import do Neon Europe Explorer — 2026-11-29

Na výslovný pokyn uživatele byla nová ověřená Dropbox záloha bezpečně přenesena do Neonu.

- Projekt: **Europe Explorer** (dry-rain-69965329), větev **production**, databáze neondb.
- Cílová tabulka: public.czechia_cap_records.
- Zdroj: CZ_AUDIT_MLADABOLESLAVSKO_29301-29501_2026-11-29T01-12-39-277Z/backup.json; SHA-256 8c40b9486ab71cea9278e488e64052e59c1ee2f538374b3636f628f7f2593a99.
- Před importem ověřeno 0 kolizí pro všech 40 PSČ i všech 40 source_record_id.
- Předimportní návratová větev: pre-mladaboleslavsko-import-20261129 (br-restless-dream-bgeggjvi). Větev byla vytvořena před zápisem; Neon odmítl její ochranu kvůli dosaženému limitu chráněných větví účtu. Větev proto zůstává nechráněná, ale zachovaná.
- Import proběhl insert-only v 8 dávkách po 5 řádcích, s ON CONFLICT DO NOTHING; žádné existující řádky nebyly aktualizovány ani mazány.
- Mapové body se v Neon schématu neukládají do samostatné tabulky: všech 332 geografických poloh je obsaženo přímo v record.facts[].location. Samostatná tabulka explorer_map_points ani tabulka validačních schémat v cílové databázi neexistuje; validační schéma zůstává spravováno ve zdrojovém projektu.

**Výsledek read-backu Production:**
- 40/40 PSČ vloženo a publikováno; 40/40 content_version=5.
- 40/40 unikátních PSČ; 0 konfliktů.
- 332/332 faktů a 332/332 geograficky lokalizovaných faktů.
- Každý ze 7 jazyků (cs, de, en, es, fr, it, nl) obsahuje 332/332 překladových položek.
- Správní údaje county a state jsou vyplněny u 40/40 záznamů.
- Hluboké porovnání JSONB proti zdrojovému backup.json: **40/40 přesná shoda, 0 rozdílů**; shodují se také source_record_id, stav a verze obsahu.

**Konečný stav:** BACKUP VERIFIED · NEON PRODUCTION IMPORT VERIFIED · 40/40 V5/PUBLISHED · 332 FAKTŮ · 332 POLOH · 7 JAZYKŮ · JSONB READ-BACK 40/40 PASS.
