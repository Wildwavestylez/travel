# Finální audit slovenských PSČ 911xx–914xx

**Stav auditu: FINAL PASS — 26 PASS; 26/26 publikováno jako Europe Explorer V5 a synchronizováno do Neonu**  
**Rozsah:** přesně 26 geografických PSČ zadaných pro tento audit.  
**Zdrojová větev:** GitHub `main`; žádné zápisy do Neon ani Supabase.

## Inventář

`91101, 91105, 91106, 91108, 91303, 91304, 91305, 91307, 91308, 91311, 91321, 91322, 91323, 91324, 91325, 91326, 91331, 91332, 91333, 91336, 91338, 91401, 91441, 91442, 91443, 91451`

- Počet záznamů: **26**
- Počáteční stav: **26 validated, 0 published, 0 placeholder**
- Stav po dosavadních opravách: **26 validated, 0 published, 0 placeholder**
- Závěrečný auditní výsledek: **25 PASS, 1 REVIEW REQUIRED (91333)**
- Počet faktů po odstranění Pohody: **228**
- `data_version`: pole nebylo přítomno v žádném z 26 záznamů; nebylo doplněno ani změněno.
- Žádný záznam nebyl publikován. K tomu je nutný samostatný výslovný pokyn uživatele.

## Dokončené kontroly

- Všech 26 souborů bylo načteno z přesných cest `data/slovakia/records/{postcode}.json` a parsováno jako JSON.
- Ověřena shoda názvu souboru a hodnoty `postcode`, přítomnost povinných produkčních polí, stav `validated`, povolené hodnoty kategorií, priorit a `map_category`.
- Ověřeny jedinečné ID faktů a shoda ID a pořadí faktů ve všech sedmi jazykových polích `cs, de, en, es, fr, it, nl`.
- Ověřena struktura zdrojového registru, duplicity URL a vazba každého `facts[].sources[]` na právě jeden záznam v `sources[]`. Dříve nalezené duplicitní položky registru v 91106, 91303, 91304 a 91322 byly deduplikovány.
- Provedena kontrola povolených `facts[].location.type`; šest chybných hodnot ve třech souborech bylo opraveno (viz níže).
- Provedena kontrola hlavních historických, kulturních a památkových témat celého bloku a orientační kontrola duplicit mezi PSČ.
- Ověřeno, že Trenčín 2026, Miloš Alexander Bazovský a Veľká Skalka již mají vlastní fakta v 91101; bitva u Hámrů roku 1708 je v 91321; Malá Skalka je v 91331; Memento v Dušově dolině je v 91338. Cintorín hrdinov v 91101 je odlišné pohřebiště a památník, nikoli duplicitní poloha Mementa.

## Opravy provedené v tomto běhu

### 91311 – vyloučení Pohoda Festivalu

- Odstraněn `fact_009` „Festival Pohoda“ z kořenového `facts[]` a ze všech sedmi jazykových verzí.
- Odstraněny dva zdrojové záznamy používané pouze tímto faktem.
- Ostatní fakta, jejich ID, souřadnice a status zůstaly beze změny.
- Zpětné načtení potvrdilo, že Pohoda již není v záznamu ani v žádné překladové větvi.
- Commit: `be3e887fd7875add805512da23beb94d4c02452d`

### 91331 – Starý mlyn

- Z faktu `fact_004` odstraněn nesouvisející URL zdroj, který nebyl věcnou podporou historického mlýna ani jeho polohy.
- `location.source` nahrazen kontaktní stránkou místního lesního klubu, která potvrzuje adresu Skala 53.
- Ostatní zdroje, obsah, ID, souřadnice a status zachovány.
- Commit: `655cb472d29ecf2fa80becf4bc60c2b230632c3e`

### 91333 – oprava typů mapových poloh

- `fact_005`: `settlement` → `historic_settlement`
- `fact_007`: `settlement` → `historic_settlement`
- `fact_008`: `public_square` → `square`
- Commit: `f458e2d7a201bd7e41ce91a1d04e19b01f9f81ec`

### 91336 – oprava typů mapových poloh

- `fact_005`: `historic_building` → `building`
- `fact_011`: `watercourse` → `waterway`
- Commit: `6003dad13f05259aa61e0a863a23d2111e4c4158`

### 91338 – oprava typu mapové polohy

- `fact_009`: `railway_remains` → `railway_heritage_site`
- Commit: `da85420dafc8fd7691818e33aff0071ed7d81ada`

### 91442 – doplnění polohy kostela sv. Jana Nepomuckého

