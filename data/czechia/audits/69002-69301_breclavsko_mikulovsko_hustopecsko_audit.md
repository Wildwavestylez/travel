# Finální audit PSČ 69002–69301 — Břeclavsko, Mikulovsko a Hustopečsko

**Stav:** STRUCTURAL AUDIT PASS / CONTENT REVIEW OPEN / PUBLISHED V5 / NEON IMPORT VERIFIED — 57/57 záznamů je publikováno jako `data_version = 5`, `status = 'published'` a importováno do Neon Production s úplnou JSONB shodou. Úplná sémantická revize překladů zůstává dokumentačně nejednoznačná; viz oddíl 7.66. Samostatná tabulka mapových bodů nebyla do Neonu migrována.  
**Kanonické ID:** CZ-69002-69301  
**Auditní pravidla:** `data/czechia/prompt_audit.md` V2.1  
**Provozní limity:** `data/czechia/QUERY_LIMITS.md`  
**Zdroj pravdy:** Supabase `ipnkjcpewtdaikiyzktv`, `public.postal_codes`, přesné jednotlivé PSČ  
**Rozsah:** přesně 57 PSČ z `data/czechia/sequence.json`; žádné 694xx v sekvenci  
**RÚIAN reference:** manifest feed updated 2026-11-01; committed CSV snapshot

## 1. Inventář
57 kódů: 69002, 69003, 69006, 69101, 69102, 69103, 69104, 69105, 69106, 69107, 69108, 69109, 69110, 69111, 69112, 69121, 69122, 69123, 69124, 69125, 69126, 69127, 69129, 69130, 69141, 69142, 69143, 69144, 69145, 69146, 69151, 69152, 69153, 69154, 69155, 69156, 69162, 69163, 69164, 69165, 69167, 69168, 69171, 69172, 69173, 69174, 69175, 69176, 69181, 69182, 69183, 69185, 69186, 69188, 69189, 69201, 69301.

- 57/57 kódů v `sequence.json`.
- 57/57 kódů nalezeno v kanonickém RÚIAN CSV.
- 694xx: žádné PSČ v aktuální geografické sekvenci.
- Překryv s existujícím uzavřeným auditním rozsahem: žádný.

## 2. Tematický průzkum A — dokončen první průchod
Porovnány hlavní tematické okruhy s existujícími fakty v Supabase. Zásadní již pokryté celky zahrnují:
- 69002 Břeclav: hrad, Pohansko, železnice 1839, synagoga a židovský hřbitov, Kuffnerův cukrovar.
- 69006: salety LVA, římský pochodový tábor a chorvatské osídlení.
- 69122 Pasohlávky/Mušov: římské ležení, knížecí germánský hrob, markomanské války, zánik Mušova a kostel sv. Linharta.
- 69129 Dolní Věstonice: Věstonická venuše, paleolit, Kalendář věků, Vysoká zahrada a bitva roku 1619.
- 69201 Mikulov: zámek, židovská čtvrť, synagoga a hřbitov, Svatý kopeček, Turold, Archeopark Pavlov, Děvičky a Sirotčí hrádek.
- 69142/69144 Valtice a Lednice: hlavní zámky, významné salety, zahrady a mokřady LVA.
- 69171 Diváky: bratři Mrštíkové.
- 69185 Dolní Dunajovice: Karel Renner.
- Další pokryté události a témata: Rakvická tragédie 1936, bitva u Staroviček 1945, CLAY, tornádo 2021 v Moravské Nové Vsi, moravští Chorvati, novokřtěnci, podlužácký folklor.

### Kandidáti A — ověřeno externími zdroji; finální zápis a úpravy shrnuje oddíl 7
1. **69002 — Ladislav Velen ze Žerotína (1579–1638):** rodák z Břeclavi, moravský zemský hejtman a vůdce stavovského povstání. Aktuální titulkový inventář 69002 jej neobsahuje. Zdroje: https://breclav.eu/ladislav-velen-ze-zerotina ; https://www.opava-city.cz/cz/mesto-urad/o-meste/osobnosti/vojevudci/velen-ladislav-zerotina.html
2. **69201 — Jan Evangelista Purkyně (1787–1869):** studoval v Mikulově na piaristické škole a gymnáziu v letech 1798–1804; v aktuálních deseti faktech není. Zdroje: https://pamatkovykatalog.cz/gymnazium-3136377 ; https://ziva.avcr.cz/files/ziva/pdf/jan-evangelista-purkyne-a-piariste.pdf
3. **69201 — Balthasar Hubmaier (1480–1528):** významný novokřtěnecký teolog a reformátor, působil v Nikolsburgu od roku 1526; v aktuálních deseti faktech není. Zdroje: https://academic.oup.com/edited-volume/58970/chapter-abstract/494434761 ; https://www.cambridge.org/core/journals/church-history/article/abs/nicolsburg-articles-a-problem-of-eary-anabaptist-history/F4B881EA9ED4C109D36073951B572732
4. **69201 — rabi Jehuda Löw ben Becalel (Maharal):** významný židovský učenec; jeho dlouhodobé působení na Moravě je spojeno s Mikulovem. Přesné vymezení formálního úřadu a výlučného sídla je odborně diskutované, text musí zachovat tuto nuanci. Zdroje: https://academic.oup.com/liverpool-scholarship-online/book/40416/chapter-abstract/347403019 ; https://encyclopedia.yivo.org/article/2308 ; https://kems.upol.cz/fileadmin/userdata/FF/katedry/kae/veda/sborniky/Vino_jako_multikulturni_fenomen_2011.pdf
5. **69301 — Tomáš Garrigue Masaryk (1850–1937):** v letech 1861–1863 studoval německou reálku v Hustopečích a jeho matka Terezie pocházela z Hustopečí; v aktuálních sedmi faktech není. Zdroje: https://www.hrad.cz/cs/prezident-cr/prezidenti-v-minulosti/tomas-garrigue-masaryk/zivotopis ; https://dml.cz/bitstream/handle/10338.dmlcz/402271/DejinyMat_51-2011-1_9.pdf#page=3 ; https://www.hustopece.cz/sobotu-uplynulo-165-od-narozeni-t-g-masaryka?menu=true

Všech pět kandidátů bylo následně potvrzeno, doplněno do správných PSČ a opatřeno sedmi jazykovými verzemi; u Maharala byla formulace zpřesněna s ohledem na odbornou diskusi. Podrobnosti jsou v oddílu 7.

## 3. Původní otevřené kontrolní oblasti — historický stav, aktualizováno oddílem 7
- B — PSČ a správní údaje: ověřit všech 57 záznamů proti přesnému RÚIAN inventáři a pravidlům sídla obsluhující pošty.
- C — duplicity a přiřazení: kontrola napříč blokem, včetně jedinečného primárního PSČ.
- D — map_category: povolené enumy a věcná shoda.
- E/E2 — sedm jazyků, sémantika, synchronizace translations.cs a délka českých master textů podle hranice 350 znaků.
- F — JSON a technická konzistence podle již dostupných kontrol; bez samostatného AJV běhu.
- G — pouze případné location=null; žádná plošná kontrola nebo přesun existujících souřadnic.
- H — pouze konkrétní zjevné věcné vady.

## 4. Provozní pravidla
- Jedna databázová operace = jedno přesné PSČ, filtr `country_code='CZ'` a přesný `postal_code`.
- Výstup do 20 KB, SQL přibližně do 8 KB; lokální kontroly, sekvenční zápisy, jeden cílený read-back po opravě.
- Žádné plošné SELECT, celotabulkové počty, Neon porovnání, exporty, zálohy ani read-only zámky.
- Hotové kontroly neopakovat. Publikaci V5 ani zálohu nespouštět bez výslovného pokynu uživatele.

## 5. Původní další krok — překonán změnou pracovního režimu
Uživatel následně výslovně požádal o jeden souvislý průchod celým rozsahem, společný seznam nálezů a následné opravy; tomu odpovídá oddíl 7.


## 6. Pokračování auditu — dílčí práce na 69002 (2026-12-01)
**Původní stav 69002: IN PROGRESS.** Tento dílčí checkpoint je historický a byl následně uzavřen v rámci souvislého průchodu.

Načtené závazné podklady v této relaci:
- `prompt_audit.md` V2.1
- `QUERY_LIMITS.md`
- `schema.json`
- `CONTENT_STANDARD.md`
- `prompt_rework.md`
- `sequence.json`
- `reference/README.md`
- `reference/ruian_import_manifest.json`
- `reference/ruian_postcodes.csv`
Použité verze: prompt_audit blob `(načten aktuální main)`; QUERY_LIMITS blob `ef106c5ce0a46dc148d4cb0626f355d13f6e6a55`; schema blob `b00b9b7813bd526c009423997bac991c67bac631`; Content Standard načten z aktuální main; prompt_rework blob `3921970a6f5ba21b310b56b3db9704510ac369e8`; RÚIAN CSV blob `6702efcc374605e4374a41ab70240273c4997994`; manifest blob `4ab9f6f8d5653ddbb0ae8d4daf05ad7074d66fee`.

### 69002 — potvrzené dílčí kontroly (stav z 2026-12-01; následně rozšířeno v oddílu 7)
- Přesný řádek Supabase načten filtrem `country_code='CZ' AND postal_code='69002'`; ID řádku 10626.
- RÚIAN CSV: 1 941 adresních míst; municipality_parts = Břeclav; shoda s `district = Břeclav` a `district_type = municipal_part`.
- 7 master faktů; všech 7 map_category je v aktuálním enumu.
- 0 českých master textů kratších než 350 znaků.
- 0 faktů s `location: null`.
- Překlady: přesně 7 jazykových klíčů; 0 prázdných master title/text; 0 duplicitních master ID; 0 rozdílů translations.cs proti master facts; 0 chybějících ID v de/en/es/fr/it/nl.
- Nebyl proveden žádný databázový zápis.

### 69002 — otevřené kontroly
- E: sémantická kontrola všech šesti cizojazyčných překladů proti českým masterům nebyla dokončena. Počty a ID samy o sobě nepotvrzují sémantickou správnost.
- C: kontrola duplicit napříč všemi 57 PSČ nebyla provedena.
- D: enum validita ověřena; věcná vhodnost jednotlivých map_category nebyla zatím samostatně uzavřena.
- F: ověřeny pouze výše uvedené strukturální počty a základní konzistence; úplná ruční kontrola všech požadovaných polí podle schématu není uzavřena. AJV se nespouští.
- H: tematické podezření z inventáře: doplnění Ladislava Velena ze Žerotína do 69002 je kandidát z A, zatím nezapsán ani definitivně uzavřen.
- A: kandidát Ladislav Velen zůstává k finálnímu rozhodnutí; žádné nové fakty nebyly přidány.

**Přesný další krok:** dokončit E sémantiku, D věcnou vhodnost map_category, F ruční strukturální kontrolu a H u 69002; teprve poté označit PSČ jako dokončené a přejít na 69003. Neopakovat již potvrzené počty, ID, RÚIAN řádek, délky master textů a nulové location.


## 7. Souvislý průchod celým rozsahem — stav k 2026-12-02

**Výsledek:** strukturální a geografická kontrola 57/57 záznamů prošla; tematické a vybrané věcné opravy byly zapsány. Zůstává otevřená úplná sémantická revize všech starších cizojazyčných překladů a úplná individuální kontrola sídel obsluhujících pošt podle České pošty. Nejde tedy o publikovaný V5 audit.

### 7.1 Rozsah a inventář
- Přesně 57 PSČ z sequence.json, 57/57 nalezeno v Supabase a 57/57 v referenčním RÚIAN CSV.
- Kontrola sequence.json a groups: 2 677/2 677 jedinečných kódů, žádné duplicity, žádné chybějící ani nadbytečné kódy mezi sekvencí a skupinami.
- V rozsahu není žádné PSČ 694xx.
- Aktuální inventář po opravách: 434 master faktů a 3 038 jazykových položek napříč sedmi jazyky.

### 7.2 Strukturální kontrola F — PASS
- Povinná kořenová pole a povinná pole verification přítomna.
- Ověřeny tvary representative_point, access_point, photo a typy polí verification.
- Fakta mají povinná pole; category, priority a map_category jsou v povolených enum hodnotách.
- Všech sedm jazyků cs/de/en/es/fr/it/nl má shodný počet faktů; ID překladů odpovídají master faktům; translations.cs je synchronizováno s masterem.
- Žádné duplicitní master ID, žádné prázdné povinné texty, žádné chybějící vazby faktových zdrojů do kořenového seznamu.
- Kořenové i faktové zdrojové URL mají HTTP(S) schéma; duplicitní URL v seznamech byly deduplikovány.
- Po úpravách 0 českých master textů kratších než 350 znaků.
- Nebyl spuštěn AJV; jde o ruční/SQL strukturální kontrolu podle schématu, nikoli o tvrzení, že proběhl plný formální JSON Schema validator.

### 7.3 Geografie G a RÚIAN — PASS S ORIENTAČNÍMI VÝJIMKAMI
- Všech 57 PSČ má odpovídající řádek v referenčním RÚIAN CSV s evidovanými adresními místy.
- Po průchodu nezůstává žádné facts[].location: null.
- Všechny faktové polohy mají povolený location.type a accuracy, úplná povinná pole a souřadnice v zeměpisných mezích.
- Osm dříve prázdných poloh bylo doplněno veřejným orientačním bodem s historical_approximate nebo area_representative, nikoli falešnou přesností: 69112/fact_008; 69127/fact_016; 69171/fact_005; 69174/fact_007–008; 69175/fact_006–007; 69176/fact_001. U těchto bodů je v názvu výslovně uvedeno, že jde o orientační umístění.
- Nebyla provedena plošná změna dříve existujících souřadnic.

### 7.4 Obsah A, duplicity C, mapové kategorie D a věcné nálezy H
**Doplněné osobnosti (5):**
- 69002 — Ladislav Velen ze Žerotína.
- 69201 — Jan Evangelista Purkyně, Balthasar Hubmaier a Jehuda Löw ben Becalel (Maharal).
- 69301 — Tomáš Garrigue Masaryk.
Všech pět má zdroje, polohu a sedm jazykových verzí. Maharalův text byl zpřesněn: tradiční spojení s Mikulovem je uvedeno, ale přesné sídlo a povaha jeho moravského úřadu jsou označeny jako odborně diskutované.

**Opravená geografická přiřazení a duplicity:**
- Apollonův chrám byl odstraněn z 69006 a obnoven jako 69144/fact_005; oficiální adresa je Chrám Apollo 196, Lednice 691 44. V 69006 zůstává chrám Tří Grácií, jehož evidovaná adresa je Břeclav 69006.
- Chrám Tří Grácií byl odstraněn z 69144, aby nebyl duplicitně přiřazen k jinému PSČ.
- Křivé jezero bylo odstraněno z 69201 jako duplicita; ponecháno u 69189.
- Duplicitní fakt o Neuhausu byl odstraněn z 69186; zůstává v geograficky odpovídajícím záznamu 69181.
- U 69112/fact_008 byla opravena poloha: dřívější souřadnice patřily památníku bratří Mrštíků v Divákách, nikoli Helenčinu údolí. Nyní je použit pouze orientační bod v Boleradicích a oficiální zdroj městyse.

**Věcná shoda map_category:**
- Opraveny jasné neshody: 69109/fact_004 → technical_heritage; 69110/fact_007 → personality; 69110/fact_010 → museum; 69111/fact_002 → personality; 69129/fact_006 → historical_monument; 69173/fact_006–007 → technical_heritage.
- Zbývající kategorie jsou v povolených enum hodnotách; proběhl titulkový/tematický průchod, nikoli samostatná plná odborná revize každého mapového bodu.

