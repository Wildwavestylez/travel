# Finální audit slovenských PSČ 911xx–914xx

**Stav auditu: ROZPRACOVÁNO – bez publikace do produkce**  
**Rozsah:** přesně 26 geografických PSČ zadaných pro tento audit.  
**Zdrojová větev:** GitHub `main`; žádné zápisy do Neon ani Supabase.

## Inventář

`91101, 91105, 91106, 91108, 91303, 91304, 91305, 91307, 91308, 91311, 91321, 91322, 91323, 91324, 91325, 91326, 91331, 91332, 91333, 91336, 91338, 91401, 91441, 91442, 91443, 91451`

- Počet záznamů: **26**
- Počáteční stav: **26 validated, 0 published, 0 placeholder**
- Stav po dosavadních opravách: **26 validated, 0 published, 0 placeholder**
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

Po aplikaci metodiky z promptů zůstává pouze **1 fakt s `location: null`**. Celkem bylo doplněno 36 obhajitelných mapových poloh; zbylý bod je ponechán null, protože pro relevantní část chráněného vodního toku nebyl nalezen dostatečně přesný a obhajitelný bod uvnitř PSČ 91332.

| PSČ | Fakta bez polohy |
|---|---|
| 91332 | fact_003 – Prírodná pamiatka Súčanka |

### Doplnění 36 mapových poloh podle prompt metodiky

Po načtení pravidel pro práci s `null` byly doplněny následující polohy. Každý bod má samostatný zdroj v `facts[].location.source`; orientační body nejsou vydávány za přesnou polohu historického objektu.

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
| 91336 | fact_003 |
| 91338 | fact_008, fact_012 |
| 91401 | fact_002, fact_008, fact_010, fact_011 |
| 91441 | fact_004, fact_006, fact_007, fact_010, fact_014 |
| 91443 | fact_010 |

U historických míst s neznámou přesnou polohou byly použity veřejné orientační body v příslušné místní části a `historical_approximate`. U chráněných území a širších krajinných témat byly použity body v území nebo jeho doložené orientační body s odpovídající přesností. Například PP Petrová má orientační bod Rubanica, rezervace Bindárka má bod přímo v mapovaném chráněném území a NPP Lánce je orientována přes vrchol Baské. Původní `null` nebyl nahrazován automaticky reprezentativním bodem PSČ.

### 2. Křížové přiřazení a možné duplicity k dořešení

- **91336 fact_003 × 91338 fact_009:** obě fakta popisují lesní železnici Trenčín–Selec z roku 1912. V 91336 je železnice sloučena s příběhem vodního kola; v 91338 má vlastní fakt. Jde o potvrzené překrytí stejného železničního příběhu. Je třeba rozhodnout, zda se fakt v 91336 zúží pouze na vodní kolo, nebo se odstraní jako duplicitní/nízkoprioritní celek. Zatím bez změny.
- **91325 fact_003 × 91333 fact_003:** Michal Rešetka je popsán v obou záznamech. Lokální vazby jsou odlišné (rodiště a připomínka v Bobotě versus hlavní působení a hrob v Horné Súči), ale texty se biograficky překrývají. Vyžaduje se redakční rozdělení příběhu, nikoli automatické smazání.
- **91336 fact_003 × 91338 fact_009:** oficiální obecní zdroj potvrzuje, že jde o tutéž lesní železnici Trenčín–Selec, která vedla přes Selec i Soblahov. V 91336 je navíc zmíněn vodní mlýn; rozhodnout, zda fakt rozdělit a ponechat pouze mlýn, nebo odstranit jako nízkoprioritní překryv. Zatím bez změny.
- **91101 fact_012 × 91338 fact_015:** nejde o stejnou polohu. Cintorín hrdinov je pohřebiště; Memento je památník v místě poprav v Dušově dolině. Obě fakta mohou zůstat samostatná.

### 3. Zbývající auditní kontroly

- Zbývá jediná null poloha: 91332 fact_003 (PP Súčanka). Jde o chráněný liniový vodní tok; bez spolehlivě ověřeného bodu na relevantním úseku v rámci PSČ 91332 zůstává null. Nepoužívat náhodný bod v centru obce ani bod z jiné části toku.
- Dokončit cílenou kontrolu geografického PSČ, reprezentativní obce a administrativních polí proti příslušným slovenským autoritám.
- Při doplňování poloh byla dodržena hierarchie: přesný objekt/přírodní prvek → bod reprezentující rozšířené území → veřejný orientační bod v příslušné místní části pro historicky neurčitá místa. U orientačních bodů je použita `historical_approximate` nebo `approximate`; plošná území mají `area_representative`. Nebyly domýšleny souřadnice archeologických sond, zaniklých objektů ani liniových toků.
- Dokončit obsahovou jazykovou kontrolu skutečného prose textu ve všech sedmi jazycích, zejména čeština/slovenština a případné zbytky češtiny či slovenštiny v překladech. Strukturální shoda ID sama o sobě jazykovou správnost nedokazuje.
- Po uzavření všech otevřených bodů znovu vyhodnotit každý záznam. Do té doby zůstává všech 26 záznamů ve stavu `validated`.

## Produkce a verze

- GitHub archiv: opravy uvedené výše byly zapsány a ověřeny.
- Neon: žádné zápisy ani produkční ověření nebyly provedeny.
- Supabase: nepoužito.
- `status` nebyl změněn na `published`.
- `data_version` nebyl doplněn ani změněn.
- Další krok: dokončit null polohy a vyřešit dvě překryvná témata, poté pokračovat v jazykové a geografické validaci.