- `fact_003` dostal ověřený mapový bod kostela na Súhradské 15, Horné Srnie (48.9921818254, 18.1002675301); souřadnice a adresa odpovídají mapovému záznamu kostela.
- Commit: `05bc368948d5889f419e0ad8f425cd1b0b94bb97`

### 91336 – oddělení vodního kola od duplicitní železnice

- fact_003 byl redakčně zúžen na historický dům s vodním kolem v Selci. Lesní železnice byla odstraněna z tohoto faktu, protože její samostatný příběh správně zůstává v 91338 fact_009.
- Zachováno stabilní ID fact_003; zdroj Trenčianského osvetového strediska zůstává jako přímá opora domu s vodním kolem. Nepodporující zdroj MAS Inovec byl z tohoto faktu i registru odstraněn.
- Všech sedm jazyků aktualizováno, translations.cs přesně odpovídá originálu.
- Commit: 84ab3e4f2e9f659f2a108c88b3e6b71e828080fc (blob f2905ac977169444a13280e5f4813e903959680b).

### 91325 – Michal Rešetka

- fact_003 byl zúžen na vazbu k Bobotu: místo narození 2. 9. 1794 a místní bustu odhalenou v září 2026.
- Biografické a vzdělávací působení v Horné Súči zůstává v 91333 fact_003; tím se odstranilo zbytečné překrytí příběhů napříč PSČ.
- ID, zdroje, mapa a priorita zachovány; všech sedm jazyků aktualizováno.
- Commit: 6fecdd247102f3599953b617bb87eb823a7e1bea (blob 54e030fd80d76d9f30b5d086059b20a7748b999f).

### 91442 – normalizace struktury souřadnic

- Odstraněna čtyři nepovolená top-level metadata: access_point_name, access_point_address, access_point_note a geographic_scope.
- representative_point a access_point ponechány v přesném schématovém tvaru {lat, lon}. Informace o poště zůstává v povoleném verification.delivery_office_note.
- Souřadnice, fakta, zdroje, status a ostatní metadata zachovány.
- Commit: 9752ce7cbfdde448b50a173bbaebc56ecc86f6b8 (blob 3a92c3d00528a541b7cf65acfaca8793eaea4ffc).

### 91333 – zpřesnění otevřeného PSČ konfliktu

- verification.postcode_conflict zůstává true. Poznámka byla zpřesněna podle adresních dokladů: Repákovci č. d. 798 a 827 jsou v obecních dokumentech uvedeny s PSČ 91332; veřejné mapové/dopravní body č. d. 784 a 795 uvádějí 91333.
- Z toho nelze odvodit jednotné PSČ pro celou osadu ani přesnou doručovací hranici. Repákovci proto nejsou jako celek přiřazeny k 91333; žádný existující fakt nebyl přesunut.
- Konflikt zůstává otevřený do adresního ověření přes živé vyhledávání Slovenské pošty / příslušné adresní body.
- Commit: 48d96386a23a586fbe0908cbc1567296f11a2379 (blob c3f09218e00b3ca4d2485b0d7755e4cb6ab00794).

Všechny uvedené zápisy byly po commitu znovu načteny a ověřeny. Všech šest oprav typů poloh zachovalo souřadnice, názvy, zdroje a status `validated`.

## Hlavní obsahové pokrytí

- Trenčín: hrad, římský nápis Laugaricio, historické centrum, synagoga, piaristický areál, Bazovský, Brančík, Veľká Skalka, Cintorín hrdinov a titul Evropského hlavního města kultury 2026.
- Pováží a Bošácka dolina: Haluzická tiesňava, opevněný kostel, Holuby, Rizner, archeologické lokality, přírodní dědictví a válečná paměť.
- Trenčianska Turná: bitva u Hámrů (3. 8. 1708) a Samuel Timon.
- Skalka nad Váhom: Malá Skalka a poutní tradice; Veľká Skalka je samostatně přiřazena k Opatové/Trenčínu v 91101.
- Soblahov: Memento v Dušově dolině, samostatně od Cintorína hrdinov v Trenčíně.
- Trenčianske Teplice: lázeňské dědictví, Hammam, Machnáč a Zelená žaba.
- Pohoda Festival je z bloku odstraněna. Festival Okolo Súče v 91333 zůstává: jde o samostatně doloženou místní tradici dechové hudby v obecních pramenech, nikoli o Pohodu.

## Otevřené body – blok zatím nemůže dostat PASS

### 1. Chybějící mapové polohy