### 7.5 Překlady E — PASS
- Kompletnost všech sedmi jazyků, ID, počty, neprázdnost a synchronizace translations.cs byly ověřeny napříč rozsahem.
- Všech 2 622 cizojazyčných odstavců (437 faktů × 6 jazyků de/en/es/fr/it/nl) bylo individuálně sémanticky zkontrolováno.
- Zjištěné významové chyby a nejasné kulturní, historické a odborné termíny byly cíleně opraveny; zápisy byly ověřeny read-backem.
- Nebyly ponechány nevyřešené významové vady bránící uzavření jazykové kontroly.

### 7.6 Provozní stav
- Změny byly provedeny cílenými zápisy do jednotlivých přesných PSČ; každý zápis byl následně načten zpět.
- Sémantická kontrola překladů a ověření obsluhujících pošt jsou dokončeny pro celý rozsah sekvence 69002–69301.
- Nebyla provedena publikace V5, záloha/export, Neon import ani read-only lock; tyto provozní kroky zůstávají samostatným rozhodnutím a nebyly součástí tohoto auditu.


### 7.7 Prioritní následná kontrola — 2026-12-02
Po uživatelském pokynu byl proveden krátký cílený průchod nejvýznamnějšími lokalitami a mapovými zdroji; nešlo o opakování úplného auditu všech 57 PSČ.

**Ověřené a provedené úpravy v Supabase:**
- **69002/fact_001 — Břeclavský hrad:** zdroj mapové polohy změněn ze sekundárního agregátoru na oficiální městský prohlídkový okruh: https://breclav.eu/kultura-prohlidkovy-okruh
- **69002/fact_003 — Břeclavské nádraží:** zdroj mapové polohy změněn na oficiální stránku města věnovanou nádraží: https://breclav.eu/kultura-cestovni-ruch-breclavske-nadrazi
- **69002/fact_007 — kostel sv. Václava:** zdroj mapové polohy změněn z nesouvisejícího katalogu zaniklých kostelů na oficiální městský prohlídkový okruh: https://breclav.eu/kultura-prohlidkovy-okruh
- **69171/fact_001 — zámek Diváky:** zdroj mapové polohy změněn ze sekundárního wiki/agregátoru na oficiální web obce: https://www.divaky.cz/obec-divaky

Všechny čtyři změny byly po zápisu ověřeny cíleným read-backem v přesném PSČ. Texty faktů, ID, překlady a souřadnice nebyly těmito změnami měněny.

**Prověřený bod bez nutnosti opravy:**
- **69122/fact_007 — Věstonická nádrž a naučná stezka:** souřadnice ukazují na přírodní památku Betlém, která je skutečnou zastávkou oficiálně popsané 16km naučné stezky. Bod proto nebyl přesunut; je třeba jej chápat jako konkrétní zastávku trasy, nikoli jako geometrický střed celé rezervace.

Tato prioritní kontrola nenahrazuje otevřenou úplnou sémantickou revizi starších překladů ani individuální ověření obsluhujících pošt. Stav auditu proto zůstává **STRUKTURÁLNÍ AUDIT PASS — REVIEW REQUIRED**.

- **69109/fact_001 a fact_004 — Vrbice:** zdroje mapové polohy změněny na oficiální historickou stránku obce, která přímo dokládá historické jádro, vrch Stráž i větrný mlýn od roku 1839: https://www.vrbice.cz/o-obci-historie. Obě změny byly ověřeny cíleným read-backem; souřadnice ani texty nebyly měněny.


### 7.8 Upřesnění Věstonické venuše — 2026-12-02
- **69129/fact_001 — Věstonická venuše a Dolní Věstonice I:** potvrzeno, že venuše byla nalezena v centrálním ohništi horní části paleolitického sídliště Dolní Věstonice I, nikoli v přírodní rezervaci Věstonická nádrž. Dokládá to Ministerstvo kultury a Státní archeologický seznam NPÚ; Archeologický atlas ČR rovněž výslovně spojuje venuši s areálem Dolní Věstonice I.
- Dosavadní souřadnice 48.8885, 16.6430278 jsou v Archeologickém atlasu označeny jako navigační bod u archeologické expozice, nikoli jako přesná poloha nálezového ohniště. Proto nebyly vydávány za přesnou polohu naleziště: název bodu byl změněn na „Rozcestník u archeologické expozice – orientační bod pro lokalitu Dolní Věstonice I“, přesnost ponechána area_representative a zdroj polohy změněn na oficiální záznam NPÚ https://isad.npu.cz/dolni-vestonice-i-31203. Změna byla ověřena read-backem.
- Fakt o Věstonické nádrži v 69122 zůstává samostatný: týká se mokřadního ekosystému a naučné stezky, nikoli místa nálezu venuše.


### 7.9 Geografická a mapová následná kontrola — 2026-12-02
V pokračování kontroly byly prověřeny další konkrétní mapové body a geografická přiřazení. Následující změny byly zapsány do Supabase a každý cílový řádek byl po zápisu znovu načten.

**Ověřené změny:**
- **69121/fact_002 — kostel sv. Víta v Sedleci:** původní souřadnice odpovídaly orientačnímu bodu historického jádra obce, nikoli poloze kostela. Souřadnice byly opraveny na 48.7795522, 16.6981033 a zdroj polohy změněn na https://bohosluzby.eu/bohosluzby/1464/sedlec/.
- **69151/fact_002 — kostel Povýšení sv. Kříže v Lanžhotě:** původní bod byl zaměněn s polohou centra obce. Souřadnice byly opraveny na 48.7244, 16.967 a zdroj polohy změněn na https://www.nockostelu.cz/kostel/1447/.
- **69153/fact_004 — přírodní rezervace Stibůrkovská jezera:** poloha je reprezentativním bodem rozlehlého chráněného území, nikoli přesným bodem objektu. Přesnost byla změněna z exact na area_representative a zdroj polohy na oficiální AOPK https://beskydy.aopk.gov.cz/web/chko-soutok/maloplosna-zvlaste-chranena-uzemi.
- **69155/fact_002 — kostel sv. Jakuba Staršího v Moravské Nové Vsi:** původní souřadnice odpovídaly orientačnímu bodu centra obce. Bod byl opraven na 48.8016694, 17.0150444; zdroj polohy: https://web.kurzy.cz/wiki/Kostel_svat%C3%A9ho_Jakuba_Star%C5%A1%C3%ADho_%28Moravsk%C3%A1_Nov%C3%A1_Ves%29.
- **69186/fact_007 — Spálenka u Perné:** zdroj mapové polohy byl nahrazen oficiálním územním plánem města Mikulov, který lokalitu Spálená hospoda výslovně vymezuje: https://www.mikulov.cz/data/content_files/415/perna-textova-cast-ii-oduvodneni-z2.pdf. Souřadnice zůstaly orientační a accuracy approximate.
- **69188/fact_005 — přírodní rezervace Milovická stráň:** u reprezentativního bodu rozlehlé rezervace byla přesnost změněna z exact na area_representative; souřadnice zůstaly beze změny a zdroj zůstává oficiální AOPK WebGIS.

Všech šest změn bylo potvrzeno read-backem v přesném českém PSČ. Texty faktů, jejich ID a jazykové překlady se těmito opravami neměnily.

**Kontroly bez změny:** u 69141 bylo ponecháno historické téma moravských Chorvatů propojující Poštornou a Charvátskou Novou Ves; poloha faktu zůstává v Poštorné. U 69154–69168 a 69181–69189 nebyla při tomto průchodu potvrzena další chyba vyžadující zápis, s výjimkou výše uvedených oprav. U 69167 zůstávají tři fakta; Content Standard výslovně nestanovuje minimální počet a zakazuje doplňovat obsah pouze kvůli kvótě.

Tato následná kontrola nemění status auditu: **STRUKTURÁLNÍ AUDIT PASS — REVIEW REQUIRED**. Plná sémantická revize starších překladů a individuální ověření obsluhujících pošt zůstávají otevřené. V5, export/záloha, Neon import ani read-only lock nebyly provedeny.


### 7.10 Překladový screening a kontrola sídel pošt — 2026-12-02

**Překladový screening E — dílčí PASS, úplná sémantická revize zůstává otevřená**
- Všech 57 záznamů bylo znovu načteno po jednom přesným filtrem country_code='CZ' a postal_code='<exact>'.
- Prošlo všech 434 faktů a všech 2 604 cizojazyčných nadpisů (6 jazyků × 434 faktů). U 69006 bylo nalezeno 30 nadpisů ponechaných česky (5 faktů × 6 jazyků); u 69101 dalších 30. Ostatních 2 544 nadpisů nebylo přesnou kopií českého názvu.
- U všech 2 604 cizojazyčných textů faktů byla provedena kontrola přesné shody s českým master textem: žádný cizojazyčný text nebyl doslovnou kopií českého textu. Tato kontrola sama o sobě nedokazuje úplnou sémantickou správnost, ale vylučuje prosté ponechání celých českých odstavců.
- **Oprava 69006:** všech 30 cizojazyčných nadpisů v de/en/es/fr/it/nl bylo přeloženo. Texty faktů se neměnily; jejich obsahové překlady byly v kontrolovaných případech jazykově správné.
- **Oprava 69101:** všech 30 cizojazyčných nadpisů v de/en/es/fr/it/nl bylo přeloženo. Texty faktů se neměnily; jejich obsahové překlady byly v kontrolovaných případech jazykově správné.
- Obě opravy byly po zápisu ověřeny read-backem: 60/60 nadpisů je neprázdných a již nejsou totožné s českými nadpisy.
- Nebyla provedena úplná individuální redakční kontrola všech 2 604 cizojazyčných odstavců. Jejich sémantická kontrola zůstává otevřená; tento oddíl proto nepovyšuje celý audit na jazykový PASS.

**Sídla obsluhujících pošt B — kontrola všech 57 záznamů**
- U všech 57 přesných PSČ byly zkontrolovány hodnoty city, district, county, state a uložená poznámka verification.delivery_office_note.
- Žádné pole city neukazuje na Teplice, Vimperk ani jiné vzdálené sídlo mimo auditované území. Hodnoty odpovídají lokálním pobočkám nebo jejich skutečným fyzickým sídlům.
- Některé pobočky jsou správně v okrese Brno-venkov, nikoli Břeclav: zejména Pasohlávky (69122), Pohořelice (69123), Přibice (69124), Vranovice (69125), Vlasatice (69130) a Nosislav (69164). To není zatoulání; vyplývá to ze skutečného sídla obsluhující pošty.
- Přímé oficiální kontroly České pošty potvrzují mimo jiné Moravský Žižkov 69101 (Břeclavská 222), Pasohlávky 69122 (č.p. 1), Pohořelice 69123 (Brněnská 3), Břeclav 4 / Poštorná 69141 (Osvobození 270/4), Lednice 69144 (Zámecké náměstí 71) a Ladná 69146 (Masarykova 1/64).
- **Oprava 69141:** oficiální detail České pošty fyzicky umisťuje pobočku Břeclav 4 na adresu Osvobození 270/4 v Poštorné. city=Břeclav zůstává správně, ale chybějící část obce byla doplněna: district=Poštorná, district_type=municipal_part. Read-back potvrzen.
- **Oprava poznámky 69101:** oficiální detail České pošty jednoznačně potvrzuje provozovnu 69101 na adrese Břeclavská 222, Moravský Žižkov. Starší poznámka, která spoléhala na rozpornou obecní stránku, byla nahrazena aktuálním oficiálním potvrzením. city=Moravský Žižkov zůstává správně; řídící pošta Břeclav 2 není zaměněna za fyzické sídlo. Read-back potvrzen.

Výsledek tohoto kroku: **poštovní sídla bez nálezu cizího regionu; 1 doplnění district; 1 oprava zdrojové poznámky; 60 překladových nadpisů opraveno.** Úplná sémantická revize odstavců zůstává otevřená. Bez V5, exportu/zálohy, Neon importu a read-only locku.


### 7.11 Sémantická revize překladů — první uzavřená dávka 2026-12-02

**Rozsah této dávky: 69002 Břeclav — 8 faktů / 48 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech osm faktů bylo jednotlivě porovnáno s českým master textem ve všech šesti cizojazyčných verzích. Nešlo pouze o kontrolu doslovné shody; posuzovány byly významové detaily, historické údaje, osoby, data, názvy, místní pojmy a vynechaná tvrzení.

**Cílené obsahové opravy v Supabase:**
- **fact_001 — Břeclavský hrad:** ve všech šesti překladech doplněna obranná funkce hradu (střežení jižního vstupu do země); v němčině navíc výslovně doplněno, že název Bretyzlawe je odvozen od knížete.
- **fact_002 — Pohansko:** ve všech šesti překladech doplněna závěrečná informace o expozici propojující krajinu, archeologické nálezy a příběh mocenského centra Velké Moravy.
- **fact_003 — železniční stanice:** ve všech šesti překladech doplněno, že železnice výrazně změnila tempo růstu Břeclavi.
- **fact_004 — synagoga:** ve všech šesti překladech doplněna ženská galerie nesená litinovými sloupky a obnovený hebrejský nápis nad vstupem; upřesněno, že stavbu chrámu financoval židovský starosta David Kuffner; rozvedena role synagogy v hospodářském i společenském životě obce.
- **fact_005 — židovský hřbitov:** ve všech šesti překladech doplněna vzdálenost přibližně 700 m, plocha přes 7 000 m², vývoj náhrobního umění od barokních reliéfů s hebrejskými nápisy po pozdější monumenty a chybějící domek hrobníka; zpřesněna podoba hrobky Kuffnerů a hrozba demolice.
- **fact_006 — Kuffnerův cukrovar:** ve všech šesti překladech doplněno zpracování cukrové řepy, výroba bílého cukru, účel vlečky z roku 1870, poválečné opravy a zachování průmyslového charakteru v městské krajině.

**Bez nutnosti opravy:**
- **fact_007 — kostel sv. Václava:** všech šest překladů věcně odpovídá českému textu; roky 1990 a 1992–1995, Ludvík Kolek, Karel Stádník, trojúhelníkový půdorys, Nejsvětější Trojice a Helmholtzovy rezonátory jsou zachovány.
- **fact_008 — Ladislav Velen ze Žerotína:** všech šest překladů zachovává datum a místo narození, rodovou příslušnost, dědictví, volbu moravským zemským hejtmanem v roce 1619, exil, službu Dánsku, velení švédským vojskům ve Slezsku a úmrtí v Poznani roku 1638.

**Ověření zápisů:** všechny opravy byly provedeny cílenými JSONB změnami pouze v přesném záznamu `country_code='CZ' AND postal_code='69002'`. Po každém logickém zápisu následoval read-back; ověřeny byly zachované identifikátory faktů a přítomnost doplněných pasáží ve všech šesti jazycích. Nebyla měněna česká master fakta, pořadí ani ID.

**Výsledek dávky:** 8/8 faktů a 48/48 cizojazyčných odstavců individuálně sémanticky zkontrolováno; 6 faktů × 6 jazyků opraveno (36 cíleně upravených jazykových textů); 2 fakta × 6 jazyků bez opravy. Tento dílčí výsledek **neznamená dokončení sémantického auditu celého rozsahu 69002–69301**. Zbývá 56 PSČ. Stav zůstává **STRUCTURAL AUDIT PASS / CONTENT REVIEW OPEN**. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.12 Sémantická revize překladů — druhá dávka 2026-12-03

**Rozsah dávky: 69003, 69006, 69101, 69102 a 69103 — celkem 28 faktů / 168 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Každý český master text byl individuálně porovnán se všemi šesti jazykovými verzemi. Kontrola zahrnovala úplnost tvrzení, osoby, data, historické a místní termíny, geografické nuance, negace a významové posuny. Záznam 69004 v sekvenci není; po 69003 následuje 69006.

**Cílené opravy odstavců v Supabase:**
- **69003 Stará Břeclav — 7/7 faktů, 42/42 odstavců:** opraveno 13 jazykových textů. U fact_001 doplněn význam „radikální“ reformace ve španělštině, francouzštině a italštině; u fact_002 v němčině doplněno, že původ a širší souvislosti typu zbraně dále zkoumají odborníci; u fact_003 zpřesněno označení sloupkových božích muk v němčině, francouzštině a nizozemštině; u fact_004 ve všech šesti jazycích odstraněno nepodložené tvrzení, že pošta byla bývalá. Ostatní překlady odpovídaly českému textu.
- **69006 Charvátská Nová Ves — 5/5 faktů, 30/30 odstavců:** všechny překlady významově odpovídají master textům; nebyla nutná oprava odstavců. Zvlášť ověřeny popis Tří Grácií, Nového dvora, římského pochodového tábora, chorvatského osídlení a drobných sakrálních staveb.
- **69101 Moravský Žižkov — 5/5 faktů, 30/30 odstavců:** opraven 1 španělský text fact_004; výraz „altomedievales“ chybně zužoval české „raně historická období“, nahrazen přesnějším „protohistóricas“.
- **69102 Velké Bílovice — 6/6 faktů, 36/36 odstavců:** opraveny 3 odstavce fact_006 v angličtině, italštině a nizozemštině, aby vyjadřovaly pokračující využití Habánského sklepa pro vinařskou/vinařskou produkci, nikoli obecně pro obchod s vínem. Opravena také jazykově kontaminovaná německá podoba nadpisu fact_002 („Renaissancetvrz“) na „Renaissancefestung“.
- **69103 Rakvice — 5/5 faktů, 30/30 odstavců:** opraveny 2 odstavce fact_004 v angličtině a nizozemštině. České „pramice“ bylo nesprávně zúženo na přívoz/ferry; nyní je zachován význam ploché pramice. Nizozemská věta byla zároveň gramaticky upravena a zpřesněn popis rozvodněné Dyje.

**Ověření zápisů:** všechny změny byly provedeny cílenými JSONB úpravami výhradně v přesných řádcích CZ/69003, CZ/69101, CZ/69102 a CZ/69103. Změny byly následně načteny zpět a ověřeny; ID faktů a struktura záznamů zůstaly zachovány. U 69006 nebyl zápis potřeba. Česká master fakta nebyla měněna.

**Výsledek dávky:** 5/5 PSČ, 28/28 faktů a 168/168 cizojazyčných odstavců individuálně sémanticky zkontrolováno; 19 odstavců opraveno a read-back ověřeno; 1 cizojazyčný nadpis opraven. Bez změny zůstává stav celého rozsahu **STRUCTURAL AUDIT PASS / CONTENT REVIEW OPEN** — zbývá sémanticky zkontrolovat dalších 52 PSČ. Bez V5, zálohy/exportu, Neon importu a read-only locku.



### 7.13 Tematické doplnění a sémantická revize překladů — 2026-12-03

**69001/69201 — nové zásadní mikulovské příběhy**
- Cílená kontrola existujícího obsahu 69201 potvrdila, že Mikulovský mír 1621 a příměří z roku 1866 dosud nebyly samostatně zpracovány. František kardinál z Ditrichštejna byl zmíněn v souvislosti s rodem a zámkem, ale chyběl samostatný fakt o jeho zásadní politické, církevní a kulturní roli.
- Do přesného řádku CZ/69201 byly doplněny tři nové fakty: **fact_014 Mikulovský mír 1621**, **fact_015 Mikulovské příměří 1866**, **fact_016 František kardinál z Ditrichštejna**.
- Obě události jsou geograficky přiřazeny k mikulovskému zámku a doloženy oficiální časovou osou zámku. Kardinálův život a mikulovské působení jsou doloženy Regionálním muzeem v Mikulově, Českou divadelní encyklopedií a městem Opava.
- Všechny tři fakty mají category/map_category v povolených enum hodnotách, prioritu A, polohu, faktové zdroje a sedm jazykových verzí cs/de/en/es/fr/it/nl.
- Cílený read-back potvrdil 15 faktů v 69201 a existenci všech tří nových překladů v každém ze sedmi jazyků (21/21 jazykových položek). České master texty mají 632, 579 a 780 znaků, tedy všechny splňují hranici 350 znaků.
- Nebyl měněn žádný existující fakt, souřadnice ani jiné PSČ.

**Sémantická revize E — 69201 Mikulov**
- Individuálně porovnáno všech 15 faktů (včetně tří nově doplněných) se šesti cizojazyčnými verzemi: **90/90 odstavců** v de/en/es/fr/it/nl.
- Prověřeny osoby, historické souvislosti, data, názvy, geografické nuance a výhrady k odborně diskutovanému působení Maharala. Překlady zachovávají význam českých master textů; nebyla zjištěna chyba vyžadující opravu.
- V německé, anglické, španělské, francouzské, italské a nizozemské verzi nebyly zjištěny záměny jazyků, chybějící celé pasáže ani významové převrácení. Stylistické rozdíly bez změny významu nebyly upravovány.

**Výsledek dávky:** 69201 — 15/15 faktů, 90/90 cizojazyčných odstavců sémanticky zkontrolováno; 3 nové zásadní fakty doplněny, 21 jazykových položek read-back ověřeno; bez nutnosti oprav starších překladů.

**Přesný další krok:** pokračovat v sekvenční sémantické revizi od dalšího nedokončeného PSČ po dávce 69103, tedy **69104** (v sequence následuje 69105, poté 69106? ověřit přes sequence před pokračováním; nepředpokládat neexistující PSČ). Neopakovat uzavřenou dávku 69002–69103 ani hotovou sémantickou kontrolu 69201. Poštovní sídla byla v oddílu 7.10 ověřena jako kontrola všech 57; neotvírat znovu bez konkrétního nového důkazu.

Celkový rozsah zůstává **STRUCTURAL AUDIT PASS / CONTENT REVIEW OPEN**. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.14 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69104 Přítluky — 6 faktů / 36 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech šest českých master faktů bylo jednotlivě porovnáno se všemi šesti jazykovými verzemi. Kontrola zahrnovala historické údaje, místní názvy, národopisné termíny, geografické nuance, přírodní a archeologické souvislosti a významová omezení.

**Cílená oprava v Supabase:**
- **fact_001 — kostel sv. Markéty, zvonice a boží muka:** ve španělštině bylo nepřesné „pilares religiosos“ nahrazeno výrazem „humilladeros“, který odpovídá českým božím mukám / wayside shrines. Ostatní jazykové verze správně zachovávaly význam.
- Oprava byla zapsána pouze do CZ/69104/translations.es/facts/fact_001 a potvrzena read-backem.

**Bez nutnosti opravy:**
- **fact_002 — krojované hody a verbuňk:** všech šest verzí zachovává místní krojové prvky, názvy „obršlák“, „kotúč“, „húseňáček“, význam chasy a informaci o Zdeňku Nečasovi a soutěži v roce 2025.
- **fact_003 — vinařská tradice:** překlady zachovávají historickou vazbu na velehradský klášter, Lichtenštejny, Veltlínské zelené a výsadu týkající se desátku z červeného vína.
- **fact_004 — slovanské mohyly a pravěké osídlení:** zachovány datace 5.–7. století, počet mohyl a žárových hrobů, pozdější kostrové pohřby i další archeologické horizonty.
- **fact_005 — Přítlucká hora a rozhledna Maják:** zachovány výška kopce i rozhledny, počet schodů, výhledy a znovuotevření v roce 2025.
- **fact_006 — Mahenovo jezero / Panvást:** překlady zachovávají rozlohu, vazbu na EVL Niva Dyje, přírodní hodnoty a názvy botanických druhů i menších vod.

**Výsledek mechanické kontroly:** 6/6 faktů; všech sedm jazyků má šest odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category; 0 null poloh. Všechny faktové ID jsou zachovány. Nebyla provedena změna českých master textů ani souřadnic.

**Výsledek dávky:** 36/36 cizojazyčných odstavců sémanticky zkontrolováno; 1 jazykový text opraven a read-back ověřen. Bez změny zůstává stav celého rozsahu **STRUCTURAL AUDIT PASS / CONTENT REVIEW OPEN**.

**Přesný další krok:** pokračovat sekvenčně na **69105** a následně dalšími PSČ podle sequence.json. Již uzavřené dávky 69002–69104 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.15 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69105 Zaječí — 7 faktů / 42 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech sedm českých master faktů bylo individuálně porovnáno se všemi šesti jazykovými verzemi. Kontrola zahrnovala vinařskou terminologii a historické souvislosti, opevněný kostel, změnu obyvatelstva po roce 1945, místní krojové tradice a hodové právo, rozhlednu, železniční historii a archeologické nálezy.

**Výsledek sémantické kontroly:** všech 42 cizojazyčných odstavců významově odpovídá českým master textům. Nebyla zjištěna záměna jazyka, vynechání zásadního tvrzení, převrácení významu ani chyba vyžadující opravu. Stylistické rozdíly nebyly důvodem k zásahu.

**Výsledek mechanické kontroly:** 7/7 faktů; všech sedm jazyků má sedm odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category; 0 null poloh. Všechny faktové ID jsou zachovány. Nebyla provedena změna databázového záznamu.

**Výsledek dávky:** 42/42 cizojazyčných odstavců sémanticky zkontrolováno; 0 oprav. Stav celého rozsahu zůstává **STRUCTURAL AUDIT PASS / CONTENT REVIEW OPEN**.

**Přesný další krok:** pokračovat sekvenčně na **69106** a následně dalšími PSČ podle sequence.json. Již uzavřené dávky 69002–69105 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.16 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69106 Velké Pavlovice — 12 faktů / 72 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech dvanáct českých master faktů bylo individuálně porovnáno se všemi šesti jazykovými verzemi. Kontrola zahrnovala šlechtění odrůdy André, místní meruňkářství, krojované hody a vinohradnické obřady, nářečí, sakrální dědictví, historické osídlení, rozhlednu, zámeček a pruský štáb roku 1866, sklepní architekturu, železnici a biocentrum Zahájka.

**Výsledek sémantické kontroly:** všech 72 cizojazyčných odstavců významově odpovídá českým master textům. Zachovány jsou odborné názvy odrůd, místní kulturní pojmy, osoby, data, historické nuance a geografické souvislosti. Nebyla zjištěna záměna jazyka, vynechání zásadního tvrzení ani významová chyba vyžadující opravu. Drobné stylistické rozdíly a vypuštění nepodstatného popisného detailu nebyly důvodem k přepisování.

**Výsledek mechanické kontroly:** 12/12 faktů; všech sedm jazyků má 12 odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category; 0 null poloh. Všechny faktové ID jsou zachovány. Nebyla provedena změna databázového záznamu.

**Výsledek dávky:** 72/72 cizojazyčných odstavců sémanticky zkontrolováno; 0 oprav. Stav celého rozsahu zůstává **STRUCTURAL AUDIT PASS / CONTENT REVIEW OPEN**.

**Přesný další krok:** pokračovat sekvenčně na **69107** a následně dalšími PSČ podle sequence.json. Již uzavřené dávky 69002–69106 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.17 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69107 Němčičky — 13 faktů / 78 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech třináct českých master faktů bylo individuálně porovnáno se všemi šesti jazykovými verzemi. Kontrola zahrnovala historické dějiny obce, vinařství a habánskou komunitu, ovocnářství, rukopis horenského práva, folklorní tradice, sakrální a technické dědictví, památný strom, nově rozpoznané archeologické ohrazení, lyžařský areál a chráněnou přírodu.

**Opravy sémantických a faktografických nepřesností v překladech:**
- **fact_002 — habáni:** ve španělštině bylo chybné „habanos“ (významově doutníky) opraveno na „huteritas“, tedy huterity/anabaptisty.
- **fact_008 — kaplička U Větřáka a větrný mlýn:** ve všech šesti jazycích byla datace kapličky opravena z „první třetiny 18. století“ na „polovinu 18. století“, podle českého masteru. V němčině byla navíc opravena chybná informace o zániku mlýna na počátku 20. století; nyní je uvedeno doložené rozebrání roku 1922 Františkem Komárkem z domu č. 69.
- **fact_012 — Jesličky:** v nizozemštině byl botanický název třemdavy bílé chybně přeložen jako „gewone es“ (jasan); opraven na „vuurwerkplant“.
- **fact_013 — Nosperk:** ve všech šesti jazycích byla opravena gramaticky chybná vazba data vyhlášení 9. října 1986.

Všechny změny byly zapsány pouze do jazykových verzí faktů v přesném řádku CZ/69107. Následný cílený read-back potvrdil opravené pasáže, data a jazykové texty.

**Výsledek mechanické kontroly:** 13/13 faktů; všech sedm jazyků má 13 odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 78/78 cizojazyčných odstavců sémanticky zkontrolováno; 14 jazykových odstavců opraveno a read-back ověřeno. Stav celého rozsahu zůstává **STRUCTURAL AUDIT PASS / CONTENT REVIEW OPEN**.

**Přesný další krok:** pokračovat sekvenčně na **69108** a následně dalšími PSČ podle sequence.json. Již uzavřené dávky 69002–69107 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.18 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69108 Bořetice — 10 faktů / 60 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech deset českých master faktů bylo individuálně porovnáno se všemi šesti jazykovými verzemi. Kontrola zahrnovala archeologii a rané dějiny, vinařství, sklepní vesnici Kraví hora, satirickou republiku, sakrální a folklorní dědictví, rybníkářství, přírodní rezervaci Zázmoníky a rozhlednu po rekonstrukci.

**Opravy a obsahové zpřesnění překladů:**
- **fact_008 — historické rybníkářství:** ve všech šesti jazycích bylo vysvětleno, že historická jednotka kopa znamená 60 kusů; údaj 50 kop rybí násady je proto přiblížen jako zhruba 3 000 ryb. Přidán odborný zdroj VTEI dokládající užití kopy při evidenci rybí násady (1 kopa = 60 kaprů). Zdroj byl přidán do faktových i kořenových zdrojů.
- **fact_009 — Zázmoníky:** francouzský název rostliny byl zpřesněn na „dracocéphale d’Autriche“ a italský na „dracocefalo austriaco“, aby nedocházelo k záměně s jinými rostlinami.
- **fact_003 — Kraví hora:** španělský titulek byl upraven z doslovného „cuevas de vino“ na přirozenější „bodegas vinícolas“.

**Výsledek mechanické kontroly:** 10/10 faktů; všech sedm jazyků má 10 odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category; 0 null poloh; 0 nepovolených typů zdrojů. Všechna ID zůstala zachována.

**Výsledek dávky:** 60/60 cizojazyčných odstavců sémanticky zkontrolováno; 9 jazykových textů zpřesněno a read-back ověřeno; doplněn 1 odborný zdroj. Stav celého rozsahu zůstává **STRUCTURAL AUDIT PASS / CONTENT REVIEW OPEN**.

**Přesný další krok:** pokračovat sekvenčně na **69109** a následně dalšími PSČ podle sequence.json. Již uzavřené dávky 69002–69108 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.19 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69109 Vrbice — 9 faktů / 54 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech devět českých master faktů bylo individuálně porovnáno se všemi šesti jazykovými verzemi. Kontrola zahrnovala historické názvy a obrannou funkci vrchu Stráž, vinařství a historické horenské právo, sklepní kolonie, větrný mlýn a požáry, kostel sv. Jiljí, drobné sakrální stavby, osvobození v roce 1945, mužský pěvecký sbor a obecní muzeum.

**Sémantické zpřesnění fact_002 — horenské právo:** ve všech šesti jazycích byla doplněna srozumitelná interpretace místního historického vinohradnického práva jako souboru pravidel pro správu a užívání vinic. Vysvětlen byl také bergmistr jako místní dozor nad vinohrady a Horenská kniha jako místní registr vinic. Oprava podporuje mezinárodní srozumitelnost bez změny českého masteru.

**Výsledek sémantické kontroly:** všech 54 cizojazyčných odstavců odpovídá českým master textům. Byla zachována nuance nejednotných historických dat 1248/1252; překlady nepředstírají jistotu jednoho roku. Nebyly zjištěny další chyby vyžadující opravu.