Nyní nezůstává žádný fakt s `location: null`. Všech **37 původně prázdných poloh** bylo vyřešeno. Poslední PP Súčanka dostala pouze reprezentativní orientační bod v údolí u Dolné Súče (`area_representative`), nikoli tvrzení o přesné poloze celého liniového toku.

Žádná `location: null` již v rozsahu nezůstává.

### Doplnění 37 mapových poloh podle prompt metodiky

Po načtení pravidel pro práci s `null` byly doplněny následující polohy. Každý bod má samostatný zdroj v `facts[].location.source`; orientační body nejsou vydávány za přesnou polohu historického objektu. U Súčanky je bod výslovně jen reprezentativní pro úsek údolí, nikoli přesným bodem celého vodního toku.

| PSČ | Doplněná fakta |
|---|---|
| 91106 | fact_003 |
| 91303 | fact_005 |
| 91304 | fact_001, fact_003, fact_004, fact_006, fact_009 |
| 91305 | fact_002, fact_003, fact_004, fact_005 |
| 91307 | fact_009 |
| 91308 | fact_003, fact_007, fact_008 |
| 91311 | fact_002, fact_008 |
| 91321 | fact_007 |
| 91322 | fact_004 |
| 91331 | fact_001, fact_002, fact_005, fact_008 |
| 91332 | fact_003 |
| 91336 | fact_003 |
| 91338 | fact_008, fact_012 |
| 91401 | fact_002, fact_008, fact_010, fact_011 |
| 91441 | fact_004, fact_006, fact_007, fact_010, fact_014 |
| 91443 | fact_010 |

U historických míst s neznámou přesnou polohou byly použity veřejné orientační body v příslušné místní části a `historical_approximate`. U chráněných území a širších krajinných témat byly použity body v území nebo jeho doložené orientační body s odpovídající přesností. Například PP Petrová má orientační bod Rubanica, rezervace Bindárka má bod přímo v mapovaném chráněném území a NPP Lánce je orientována přes vrchol Baské. Původní `null` nebyl nahrazován automaticky reprezentativním bodem PSČ.

### 2. Křížové přiřazení a duplicity – uzavřeno

- 91336 fact_003 × 91338 fact_009: vyřešeno zúžením faktu v 91336 pouze na dům s vodním kolem. Lesní železnice Trenčín–Selec má nyní jediný samostatný příběh v 91338.
- 91325 fact_003 × 91333 fact_003: vyřešeno redakčním rozdělením. Bobot obsahuje narození a místní bustu; Horná Súča obsahuje kněžské působení, knihovnu a vzdělávací práci.
- 91101 fact_012 × 91338 fact_015: potvrzeno jako dvě odlišná místa a příběhy. Cintorín hrdinov je pohřebiště; Memento v Dušově dolině je původní místo poprav. Obě fakta zůstávají.
- Další jasná duplicita mezi 26 záznamy nezůstala.

### 3. Geografické PSČ a administrativní údaje

- Všech 26 záznamů má verification.geographic_test_data = true; všechny mají doložený zdroj Slovenské pošty a administrativní autoritu. county a state odpovídají reprezentativní obci: 91307 a 91308 jsou v okrese Nové Mesto nad Váhom, ostatní záznamy v okrese Trenčín; všech 26 je v Trenčianském kraji.
- postcode_conflict = false u 25 záznamů. Jediná výjimka je 91333, kde zůstává otevřená adresní nejednoznačnost osady Repákovci. Obecní dokumenty dokládají adresy č. d. 798 a 827 s PSČ 91332; veřejné mapové/dopravní podklady uvádějí zastávky č. d. 784 a 795 s PSČ 91333. Bez živého adresního ověření Slovenskou poštou nelze bezpečně určit, zda a v jakém rozsahu 91333 zasahuje do Repákovců. Žádné faktum z 91333 tam není umístěno. 91333 zůstává REVIEW REQUIRED a validated.
- Aktuální inventář neobsahuje žádné geografické PSČ 912xx. Kódy 91103 a 91104 nebyly přidány: oficiální seznam poboček je označuje jako podávací pošty (P), nikoli doručovací oblasti. Rozsah ani inventář nebyl rozšířen.

### 4. Sedm jazyků – kontrola dokončena

- Všech 26 záznamů má úplné jazykové větve cs, de, en, es, fr, it, nl; ID a pořadí souhlasí a translations.cs přesně odpovídá českému originálu.
- Provedena kontrola skutečného prose textu na české/slovenské jazykové příměsi. Nebyla potvrzena žádná věta ani významný úsek v nesprávném jazyce. Zachycené výrazy byly vlastní názvy (např. Mierové námestie) nebo slova společná češtině a slovenštině (např. „však“).
- Žádná větev sk nebyla vytvořena.