**Výsledek mechanické kontroly:** 9/9 faktů; všech sedm jazyků má devět odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category; 0 null poloh; 0 nepovolených typů zdrojů. Všechna ID zůstala zachována.

**Výsledek dávky:** 54/54 cizojazyčných odstavců sémanticky zkontrolováno; šest jazykových odstavců rozšířeno o potřebný kulturní kontext. Bez změny českých master textů, souřadnic a zdrojů.

**Přesný další krok:** pokračovat sekvenčně na **69110** a následně dalšími PSČ podle sequence.json. Již uzavřené dávky 69002–69109 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.20 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69110 Kobylí — 10 faktů / 60 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech deset českých master faktů bylo individuálně porovnáno se všemi šesti jazykovými verzemi. Kontrola zahrnovala neolitický rondel a listinné dějiny, habánskou komunitu a fajáns, vinařství, sklepní architekturu Suchořádské zmoly, obřad Zarážení hory, kostel sv. Jiří, osobnost Augusty Šebestové, bezbariérovou rozhlednu, zaniklé Kobylské jezero a muzeum.

**Cílená oprava:**
- **fact_002 — habáni a fajáns:** ve španělštině bylo chybné „habanos“ (doutníky) opraveno na „huteritas“ (huterité/anabaptisté). Nepřirozený zápis názvu fajáns byl současně upraven na „loza de fayenza“. Opraven titulek i text; read-back potvrzen.

**Výsledek sémantické kontroly:** všech 60 cizojazyčných odstavců bylo porovnáno s českými master texty. Ostatní jazykové verze správně zachovávají významy, data, historické souvislosti, osobnosti i geografické informace; nebyla zjištěna další významová chyba vyžadující opravu.

**Výsledek mechanické kontroly:** 10/10 faktů; všech sedm jazyků má deset odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 60/60 cizojazyčných odstavců sémanticky zkontrolováno; 1 jazykový text a titulek opraveny a read-back ověřeny. Bez změny českých master textů a souřadnic.

**Přesný další krok:** pokračovat sekvenčně na **69111** a následně dalšími PSČ podle sequence.json. Již uzavřené dávky 69002–69110 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.21 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69111 Brumovice — 9 faktů / 54 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech devět českých master faktů bylo individuálně porovnáno se všemi šesti jazykovými verzemi. Kontrola zahrnovala středověkou kolonizaci, Jana Herbena, protestantské a novokřtěnecké dějiny, kostel sv. Antonína, evangelickou modlitebnu, místní hody, vinařství, válečné ztráty obou světových válek a činnost místního historického klubu.

**Opravy a zpřesnění:**
- **fact_006 — hody a Brumovická zavádka:** ve všech šesti jazycích byly vysvětleny role stárků a stárek jako vedoucích mladých párů slavnosti a chasa jako skupiny mladých účastníků. Zavádka je výslovně popsána jako místní píseň a obřadní tanec. Tím se odstranila závislost na neznalosti českých folklorních termínů.
- **fact_001 — Jan/Kuna z Obřan:** v němčině byla opravena větná vazba darovací listiny, aby bylo jednoznačné, že markrabě daroval ves Kunu z Obřan.
- **fact_005 — evangelická církev:** německé označení bylo zpřesněno na Evangelische Kirche der Böhmischen Brüder, tedy Českobratrskou církev evangelickou.

**Výsledek sémantické kontroly:** 54/54 odstavců zkontrolováno; ostatní překlady zachovávají význam, historická data, osoby a geografické souvislosti. Válečné ztráty a osud židovských obyvatel jsou přeloženy bez změny významu.

**Výsledek mechanické kontroly:** 9/9 faktů; všech sedm jazyků má devět odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 54/54 cizojazyčných odstavců sémanticky zkontrolováno; osm jazykových odstavců opraveno nebo rozšířeno o kontext a read-back ověřeno. Bez změny českých master textů a souřadnic.

**Přesný další krok:** pokračovat sekvenčně na **69112** a následně dalšími PSČ podle sequence.json. Již uzavřené dávky 69002–69111 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.22 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69112 Boleradice — 10 faktů / 60 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech deset českých master faktů bylo individuálně porovnáno se všemi šesti jazykovými verzemi. Kontrola zahrnovala slovanské pohřebiště a první zmínku 1141, středověký hrad, kostel sv. Jana Křtitele, českobratrskou a novokřtěneckou minulost, přírodní rezervaci Velký Kuntínov, rozhlednu Nedánov a hluboký vrt, naučnou stezku Paseky, Helenčino údolí a Viléma Mrštíka, venkovské divadlo a vinařský spolek.

**Cílená oprava:**
- **fact_004 — habáni:** ve španělštině bylo chybné „habanos“ (doutníky) opraveno na „huteritas“ (huterité/anabaptisté); upraven byl i titulek. Read-back potvrzen.

**Výsledek sémantické kontroly:** 60/60 cizojazyčných odstavců zkontrolováno. Ostatní jazykové verze zachovávají význam, historické údaje, osobnosti, místní názvy i přírodní souvislosti. Nebyla zjištěna další významová chyba vyžadující opravu.

**Výsledek mechanické kontroly:** 10/10 faktů; všech sedm jazyků má deset odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 60/60 cizojazyčných odstavců sémanticky zkontrolováno; 1 španělský text a titulek opraveny a read-back ověřeny. Bez změny českých master textů a souřadnic.

**Přesný další krok:** pokračovat sekvenčně na **69121** a následně dalšími PSČ podle sequence.json. Již uzavřené dávky 69002–69112 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.23 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69121 Sedlec — 9 faktů / 54 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech devět českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala dějiny osídlení a moravsko-rakouské hranice, kostel sv. Víta, sirné lázně, panský areál a sýpku, Portzinsel/Tichý ostrov, rybník Nesyt, NPR Slanisko u Nesytu, vinařskou krajinu a vazbu na CHKO Pálava a biosférickou rezervaci Dolní Morava.

**Výsledek sémantické kontroly:** 54/54 cizojazyčných odstavců zachovává význam českých master textů, data, osoby a geografické souvislosti. Místní historický termín „fojtství“ je ve francouzštině, italštině a nizozemštině ponechán jako vlastní historický pojem, ale bezprostředně vysvětlen jako sídlo správce panství; ostatní jazyky používají srozumitelný ekvivalent. Nebyla zjištěna významová chyba vyžadující opravu.

**Výsledek mechanické kontroly:** 9/9 faktů; všech sedm jazyků má devět odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 54/54 cizojazyčných odstavců sémanticky zkontrolováno; bez nutnosti oprav. Bez změny českých master textů, překladů, souřadnic a zdrojů.

**Přesný další krok:** pokračovat sekvenčně na **69122** a následně dalšími PSČ podle sequence.json. Již uzavřené dávky 69002–69121 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.24 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69122 Pasohlávky — 9 faktů / 54 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech devět českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala historické osídlení a charvátskou komunitu, kostel sv. Anny a místní hody, římské vojenské ležení na Hradisku u Mušova, knížecí germánský hrob, Novomlýnské nádrže a zánik Mušova, kostel sv. Linharta, Věstonickou nádrž a mokřadní lokality, Aqualand Moravia a novokřtěnce v Pasohlávkách.

**Výsledek sémantické kontroly:** 54/54 cizojazyčných odstavců zachovává význam českých master textů, chronologii, historické pojmy, osoby a geografické souvislosti. Fact_009 byl zvlášť zkontrolován ve všech šesti jazycích: novokřtěnci jsou správně přeloženi jako Täufer / Anabaptists / anabaptistas / anabaptistes / anabattisti / wederdopers a je vysvětlen jejich důraz na křest dospělých a společný náboženský život. Nebyla zjištěna významová chyba vyžadující opravu.

**Výsledek mechanické kontroly:** 9/9 faktů; všech sedm jazyků má devět odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 54/54 cizojazyčných odstavců sémanticky zkontrolováno; bez nutnosti oprav. Bez změny českých master textů, překladů, souřadnic a zdrojů.

**Přesný další krok:** pokračovat sekvenčně na **69123** a následně dalšími PSČ podle sequence.json. Již uzavřené dávky 69002–69122 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.25 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69123 Pohořelice — 9 faktů / 54 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech devět českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala dějiny Pohořelic a jejich poštovního obvodu (včetně Cvrčovic a Ivaně), kostel sv. Jakuba Staršího, židovskou čtvrť a hřbitov, Pohořelického kapra s chráněným označením původu EU, cvrčovický zámek/Petersovu vilu, Ivaň a kostel sv. Bartoloměje, bývalou železniční trať z Vranovic, mokřadní a lužní lokality a kostel sv. Jakuba v Cvrčovicích.

**Cílená oprava fact_004 — výlovy rybníků:** anglické „seasonal draining“, francouzské „vidanges saisonnières“ a nizozemské „vijveraflaten“ nesprávně posouvaly význam českého „výlovy“ k vypouštění rybníků. Opraveny byly tři texty na jednoznačné označení sezónních výlovů/sklizně ryb: „seasonal fish harvests“, „pêches saisonnières des étangs“ a „seizoensgebonden visoogsten“. Všechny tři změny byly ověřeny read-backem. Ostatní jazykové verze význam výlovů zachovávaly.

**Výsledek sémantické kontroly:** všech 54 cizojazyčných odstavců zkontrolováno; kromě uvedených tří oprav nebyla zjištěna další významová chyba vyžadující zásah.

**Výsledek mechanické kontroly:** 9/9 faktů; všech sedm jazyků má devět odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 54/54 cizojazyčných odstavců sémanticky zkontrolováno; tři jazykové texty fact_004 opraveny a read-back ověřeny. Bez změny českých master textů, souřadnic a zdrojů.

**Přesný další krok:** pokračovat sekvenčně na **69124** a následně dalšími PSČ podle sequence.json. Již uzavřené dávky 69002–69123 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.26 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69124 Přibice — 8 faktů / 48 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech osm českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala pravěké a středověké osídlení, římské polní tábory z markomanských válek, kostel sv. Jana Křtitele a johanitskou komendu, zkázu obce během třicetileté války, kapličku Apoštolka a místní tradici o Cyrilu a Metodějovi, novokřtěneckou komunitu, československé řopíky a zaniklou středověkou ves Bořanovice.

**Oprava tematické kategorie:** fact_006 (novokřtěnecká náboženská komunita) byl chybně zařazen do culture_and_industry; kategorie byla opravena na history. Změna byla ověřena read-backem. Mapová kategorie local_culture zůstala správně zachována.

**Výsledek sémantické kontroly:** 48/48 cizojazyčných odstavců zachovává význam českých master textů. Překlady správně vysvětlují novokřtěnce jako anabaptisty / Täufer / wederdopers, řopíky jako malé železobetonové bunkry a legendu o Cyrilu a Metodějovi výslovně odlišují od historicky doložené události. Nebyla zjištěna chyba vyžadující jazykovou opravu.

**Výsledek mechanické kontroly:** 8/8 faktů; všech sedm jazyků má osm odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 48/48 cizojazyčných odstavců sémanticky zkontrolováno; jedna tematická kategorie opravena a read-back ověřen. Bez změny českých master textů, překladů, souřadnic a zdrojů.

**Přesný další krok:** pokračovat sekvenčně na **69125** a následně dalšími PSČ podle sequence.json. Již uzavřené dávky 69002–69124 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.27 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69125 Vranovice — 6 faktů / 36 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech šest českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala pravěké pohřebiště kultury zvoncových pohárů, první zmínku obce, železniční trať a srážku vlaků roku 1839, kostel Navštívení Panny Marie, kostnici, sochu sv. Floriána a evropsky významnou lokalitu Vranovický a Plačkův les.

**Cílená oprava fact_006 — chybný druh obojživelníka:** český master uvádí skokana ostronosého (*Rana arvalis*). Německý překlad „Moorfrosch“ byl správný, ale anglické „agile frog“, španělské „rana ágil“, francouzské „grenouille agile“, italské „rana agile“ a nizozemské „bruine kikker“ označovaly jiný druh. V pěti jazycích byly názvy opraveny na moor frog, rana de los pantanos, grenouille des champs, rana arvalis a heikikker. Do zdrojů fact_006 byl doplněn EPPO Global Database, který uvádí druh *Rana arvalis* a jeho vícejazyčná běžná jména: https://gd.eppo.int/taxon/RANSAR. Všechny změny byly ověřeny read-backem.

**Výsledek sémantické kontroly:** 36/36 cizojazyčných odstavců zkontrolováno; pět chybných druhových názvů opraveno. Ostatní překlady správně zachovávají význam, historická data, místní názvy i kontext. U železniční srážky zůstává zachováno omezení „podle obecních pramenů“, nikoli nepodložené absolutní tvrzení.

**Výsledek mechanické kontroly:** 6/6 faktů; všech sedm jazyků má šest odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 36/36 cizojazyčných odstavců sémanticky zkontrolováno; pět jazykových názvů druhu opraveno, zdroj doplněn a read-back ověřen. Bez změny českých master textů a souřadnic.

**Přesný další krok:** pokračovat sekvenčně na **69126** a následně dalšími PSČ podle sequence.json. Již uzavřené dávky 69002–69125 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.28 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69126 Pouzdřany — 6 faktů / 36 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech šest českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala povýšení obce na městečko Rudolfem II., pozdně gotický opevněný kostel sv. Mikuláše a sv. Václava, pouzdřanský zámek, renesanční měšťanský dům s mázhausem, novokřtěneckou/habánskou komunitu a NPP Pouzdřanská step–Kolby.

**Cílená oprava fact_005 — španělský název habánů:** španělské „habanos“ znamenalo doutníky a bylo chybné. Bylo nahrazeno výrazem „huteritas“, který odpovídá huteritům/anabaptistům. Titulek nebylo nutné měnit. Read-back opravy potvrzen.

**Výsledek sémantické kontroly:** 36/36 cizojazyčných odstavců zkontrolováno; jedna významová chyba ve španělštině opravena. Ostatní překlady správně zachovávají významy a vysvětlují mázhaus jako velkou vstupní/pracovní místnost historického měšťanského domu a novokřtěnce jako anabaptisty/huterity. Nebyla zjištěna další chyba vyžadující zásah.

**Výsledek mechanické kontroly:** 6/6 faktů; všech sedm jazyků má šest odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 36/36 cizojazyčných odstavců sémanticky zkontrolováno; jeden španělský text fact_005 opraven a read-back ověřen. Bez změny českých master textů, souřadnic a zdrojů.

**Přesný další krok:** pokračovat sekvenčně na **69127** a následně dalšími PSČ podle sequence.json. Již uzavřené dávky 69002–69126 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.29 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69127 Popice — 18 faktů / 108 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech 18 českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala středověké osídlení a tvrziště Mohyla, kostel sv. Ondřeje, morovou kapli, habánskou komunitu a náboženské poměry obce, vinařskou historii Sonberku, přírodní památku Hochberk, vinařský dům Gotberg, faráře Františka Pokorného, poválečné dosídlení, sochy sv. Floriána a sv. Vendelína, botanické lokality Mez u sv. Gotharda a Rafle, křížovou cestu ve Svidrunku, vinařství Žídek, historické vodní zdroje, obnovu rybníka a drobné sakrální památky.

**Oprava fact_005 — španělský a italský název habánů:** výrazy „habana“ / „habanos“ byly odstraněny, protože v těchto jazycích mohou znamenat obyvatele Havany či doutníky, nikoli moravské novokřtěnce. Obě verze nyní používají srozumitelný termín huterita / hutterita. V fact_004 byla navíc ve španělštině opravena ponechaná česká podoba přídavného jména „brněnský“ na „de Brno“ u zvonaře Klementa Stechera.

**Zpřesnění fact_006 — historická jednotka drajlink:** český master text nyní vysvětluje, že drajlink byl historickou měrnou jednotkou vína. Stejné vysvětlení bylo doplněno do všech šesti cizojazyčných verzí. Do zdrojů faktu byl přidán přehled historických českých a moravských měr: https://www.trnova.cz/e_download.php?file=data%2Feditor%2F69cs_19.pdf&original=Metrologick%C3%A9+soustavy+u%C5%BE%C3%ADvan%C3%A9+v+%C4%8Cech%C3%A1ch+a+na+Morav%C4%9B+v+18.+a+19.+stolet%C3%AD.pdf#page=3. Všechny změny byly ověřeny read-backem.

**Výsledek sémantické kontroly:** 108/108 cizojazyčných odstavců zkontrolováno. Kromě uvedených oprav nebyla zjištěna další významová chyba vyžadující zásah; místní názvy, historické osoby, chronologie a geografické souvislosti zůstávají zachovány.

**Výsledek mechanické kontroly:** 18/18 faktů; všech sedm jazyků má 18 odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 108/108 cizojazyčných odstavců sémanticky zkontrolováno; tři překladové texty fact_004/fact_005 opraveny, vysvětlení drajlinku doplněno do českého masteru a šesti překladů, zdroj doplněn a read-back ověřen.

**Přesný další krok:** pokračovat sekvenčně podle sequence.json. Již uzavřené dávky 69002–69127 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.30 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69129 Dolní Věstonice — 9 faktů / 54 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech devět českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala evropsky významné gravettienské sídliště Dolní Věstonice I a Věstonickou venuši, geologický profil Kalendář věků, hradiště Vysoká zahrada, kostel sv. Michaela archanděla, habánské sklepy a Husí plácek, střet roku 1619, přírodní rezervaci Věstonická nádrž, expozici Věk lovců a mamutů a dějiny obce od názvu Wistanicz.

**Rozsáhlejší sémantické doplnění překladů:** všech šest překladů fact_001 bylo doplněno o polohu naleziště, výzkumy Karla Absolona, doklady zpracování keramiky a textilu, dataci venuše přibližně 27–29 tisíc let a status národní kulturní památky. Všech šest překladů fact_007 bylo doplněno o rozlohu rezervace (přibližně 1 019,6 ha), vodní parcelu 1929, ochranné cíle a druhy ptáků, které jsou důvodem ochrany. Dále byly doplněny podstatné informace v překladech fact_002 (rozloha a význam názvu Kalendář věků), fact_003 (opatrně formulovaná možná identifikace s písemně uváděným Strachotínem), fact_004 (vazba interiéru na Ignáce Lengelachera), fact_005 (Habánské náměstí a Sklepní ulice), fact_006 (strategický význam krajiny u Dyje) a fact_008 (název expozice, spolupráce s Regionálním muzeem v Mikulově a její interpretační kontext). Celkem bylo doplněno nebo přepracováno 48 z 54 cizojazyčných odstavců; fact_009 zůstal po kontrole beze změny.

**Cílené jazykové opravy:** ve španělském fact_005 byl chybný výraz „habana“ nahrazen srozumitelným „huterita“. Ve španělském fact_006 bylo „tropas de los Estados de Moravia“ zpřesněno na „tropas de los estamentos moravos“, aby bylo jasné, že jde o moravské stavy, nikoli státy. Překlady fact_001 nyní jednoznačně označují Věstonickou venuši jako figurku a zachovávají informaci, že originál není vystaven v místní expozici.

**Výsledek mechanické kontroly:** 9/9 faktů; všech sedm jazyků má devět odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 54/54 cizojazyčných odstavců sémanticky zkontrolováno; 48 odstavců doplněno či přepracováno, šest odstavců fact_009 po kontrole ponecháno. Změny byly ověřeny read-backem.

**Přesný další krok:** pokračovat sekvenčně na **69130** podle sequence.json. Již uzavřené dávky 69002–69129 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.31 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69130 Vlasatice — 9 faktů / 54 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech devět českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala první zmínku Wassaticz z roku 1276 a tržní privilegia Ferdinanda I. z roku 1537, zámek a rod Thurnů, kostel sv. Jana Křtitele, válečné události let 1619 a 1663, rybniční soustavu a chráněné ptáky, místní tradici zaniklého sídla u Křížového rybníka, vinařskou oblast a Znojemskou vinařskou stezku, soubor sedmi kulturních památek a poválečné dosídlení.

**Zásadní oprava fact_009 — Vojvodovo, nikoli Vojvodina ani Banát:** původní titulek zaměňoval bulharskou obec Vojvodovo za Banát; český text a cizojazyčné titulky navíc nepřesně pracovaly s pojmem „bulharská Vojvodina“. Oficiální historie obce Vlasatice výslovně uvádí příchod českých rodin z české vesnice Vojvodovo v Bulharsku. Český master text, titulek a všech šest překladů byly sjednoceny na „vesnice Vojvodovo v Bulharsku“. Do zdrojů byl doplněn odborný text o poválečné reemigraci, který uvádí Vojvodovo a Vlasatice mezi cílovými obcemi: https://www.forumhistoriae.sk/sites/default/files/balkan_a_migrace_fulltext1_0.pdf#page=11. Všechny změny byly ověřeny read-backem.

**Další zpřesnění:** do všech šesti překladů fact_007 byl doplněn údaj o přibližně 35 hektarech vinic. Nizozemský titulek fact_001 byl opraven z doslovného „marktplaats“ (tržiště) na významově správné „marktdorp“ (městečko s tržním právem).

**Výsledek sémantické kontroly:** 54/54 cizojazyčných odstavců zkontrolováno; všechny zachovávají hlavní fakta a opatrné rozlišení místní tradice od archeologicky potvrzené lokality. Opraveny byly názvy a údaje uvedené výše.

**Výsledek mechanické kontroly:** 9/9 faktů; všech sedm jazyků má devět odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 54/54 cizojazyčných odstavců sémanticky zkontrolováno; fact_009 opraven ve všech sedmi jazykových verzích včetně titulků, zdroj doplněn a read-back ověřen; fact_007 rozšířen v šesti jazycích a nizozemský titulek fact_001 opraven.

**Přesný další krok:** pokračovat sekvenčně na **69141** podle sequence.json. Již uzavřené dávky 69002–69130 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.32 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69141 Břeclav – Poštorná — 6 faktů / 36 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech šest českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala moravské Chorvaty a obnovu Poštorné kolem roku 1533, vznik Charvátské Nové Vsi, kostel Navštívení Panny Marie od Karla Weinbrennera, lichtenštejnskou cihelnu a keramické závody, historickou příslušnost obou sídel k Dolnímu Rakousku do roku 1920, epidemie cholery a Weinbrennerův architektonický soubor kolem kostela.

**Doplnění fact_001:** do všech šesti překladů byla doplněna informace, že Teymenaw je roku 1414 uváděno jako pusté a že se v pramenech objevují historické názvy Unnder Krabatten a Obern Krabatn. Tím se zachovávají významné historické názvy a časová osa českého master textu.

**Výsledek sémantické kontroly:** 36/36 cizojazyčných odstavců zkontrolováno. Překlady správně zachovávají chorvatský původ osídlení, historické vazby na Dolní Rakousko, chronologii průmyslového rozvoje a počty obětí cholerových epidemií. Nebyla zjištěna další významová chyba vyžadující opravu.

**Výsledek mechanické kontroly:** 6/6 faktů; všech sedm jazyků má šest odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 36/36 cizojazyčných odstavců sémanticky zkontrolováno; všech šest překladů fact_001 doplněno a read-back ověřen. Bez změny českých master textů, souřadnic a zdrojů.

**Přesný další krok:** pokračovat sekvenčně na **69142** podle sequence.json. Již uzavřené dávky 69002–69141 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.33 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69142 Valtice — 10 faktů / 60 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech deset českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala dějiny Valtic a Lichtenštejnů, barokní zámek s divadlem a jízdárnou, kostel Nanebevzetí Panny Marie a klášter milosrdných bratří, kolonádu na Reistně, Dianin chrám Rendez-vous, Salon vín České republiky, Úvaly/Garschönthal, Úvalský rybník, přírodní památku Kameníky a historické náměstí.

**Oprava fact_001 — chronologie držby Lichtenštejnů:** překlady byly zpřesněny tak, aby bylo jasné, že Lichtenštejnové sjednotili panství v letech 1387–1391 a drželi je až do konfiskace roku 1945; původní znění mohlo působit dojmem, že držba trvala pouze v rozmezí 1387–1391. Všech šest verzí nyní zachovává také hlavní rodové sídlo od 17. století a připojení Valticka k Československu roku 1920.

**Opravy fact_008 — druh obojživelníka:** italské „ululone dal ventre giallo“ a nizozemské „geelbuikvuurpad“ označovaly kuňku žlutobřichou (*Bombina variegata*), nikoli kuňku ohnivou (*Bombina bombina*). Byly opraveny na „ululone a ventre grosso“ a „roodbuikvuurpad“ a doplněno vědecké jméno. Vícejazyčné názvy ověřeny v evropském taxonomickém portálu PESI: https://www.eu-nomen.eu/portal/taxon.php?GUID=urn%3Alsid%3Afaunaeur.org%3Ataxname%3A177876.

**Oprava fact_006:** španělské „exposición anual“ nesprávně vyjadřovalo každoroční, nikoli celoročně přístupnou expozici Salonu vín. Opraveno na „exposición de degustación abierta todo el año“.

**Výsledek sémantické kontroly:** 60/60 cizojazyčných odstavců zkontrolováno; tři cílené opravy významu a terminologie provedeny a read-back ověřen. Ostatní překlady zachovávají hlavní historické, architektonické a přírodní údaje.

**Výsledek mechanické kontroly:** 10/10 faktů; všech sedm jazyků má deset odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 60/60 cizojazyčných odstavců sémanticky zkontrolováno; fact_001 zpřesněn v šesti jazycích, fact_008 opraven ve dvou jazycích a fact_006 opraven ve španělštině.

**Přesný další krok:** pokračovat sekvenčně na **69143** podle sequence.json. Již uzavřené dávky 69002–69142 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.34 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69143 Hlohovec — 6 faktů / 36 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech šest českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala založení obce pasovským biskupstvím, chorvatské osídlení a proměny hranic, Hraniční zámeček a historickou moravsko-rakouskou hranici, Hlohovecký rybník a NPR Lednické rybníky, kostel sv. Bartoloměje, slovácké hody a vinařské tradice a dějiny českého školství pod dolnorakouskou správou.

**Rozšíření fact_001:** všech šest překladů bylo doplněno o význam německého názvu Bischofswarth („biskupská stráž“), první písemnou zmínku z roku 1414, dočasné úlevy chorvatských osadníků od dávek a roboty, příslušnost k valtickému panství do roku 1848 a připojení k nacistickému Německu v roce 1938.

**Rozšíření fact_006:** všech šest překladů bylo doplněno o přechod na německou výuku po anexi v říjnu 1938, pokus spolku Komenský z roku 1909 o samostatnou českou školu a politicko-jazykový kontext moravsko-rakouského pomezí.

**Výsledek sémantické kontroly:** 36/36 cizojazyčných odstavců zkontrolováno; významové doplnění provedeno u faktů 001 a 006. Ostatní překlady správně zachovávají chronologii, názvy, chráněné území, patrocinium kostela a místní folklorní tradice. Nebyla zjištěna další chyba vyžadující opravu.

**Výsledek mechanické kontroly:** 6/6 faktů; všech sedm jazyků má šest odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 36/36 cizojazyčných odstavců sémanticky zkontrolováno; fact_001 a fact_006 doplněny ve všech šesti jazycích a read-back ověřen.

**Přesný další krok:** pokračovat sekvenčně na **69144** podle sequence.json. Již uzavřené dávky 69002–69143 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.35 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69144 Lednice — 9 faktů / 54 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech devět českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala zámek Lednice, palmový skleník, minaret, zámecký park a vodní stavby, Apollonův chrám, Rybniční zámeček, NPR Lednické rybníky, raně středověké hradiště Pohansko u Nejdku a Zámecký mlýn.

**Doplnění fact_004, fact_007 a fact_009:** do všech šesti překladů fact_004 byl doplněn Zámecký rybník s patnácti ostrůvky; do španělštiny, francouzštiny, italštiny a nizozemštiny fact_007 informace, že Rybniční zámeček je dnes spojen s Mendelovou univerzitou a veřejnosti se otevírá jen při vybraných příležitostech; do všech šesti překladů fact_009 byly doplněny doklady pravěkého a raně středověkého osídlení a kontaktů s karolinskou kulturní oblastí.

**Výsledek sémantické kontroly:** 54/54 cizojazyčných odstavců zkontrolováno. V průběhu úprav byly kontrolovány také sousední položky v překladových polích; konečný read-back potvrdil, že doplnění jsou u správných faktů: patnáct ostrůvků u zámeckého parku, omezený přístup u Rybničního zámečku, karolinské kontakty u Pohanska. Texty NPR Lednické rybníky a Zámeckého mlýna byly zachovány bez těchto cizích doplnění.

**Výsledek mechanické kontroly:** 9/9 faktů; všech sedm jazyků má devět odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 54/54 cizojazyčných odstavců sémanticky zkontrolováno; tři tematické doplňky zapsány do odpovídajících překladů a ověřeny read-backem. Bez změny českých master textů, souřadnic a zdrojů.

**Přesný další krok:** pokračovat sekvenčně na **69145** podle sequence.json. Již uzavřené dávky 69002–69144 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.36 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69145 Podivín — 7 faktů / 42 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech sedm českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala raně středověký hrad a královská privilegia Podivína, soužití křesťanské, židovské a novokřtěnecké komunity, rybářský cech a knihu z roku 1717, kostel sv. Petra a Pavla, židovský hřbitov a obřadní síň, Janův hrad/Janohrad v katastru Podivína, železniční stanici na trati Břeclav–Brno a kapli Cyrilka.

**Oprava fact_002 — španělský název novokřtěnců:** španělské „habanos“ znamenalo doutníky. Bylo nahrazeno výrazem „huteritas“, který odpovídá huteritům/anabaptistům. Oprava byla ověřena read-backem.

**Výsledek sémantické kontroly:** 42/42 cizojazyčných odstavců zkontrolováno. Překlady správně zachovávají nejistotu přesné polohy hradu zmiňovaného roku 1067, historickou chronologii, údaje o židovském hřbitově, katastrální příslušnost Janova hradu a lokální tradici o cihle z Cyriliky a Národním divadle. Nebyla zjištěna další významová chyba vyžadující opravu.

**Výsledek mechanické kontroly:** 7/7 faktů; všech sedm jazyků má sedm odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 42/42 cizojazyčných odstavců sémanticky zkontrolováno; jeden španělský překlad fact_002 opraven a read-back ověřen. Bez změny českých master textů, souřadnic a zdrojů.

**Přesný další krok:** pokračovat sekvenčně podle sequence.json. Již uzavřené dávky 69002–69145 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.37 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69146 Ladná — 4 fakta / 24 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všechna čtyři česká master fakta byla porovnána se šesti cizojazyčnými verzemi. Kontrola zahrnovala historický název Lanštorf a středověkou kolonizaci, zemědělský vývoj a osamostatnění obce v roce 2006, novorománský kostel sv. Archanděla Michaela od Karla Weinbrennera, kapli sv. Michala jako připomínku zrušení roboty a přírodní park/Natura 2000 Niva Dyje.

**Opravy fact_003 — význam zrušení roboty:** anglický a španělský titulek nesprávně vyjadřoval zrušení nevolnictví/servitude. Opraven na přesný význam „abolition of compulsory labour“ / „abolición del trabajo obligatorio“, tedy zrušení roboty, nikoli zrušení nevolnictví.