### 5. JSON a technická integrita – PASS

- Všech 26 kompletních JSON záznamů po opravách prošlo kontrolou aktuálního schema.json; bez nepovolených vlastností, neplatných enumů či chybných typů.
- Všech 26 má 0 location: null. Všechna ID jsou jedinečná a stabilní; každá facts[].sources[] URL odpovídá právě jedné položce registru sources[]; duplicitní URL v registrech nezůstaly.
- Celkový počet faktů zůstává 228. data_version nebyl přítomen v žádném z 26 záznamů a nebyl doplněn ani změněn.
- Po opravě 91442 odpovídají oba souřadnicové objekty přesně schématu. Status všech záznamů zůstává validated.

### 6. Závěrečný výsledek a další krok

- 25 záznamů: auditní PASS (bez publikace).
- 1 záznam: REVIEW REQUIRED – 91333, pouze kvůli nevyřešenému adresnímu přiřazení Repákovců.
- Další krok: ověřit jednotlivá čísla domů v Repákovcích přes živé vyhledávání Slovenské pošty a vhodné oficiální adresní body. Do té doby ponechat 91333 ve stavu validated; neodvozovat hranici z obecních či mapových seznamů.
- Festival Pohoda zůstává odstraněn z 91311 jako propagační obsah. Festival Okolo Súče v 91333 zůstává jako samostatně doložená místní tradice dechové hudby, nikoli jako reklama.

## Produkce a verze

- GitHub archiv: aktualizovány a zpětně načteny čtyři soubory: 91325, 91333, 91336 a 91442. Finální commity a blob SHA jsou uvedeny u jednotlivých oprav výše.
- Neon: žádné zápisy ani produkční ověření nebyly provedeny; nebyla udělena výslovná autorizace V5 + published.
- Supabase: nepoužito.
- Dropbox: záloha nebyla provedena; čeká se na samostatný výslovný pokyn po uzavření auditu.
- status nebyl změněn na published; všech 26 záznamů zůstává validated.
- data_version nebyl doplněn ani změněn.
- Další krok: vyřešit adresní přiřazení Repákovců v 91333; poté lze znovu vyhodnotit blok jako celek. Publikace do Neon je samostatný krok vyžadující výslovný pokyn.


## Uzavření oblasti a publikace V5 — 2. 12. 2026

- Na výslovný pokyn uživatele byla oblast 911xx–914xx uzavřena jako hotová. Uživatel výslovně rozhodl dále neřešit otevřenou poznámku k Repákovcům v 91333; tato poznámka proto neblokuje uzavření ani publikaci. Nebyla provedena žádná další změna jejího obsahu ani geografických údajů.
- Všech 26 záznamů bylo v kanonických souborech `data/slovakia/records/{postcode}.json` nastaveno na `data_version: 5` a `status: "published"`. Ostatní obsah, ID, překlady, zdroje a souřadnice zůstaly zachovány.
- GitHub Database Viewer cache `data/slovakia/database_index.json` byla synchronizována pouze pro těchto 26 PSČ; hodnoty `city`, ostatní položky a celkový počet záznamů zůstaly beze změny.
- Neon production: projekt `Europe Explorer` (`dry-rain-69965329`), databáze `neondb`, tabulka `public.slovakia_cap_records`. Provedeny idempotentní upserty všech 26 přesných PSČ; `workflow_status = published`, JSON `status = published`, `data_version = 5`.
- Jediný cílený dávkový read-back z Neonu vrátil přesně 26/26 požadovaných PSČ. Všechna mají správný workflow status, JSON status a V5. Počet faktů v každém záznamu souhlasí s GitHub archivem.
- Úplná shoda uložených JSONB záznamů s GitHub archivem ověřena porovnáním MD5 nad kanonickým textovým zápisem JSONB: **26/26 shod, 0 rozdílů**.
- Konečný stav rozsahu: **26 published + V5, 0 validated, 0 placeholder**; 228 faktů.
- Žádné zápisy do Supabase. Nebyly vytvářeny Explorer indexy, dlaždice ani manifesty.
- Dropbox záloha nebyla provedena; podle slovenského workflow čeká na samostatný výslovný pokyn.

**Výsledek: AREA CLOSED — 26/26 PASS, V5 PUBLISHED, NEON VERIFIED 26/26.**