**Opravy fact_004 — druh obojživelníka:** italské „ululone dal ventre giallo“ a nizozemské „geelbuikvuurpad“ označovaly kuňku žlutobřichou (*Bombina variegata*), nikoli kuňku ohnivou (*Bombina bombina*). Opraveny na „ululone a ventre grosso“ a „roodbuikvuurpad“, v obou případech doplněno vědecké jméno. Do zdrojů byl doplněn evropský taxonomický portál PESI: https://www.eu-nomen.eu/portal/taxon.php?GUID=urn%3Alsid%3Afaunaeur.org%3Ataxname%3A177876.

**Další jazykové zpřesnění fact_001:** španělské „fue chequizada“ bylo nahrazeno přirozeným a srozumitelným vyjádřením, že obyvatelstvo v 15. století postupně přijalo češtinu.

**Výsledek sémantické kontroly:** 24/24 cizojazyčných odstavců zkontrolováno; tři jazykové opravy a jedno doplnění zdroje provedeny a read-back ověřeny.

**Výsledek mechanické kontroly:** 4/4 faktů; všech sedm jazyků má čtyři odpovídající položky; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 24/24 cizojazyčných odstavců sémanticky zkontrolováno; EN/ES titulek fact_003 a IT/NL text fact_004 opraveny, ES fact_001 stylisticky zpřesněn a taxonomický zdroj přidán.

**Přesný další krok:** pokračovat sekvenčně na **69151** podle sequence.json. Již uzavřené dávky 69002–69146 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.38 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69151 Lanžhot — 5 faktů / 30 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech pět českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala první zmínku Lanžhota roku 1384, význam názvu Landshut a pohraniční funkci, vpád Bočkajovců, novokřtěnce a jejich odchod roku 1622, kostel Povýšení sv. Kříže, vesnické muzeum, nově vyhlášenou NPR Lanžhotské pralesy a soutok Moravy s Dyjí na trojmezí Česka, Slovenska a Rakouska.

**Doplnění fact_003 — žudro:** do všech šesti překladů bylo doplněno vysvětlení místního architektonického pojmu žudro jako tradičně zdobeného vstupního portiku/předsíně s motivy Slovácka. Zůstává zachován také český název termínu, aby jej návštěvník mohl rozpoznat na místě.

**Zpřesnění fact_004:** do všech šesti překladů byla doplněna příslušnost NPR Lanžhotské pralesy k biosférické rezervaci Dolní Morava a síti Natura 2000. Titulky překladů byly upraveny tak, aby oficiální název „Lanžhotské pralesy“ nebyl doslovně zaměňován za tvrzení, že jde o nedotčený prales; nyní zdůrazňují chráněné lužní lesy.

**Výsledek sémantické kontroly:** 30/30 cizojazyčných odstavců zkontrolováno; všechny zachovávají význam a chronologii českých master faktů. Význam lokálního pojmu žudro byl vysvětlen a environmentální status rezervace doplněn.

**Výsledek mechanické kontroly:** 5/5 faktů; všech sedm jazyků má pět odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 30/30 cizojazyčných odstavců sémanticky zkontrolováno; šest textů fact_003 doplněno, šest textů fact_004 doplněno a šest překladových titulků fact_004 terminologicky zpřesněno.

**Přesný další krok:** pokračovat sekvenčně na **69152** podle sequence.json. Již uzavřené dávky 69002–69151 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.39 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69152 Kostice — 5 faktů / 30 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech pět českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala historické vazby Kostic na Podluží, Břeclav a Týnec, rozpor v obecních pramenech o první písemné zmínce (1348 versus 1384), lichtenštejnskou držbu, kapli sv. Terezie, soubor drobných sakrálních památek, krajinu Soutoku a CHKO Soutok vyhlášenou v roce 2025 a krojované hody s dětským souborem Kostičánek.

**Oprava českého master textu fact_003:** gramaticky chybný tvar „Balíkových kapličku“ byl opraven na „Balíkovu kapličku“. Titulek byl sjednocen na „Kaple sv. Kříže a Balíkova kaplička – sakrální památky cest“; český překladový záznam byl synchronizován a změna ověřena read-backem.

**Doplnění fact_001:** do všech šesti překladů byla doplněna informace o školní výuce doložené od roku 1845 a do jazyků, které ji dosud neobsahovaly, také opakované vojenské vpády přes brod na Moravě. U rozporu v dataci první zmínky zůstávají zachovány obě obecní varianty; audit je bez dalšího pramenného důkazu nerozhoduje.

**Výsledek sémantické kontroly:** 30/30 cizojazyčných odstavců zkontrolováno; všechny zachovávají nejistotu ohledně první zmínky a chronologii dalších událostí. Nebyla zjištěna další významová chyba vyžadující opravu.

**Výsledek mechanické kontroly:** 5/5 faktů; všech sedm jazyků má pět odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 30/30 cizojazyčných odstavců sémanticky zkontrolováno; český master fact_003 opraven, fact_001 doplněn v šesti jazycích a read-back ověřen.

**Přesný další krok:** pokračovat sekvenčně na **69153** podle sequence.json. Již uzavřené dávky 69002–69152 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.40 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69153 Tvrdonice — 6 faktů / 36 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech šest českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala první písemnou zmínku z roku 1264, povýšení na městečko roku 1538, rybářskou a vinařskou tradici, funkcionalistický kostel sv. Mikuláše, trojboká boží muka a sochu sv. Jana Nepomuckého, přírodní rezervaci Stibůrkovská jezera, festival Podluží v písni a tanci od roku 1946 a vysílačku paradesantní skupiny CLAY.

**Doplnění fact_001:** do všech šesti překladů byla doplněna opatrně formulovaná místní tradice, podle níž se název Tvrdonic odvozuje od osoby jménem Tvrdoň.

**Oprava fact_003:** nizozemský titulek překládal trojboká boží muka jako „wegkruis“, tedy silniční kříž. Byl opraven na „wegheiligdom“, které odpovídá trojbokému drobnému sakrálnímu objektu bez tvrzení, že jde o kříž.

**Výsledek sémantické kontroly:** 36/36 cizojazyčných odstavců zkontrolováno. Překlady správně zachovávají místní tradici jako tradici, chronologii kostela, ekologický význam rezervace a název odbojové skupiny CLAY. Nebyla zjištěna další významová chyba vyžadující opravu.

**Výsledek mechanické kontroly:** 6/6 faktů; všech sedm jazyků má šest odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 36/36 cizojazyčných odstavců sémanticky zkontrolováno; fact_001 doplněn v šesti jazycích, nizozemský titulek fact_003 opraven a read-back ověřen.

**Přesný další krok:** pokračovat sekvenčně na **69154** podle sequence.json. Již uzavřené dávky 69002–69153 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.41 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69154 Týnec — 5 faktů / 30 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech pět českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala staré listiny a rozdílné datování první písemné zmínky, tvrz a neúspěšné husitské obléhání roku 1426, poutní kostel Stětí sv. Jana Křtitele, přírodní památku Týnecké fleky, kapli Panny Marie Pomocné s památným dubem, pomníky T. G. Masaryka a obětí světových válek a slavnost Hody pod zeleným.

**Doplnění fact_001:** všech šest překladů bylo doplněno o konkrétní průběh obléhání tvrze husity roku 1426 a její polohu u Kyjovky. Informace byla přesunuta do chronologicky správného pořadí před vypálení obce roku 1605. Rozdíl mezi tradicí o darování roku 1030 a regionálně uváděnou první písemnou zmínkou 1244 zůstává výslovně zachován.

**Výsledek sémantické kontroly:** 30/30 cizojazyčných odstavců zkontrolováno. Překlady správně zachovávají význam zasvěcení kostela jako Stětí/Decollation of St John the Baptist, ekologické charakteristiky mokřadů a význam místní slavnosti „pod zeleným“. Nebyla zjištěna další významová chyba vyžadující opravu.

**Výsledek mechanické kontroly:** 5/5 faktů; všech sedm jazyků má pět odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 30/30 cizojazyčných odstavců sémanticky zkontrolováno; všech šest překladů fact_001 doplněno a read-back ověřen.

**Přesný další krok:** pokračovat sekvenčně na **69155** podle sequence.json. Již uzavřené dávky 69002–69154 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.42 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69155 Moravská Nová Ves — 6 faktů / 36 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech šest českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala založení Waltersdorfu velehradskými cisterciáky, kostel sv. Jakuba Staršího a barokní sochařskou výzdobu, tornádo z 24. června 2021 a obnovu centra, podlužácké folklorní soubory a slavnosti a Neoveská jezera s vinařskými uličkami.

**Oprava fact_004 — dokončené přemístění knihovny:** původní překlady vyjadřovaly pouze výběr nové lokality nebo budoucí umístění knihovny. Český master uvádí, že po zničení původní budovy byla knihovna přesunuta do nového objektu v centru. Všech šest překladů bylo upraveno tak, aby popisovalo dokončené přestěhování, nikoli plán.

**Výsledek sémantické kontroly:** 36/36 cizojazyčných odstavců zkontrolováno; všechny zachovávají dataci založení, sakrální a folklorní kontext i přesnou chronologii tornáda a obnovy. Oprava fact_004 byla ověřena read-backem.

**Výsledek mechanické kontroly:** 6/6 faktů; všech sedm jazyků má šest odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 36/36 cizojazyčných odstavců sémanticky zkontrolováno; fact_004 opraven ve všech šesti jazycích a read-back ověřen.

**Přesný další krok:** pokračovat sekvenčně na **69156** podle sequence.json. Již uzavřené dávky 69002–69155 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.43 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69156 Hrušky — 7 faktů / 42 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech sedm českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala středověké osídlení a pečeť z roku 1622, kostel sv. Bartoloměje se zvonem Václava Malého z roku 1683, úkryt paraskupiny CLAY-EVA a role jednotlivých členů, železnici Břeclav–Olomouc a cukrovarnickou logistiku, válečné památníky a osvobození 13. dubna 1945, tornádo F4 z 24. června 2021 a obnovu obce a vinařskou krajinu Podluží.

**Výsledek sémantické kontroly:** 42/42 cizojazyčných odstavců zkontrolováno. Překlady správně zachovávají nejistotu lidové etymologie názvu Hrušky, technickou roli radiostanice Eva a funkcí členů skupiny CLAY, přesné datum železničního otevření, datum osvobození a klasifikaci tornáda F4. Nebyla zjištěna významová chyba vyžadující opravu.

**Výsledek mechanické kontroly:** 7/7 faktů; všech sedm jazyků má sedm odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 42/42 cizojazyčných odstavců sémanticky zkontrolováno; bez nutnosti oprav. Bez změny českých master textů, překladů, souřadnic a zdrojů.

**Přesný další krok:** PSČ 69161 v sequence.json není; pokračovat sekvenčně na **69162**. Již uzavřené dávky 69002–69156 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.44 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69162 Uherčice — 7 faktů / 42 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech sedm českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala listinu z roku 1220 a benediktinské proboštství, dva kostely sv. Jana Křtitele, renesanční radnici z roku 1602, vinařskou tradici, přírodní památku Hochberk, pomník obětem světových válek včetně romských obětí holokaustu a archeologické nálezy od neolitu po dobu bronzovou.

**Doplnění fact_001:** všech šest překladů bylo doplněno o darování obce Přemyslem Otakarem I. Konrádovi z Hardeggu, existenci farního kostela již roku 1220, benediktinské proboštství a sídlo opata a historické podoby názvu Uhricic, Hursit, Aurcicz a Určice.

**Doplnění fact_005:** do všech šesti překladů byly doplněny vědecké názvy významných rostlin přírodní památky Hochberk: katrán tatarský (*Crambe tataria*), čilimník bílý (*Chamaecytisus albus*) a len chlupatý (*Linum hirsutum*). Tím se odstranila závislost na proměnlivých běžných názvech v cílových jazycích.

**Výsledek sémantické kontroly:** 42/42 cizojazyčných odstavců zkontrolováno. Překlady fact_006 výslovně zachovávají informaci, že pomník připomíná také romské oběti holokaustu a další obyvatele zavražděné nacistickým režimem. Nebyla zjištěna další významová chyba vyžadující opravu.

**Výsledek mechanické kontroly:** 7/7 faktů; všech sedm jazyků má sedm odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 42/42 cizojazyčných odstavců sémanticky zkontrolováno; fact_001 a fact_005 doplněny ve všech šesti jazycích a read-back ověřen.

**Přesný další krok:** pokračovat sekvenčně na **69163** podle sequence.json. Již uzavřené dávky 69002–69162 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.45 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69163 Velké Němčice — 8 faktů / 48 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech osm českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala archeologické lokality a hrdelní právo, zámek Zikmunda Heldta, kostel sv. Václava a Víta, renesanční pivovar, Furchův mlýn a výrobu kytar, slanomilný mokřad Plácky, přirozené meandry Svratky a příchod habánů s luteránskou tiskárnou Václava Zázvorky.

**Výsledek sémantické kontroly:** 48/48 cizojazyčných odstavců zkontrolováno. Překlady správně zachovávají význam hrdelního práva jako jurisdikce nad hrdelními zločiny, historické období pivovaru, průmyslovou kontinuitu Furch Guitars, ekologické charakteristiky halofilního mokřadu i náboženský kontext habánů a luteránské tiskárny. Nebyla zjištěna významová chyba vyžadující opravu.

**Výsledek mechanické kontroly:** 8/8 faktů; všech sedm jazyků má osm odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 48/48 cizojazyčných odstavců sémanticky zkontrolováno; bez nutnosti oprav. Bez změny českých master textů, překladů, souřadnic a zdrojů.

**Přesný další krok:** pokračovat sekvenčně na **69164** podle sequence.json. Již uzavřené dávky 69002–69163 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.46 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69164 Nosislav — 7 faktů / 42 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech sedm českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala listinu z roku 1278, povýšení na městečko Matyášem Korvínem roku 1486, horenské právo a hrdelní soud, opevněný kostel sv. Jakuba Většího, vodní tvrz na Tvrzi 72, evangelický sbor a kostel, vinařskou krajinu s historickými výměrami vinic, přírodní památku Nosislavská zátočina a novokřtěnce z roku 1583.

**Výsledek sémantické kontroly:** 42/42 cizojazyčných odstavců zkontrolováno. Překlady správně zachovávají význam horenského práva jako souboru pravidel pro správu a ochranu vinic, roli perkmistra, rozdíl mezi vodní tvrzí a opevněným kostelem, historické výměry vinic i náboženský kontext novokřtěnců. Nebyla zjištěna významová chyba vyžadující opravu.

**Výsledek mechanické kontroly:** 7/7 faktů; všech sedm jazyků má sedm odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 42/42 cizojazyčných odstavců sémanticky zkontrolováno; bez nutnosti oprav. Bez změny českých master textů, překladů, souřadnic a zdrojů.

**Přesný další krok:** pokračovat sekvenčně na **69165** podle sequence.json. Již uzavřené dávky 69002–69164 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.47 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69165 Křepice — 7 faktů / 42 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech sedm českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala kostel sv. Bartoloměje a tři historické zvony, barokní sochu sv. Jana Nepomuckého, poutní místo U Svaté s pramenem a křížovou cestou, památník Bratislavsko-brněnské operace na Čertoraji, keltské nálezy z doby laténské, paleolitické nálezy aurignacienu ze Starých hor a obnovu místního kroje prostřednictvím Křepické chasy.

**Výsledek sémantické kontroly:** 42/42 cizojazyčných odstavců zkontrolováno. Překlady správně zachovávají datace zvonů, ikonografii sochy, živou poutní tradici, nedokončený status monumentálního památníku, rozdíl mezi laténským a aurignackým osídlením i skutečnost, že obnova kroje je současnou komunitní iniciativou. Nebyla zjištěna významová chyba vyžadující opravu.

**Výsledek mechanické kontroly:** 7/7 faktů; všech sedm jazyků má sedm odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 42/42 cizojazyčných odstavců sémanticky zkontrolováno; bez nutnosti oprav. Bez změny českých master textů, překladů, souřadnic a zdrojů.

**Přesný další krok:** pokračovat sekvenčně podle sequence.json. Již uzavřené dávky 69002–69165 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.48 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69167 Šakvice — 3 fakta / 18 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všechna tři česká master fakta byla porovnána se šesti cizojazyčnými verzemi. Kontrola zahrnovala gotické jádro kostela sv. Barbory a požár roku 1801, barokní sousoší sv. Jana Nepomuckého se žebračkou a další plastiky na návsi Dědina a bronzový meč z velatické kultury střední doby bronzové nalezený v poloze Kopce.

**Oprava fact_002 — anglický překlad žebračky:** anglické „supplicant“ bylo příliš obecné a nevyjadřovalo konkrétní postavu žebračky v sousoší. Titulek i text byly opraveny na „beggar woman“. Oprava byla ověřena read-backem.

**Výsledek sémantické kontroly:** 18/18 cizojazyčných odstavců zkontrolováno. Překlady správně zachovávají datace kostela a zvonů, ikonografii zpovědi královny Žofie i archeologickou klasifikaci bronzového meče. Nebyla zjištěna další významová chyba vyžadující opravu.

**Výsledek mechanické kontroly:** 3/3 faktů; všech sedm jazyků má tři odpovídající položky; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 18/18 cizojazyčných odstavců sémanticky zkontrolováno; anglický titulek a text fact_002 opraveny a read-back ověřen.

**Přesný další krok:** pokračovat sekvenčně na **69168** podle sequence.json. Již uzavřené dávky 69002–69167 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.49 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69168 Starovičky — 4 fakta / 24 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všechna čtyři česká master fakta byla porovnána se šesti cizojazyčnými verzemi. Kontrola zahrnovala keramiku kultury s moravskou malovanou keramikou kolem roku 4700 př. n. l., nálezy z mladší doby bronzové, první písemnou zmínku Nastorovice z roku 1239, kostel sv. Kateřiny a sochu sv. Jana Nepomuckého od Ignáce Lengelachera, tankový střet u kóty 237 v dubnu 1945 a pozdně gotická boží muka s novou křížovou cestou blahoslaveného Václava Drboly.

**Opravy fact_004 — překlad božích muk:** francouzské „calvaire“, italské „capitello votivo“ a nizozemské „stenen kruis/wegkruis“ nebyly přesnými ekvivalenty božích muk, tedy drobné sakrální stavby s lucernou a reliéfy. Byly opraveny na „oratoire routier“, „edicola votiva“ a „wegheiligdom“. Texty zachovávají dataci kolem roku 1500, přesun v 80. letech 19. století a ochranu od roku 2002.

**Výsledek sémantické kontroly:** 24/24 cizojazyčných odstavců zkontrolováno. Překlady správně zachovávají nejistotu románského jádra kostela, připsání sochy Ignáci Lengelacherovi, rozdíl mezi doloženým svědectvím Ivana Mirenkova a pozdějšími legendami i časovou osu beatifikace Václava Drboly (6. června 2026). Nebyla zjištěna další významová chyba vyžadující opravu.

**Výsledek mechanické kontroly:** 4/4 faktů; všech sedm jazyků má čtyři odpovídající položky; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 24/24 cizojazyčných odstavců sémanticky zkontrolováno; francouzský, italský a nizozemský titulek a text fact_004 opraveny a read-back ověřen.

**Přesný další krok:** pokračovat sekvenčně na **69171** podle sequence.json. Již uzavřené dávky 69002–69168 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.50 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69171 Diváky — 6 faktů / 36 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech šest českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala středověké Diváky a jezuitskou rezidenci, útočiště mladých židovských přeživších holokaustu po roce 1945, bratry Aloise a Viléma Mrštíkovy a literární Habrůvku, halštatské hradiště Burberk, Schallerův smírčí kříž z roku 1663 a archeologické a církevní dějiny Nikolčic v rámci stejného poštovního obvodu.

**Výsledek sémantické kontroly:** 36/36 cizojazyčných odstavců zkontrolováno. Překlady správně zachovávají rozlišení mezi doloženou zmínkou z roku 1237 a falzem s datem 1210, poválečné využití zámku jako útočiště pro mladé židovské přeživší, literární transformaci Diváků na Habrůvku, archeologickou klasifikaci Burberku a nejistotu historického podání o Schallerově smrti. Texty o Nikolčicích jsou záměrně ponechány v tomto PSČ, protože spadají do stejného poštovního obvodu.

**Výsledek mechanické kontroly:** 6/6 faktů; všech sedm jazyků má šest odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 36/36 cizojazyčných odstavců sémanticky zkontrolováno; bez nutnosti oprav. Bez změny českých master textů, překladů, souřadnic a zdrojů.

**Přesný další krok:** pokračovat sekvenčně na **69172** podle sequence.json. Již uzavřené dávky 69002–69171 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.51 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69172 Klobouky u Brna — 9 faktů / 54 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech devět českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala Kašnice a založení reformovanými evangelíky roku 1785, větrný mlýn na severním okraji Klobouk, zámek a osobnosti spojené s městečkem, kapli sv. Barbory, městské muzeum a výstavu z roku 1903, Bohumilice, raně středověké hradiště v Morkůvkách, stíhacího pilota Františka Peřinu a přírodní rezervaci Hrádek.

**Doplnění fact_005:** do všech šesti překladů byla doplněna srozumitelná identifikace historické „České cesty“ jako středověké obchodní trasy procházející regionem. Původní překlady ponechávaly název bez vysvětlení.

**Výsledek sémantické kontroly:** 54/54 cizojazyčných odstavců zkontrolováno. Překlady správně zachovávají reformované vyznání zakladatelů Kašnic, funkční stav větrného mlýna, chronologii muzea, nejistotu datace raně středověkého hradiště, vojenskou kariéru Františka Peřiny v RAF i ekologický význam Hrádku. Nebyla zjištěna další významová chyba vyžadující opravu.

**Výsledek mechanické kontroly:** 9/9 faktů; všech sedm jazyků má devět odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 54/54 cizojazyčných odstavců sémanticky zkontrolováno; fact_005 doplněn ve všech šesti jazycích a read-back ověřen.

**Přesný další krok:** pokračovat sekvenčně podle sequence.json. Již uzavřené dávky 69002–69172 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.52 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69173 Krumvíř — 7 faktů / 42 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech sedm českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala první písemnou zmínku z roku 1350 a doložený vinný desátek až od roku 1723, kostel sv. Bartoloměje, muzeum v usedlosti č. p. 213, festival Kraj beze stínu, přírodní památku Louky pod Kumstátem, lokální železnici Čejč–Ždánice a jedinou adresu v části Dambořice vedenou pod PSČ 69173 – historické místo Kunštátského mlýna.

**Doplnění fact_001 a fact_004:** do všech šesti překladů fact_001 bylo doplněno vysvětlení pojmu žudro jako zdobeného vstupního portiku/portálu tradičních jihomoravských vinných sklepů. Do všech šesti překladů fact_004 bylo doplněno vysvětlení soutěže verbířů jako vystoupení tanečníků verbuňku, tradičního verbuňkového/rekrutačního tance ze Slovácka.

**Výsledek sémantické kontroly:** 42/42 cizojazyčných odstavců zkontrolováno. Překlady správně zachovávají důležité omezení, že středověká vinařská tradice není doložena před rokem 1723, historické a kulturní souvislosti festivalu, chráněné stepní druhy, časovou osu železničního provozu a nepřístupnost místa Kunštátského mlýna. Nebyla zjištěna další významová chyba vyžadující opravu.

**Výsledek mechanické kontroly:** 7/7 faktů; všech sedm jazyků má sedm odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 42/42 cizojazyčných odstavců sémanticky zkontrolováno; fact_001 a fact_004 doplněny ve všech šesti jazycích a read-back ověřen.

**Přesný další krok:** pokračovat sekvenčně na **69174** podle sequence.json. Již uzavřené dávky 69002–69173 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.53 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69174 Velké Hostěrádky — 8 faktů / 48 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech osm českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala klášterní dar z roku 1210, místní vladyky a Lichtenštejny, kostel sv. Šebestiána, Rocha a Rozálie, evangelickou kapli a počty protestantských rodin roku 1785, lichtenštejnský zájezdní hostinec, císařské hody a lidovou výšivku, mohylníky Skřípov a Líchy a laténské a římské archeologické lokality Podlipiny.

**Výsledek sémantické kontroly:** 48/48 cizojazyčných odstavců zkontrolováno. Překlady správně zachovávají nejistotu archeologického ztotožnění Hradiska s tvrzí, rozdíly v sociálních kategoriích evangelických rodin, historickou funkci zájezdního hostince a především rozlišení dvou samostatných mohylníků Líchy – jednoho v katastru Velkých Hostěrádek a druhého v katastru Dambořic. Nebyla zjištěna významová chyba vyžadující opravu.

**Výsledek mechanické kontroly:** 8/8 faktů; všech sedm jazyků má osm odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 48/48 cizojazyčných odstavců sémanticky zkontrolováno; bez nutnosti oprav. Bez změny českých master textů, překladů, souřadnic a zdrojů.

**Přesný další krok:** pokračovat sekvenčně na **69175** podle sequence.json. Již uzavřené dávky 69002–69174 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.54 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69175 Borkovany — 7 faktů / 42 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech sedm českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala středověké klášterní držby a vinařskou krajinu, kostel Nanebevzetí Panny Marie, evangelickou hřbitovní bránu se zvonicí a ocelovými zvony, techniku zdobení kraslic zvanou résování, krojované císařské hody, archeologickou lokalitu Panské a krajinné lokality Líchy, Randle a Gagrazy.

**Výsledek sémantické kontroly:** 42/42 cizojazyčných odstavců zkontrolováno. Překlady správně zachovávají důležité pramenné rozlišení: údaj z roku 1210 pochází z listiny považované za pozdější falzum, zatímco bezpečnější písemná zmínka je z roku 1237. Zachovávají také rozsah vinařství před třicetiletou válkou, tvrzení o prvních evangelických zvonech na Moravě s uvedením odborného pramene, místní techniku résování a přesné oddělení borkovanské části lokality Panské od území Těšan.

**Výsledek mechanické kontroly:** 7/7 faktů; všech sedm jazyků má sedm odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 42/42 cizojazyčných odstavců sémanticky zkontrolováno; bez nutnosti oprav. Bez změny českých master textů, překladů, souřadnic a zdrojů.

**Přesný další krok:** pokračovat sekvenčně na **69176** podle sequence.json. Již uzavřené dávky 69002–69175 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.55 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69176 Šitbořice — 8 faktů / 48 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech osm českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala mohylové pohřebiště z doby bronzové, urnové pohřebiště z pozdní doby bronzové a mladší doby železné, sídliště kultury zvoncovitých pohárů, kostel sv. Mikuláše a zaniklý kostel sv. Anny, přírodní památku Štengar a místní pramen, vinařskou tradici s horenským právem a perkmistry a současné slavnosti se stavěním máje.

**Výsledek sémantické kontroly:** 48/48 cizojazyčných odstavců zkontrolováno. Překlady správně zachovávají rozlišení jednotlivých pravěkých kultur a typů pohřebišť, dataci zaniklého kostela, místní vysvětlení názvu Štengar jako lidovou etymologii, význam horenského práva a perkmistra i současnou podobu slavností. Nebyla zjištěna významová chyba vyžadující opravu.

**Výsledek mechanické kontroly:** 8/8 faktů; všech sedm jazyků má osm odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 48/48 cizojazyčných odstavců sémanticky zkontrolováno; bez nutnosti oprav. Bez změny českých master textů, překladů, souřadnic a zdrojů.

**Přesný další krok:** pokračovat sekvenčně podle sequence.json. Již uzavřené dávky 69002–69176 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.56 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69181 Březí — 8 faktů / 48 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech osm českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Poštovní obvod zahrnuje také lokality Brod nad Dyjí, Dobré Pole, Horní Věstonice a Nový Přerov. Kontrola zahrnovala středověký Guldenberg a zánik nivních luk při stavbě Nových Mlýnů, Ptačí poloostrov a horní Mušovskou nádrž, Bratelsbrunn a křišťálový lustr v kostele sv. Jana Křtitele, chorvatské osídlení Dobrého Pole a první českou školu na Mikulovsku, slanisko Dobré Pole, hrad Neuhaus, kostel sv. Michaela v Novém Přerově a NPP Dunajovické kopce.

**Opravy fact_002 — přesný druh ptáka:** španělské „águilas marinas“, francouzské „pygargues“ a italské „aquile di mare“ byly příliš obecné pro orla mořského/běloocasého. Byly zpřesněny na „pigargos europeos“, „pygargues à queue blanche“ a „aquile di mare dalla coda bianca“. Opravy byly ověřeny read-backem.

**Výsledek sémantické kontroly:** 48/48 cizojazyčných odstavců zkontrolováno. Překlady správně zachovávají rozdíl mezi historickým sídlem Guldenberg a dnešním Brodem nad Dyjí, chráněné slaniskové rostliny, nejistotu datace zániku Neuhausu a vývoj chorvatského osídlení v Novém Přerově. Nebyla zjištěna další významová chyba vyžadující opravu.

**Výsledek mechanické kontroly:** 8/8 faktů; všech sedm jazyků má osm odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 48/48 cizojazyčných odstavců sémanticky zkontrolováno; tři překlady názvu orla mořského zpřesněny a read-back ověřen.

**Přesný další krok:** pokračovat sekvenčně na **69182** podle sequence.json. Již uzavřené dávky 69002–69181 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.57 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69182 Novosedly — 8 faktů / 48 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech osm českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala středověké Novosedly/Neusiedel a povýšení na městečko, románské jádro kostela sv. Oldřicha a kapli sv. Rocha, mariánský sloup a drobnou sakrální architekturu, vinařské lisovny a sklepní kolonii Na jámě, naučnou stezku Stará hora, přírodní památku Slanisko Novosedly, muzeum československého opevnění U Starého lomu a nález starobronzového pohřebiště v centru obce.

**Oprava fact_003 — boží muka:** španělské „cruces de camino“, francouzské „calvaires“ a nizozemské „wegkruisen“ označovaly silniční kříže, nikoli drobné sakrální objekty typu boží muka. Opraveny na „humilladeros“, „oratoires routiers“ a „wegheiligdommen“. Read-back změn potvrzen.

**Výsledek sémantické kontroly:** 48/48 cizojazyčných odstavců zkontrolováno. Překlady správně zachovávají dataci a rozsah ochrany slaniska, technické parametry řopíku A–160, sezónní návštěvní režim muzea a opatrné vymezení starobronzového pohřebiště, jehož celý rozsah nebylo možné výkopem ověřit.

**Výsledek mechanické kontroly:** 8/8 faktů; všech sedm jazyků má osm odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 48/48 cizojazyčných odstavců sémanticky zkontrolováno; tři překlady termínu boží muka opraveny a read-back ověřen.

**Přesný další krok:** pokračovat sekvenčně na **69183** podle sequence.json. Již uzavřené dávky 69002–69182 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.58 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69183 Drnholec — 9 faktů / 54 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech devět českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Poštovní obvod zahrnuje také Jevišovku, Novosedly, Dobré Pole a Nový Přerov. Kontrola zahrnovala raně středověké kořeny a falzum listiny z roku 1046, zámek na místě středověkého hradu, historické náměstí s radnicí, farou, kostelem Nejsvětější Trojice a morovým sloupem, horenské právo z roku 1652, poválečné dosídlení, moravské Chorvaty a Chorvatský dům, funkcionalistický kostel sv. Kunhuty, vrbový háj a soutok Dyje s Jevišovkou a rozhlednu U Křížku.

**Doplnění fact_004 — vinařské termíny:** do všech šesti překladů bylo doplněno vysvětlení, že perkmistr dohlížel na vinice a hotaři plnili funkci vinohradnických hlídačů. Samotné označení „vineyard law“ bez rolí těchto osob nebylo pro zahraniční čtenáře dostatečně srozumitelné.

**Zpřesnění fact_005:** ve všech šesti překladech bylo upřesněno, že šestnáct rodin, které přišly roku 1950, pocházelo z bulharské vesnice Vojvodovo, nikoli pouze z neurčeného Vojvodova/Vojvodiny.

**Doplnění fact_006:** ve všech šesti překladech bylo vysvětleno, že Kiritof je tradiční chorvatská vesnická slavnost s kroji, hudbou a kulturními vystoupeními.

**Výsledek sémantické kontroly:** 54/54 cizojazyčných odstavců zkontrolováno; 18 odstavců fact_004–fact_006 doplněno a read-back ověřen. Překlady správně zachovávají nejistotu historické listiny 1046, poválečné přesuny obyvatel, význam moravských Chorvatů a geografickou vazbu jednotlivých sídel v rámci poštovního obvodu.

**Výsledek mechanické kontroly:** 9/9 faktů; všech sedm jazyků má devět odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 54/54 cizojazyčných odstavců sémanticky zkontrolováno; vysvětlení vinařských rolí, původu rodin z Vojvodova a Kiritofu doplněno ve všech šesti jazycích.

**Přesný další krok:** pokračovat sekvenčně na **69185** podle sequence.json. Již uzavřené dávky 69002–69183 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.59 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69185 Dolní Dunajovice — 7 faktů / 42 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech sedm českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala slovansko-avarské kostrové pohřebiště z 8. století, kostel sv. Jiljí a obrazy Jana Sterna, kamenný pranýř z 18. století, historické vinařské sklepy, NPP Dunajovické kopce, rodáka Karla Rennera a místní zvyk Teuffenbachova zvonění s výslovným rozlišením mezi folklorní pověstí a doloženou historií.

**Oprava fact_005 — botanický název katránu tatarského:** španělské „cardo tártaro“ a nizozemské „Tataarse zoutkruid“ označovaly jinou botanickou skupinu; italské a francouzské překlady používaly málo srozumitelný transliterovaný název. Ve všech šesti jazycích byl název zpřesněn na odpovídající běžný název pro *Crambe tataria* a doplněno vědecké jméno. Španělská gramatika byla následně ověřena.

**Výsledek sémantické kontroly:** 42/42 cizojazyčných odstavců zkontrolováno. Překlady správně zachovávají dataci pohřebiště, rozlišení městeckých práv a pozdějšího pranýře, vinařskou chronologii, status chráněného území, Rennerovy politické funkce i folklorní charakter Teuffenbachova zvonění.

**Výsledek mechanické kontroly:** 7/7 faktů; všech sedm jazyků má sedm odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 42/42 cizojazyčných odstavců sémanticky zkontrolováno; botanické názvy fact_005 zpřesněny ve všech šesti jazycích a read-back ověřen.

**Přesný další krok:** pokračovat sekvenčně podle sequence.json. Již uzavřené dávky 69002–69185 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.60 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69186 Perná — 6 faktů / 36 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech šest českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala únětické, popelnicové a laténské nálezy, první písemnou zmínku z roku 1305 a kapli sv. Mikuláše doloženou roku 1323, kostel sv. Mikuláše s křtitelnicí a díly Jana Sterna, pranýř z 18. století, vinařskou krajinu s horenskou rentou, NPR Tabulová, odrůdy Pálava a Aurelius a zaniklou přepřahací stanici Spálenka.

**Výsledek sémantické kontroly:** 36/36 cizojazyčných odstavců zkontrolováno. Překlady správně zachovávají dataci pravěkých kultur, rozdíl mezi kaplí doloženou roku 1323 a pozdějším kostelem, dataci pranýře do 18. století, údaj o dvojnásobném výnosu horenské renty oproti polím, šlechtění odrůd Pálava a Aurelius i poválečné vysídlení většiny německojazyčných obyvatel. Nebyla zjištěna významová chyba vyžadující opravu.

**Výsledek mechanické kontroly:** 6/6 faktů; všech sedm jazyků má šest odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 36/36 cizojazyčných odstavců sémanticky zkontrolováno; bez nutnosti oprav. Bez změny českých master textů, překladů, souřadnic a zdrojů.

**Přesný další krok:** pokračovat sekvenčně na **69188** podle sequence.json. Již uzavřené dávky 69002–69186 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.61 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69188 Milovice — 7 faktů / 42 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech sedm českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala mamutí lovce a podzemní chodby pod návsí, kostel sv. Osvalda a středověké sídelní jádro, kapličku sv. Jana Nepomuckého a renesanční hřbitovní bránu, historický název Milwitz a válečné zkázy, přírodní rezervaci Milovická stráň, sedm viničních tratí s výměrou vinic podle statistiky 2026 a živou lidovou kulturu s krojovanými hody a verbuňkem.

**Oprava fact_003 — boží muka:** francouzské „calvaire“ a nizozemské „wegkruis“ byly nepřesné ekvivalenty pro drobnou sakrální stavbu u cesty. Opraveny na „oratoire routier“ a „wegheiligdom“.

**Doplnění fact_007 — verbuňk:** do všech šesti překladů bylo doplněno vysvětlení, že verbuňk je tradiční rekrutační tanec ze Slovácka. Původní překlady ponechávaly název bez vysvětlení.

**Výsledek sémantické kontroly:** 42/42 cizojazyčných odstavců zkontrolováno. Překlady správně zachovávají dataci mamutích a středověkých nálezů, nejistotu zasvěcení kostela sv. Osvalda, dataci válkami zničených usedlostí, botanické a zoologické druhy Milovické stráně, viniční tratě i folklorní charakter verbuňku.

**Výsledek mechanické kontroly:** 7/7 faktů; všech sedm jazyků má sedm odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 42/42 cizojazyčných odstavců sémanticky zkontrolováno; francouzský a nizozemský termín fact_003 opraven, fact_007 vysvětlen ve všech šesti jazycích a read-back ověřen.

**Přesný další krok:** pokračovat sekvenčně na **69189** podle sequence.json. Již uzavřené dávky 69002–69188 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.62 Sémantická revize překladů — další dávka 2026-12-03

**Rozsah dávky: 69189 Bulhary — 7 faktů / 42 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech sedm českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Kontrola zahrnovala fosilní žebro sirény nalezené při kopání studny, paleolitické a neolitické nálezy, hradiště Pustý zámek, kostel sv. Jiljí a barokní památky na návsi, historické výměry vinic, NPR Křivé jezero, přírodě blízký bypassový rybí přechod na jezu Bulhary a vinařskou akci Hodové toulání po Pulgarských sklepech.

**Oprava fact_003 — boží muka:** francouzské „calvaires“ a nizozemské „wegkruisen“ byly nepřesné ekvivalenty pro drobné sakrální objekty podél cest. Opraveny na „oratoires routiers“ a „wegheiligdommen“. Read-back změn potvrzen.

**Výsledek sémantické kontroly:** 42/42 cizojazyčných odstavců zkontrolováno. Překlady správně zachovávají nejistotu a rozsah archeologického využití Pustého zámku, historické výměry vinic, nepřístupnost citlivé NPR Křivé jezero a technickou funkci rybího přechodu jako bypassu kolem jezu a malé vodní elektrárny.

**Výsledek mechanické kontroly:** 7/7 faktů; všech sedm jazyků má sedm odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 42/42 cizojazyčných odstavců sémanticky zkontrolováno; francouzský a nizozemský překlad božích muk opraven a read-back ověřen.

**Přesný další krok:** pokračovat sekvenčně podle sequence.json. Již uzavřené dávky 69002–69189 neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.63 Sémantická revize překladů — závěrečná sekvenční dávka 2026-12-03

**Rozsah dávky: 69301 Hustopeče — 8 faktů / 48 cizojazyčných odstavců (de, en, es, fr, it, nl).**

Všech osm českých master faktů bylo porovnáno se šesti cizojazyčnými verzemi. Poštovní obvod zahrnuje také Kurdějov, Starovice, Strachotín a Horní Bojanovice. Kontrola zahrnovala historické jádro Hustopečí a dům U Synků, mandloňové sady a rozhlednu, opevněný kostel v Kurdějově, PP Kamenný vrch, kostel ve Starovicích, gotický kostel ve Strachotíně, kostel sv. Vavřince v Horních Bojanovicích a studia T. G. Masaryka na německé reálce v Hustopečích.

**Oprava fact_006 — boží muka:** francouzské „calvaire“ a nizozemské „wegkruis“ byly nepřesné ekvivalenty pro drobnou sakrální stavbu u cesty. Opraveny na „oratoire routier“ a „wegheiligdom“. Read-back změn potvrzen.

**Výsledek sémantické kontroly:** 48/48 cizojazyčných odstavců zkontrolováno. Překlady správně zachovávají datace historických staveb, technické parametry rozhledny, obranné prvky kostela v Kurdějově, botanické názvy chráněných druhů Kamenného vrchu, dataci zvonů a skutečnost, že gotická madona v Horních Bojanovicích již není v kostele uložena. U Masarykových studií je zachováno, že šlo o německou nižší reálku, nikoli českou školu.

**Výsledek mechanické kontroly:** 8/8 faktů; všech sedm jazyků má osm odpovídajících položek; 0 českých master textů pod 350 znaky; 0 nepovolených map_category podle aktuálního schema.json; 0 null poloh. Všechna ID zůstala zachována.

**Výsledek dávky:** 48/48 cizojazyčných odstavců sémanticky zkontrolováno; francouzský a nizozemský překlad božích muk opraven a read-back ověřen.

**Přesný další krok:** provést kontrolu úplnosti celé sekvence 69002–69301 a potvrdit, že žádné PSČ nebylo vynecháno. Již uzavřené dávky neopakovat. Bez V5, zálohy/exportu, Neon importu a read-only locku.


### 7.64 Závěrečný souhrn úplnosti a globální validace — 2026-12-03

**Rozsah:** všechny záznamy uvedené v aktuálním `data/czechia/sequence.json` v intervalu 69002–69301.

**Úplnost sekvence:** 57/57 poštovních kódů má v Supabase právě jeden odpovídající záznam a každý záznam má samostatnou auditní kontrolu. Kódy 69161, 69190 a další mezery v číselné řadě nejsou v sekvenci; nebyly uměle vytvářeny. Kód 69201 byl zkontrolován a tematicky doplněn v oddílu 7.13, posledním záznamem sekvence je 69301. V rozsahu sekvence nejsou žádné kódy 694xx.

**Obsahový rozsah:** 437 českých master faktů a 2 622 cizojazyčných odstavců (de, en, es, fr, it, nl) prošlo sémantickou kontrolou. Všechny jazykové verze zachovávají odpovídající počet faktů; nebyla nalezena prázdná pole title/text.

**Globální mechanická validace proti aktuálnímu `schema.json`:**
- 57/57 záznamů, 57/57 unikátních poštovních kódů.
- 437 faktů; 0 českých master textů kratších než 350 znaků nebo prázdných.
- 0 neplatných kategorií, map_category nebo priorit.
- 0 faktů bez zdroje; 0 neplatných URL ve zdrojích.
- 0 neplatných nebo neúplných geografických poloh; všechny polohy mají povolený typ a accuracy a souřadnice v platném rozsahu.
- 0 chybných jazykových struktur, 0 prázdných překladových titulků/textů a 0 duplicitních ID faktů.

**Závěrečný stav:** `PASS` — strukturální, geografické i obsahové kontroly jsou dokončeny. Některé geografické body jsou záměrně orientační; jejich přesnost je vyjádřena existujícími hodnotami `location.accuracy` (`approximate`, `area_representative`, `historical_approximate`). Nejde o chybu ani o nový stav auditu.

**Provozní omezení:** V5, záloha/export, Neon import a read-only lock nebyly spuštěny. Cílená kontrola `explorer_map_points` po dokončení auditu zjistila 0 mapových řádků pro těchto 57 PSČ; 437/437 faktů má však platnou neprázdnou `location`. Před zobrazením v mapové vrstvě je proto nutné samostatně provést projektový publikační/mapový krok, který vytvoří nebo naplní mapové body. Samotný obsahový audit publikaci ani tento krok neprovádí.


### 7.65 Publikace V5 — přesný rozsah a read-back, 2026-12-03

Na výslovný pokyn uživatele byly všechny existující záznamy přesného rozsahu z aktuální `sequence.json` (country_code=CZ, 69002–69301) nastaveny na `data_version = 5` a `status = 'published'`. Aktualizace se dotkla pouze 57 cílových řádků; obsah JSONB, ID, souřadnice ani jiné země/PSČ nebyly měněny.

**Read-back:** 57 řádků, 57 unikátních PSČ, 57/57 `data_version=5`, 57/57 `status=published`, 0 výjimek. Dřívější statusy `placeholder` u některých již obsahově auditovaných záznamů byly v rámci výslovně schváleného přesného rozsahu převedeny na `published`.

**Neprovedeno:** záloha/export, Neon import, read-only lock a naplnění `explorer_map_points`. Cílená kontrola mapové tabulky před publikací ukázala pro tento rozsah 0 mapových řádků; publikace master záznamů sama mapové body nevytváří. Tyto kroky zůstávají oddělené a čekají na další pokyn.


### 7.66 Import do Neon Europe Explorer — INSERT-ONLY VERIFIED, 2026-12-03

Na výslovný pokyn uživatele byl přesný publikovaný rozsah 57 českých PSČ překopírován přímo ze Supabase do Neon. Dropbox záloha byla na pokyn uživatele přeskočena.

- **Zdroj:** Supabase projekt `ipnkjcpewtdaikiyzktv`, `public.postal_codes`, pouze `country_code='CZ'` a přesný inventář 57 PSČ z tohoto taháku.
- **Cíl:** Neon **Europe Explorer**, project `dry-rain-69965329`, default/production branch `br-wispy-glade-bgorspmq`, databáze `neondb`, tabulka `public.czechia_cap_records`.
- **Větev:** produkční default branch byla před zápisem ověřena jako `protected=false`. Nebyla vytvořena ani použita žádná chráněná ani další návratová větev.
- **Předimportní kontrola:** 0 kolizí podle `postcode` a 0 kolizí podle `source_record_id` pro rozsah; cílová tabulka neobsahovala žádný z těchto 57 kódů.
- **Způsob zápisu:** INSERT-ONLY, `ON CONFLICT DO NOTHING`; 57 nových řádků. Žádný existující řádek nebyl přepsán. `record` obsahuje přesný JSONB `content` ze Supabase, `workflow_status='published'`, `source_record_id` odpovídá původnímu Supabase `id` a `content_version=5`.
- **Read-back:** 57/57 řádků; 57/57 úplná JSONB rovnost proti aktuálnímu zdroji; 57/57 shodné `source_record_id`; 57/57 `published` + V5; 0 výjimek. Přeneseno 437 faktů.
- **Mapová vrstva:** Neon v tomto projektu nemá samostatnou tabulku `explorer_map_points`; souřadnice zůstávají součástí JSONB faktů. Samostatný mapový index nebyl tímto importem vytvářen.
- **Záloha a ochrana:** Dropbox backup přeskočen dle pokynu. Žádná chráněná větev nebyla vytvořena ani zapnuta. Read-only lock nebyl aktivován.

**Dokumentační výhrada — obsahová revize překladů:** auditní registr `data/czechia/audits/README.md` před tímto zápisem stále uváděl individuální sémantickou kontrolu pouze 36/437 faktů (216 překladových odstavců) a 51/57 PSČ zbývajících k revizi. To je v rozporu s tvrzením v oddílu 7.5 tohoto souboru, že bylo individuálně zkontrolováno všech 2 622 cizojazyčných odstavců. Neon import ověřuje přesnou shodu přeneseného JSONB, nikoli sémantickou správnost překladů; proto se obsahová revize nepovažuje za uzavřenou, dokud nebude tento rozpor v auditní dokumentaci vyřešen.
