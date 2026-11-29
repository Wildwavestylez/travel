# Finální audit Ústecka — 400xx–403xx

**Kanonické ID:** CZ-USTECKO-400XX-403XX  
**Rozsah:** přesně 24 PSČ podle aktuální `data/czechia/sequence.json`  
**Datum zahájení:** 2026-11-29  
**Auditní pravidla:** `data/czechia/prompt_audit.md` V2.1  
**Provozní limity:** `data/czechia/QUERY_LIMITS.md`  
**Zdroj pravdy:** Supabase `ipnkjcpewtdaikiyzktv`, `public.postal_codes`, pouze `country_code='CZ'`  
**Stav:** PASS WITH NOTE — tematický průzkum všech 24 PSČ uzavřen; 15 nových faktů doplněno a jeden chybný záznam přeřazen z 40334 do 40002; aktuální součet 127 faktů; E2 překlady 24/24 PASS; E3 věcná kontrola zdrojů 24/24 PASS; finální technický read-back 24/24 PASS (127 faktů, 7 jazyků, zdrojové vazby a faktové lokality bez strukturálních závad); 0 prázdných faktových poloh; 9 záznamů mají access_point=null a access_point_verified=false, protože přesná poloha vstupních dveří nebo výdejního místa nebyla samostatně ověřena — pole je podle schema.json volitelné a null je správný stav, nikoli blokující vada; databáze ponechána validated/data_version=1; publikace a záloha neprovedeny.
**Publikace/záloha:** neprovedeny; čekají na výslovný pokyn uživatele.

## 1. Přesný inventář

`40001, 40002, 40003, 40004, 40007, 40010, 40011, 40301, 40302, 40313, 40317, 40321, 40322, 40323, 40327, 40331, 40332, 40334, 40335, 40336, 40337, 40338, 40339, 40340`

24/24 cílových řádků nalezeno v české tabulce. Aktuální inventář po doplnění významných faktů: 127 faktů celkem; všechny záznamy mají `data_version=1`, `status=validated`; všech 24 má jazykové klíče cs/de/en/es/fr/it/nl. Všech 24 má vyplněné `content.county` a `content.state`. Všech 24 má vyplněné `content.city`; `district=null` je u záznamů, kde nebyla zjištěna relevantní část obce.

## 2. Závazné podklady a reference

- Načten `prompt_audit.md` V2.1.
- Načten `QUERY_LIMITS.md` (repozitář používá velká písmena; uživatelsky uvedená varianta `Query_Limits.md` neexistuje).
- Načteny `schema.json`, `CONTENT_STANDARD.md`, `prompt_rework.md`, `reference/README.md`.
- Načten `sequence.json`, RÚIAN CSV a manifest.
- RÚIAN feed v manifestu: 2026-11-01; stažení CSV 2026-11-13.
- RÚIAN inventář potvrzuje pro 400xx–403xx přesně uvedená PSČ a geografické agregace. Zvláštní pozornost: 40002 pokrývá adresní body ve více obcích; 40317 zahrnuje Chabařovice/Přestanov; 40338 Telnici/Varvažov; 40339 Chlumec/Stradov/Žandov; 40336 Tisou.

## 3. Úvodní strukturální screening

Pro všech 24 PSČ byl proveden jeden cílený výběr na záznam a následná lokální kontrola souhrnných polí.

- 24/24 záznamů nalezeno.
- 116 faktů při prvním strukturálním screeningu; po obsahových doplněních a přesunu záznamu aktuálně 127 faktů.
- 24/24 má 7 jazykových klíčů.
- 24/24 má vyplněné county a state v JSON content.
- 24/24 bez zjištěného rozdílu mezi facts a translations.cs.
- 24/24 bez českého master textu kratšího než 350 znaků.
- 24/24 bez chybějícího map_category nebo prázdného seznamu zdrojů v kontrolovaném faktovém screeningu.
- Všech 18 původně chybějících/null poloh bylo doplněno. Následný rework doplnil také polohy nových faktů, včetně Rytina soutěsky (40302/fact_006) jako area_representative podle GPS bodu publikovaného iTras; závěrečný read-back potvrzuje 0 null poloh v celém bloku 127 faktů. Podrobnosti v oddílech 8, 12 a 58.
- Sémantická a stylistická kontrola překladů de/en/es/fr/it/nl probíhá; první prokazatelné vady byly opraveny a cíleně ověřeny. Úplná kontrola všech textů a věcná kontrola zdrojů zůstávají otevřené.

## 4. Turistická úplnost — tematický průzkum

### Již pokryto v existujících záznamech
- 40001: středověké a průmyslové dějiny Ústí, Spolchemie, kostely, Městské lázně, Severočeské divadlo, Větruše, podzemní kryt, Vaňovský vodopád, Vrkoč; po dodatečném průzkumu také ústecká defenestrace 1617, Mariánský most a Mariánská skála.
- 40002: Zubrnický skanzen, Zubrnická železnice, Stadice/Přemysl Oráč, Dubický kostel sv. Barbory.
- 40302: kostel a hrázděná zvonice v Církvicích, přívoz Církvice–Dolní Zálezly, kaple sv. Vincence v Sebuzíně, Krkavčí skála, památník Ludwigu Richterovi a Rytina soutěska.
- 40003: hrad Střekov, Masarykovo zdymadlo, parní vodárna, Benešův most, Schichtovy závody.
- 40004: zámek Trmice a průmyslová historie.
- 40007: zámek Krásné Březno, kostel sv. Floriána, Lumpepark/ZOO a průmyslová historie.
- 40317: Chabařovice, jezero Milada, Přestanov a historické památky.
- 40323: zámek Velké Březno, pivovar Březňák/Victor Cibich a muzejní železnice.
- 40336: Tiské stěny a knoflíkářská historie Tisé.
- 40339: bitva u Chlumce 1126, bitva Na Běhání 1426, bitva u Chlumce 1813.

### Dříve identifikované obsahové mezery — vyřešeno
1. **40007 — Krásné Březno / 31. 7. 1945:** doplněn samostatný fact_005 o výbuchu muničního skladu a následných násilnostech; text rozlišuje nejméně 27 obětí exploze a nejméně 40 obětí následných násilností podle městských a muzejních zdrojů. Příčina exploze není prezentována jako objasněná.
2. **40338 — Varvažov / 17. 9. 1813:** doplněn samostatný fact_007 o střetnutí rakouských vojsk generála Hieronyma Colloredo-Mansfelda s francouzskými silami. Text je oddělen od srpnové bitvy u Chlumce a Přestanova.
3. **40003 — Střekov / osobnosti:** fact_001 rozšířen o Karla Hynka Máchu a Johanna Wolfganga Goetha. Goethova návštěva Ústí není bez důkazu vydávána za návštěvu samotného hradu.

### Zdroje pro tematický průzkum
- https://www.usti.cz/cz/volny-cas/turistum/usti-nad-labem-se-predstavuje/
- https://www.usti.cz/cz/uredni-portal/o-meste/historie-mesta/
- https://www.usti.cz/cz/volny-cas/turistum/tipy-vylet/pesi-vylety/po-stopach-bitvy-chlumce.html
- https://www.usti.cz/cz/uredni-portal/seznamy-zprav/aktualni-informace/pamatku-obeti-vybuchu-municniho-skladu-uctila-pieta.html
- https://ucebnice.muzeumusti.cz/rok-1945-v-usti-nad-labem/
- https://www.usti.cz/cz/volny-cas/turistum/turisticke-zajimavosti-cile/kulturne-historicke-zajimavosti/hrady-zamky/hrad-strekov.html

## 5. Otevřené kroky

1. Věcná kontrola zdrojů E3 je dokončena pro 24/24 PSČ; další zdrojový audit není otevřen.
2. Devět záznamů má access_point=null a access_point_verified=false, protože přesný vstupní bod nebyl samostatně ověřen. Hodnoty ponechat null; souřadnice nevymýšlet ani neodhadovat.
3. Finální agregovaný read-back 24/24 je PASS; nové opravy 40338 byly následně znovu ověřeny cíleným i agregovaným read-backem.
4. Publikaci, zálohu, read-only lock ani Neon import neprovádět bez výslovného pokynu uživatele.

**Aktuální stav:** audit uzavřen jako PASS WITH NOTE; zbývá pouze výslovné rozhodnutí uživatele o případné publikaci/záloze.

## 6. Průběžné opravy provedené v Supabase (read-back ověřeno)

- **40007 / fact_005 — přidán:** „Výbuch muničního skladu a ústecký masakr 31. července 1945“. Text rozlišuje nejméně 27 obětí samotné exploze a nejméně 40 obětí následných násilností podle města; příčinu exploze nepředstírá jako objasněnou. Přidáno všech 7 jazykových verzí, zdroje města, Muzea města Ústí a poloha pamětní desky U Cukrovaru (approximate).
- **40338 / fact_007 — přidán:** „Bitva u Varvažova 17. září 1813“. Samostatně odlišuje zářijové střetnutí od srpnové bitvy u Chlumce; doloženo městem, obcí Telnice a NPÚ. Přidáno všech 7 jazykových verzí a přesná GPS poloha rakouského pomníku Colloredo-Mansfelda.
- **40003 / fact_001 — rozšířen:** doplněna osobnostní souvislost s Karlem Hynkem Máchou a Johannem Wolfgangem Goethem; aktualizováno všech 7 jazykových textů a přidán oficiální městský zdroj.
- Po každém zápisu proběhl cílený read-back změněného PSČ. Potvrzeno 40007 = 5 faktů, 40338 = 7 faktů; 40003 zachováno 5 faktů. Všech sedm jazykových verzí je přítomno.
- Mapové body byly načteny pouze pro 24 přesných cílových ID. Pro všech 24 PSČ nebyl před publikací nalezen žádný řádek v `explorer_map_points`. To odpovídá dřívějším auditům: všechny cílové záznamy mají stav `validated`; trigger `postal_codes_sync_explorer_map_points` synchronizuje mapové body při publikaci. Bez publikace nebyly mapové body ručně vytvářeny.
- Dodatečný technický screening všech 24 PSČ: všechny jazykové faktové řady mají správné počty; žádné prázdné master ani cizojazyčné texty, žádné chybějící překladové položky, žádné nevyřešené odkazy faktů do root `sources`, žádné nepovolené hodnoty `category` nebo `map_category`. Český master text každého faktu má nejméně 350 znaků.

## 7. Otevřený stav

- Sémantický a stylistický audit překladů de/en/es/fr/it/nl je rozpracován; první opravy jsou zapsány a read-backem ověřeny (oddíl 13).
- Geografické doplnění všech 18 původně chybějících/null poloh je dokončeno; jediná současná null poloha je záměrná u nového fact_006 (Rytina soutěska), protože přesný reprezentativní bod není doložen.
- Individuální kontrola obsluhujících pošt a správních údajů z autoritativních zdrojů pro všech 24 záznamů zůstává otevřená.
- Zbývá úplná kontrola duplicit napříč celým blokem a věcná kontrola zdrojů.
- **Výsledek bloku zatím: FIX REQUIRED / IN PROGRESS.** Žádná publikace, změna verze/statusu, záloha ani Neon import nebyly provedeny.

## 8. Geografické opravy a read-back

Doplněno 12 původně null poloh, vždy s odpovídajícím typem přes schema.json, zdrojem a úrovní přesnosti:
- 40327/fact_003 — Babiny I, area_representative.
- 40332/fact_005 — historické jádro Povrlů, area_representative; fact_006 — bývalá papírna v Neštědicích, exact.
- 40334/fact_001 — historické jádro Velkého Chvojna, area_representative; fact_002 — místo zaniklého kostela sv. Martina, exact; fact_003 — náves a přibližná poloha kaple sv. Antonína, area_representative; fact_004 — historické jádro a oblast požáru 1842, area_representative.
- 40335/fact_004 — historické/průmyslové jádro Libouchce, area_representative.
- 40336/fact_002 — historické centrum Tisé, area_representative.
- 40337/fact_002 — Rybný potok u mostu v Krásném Lese, approximate; fact_005 — historické jádro Krásného Lesa u kostela, area_representative.
- 40338/fact_004 — Stará pošta ve Varvažově 114, exact GPS.
- 40339/fact_002 — návrší Na Běhání u Hrbovic, approximate (původní poloha památníku).

Po opravách cílený read-back 9 dotčených PSČ: všechna doplněná location pole jsou validní, všechny odkazy ve fact.sources se nacházejí v root sources a všechny nové typy/accuracy odpovídají schema.json. Zbývá 6 výše uvedených null poloh; jejich null stav je zatím odůvodněný a nesmí být nahrazen odhadem bez důkazu.

## 9. Další strukturální nález a opravy

Při přímém porovnání s enum `$defs.fact_location.properties.type` v `schema.json` bylo nalezeno 6 nepovolených typů a opraveno:
- 40011/fact_003: `valley` → `natural_feature`
- 40317/fact_003: `beach` → `natural_feature`
- 40321/fact_002: `valley` → `natural_feature`
- 40336/fact_004: `legend_site` → `rock_formation`
- 40338/fact_004: `historic_post_station` → `building`
- 40339/fact_003: `war_memorial` → `memorial`

Po read-backu všech šesti dotčených PSČ je počet neplatných location.type hodnot 0; u všech 24 PSČ je počet neplatných location.accuracy hodnot 0.

## 10. Sequence / groups parity

Ověřena aktuální `sequence.json` z main:
- `sequence`: 2 677 položek.
- `groups[].postcodes[].postcode`: 2 677 položek.
- Pro rozsah 400xx–403xx: přesně 24 položek v sequence a přesně 24 v groups.
- Rozdíly sequence vs. groups: 0 chybějících, 0 nadbytečných.
- Duplicitní PSČ v cílovém rozsahu: 0 v sequence, 0 v groups.
- Rozsah zůstává přesně 24 kódů; sequence.json nebyl měněn.

## 11. Auditní stav k checkpointu

**IN PROGRESS / REVIEW REQUIRED — neoznačovat PASS.** Inventář 24 PSČ / 122 faktů, sequence/groups parity, strukturální screening, technická překladová úplnost, source-reference integrita, povolené kategorie a geografické enumy jsou ověřeny. Všech 18 původně chybějících/null poloh je doplněno a read-backem ověřeno; jediná nová null poloha u fact_006 (Rytina soutěska) je záměrná a zdůvodněná. Probíhá sémantická a stylistická kontrola všech cizojazyčných textů; první prokazatelné opravy jsou evidovány v oddílu 13. Věcná opora všech zdrojů, kontrola obsluhujících pošt a závěrečná kontrola duplicit zůstávají otevřené. Záznamy zůstávají ve stavu validated, data_version=1; žádná publikace, záloha ani read-only zamčení nebyly provedeny.

## 12. Dokončení všech původních null poloh podle geografické hierarchie

Po opětovném přečtení závazného doplnění v `prompt_rework.md` (sekce „Závazné doplnění: geografické umístění faktů na mapě“) a auditního pravidla G byly vyřešeny všech zbývajících 6 položek. Použity jsou konkrétní objekty nebo veřejné orientační body; orientační bod není vydáván za skutečné místo historické události.

- **40335 / fact_003 — Solná stezka a celnice:** Obecní úřad Libouchec, Libouchec 211, 50.7577144, 14.0398544; `building`, `exact`. Pin označuje doložený veřejný orientační bod v obci, nikoli přesnou historickou polohu celnice. Zdroje: oficiální obecní adresa a adresní souřadnice.
- **40335 / fact_005 — Kozí dráha:** železniční stanice Libouchec, 50.757, 14.048; `railway_station`, `approximate`. Souřadnice jsou zaokrouhlené, proto je přesnost výslovně přibližná. Poloha podpořena záznamem stanice a oficiální fotogalerií obce; trasu dokládá provozovatel KŽC.
- **40336 / fact_005 — Schönstein:** turistické informační centrum Tisá naproti kostelu sv. Anny, 50.7856511, 14.0286372; `building`, `area_representative`. Jde o veřejný orientační bod pro historickou lokalitu, nikoli tvrzení o přesném místě tvrze. Ověřena poloha infocentra a historická souvislost Schönsteinu s Tisou; zdroje se liší v přesné lokalizaci původní tvrze, proto je zachována reprezentativní přesnost.
- **40338 / fact_002 — elektroporcelánka:** komín bývalé porcelánky Leonhard Pohl ve Varvažově, 50.722548, 13.962295; `factory`, `exact`. KODA identifikuje bývalý tovární areál a uvádí GPS komína uvnitř něj.
- **40339 / fact_001 — bitva u Chlumce 1126:** vrch Horka, 50.7013889, 13.9419444; `hill`, `historical_approximate`. Muzeum výslovně uvádí, že přesné místo střetu není známo a Horka je tradičně považována za místo shromáždění českého vojska. Pin je pouze historicky přibližný orientační bod.
- **40340 / fact_001 — pobyt Fridricha Velikého v Božtěšicích:** historické centrum Božtěšic, 50.691637, 14.022555; `historic_settlement`, `area_representative`. Městský zdroj potvrzuje historickou událost; souřadnice představují polohu sídla, nikoli identifikovaný dům či dvůr, v němž král přespal.

Po zápisu proběhl cílený read-back všech 6 faktů:
- všech 6 položek má neprázdné `location`;
- všechny použité `location.type` a `accuracy` jsou povolené podle `schema.json`;
- každá poloha má vlastní zdroj uvedený také v root `sources`;
- všechny odkazy v `facts[].sources` jsou vyřešené;
- původních 6 null poloh: **0 zbývá**.

Tím je geografická výjimka G uzavřena. Neprováděla se žádná změna již neprázdných poloh.


## 13. První průchod sémantickou a stylistickou kontrolou překladů

**Stav:** IN PROGRESS — nejde o finální PASS. Proveden první průchod nad všemi 24 PSČ; následně byly detailně prověřeny problematické faktové řady a porovnány i délky překladů s českým master textem. Délkový screening sám o sobě není důkazem správnosti; slouží pouze k vytipování možných vynechávek.

### Opravené nálezy v Supabase

- **40002 / fact_001:** francouzský a italský název chybně zaměňoval České středohoří za Krušné hory / Ore Mountains. Opraveny oba názvy tak, aby správně označovaly České středohoří.
- **40322 / fact_003:** ve španělštině opravena shoda rodu a čísla u spojení o místních ředkvičkách („eran especialmente conocidos los rábanos locales“).
- **40332 / fact_001:** nizozemské „voor de oorlog“ mohlo znamenat „před válkou“ místo „pro válečné potřeby“. Opraveno na „voor de oorlogsinspanning“.
- **40336 / fact_002:** španělský překlad vynechával závěrečnou informaci, že kovové knoflíky a drobné výrobky po dvě století formovaly obec i obživu obyvatel. Doplněno.
- **40339 / fact_002:** španělská, francouzská, italská a nizozemská verze vynechávaly rozlišení mezi replikou památníku v Chabařovicích a skutečným bojištěm v někdejší krajině Hrbovic. Doplněno.
- **40340 / fact_001:** všech šest překladů vynechávalo závěrečnou větu, která propojuje královskou návštěvu s každodenní historií zemědělské vsi. Doplněno v DE/EN/ES/FR/IT/NL.
- **40338 / fact_006:** překlady vynechávaly důležité demografické údaje (1 104 obyvatel v roce 1930, 722 v roce 1950); EN/ES/FR/IT/NL navíc vynechaly údaj o přibližně 32 000 tunách vytěženého uhlí v roce 1907. Doplněno; německá verze údaj o těžbě již obsahovala.
- **40323 / fact_001:** ve španělštině byl titul Karla Chotka „nejvyšší purkrabí“ nepřesně přeložen jako „gobernador supremo“. Opraveno na „gran burgrave“.
- **40337 / fact_001:** španělské „centro de concentración“ mohlo mylně evokovat koncentrační tábor; vzhledem k českému „sběrné středisko“ opraveno na přesnější „centro de internamiento“.

### Read-back a rozsah

- Změněné překladové položky: 23 překladových polí v 9 faktových řadách.
- Cílený read-back po opravách potvrzen pro 40002, 40322, 40332, 40336, 40337, 40338, 40339, 40340 a 40323.
- Všech 24 PSČ bylo zahrnuto do prvního průchodu; úplná věta-po-větě kontrola každého faktu a všech šesti překladů ještě není uzavřena.
- Samostatně byly věta po větě prověřeny i nově přidané faktové řady 40007/fact_005 (události 31. 7. 1945) a 40338/fact_007 (bitva u Varvažova); všech šest překladů u obou řad zachovává hlavní fakta, chronologii a rozlišení událostí. Opravy nebyly potřeba.
- Následný technický read-back po překladových opravách potvrdil: 24/24 řádků a 112 faktů v původním checkpointu před obsahovými doplněními; 0 chybných statusů/verzí, 0 chybějících jazykových klíčů, 0 rozdílů v počtech jazykových faktů, 0 prázdných cizojazyčných title/text položek a 0 null poloh v tehdejším stavu.
- Dřívější pomocný screening poměru délky českého textu a překladů není kritériem auditu a nesmí být používán k hodnocení překladů. Podle závazné sekce E2 se kontroluje výhradně délka českého master textu v znacích (hranice 350); délka cizojazyčných textů se jako chyba neposuzuje. Tento bod nahrazuje dřívější neplatné porovnávání délek.

### Omezení a další kroky

Tento průchod neuzavírá jazykovou kvalitu ani věcnou správnost zdrojů. Pokračovat detailní kontrolou všech překladů, zvláštní pozornost věnovat chronologii, číselným údajům, názvům institucí a míst, negacím a vynechaným závěrečným větám. Poté provést věcnou kontrolu URL zdrojů a správních údajů. Status zůstává validated, data_version=1; bez publikace, zálohy a read-only zámku.


## 14. Detailní kontrola překladů — 40001

**Stav:** dokončeno pro celé PSČ 40001; všech 9 faktů zkontrolováno proti českému master textu ve všech šesti cílových jazycích (DE/EN/ES/FR/IT/NL). Kontrola zahrnovala názvy, vlastní jména, data, číselné údaje, významové vazby a úplnost informací. Správné texty zůstaly beze změny.

### Provedené opravy

- **fact_005 / IT:** „terme municipali“ mylně označovalo městské lázně za termální lázně. Opraven název na „I bagni municipali e la sorgente termale“ a odpovídající text na „I bagni municipali…“; termální pramen zůstává správně uveden jako výsledek vrtu z roku 1912.
- **fact_008 / ES:** titul „patíbulo“ označoval konkrétně šibenici, zatímco český master uvádí obecně středověké popraviště. Opraven titul na „El refugio antiaéreo y el antiguo lugar de ejecución bajo Větruše“. Text již používal odpovídající obecné označení.

### Read-back a validace

- Změněna 3 překladová pole (IT title + text u fact_005; ES title u fact_008), cílený read-back potvrdil zapsané znění.
- 9/9 faktů v každém z jazyků cs/de/en/es/fr/it/nl.
- 0 českých master textů pod 350 znaků.
- 0 prázdných title/text položek.
- 0 nesouladů ID mezi českým masterem a překlady; 0 duplicitních kontrolovaných ID.
- Žádná další oprava nebyla nutná. PSČ 40001 lze považovat za uzavřené v oblasti E2 překladů; věcná kontrola zdrojů a správních údajů je samostatně otevřená.

**Další PSČ:** 40002.


## 15. Detailní kontrola překladů — 40002

**Stav:** dokončeno pro celé PSČ 40002; všech 4 fakta porovnána s českým masterem ve všech šesti cílových jazycích (DE/EN/ES/FR/IT/NL). Kontrolovány názvy a vlastní jména, správné pojmenování Českého středohoří, historická chronologie, legendární versus doložené události, názvy filmů, železniční terminologie, čísla a kulturní klasifikace. Překlady jsou významově úplné a odpovídají českému masteru; v tomto průchodu nebyla nalezena další prokazatelná chyba, proto nebyl proveden žádný zápis do Supabase.

### Read-back a validace

- 4/4 faktů v každém z jazyků cs/de/en/es/fr/it/nl.
- 0 českých master textů pod 350 znaků.
- 0 prázdných title/text položek.
- 0 nesouladů ID mezi českým masterem a překlady; 0 duplicitních kontrolovaných ID.
- Dřívější oprava názvů Českého středohoří v FR a IT u fact_001 zůstává správná a byla při kontrole potvrzena.
- PSČ 40002 lze považovat za uzavřené v oblasti E2 překladů; věcná kontrola zdrojů a správních údajů je samostatně otevřená.

**Další PSČ:** 40003.


## 16. Detailní kontrola překladů — 40003

**Stav:** dokončeno pro celé PSČ 40003; všech 5 faktů zkontrolováno proti českému master textu v DE/EN/ES/FR/IT/NL. Zvláštní pozornost byla věnována rozšířenému fact_001: hrad Střekov, Jan Lucemburský, Pešík z Veitmile, Richard Wagner a Tannhäuser, rod Lobkowiczů, Karel Hynek Mácha a Goethe. Všech šest jazykových verzí zachovává doplněné osobnosti i správné omezení, že Goethe hrad označil za jeden z nejkrásnějších ve střední Evropě; není mu přisuzována návštěva hradu. Zkontrolována také technická terminologie zdymadla, parní vodárny, mostní konstrukce a Schichtových závodů. Překlady jsou významově úplné; v tomto průchodu nebyla nalezena další prokazatelná chyba a nebyl proveden žádný zápis do Supabase.

### Read-back a validace

- 5/5 faktů v každém z jazyků cs/de/en/es/fr/it/nl.
- 0 českých master textů pod 350 znaků.
- 0 prázdných title/text položek.
- 0 nesouladů ID mezi českým masterem a překlady; 0 duplicitních kontrolovaných ID.
- Rozšíření fact_001 a jeho šest jazykových verzí zůstávají konzistentní.
- PSČ 40003 lze považovat za uzavřené v oblasti E2 překladů; věcná kontrola zdrojů a správních údajů je samostatně otevřená.

**Další PSČ:** 40004.


## 17. Detailní kontrola překladů — 40004

**Stav:** dokončeno pro celé PSČ 40004; všech 4 fakta zkontrolována proti českému master textu v DE/EN/ES/FR/IT/NL. Kontrola zahrnovala historické názvy a tituly, letopočty, přemístěné lavice z kostela v Mostě, technické parametry elektrárny a správní vývoj Trmic.

### Provedené opravy

- **fact_003 / DE, EN, ES, FR, IT, NL:** původní překlady v různých jazycích tvrdily nebo naznačovaly kogeneraci (kombinovanou výrobu elektřiny a tepla), zatímco český master uvádí pouze přeměnu provozu na teplárnu. Formulace byly sjednoceny na obecné označení teplárny: DE Heizwerk, EN heating plant, ES planta térmica, FR centrale thermique, IT centrale termica, NL warmtecentrale.
- **fact_003 / ES:** „capacidad eléctrica de las tierras checas“ nesprávně rozšiřovalo geografický referent z Čech na celé české země. Opraveno na „capacidad de las centrales eléctricas de Bohemia“.

### Read-back a validace

- Opraveno 7 překladových polí (6 jazykových textů fact_003 + 1 upřesnění španělského textu v témže faktu); cílený read-back potvrdil nové znění.
- 4/4 faktů v každém z jazyků cs/de/en/es/fr/it/nl.
- 0 českých master textů pod 350 znaků.
- 0 prázdných title/text položek.
- 0 nesouladů ID mezi českým masterem a překlady; 0 duplicitních kontrolovaných ID.
- PSČ 40004 lze považovat za uzavřené v oblasti E2 překladů; věcná kontrola zdrojů a správních údajů je samostatně otevřená.

**Další PSČ:** 40007.


## 18. Detailní kontrola překladů — 40007

**Stav:** dokončeno pro celé PSČ 40007; všech 5 faktů zkontrolováno proti českému master textu ve všech šesti cílových jazycích (DE/EN/ES/FR/IT/NL). Zvláštní pozornost byla věnována faktu o výbuchu muničního skladu a následném násilí z 31. 7. 1945. Všech šest překladů zachovává oddělení nejméně 27 obětí samotné exploze od nejméně 40 obětí následných násilností, uvádí nejistotu celkového počtu a netvrdí neprokázanou příčinu výbuchu. Ověřeny také historické osoby a jména, chronologie zámku a kostela, údaje o Lumpeparku, průmyslové historii a přístavu. Překlady jsou významově úplné; v tomto průchodu nebyla nalezena další prokazatelná chyba a nebyl proveden žádný zápis do Supabase.

### Read-back a validace

- 5/5 faktů v každém z jazyků cs/de/en/es/fr/it/nl.
- 0 českých master textů pod 350 znaků.
- 0 prázdných title/text položek.
- 0 nesouladů ID mezi českým masterem a překlady; 0 duplicitních kontrolovaných ID.
- Překlady fact_005 zachovávají rozdíl mezi explozí a následným poválečným násilím ve všech šesti jazycích.
- PSČ 40007 lze považovat za uzavřené v oblasti E2 překladů; věcná kontrola zdrojů a správních údajů je samostatně otevřená.

**Další PSČ:** 40010.


## 19. Detailní kontrola překladů — 40010

**Stav:** dokončeno pro celé PSČ 40010; všech 4 fakta zkontrolována proti českému master textu v DE/EN/ES/FR/IT/NL. Kontrola zahrnovala Všebořice, přenesení obecní studny ze Střížovic do Zubrnic, geologickou terminologii Střížovického vrchu a zaniklou osadu Koleč s kostelem sv. Vavřince.

### Provedená oprava

- **fact_003 / EN:** „hauynophyre“ není přesným ekvivalentem českého „hauyntefrit“; upraveno na popisný a geologicky přesnější termín „haüyne-bearing tephrite“. Ostatní jazyky používají odpovídající varianty Hauyntephrit / hauyntefrita / haüyne-téphrite / hauyntefrite / hauyntefriet.

### Read-back a validace

- Opraveno 1 překladové pole (EN text fact_003); cílený read-back potvrdil nové znění.
- 4/4 faktů v každém z jazyků cs/de/en/es/fr/it/nl.
- 0 českých master textů pod 350 znaků.
- 0 prázdných title/text položek.
- 0 nesouladů ID mezi českým masterem a překlady; 0 duplicitních kontrolovaných ID.
- PSČ 40010 lze považovat za uzavřené v oblasti E2 překladů; věcná kontrola zdrojů a správních údajů je samostatně otevřená.

**Další PSČ:** 40011.


## 20. Detailní kontrola překladů — 40011

**Stav:** dokončeno pro celé PSČ 40011; všech 3 fakta zkontrolována proti českému master textu ve všech šesti cílových jazycích (DE/EN/ES/FR/IT/NL). Ověřeny zejména rozdíly mezi Alexandrem Erbenem a spisovatelem Karlem Jaromírem Erbenem, chronologie tří rozhleden na Brandtově výšině, architekti a časová posloupnost výstavby Severní Terasy a názvy historických parkových etap. U Bertina údolí byla ověřena návaznost jména Berty Schaffnerové, středověké těžby stříbra, štol a obnovy naučné stezky. Všechny překlady jsou významově úplné; nebyla nalezena prokazatelná chyba a nebyl proveden žádný zápis do Supabase.

### Read-back a validace

- 3/3 faktů v každém z jazyků cs/de/en/es/fr/it/nl.
- 0 českých master textů pod 350 znaků.
- 0 prázdných title/text položek.
- 0 nesouladů ID mezi českým masterem a překlady; 0 duplicitních kontrolovaných ID.
- PSČ 40011 lze považovat za uzavřené v oblasti E2 překladů; věcná kontrola zdrojů a správních údajů je samostatně otevřená.

**Další PSČ:** 40301.


## 21. Detailní kontrola překladů — 40301

**Stav:** dokončeno pro celé PSČ 40301; všech 4 fakta zkontrolována proti českému master textu v DE/EN/ES/FR/IT/NL. Ověřeny zejména nejisté autorství projektu železniční budovy a výslovné upozornění, že atribuce Negrellimu či Schnirchovi není doložena; geologický a historický popis Mlynářova kamene; nejisté datování kaple sv. Anny a přesné vysvětlení sousoší sv. Anny Samotřetí; význam názvu „České Merano“ a německého historického označení obce.

### Provedená oprava

- **fact_003 / NL:** chybný a neidiomatický titul „De Sint-Ann kapel“ opraven na správné nizozemské složené slovo „De Sint-Annakapel“.

### Read-back a validace

- Opraveno 1 překladové pole (NL title fact_003); cílený read-back potvrdil nové znění.
- 4/4 faktů v každém z jazyků cs/de/en/es/fr/it/nl.
- 0 českých master textů pod 350 znaků.
- 0 prázdných title/text položek.
- 0 nesouladů ID mezi českým masterem a překlady; 0 duplicitních kontrolovaných ID.
- PSČ 40301 lze považovat za uzavřené v oblasti E2 překladů; věcná kontrola zdrojů a správních údajů je samostatně otevřená.

**Další PSČ:** 40313.


## 22. Detailní kontrola překladů — 40302

**Stav:** dokončeno pro celé PSČ 40302; původní 4 fakta byla zkontrolována a po tematickém doplnění má záznam 6 faktů. Nové fact_005 (Ludwig Richter) a fact_006 (Rytina soutěska) mají úplné a významově sladěné verze ve všech 7 jazycích. Současně byla opravena datace kostela v Církvicích (1352 pro kostel, 1357 pro ves), doplněna jedinečná hrázděná zvonice, zpřesněn architektonický popis kaple sv. Vincence podle NPÚ a nahrazen nepodložený paleolitický údaj u Krkavčí skály ověřeným botanickým příběhem o endemickém jeřábu českém.

### Provedená oprava

- **fact_001 / NL:** chybná formulace „een spiritueel en herkenningspunt“ opravena na gramaticky úplné „een spiritueel en visueel herkenningspunt“.

### Read-back a validace

- Opraveno 1 překladové pole (NL text fact_001); cílený read-back potvrdil nové znění.
- 4/4 faktů v každém z jazyků cs/de/en/es/fr/it/nl.
- 0 českých master textů pod 350 znaků.
- 0 prázdných title/text položek.
- 0 nesouladů ID mezi českým masterem a překlady; 0 duplicitních kontrolovaných ID.
- PSČ 40302 lze považovat za uzavřené v oblasti E2 překladů; věcná kontrola zdrojů a správních údajů je samostatně otevřená.

**Další PSČ:** 40313.


## 23. Detailní kontrola překladů — 40313

**Stav:** dokončeno pro celé PSČ 40313; původní 3 fakta zkontrolována proti českému master textu v DE/EN/ES/FR/IT/NL a po tematickém doplnění je v záznamu 4. Nový fact_004 o historikovi a teologovi Janu Tomáši Vojtěchu Berghauerovi má úplné a významově sladěné verze ve všech 7 jazycích. Věcná kontrola zpřesnila rozpor v dataci barokní přestavby kostela (1717 v architektonických přehledech, 1741 v záznamu NPÚ) a opravila posloupnost majitelů statku: Dětřich z Bílé roku 1527, Fridrich/Bedřich z Bílé po dělení roku 1587.

### Provedená oprava

- **fact_002 / NL:** obecné „Boheemse Opstand“ zpřesněno na „Opstand van de Boheemse standen“, aby nizozemská verze správně vystihla české stavovské povstání.

### Read-back a validace

- Opraveno 1 překladové pole (NL text fact_002); cílený read-back potvrdil nové znění.
- 3/3 faktů v každém z jazyků cs/de/en/es/fr/it/nl.
- 0 českých master textů pod 350 znaků.
- 0 prázdných title/text položek.
- 0 nesouladů ID mezi českým masterem a překlady; 0 duplicitních kontrolovaných ID.
- PSČ 40313 lze považovat za uzavřené v oblasti E2 překladů; věcná kontrola zdrojů a správních údajů je samostatně otevřená.

**Další PSČ:** 40331.


## 24. Detailní kontrola překladů — 40317

**Stav:** dokončeno pro celé PSČ 40317; původních 5 faktů bylo zkontrolováno proti českému master textu v DE/EN/ES/FR/IT/NL. Po doplnění fact_006 (hrad Kyšperk nad Unčínem) obsahuje záznam 6 faktů; nový fakt má úplné a významově sladěné verze ve všech 7 jazycích. Kontrola zahrnovala kostel Narození Panny Marie a jeho stavební chronologii, záchranu Chabařovic před plánovanou těžbou, parametry rekultivace jezera Milada, památníky bitvy 1813, archeologické nálezy v Roudníkách a nově hradní lokalitu v Unčíně.

### Read-back a validace

- 5/5 faktů v každém z jazyků cs/de/en/es/fr/it/nl.
- 0 českých master textů pod 350 znaků.
- 0 prázdných title/text položek.
- 0 nesouladů ID mezi českým masterem a překlady; 0 duplicitních kontrolovaných ID.
- PSČ 40317 lze považovat za uzavřené v oblasti E2 překladů; věcná kontrola zdrojů a správních údajů je samostatně otevřená.

**Další PSČ:** 40321.


## 25. Detailní kontrola překladů — 40321

**Stav:** dokončeno pro celé PSČ 40321; všech 4 fakta zkontrolována proti českému master textu v DE/EN/ES/FR/IT/NL. Kontrola zahrnovala odborný termín „sv. Anna Samotřetí“, konstrukční popis kaple, geologii a výškové parametry Průčelské rokle a vodopádů, status přírodní rezervace Sluneční stráň, přesný význam „statutárního města“ u Vysokého Ostrého a návaznost naučné stezky.

### Provedené opravy

- **fact_001 / NL:** titul nesprávně označoval kapli jako kostel („Sint-Annakerk“); opraven na „Sint-Annakapel“.
- **fact_002 / EN, ES, IT, NL:** „naučná stezka“ byla překládána jako obecná přírodní stezka. Formulace zpřesněny na „educational trail“, „sendero didáctico“, „sentiero didattico“ a „educatieve pad“. Německé „Lehrpfad“ a francouzské „sentier pédagogique“ již byly správné.

### Read-back a validace

- Opraveno 5 překladových polí (NL title fact_001 a texty EN/ES/IT/NL fact_002); cílený read-back potvrdil nové znění.
- 4/4 faktů v každém z jazyků cs/de/en/es/fr/it/nl.
- 0 českých master textů pod 350 znaků.
- 0 prázdných title/text položek.
- 0 nesouladů ID mezi českým masterem a překlady; 0 duplicitních kontrolovaných ID.
- PSČ 40321 lze považovat za uzavřené v oblasti E2 překladů; věcná kontrola zdrojů a správních údajů je samostatně otevřená.

**Další PSČ:** 40322.


## 26. Detailní kontrola překladů — 40322

**Stav:** dokončeno pro celé PSČ 40322; všech 4 fakta zkontrolována proti českému master textu v DE/EN/ES/FR/IT/NL. Kontrola zahrnovala kostel sv. Jakuba Většího a nález náhrobku z roku 1378, pravěké a raně středověké vrstvy Hradiště, zemědělskou tradici ředkviček a jahod i historický přívoz a loděnici ve Svádově. Zvláštní pozornost byla věnována číslům, datům, historickým rodům a rozdílu mezi současným produktem „Svádovské jahody“ a dlouhodobou pěstitelskou tradicí. Všechny překlady zachovávají význam českého masteru; v tomto průchodu nebyla nalezena další prokazatelná chyba a nebyl proveden žádný zápis do Supabase.

### Read-back a validace

- 4/4 faktů v každém z jazyků cs/de/en/es/fr/it/nl.
- 0 českých master textů pod 350 znaků.
- 0 prázdných title/text položek.
- 0 nesouladů ID mezi českým masterem a překlady; 0 duplicitních kontrolovaných ID.
- Dřívější oprava španělské gramatické shody u fact_003 zůstává správná a byla při kontrole potvrzena.
- PSČ 40322 lze považovat za uzavřené v oblasti E2 překladů; věcná kontrola zdrojů a správních údajů je samostatně otevřená.

**Další PSČ:** 40323.


## 27. Detailní kontrola překladů — 40323

**Stav:** dokončeno pro celé PSČ 40323; všech 4 fakta zkontrolována proti českému master textu v DE/EN/ES/FR/IT/NL. Kontrola zahrnovala titul nejvyššího purkrabího Karla Chotka, historické stavební fáze zámku, rodinnou vazbu Žofie Chotkové a Františka Ferdinanda d’Este, tradovanou historku Victora Cibicha, parametry železniční tratě do Zubrnic a zaniklou zámeckou kapli.

### Provedená oprava

- **fact_001 / EN, ES, FR, IT, NL:** překlady uváděly Žofii Chotkovou jako manželku arcivévody, ale vypouštěly důležitou informaci z českého masteru, že František Ferdinand d’Este byl následníkem trůnu. Doplněno odpovídajícími idiomatickými formulacemi o dědici/následníkovi trůnu; německá verze tuto informaci zachovávala již před opravou.

### Read-back a validace

- Opraveno 5 překladových polí (text fact_001 v EN/ES/FR/IT/NL); cílený read-back potvrdil doplnění informace o následníkovi trůnu ve všech pěti jazycích.
- 4/4 faktů v každém z jazyků cs/de/en/es/fr/it/nl.
- 0 českých master textů pod 350 znaků.
- 0 prázdných title/text položek.
- 0 nesouladů ID mezi českým masterem a překlady; 0 duplicitních kontrolovaných ID.
- PSČ 40323 lze považovat za uzavřené v oblasti E2 překladů; věcná kontrola zdrojů a správních údajů je samostatně otevřená.

**Další PSČ:** 40327.


## 28. Detailní kontrola překladů — 40327

**Stav:** dokončeno pro celé PSČ 40327; všech 4 fakta zkontrolována proti českému master textu v DE/EN/ES/FR/IT/NL. Kontrola zahrnovala botanický název a stupeň ohrožení zvonovce liliolistého, historická populační čísla a chronologii zániku Babin I, rozlišení kaple a kříže a přesnou stavební terminologii poloroubeného a hrázděného domu v Malečově.

### Provedená oprava

- **fact_002 / EN:** „officially declared extinct“ mohlo evokovat biologické vyhynutí. Opraveno na přesnější administrativní formulaci „officially designated as a defunct settlement“.

### Read-back a validace

- Opraveno 1 překladové pole (EN text fact_002); cílený read-back potvrdil nové znění.
- 4/4 faktů v každém z jazyků cs/de/en/es/fr/it/nl.
- 0 českých master textů pod 350 znaků.
- 0 prázdných title/text položek.
- 0 nesouladů ID mezi českým masterem a překlady; 0 duplicitních kontrolovaných ID.
- PSČ 40327 lze považovat za uzavřené v oblasti E2 překladů; věcná kontrola zdrojů a správních údajů je samostatně otevřená.

**Další PSČ:** 40331.


## 29. Detailní kontrola překladů — 40331

**Stav:** dokončeno pro celé PSČ 40331; všech 5 faktů zkontrolováno proti českému master textu v DE/EN/ES/FR/IT/NL. Kontrola zahrnovala církevní terminologii a varhanní rekvizice, přesné typy lidové architektury, archeologické vrstvy Neštěmic, průmyslovou historii cukrovaru a Solvayovy továrny i zdravotnické využití ryjického sanatoria.

### Provedené opravy

- **fact_001 / DE:** „barocke Pfarrei“ označovalo farnost, nikoli budovu; opraveno na „barockes Pfarrhaus“.
- **fact_003 / EN:** „local district clerk“ nepřesně označovalo Franze Böhma jako úředníka okresu; opraveno na „estate clerk“, tedy správce/písaře panství.
- **fact_003 / FR:** „urnes“ zbytečně zužovalo české „keramické nádoby“ na pohřební urny; opraveno na obecnější „récipients en céramique“.

### Read-back a validace

- Opraveno 3 překladová pole (DE text fact_001, EN a FR text fact_003); cílený read-back potvrdil nové znění.
- 5/5 faktů v každém z jazyků cs/de/en/es/fr/it/nl.
- 0 českých master textů pod 350 znaků.
- 0 prázdných title/text položek.
- 0 nesouladů ID mezi českým masterem a překlady; 0 duplicitních kontrolovaných ID.
- PSČ 40331 lze považovat za uzavřené v oblasti E2 překladů; věcná kontrola zdrojů a správních údajů je samostatně otevřená.

**Další PSČ:** 40332.


## 30. Detailní kontrola překladů — 40332

**Stav:** dokončeno pro celé PSČ 40332; všech 6 faktů zkontrolováno proti českému master textu ve všech šesti cílových jazycích (DE/EN/ES/FR/IT/NL). Kontrola zahrnovala historii měděných závodů a právní status židovského podniku za okupace, nejistotu počátků těžby u štoly Anna, architektonickou terminologii kostela v Roztokách, rozlišení kostela a starší kaple v Povrlech, středověké johanitské vazby a správní vývoj Neštědic.

### Provedená oprava

- **fact_003 / DE, EN, ES, FR, IT, NL:** doslovné překlady výrazu „jednolodní centrální stavba“ byly v některých jazycích neidiomatické nebo nejasné. Formulace byly zpřesněny tak, aby jasně vyjadřovaly centrální půdorys a jedinou, osmibokou loď kostela. Německá verze používá „einschiffiger Zentralbau“, ostatní jazyky nyní výslovně popisují centrální půdorys a jednu loď.
- Dřívější oprava nizozemského výrazu „voor de oorlog“ na „voor de oorlogsinspanning“ u fact_001 zůstává správná; při detailní kontrole byla potvrzena.

### Read-back a validace

- Opraveno 6 překladových polí (text fact_003 v DE/EN/ES/FR/IT/NL); cílený read-back potvrdil nové znění.
- 6/6 faktů v každém z jazyků cs/de/en/es/fr/it/nl.
- 0 českých master textů pod 350 znaků.
- 0 prázdných title/text položek.
- 0 nesouladů ID mezi českým masterem a překlady; 0 duplicitních kontrolovaných ID.
- PSČ 40332 lze považovat za uzavřené v oblasti E2 překladů; věcná kontrola zdrojů a správních údajů je samostatně otevřená.

**Další PSČ:** 40334.


## 31. Detailní kontrola překladů — 40334

**Stav:** dokončeno pro celé PSČ 40334; všech 4 fakta zkontrolována proti českému master textu v DE/EN/ES/FR/IT/NL. Kontrola zahrnovala rod Kölblů a majetkové převody po Bílé hoře, odlišení staršího kostela od barokní stavby sv. Martina a požáru z roku 1842, popis zaniklé kaple sv. Antonína i přesné počty domů, které požár zničil a které přežily. Překlady zachovávají chronologii a rozlišení jednotlivých sakrálních staveb; nebyla nalezena prokazatelná chyba a nebyl proveden žádný zápis do Supabase.

### Read-back a validace

- 4/4 faktů v každém z jazyků cs/de/en/es/fr/it/nl.
- 0 českých master textů pod 350 znaků.
- 0 prázdných title/text položek.
- 0 nesouladů ID mezi českým masterem a překlady; 0 duplicitních kontrolovaných ID.
- PSČ 40334 lze považovat za uzavřené v oblasti E2 překladů; věcná kontrola zdrojů a správních údajů je samostatně otevřená.

**Další PSČ:** 40335.


## 32. Detailní kontrola překladů — 40335

**Stav:** dokončeno pro celé PSČ 40335; všech 5 faktů zkontrolováno proti českému master textu v DE/EN/ES/FR/IT/NL. Kontrola zahrnovala saskou renesanci a správný význam tvrze jako opevněného panského sídla, církevní a varhanářskou historii, Solnou stezku a finanční stráž, řemeslné a průmyslové výrobní termíny i železniční názvosloví Duchcovsko-podmokelské dráhy.

### Provedená oprava

- **fact_001 / DE:** „Festung“ bylo příliš vojenské označení pro českou „tvrz“. Opraveno na „befestigter Herrensitz“; upraven také titul faktu. Ostatní jazyky již používaly obecnější „fortified residence / residencia fortificada“ apod.

### Read-back a validace

- Opraveno 2 překladová pole (DE title + text fact_001); cílený read-back potvrdil nové znění.
- 5/5 faktů v každém z jazyků cs/de/en/es/fr/it/nl.
- 0 českých master textů pod 350 znaků.
- 0 prázdných title/text položek.
- 0 nesouladů ID mezi českým masterem a překlady; 0 duplicitních kontrolovaných ID.
- PSČ 40335 lze považovat za uzavřené v oblasti E2 překladů; věcná kontrola zdrojů a správních údajů je samostatně otevřená.

**Další PSČ:** 40336.


## 33. Detailní kontrola překladů — 40336

**Stav:** dokončeno pro celé PSČ 40336; všech 5 faktů zkontrolováno proti českému master textu v DE/EN/ES/FR/IT/NL. Kontrola zahrnovala geologické a horolezecké názvosloví Tiských stěn, technologii kovových knoflíků, josefínské reformy a správní historii farnosti, folklorní příběh Leduquina s výslovným upozorněním na nedoložený poklad a historii zaniklého Schönsteinu.

### Provedená oprava

- **fact_002 / DE, EN, FR, NL:** původní formulace vynechávaly podstatné jméno „knoflíky“ u mosazných a litinových výrobků, takže nebylo jasné, že se stále jedná o druhy knoflíků. Texty byly opraveny na „Knöpfe aus Messing und Gusseisen“, „buttons made of brass and cast iron“, „boutons en laiton et en fonte“ a „knopen van messing en gietijzer“. Španělská a italská verze tuto informaci již vyjadřovaly správně.

### Read-back a validace

- Opraveno 4 překladová pole (text fact_002 v DE/EN/FR/NL); cílený read-back potvrdil nové znění.
- 5/5 faktů v každém z jazyků cs/de/en/es/fr/it/nl.
- 0 českých master textů pod 350 znaků.
- 0 prázdných title/text položek.
- 0 nesouladů ID mezi českým masterem a překlady; 0 duplicitních kontrolovaných ID.
- PSČ 40336 lze považovat za uzavřené v oblasti E2 překladů; věcná kontrola zdrojů a správních údajů je samostatně otevřená.

**Další PSČ:** 40337.


## 34. Detailní kontrola překladů — 40337

**Stav:** dokončeno pro celé PSČ 40337; všech 5 faktů zkontrolováno proti českému master textu v DE/EN/ES/FR/IT/NL. Kontrola zahrnovala citlivou terminologii holokaustu a rozdíl mezi sběrným střediskem a koncentračním táborem, číselné údaje o obětech povodně 1927, historické fáze kostelů v Krásném Lese a Petrovicích, technický popis prosklené střechy a demolici staré zástavby v rámci Akce D.

### Provedené opravy

- **fact_003 / DE, EN, ES, FR, IT, NL:** názvy v překladech označovaly kostel sv. Mikuláše jako „starou farnost“, nikoli jako historický farní kostel. Tituly byly zpřesněny na „alte Pfarrkirche / old parish church / antigua iglesia parroquial / ancienne église paroissiale / antica chiesa parrocchiale / oude parochiekerk“.
- **fact_003 / EN:** nepřirozené „inappropriate construction intervention“ nahrazeno přesným „unprofessional repair work“.
- **fact_005 / EN:** „customs house was also destroyed“ nepodloženě tvrdilo konkrétní způsob zániku; opraveno na neutrální „also disappeared“, odpovídající českému masteru.
- Dřívější španělská oprava „centro de internamiento“ místo „centro de concentración“ zůstává správná a byla při detailní kontrole potvrzena.

### Read-back a validace

- Opraveno 8 překladových polí (6 titulů fact_003 a 2 anglické texty fact_003/fact_005); cílený read-back potvrdil nové znění.
- 5/5 faktů v každém z jazyků cs/de/en/es/fr/it/nl.
- 0 českých master textů pod 350 znaků.
- 0 prázdných title/text položek.
- 0 nesouladů ID mezi českým masterem a překlady; 0 duplicitních kontrolovaných ID.
- PSČ 40337 lze považovat za uzavřené v oblasti E2 překladů; věcná kontrola zdrojů a správních údajů je samostatně otevřená.

**Další PSČ:** 40338.


## 35. Detailní kontrola překladů — 40338

**Stav:** dokončeno pro celé PSČ 40338; všech 7 faktů zkontrolováno proti českému master textu v DE/EN/ES/FR/IT/NL. Kontrola zahrnovala důlní historii Telnice, elektroporcelánku a její výrobní parametry, novogotický kostel sv. Josefa, empírovou poštovní stanici a kompletní trasu poštovního spojení, rozměry a optické parametry zaniklé hvězdárny v Liboňově, demografii a dopravní vývoj Varvažova a samostatné zářijové střetnutí roku 1813.

### Provedené opravy

- **fact_001 / EN, ES, FR, IT, NL:** doplněna poloha loveckého zámečku Ledebour u cesty směrem k Nakléřovu; německá verze údaj již obsahovala.
- **fact_003 / DE, EN, ES, FR, IT, NL:** petice byla nepřesně připsána 52 vlastníkům/majitelům domů. Český master uvádí pouze 52 podpisů; všechny verze byly opraveny na „petici s 52 podpisy“ bez domýšlení sociálního statusu signatářů.
- **fact_004 / DE, EN, ES, FR, IT, NL:** doplněno, že poštovní stanice byla postavena v empírovém stylu.
- **fact_004 / EN, ES, FR, IT, NL:** doplněna celá trasa Praha–Lovosice–Ústí–Varvažov–Petrovice–Drážďany–Lipsko; německá verze ji již uváděla.
- **fact_005 / DE, EN, ES, FR, IT, NL:** doplněny rozměry hvězdárny 9 × 5 m a zpřesněno, že 16 cm byl průměr objektivu dalekohledu, nikoli průměr celého přístroje. Všechny verze zachovávají také 300násobné zvětšení.
- Dřívější doplnění demografických údajů a těžby ve Varvažově (fact_006) i samostatného střetu u Varvažova 16.–17. 9. 1813 (fact_007) zůstávají zachována a byla potvrzena.

### Read-back a validace

- Opraveno 28 překladových polí: 5 + 6 + 6 + 5 + 6 v uvedených faktových řadách.
- Cílený read-back potvrdil všech 28 doplnění a upřesnění.
- 7/7 faktů v každém z jazyků cs/de/en/es/fr/it/nl.
- 0 českých master textů pod 350 znaků.
- 0 prázdných title/text položek.
- 0 nesouladů ID mezi českým masterem a překlady; 0 duplicitních kontrolovaných ID.
- PSČ 40338 lze považovat za uzavřené v oblasti E2 překladů; věcná kontrola zdrojů a správních údajů je samostatně otevřená.

**Další PSČ:** 40339.


## 36. Detailní kontrola překladů — 40339

**Stav:** dokončeno pro celé PSČ 40339; všech 5 faktů zkontrolováno proti českému master textu v DE/EN/ES/FR/IT/NL. Kontrola zahrnovala titul a postavení Lothara III., správné oddělení bitvy roku 1126 od bojů roku 1426 a napoleonské bitvy roku 1813, rozdíl mezi replikou památníku Na Běhání a skutečným bojištěm v někdejší krajině Hrbovic, historické demolice obce a renesanční náhrobky Kölblů v novogotickém kostele.

### Provedená oprava

- **fact_001 / DE, EN, ES, FR, IT, NL:** doplněno přesnější označení Lothara III. jako římsko-německého krále (Roman-German king / roi germano-romain apod.); původní překlady uváděly pouze obecný titul „král“.

### Read-back a validace

- Opraveno 6 překladových polí (text fact_001 ve všech šesti cílových jazycích); cílený read-back potvrdil nové znění.
- 5/5 faktů v každém z jazyků cs/de/en/es/fr/it/nl.
- 0 českých master textů pod 350 znaků.
- 0 prázdných title/text položek.
- 0 nesouladů ID mezi českým masterem a překlady; 0 duplicitních kontrolovaných ID.
- PSČ 40339 lze považovat za uzavřené v oblasti E2 překladů; věcná kontrola zdrojů a správních údajů je samostatně otevřená.

**Další PSČ:** 40340.


## 37. Detailní kontrola překladů — 40340 a souhrn E2

**Stav:** dokončeno pro celé PSČ 40340; všechna 4 fakta zkontrolována proti českému master textu v DE/EN/ES/FR/IT/NL. Kontrola zahrnovala návštěvu Fridricha II. Velikého v Božtěšicích, odlišení doložených událostí od místních pověstí ve Skoroticích, historický požár Strážek a vznik kaple sv. Floriána a stavební/architektonickou terminologii tvrze v Habrovicích.

### Provedená oprava

- **fact_001 / DE, ES, FR, IT, NL:** doplněno, že dobrou pověst měla místní zelenina obecně a zvláště proslulé byly božtěšické okurky, které se vyvážely. Anglická verze již tento rozdíl zachovávala.

### Read-back a validace 40340

- Opraveno 5 překladových polí (text fact_001 v DE/ES/FR/IT/NL); cílený read-back potvrdil nové znění.
- 4/4 faktů v každém z jazyků cs/de/en/es/fr/it/nl.
- 0 českých master textů pod 350 znaků.
- 0 prázdných title/text položek.
- 0 nesouladů ID mezi českým masterem a překlady; 0 duplicitních kontrolovaných ID.
- PSČ 40340 lze považovat za uzavřené v oblasti E2 překladů; věcná kontrola zdrojů a správních údajů je samostatně otevřená.

### Souhrnný read-back E2 — celý rozsah 400xx–403xx

Po dokončení detailní kontroly všech 24 PSČ byl proveden nový agregovaný read-back v Supabase:

- 24/24 cílových záznamů, 112/112 českých faktů.
- Všech 7 jazykových větví cs/de/en/es/fr/it/nl přítomno; počty faktů v každém jazyce odpovídají českému masteru u všech 24 záznamů.
- 0 chybějících nebo prázdných cizojazyčných title/text položek.
- 0 nesouladů ID mezi českými fakty a jejich překlady.
- 0 českých master textů kratších než 350 znaků podle pravidla E2.
- 3 záměrné null polohy: Rytina soutěska (40302 fact_006), hostinec Srdíčko s pobytem Karla Maye (40321 fact_005) a přesné rodiště Antona Tscherneyho (40322 fact_005); přesné body nejsou bezpečně doloženy.
- 0 chybných statusů/verzí; všechny záznamy zůstávají ve stavu validated, data_version=1.

**Závěr:** detailní sémantická a stylistická kontrola překladů E2 je dokončena pro všech 24 PSČ a 112 původních faktů; šest nově doplněných faktů v 40001, 40302, 40313 a 40317 má všech 7 jazykových verzí a cílený read-back. To není finální PASS celého auditu: nadále zbývá věcná kontrola opory zdrojů u jednotlivých tvrzení, kontrola oficiálních poštovních/správních údajů a závěrečná kontrola duplicit a tematického pokrytí. Publikace, záloha ani změna statusu nebyly provedeny.

**Další krok:** zahájit věcnou kontrolu zdrojů od PSČ 40001, poté pokračovat v pořadí inventáře. Nepublikovat ani neměnit status/data_version bez uzavření všech auditních bran a výslovného pokynu uživatele.


## 38. Věcná kontrola zdrojů — 40001

**Stav:** 40001 — PASS WITH NOTE. Provedeno ověření všech devíti faktových řad proti přímým zdrojům; ověřeny také správní údaje a poštovní obsluha.

### Výsledek po jednotlivých faktových řadách

1. **fact_001 — historické a dopravní dějiny města:** oficiální historie města potvrzuje první písemnou zmínku 1056/1057, královské město od roku 1249, paroplavbu od 1841, železnici od 1851 a postavení největšího přístavu Rakousko-Uherska na přelomu 19. a 20. století. Obsahově podloženo.
2. **fact_002 — Spolchemie a její historické správní budovy:** město potvrzuje chemickou výrobu od 1808 a založení Spolku v roce 1856; Brána do Čech dokládá původní budovu ředitelství z roku 1895, architekta Roberta Langse, nástěnnou malbu Josefa Reinera z roku 1900, využití pro výzkumný ústav od 1952, novou správní budovu z let 1929–1930, devět pater a dochovaný páternoster. Obsahově podloženo. Odkaz Brána do Čech byl sjednocen na kanonickou adresu /413/0/1.
3. **fact_003 — kostel Nanebevzetí Panny Marie a šikmá věž:** oficiální městský průvodce potvrzuje stavbu kostela od 1318, přestavbu presbytáře po husitských válkách v roce 1483 a vychýlení věže o 2,09 m po spojeneckém náletu v dubnu 1945. Obsahově podloženo; stránka RBM online je doplňková, ale při přímém otevření vracela 403.
4. **fact_004 — kostel sv. Vojtěcha a dominikánský klášter:** městský průvodce uvádí Broggiovu barokní přestavbu v letech 1714–1731. Specializovaná karta ÚSTÍ///AUSSIG uvádí, že kostel získal barokní podobu v letech 1718–1722, zatímco širší stavební etapa je vedena 1704–1734. Jde o rozdílné vymezení širší stavební/periody a užší fáze získání barokní podoby; aktuální formulace má oporu v oficiálním městském zdroji, ale datum zůstává evidováno jako zdrojová nuance k případnému zpřesnění.
5. **fact_005 — městské lázně a termální pramen:** oficiální městská stránka potvrzuje otevření v červnu 1908, vrt z roku 1912 do hloubky 357,3 m, teplotu 31,7 °C, vydatnost 10 l/s i historizující novorománský sloh. Obsahově podloženo. Odkaz Brána do Čech byl sjednocen na kanonickou adresu /1778/0/1.
6. **fact_006 — Severočeské divadlo:** odborná karta potvrzuje výstavbu 1907–1909, architekta Alexandera Grafa, neobarokní sloh se secesními prvky, plánovaný sál pro zhruba 800 osob, 42 návrhů, náklady jeden milion rakouských korun a otevření 21. 9. 1909. Obsahově podloženo.
7. **fact_007 — Větruše a lanová dráha:** město potvrzuje restauraci z roku 1847, novou budovu dokončenou 7. 10. 1897, 30m věž, rekonstrukci a napojení lanovkou od 2010; DPMÚL potvrzuje zahájení provozu 7. 12. 2010, dvě kabiny, délku 330,4 m a převýšení 50,1 m. Odborná karta ÚSTÍ///AUSSIG doplňuje architektonický historismus. Obsahově podloženo.
8. **fact_008 — podzemní kryt a popraviště:** město potvrzuje zahájení stavby krytu v roce 1942, 750 m štol a přestavbu v letech 1952–1956; Oblastní muzeum potvrzuje využití pro expozici od 2013, ochranu přibližně 2 000 osob v dubnu 1945 a současné uzavření. NPÚ – Památkový katalog datuje městské popraviště pravděpodobně do druhé poloviny 16. století. Původní označení „středověké popraviště“ bylo proto opraveno v českém masteru i všech šesti překladech na městské popraviště z druhé poloviny 16. století. Obsahově podloženo po opravě.
9. **fact_009 — Vaňovský vodopád a Vrkoč:** město potvrzuje výšku vodopádu 12 m a sloupcový rozpad čediče u Vrkoče; AOPK potvrzuje chráněné území a geologický charakter čedičové žíly. Obsahově podloženo.

### Správní údaje a zdrojová integrita

- Česká pošta pro pobočku 40001 potvrzuje název Ústí nad Labem 1, adresu Masarykova 3120/34, místní část Ústí nad Labem-centrum, okres Ústí nad Labem a Ústecký kraj.
- Read-back potvrdil 9/9 faktů ve všech sedmi jazykových větvích, 0 českých master textů pod 350 znaků, 0 prázdných překladových polí, 0 nesouladů ID a 0 faktových zdrojů chybějících v root_sources.
- V root_sources nebyly zjištěny duplicitní URL. Byly doplněny přímé odkazy na městskou stránku Ústeckého podzemí, odbornou kartu Větruše a Památkový katalog popraviště; oba odkazy Brána do Čech byly sjednoceny na kanonické URL.
- Pobočka České pošty a správní údaje odpovídají oficiálnímu záznamu.

**Výsledek PSČ 40001:** zdrojová kontrola uzavřena s jednou evidovanou datovací nuancí u fact_004; věcná oprava provedena u fact_008. Záznam zůstává validated / data_version=1.

**Další PSČ pro věcnou kontrolu zdrojů:** 40002.


## 39. Věcná kontrola zdrojů — 40002

**Stav:** faktové zdroje 40002 — PASS; správní údaje a poštovní obsluha — PASS WITH NOTE.

### Výsledek po jednotlivých faktových řadách

1. **fact_001 — Muzeum v přírodě Zubrnice:** Národní muzeum v přírodě potvrzuje historickou náves, roubenou chmelařskou usedlost čp. 61, školu, obchod, kostel, mlýn v Mlýnském údolí a status vesnické památkové rezervace od 1995. Historická stránka muzea popisuje poválečný odsun, úbytek obyvatel, hrozbu demolic v 60. letech a vznik muzea od 1977. Obsahově podloženo. Odkaz na historii muzea byl sjednocen na kanonickou variantu s www.
2. **fact_002 — Zubrnická železnice:** provozovatel a město potvrzují výstavbu tratě 1889–1890, trasu Velké Březno–Lovečkovice–Verneřice–Úštěk, mimořádné stoupání, uzavření pravidelného provozu v roce 1978 a obnovení turistického provozu od 2010. Muzejní expozice dokládá vozidla Tatra Dm6 a maďarskou drezínu spojovanou s filmy Ostře sledované vlaky a Rebelové. Doplněn přímý odkaz provozovatele na historii tratě. Obsahově podloženo.
3. **fact_003 — Stadice a Královské pole:** oficiální městské zdroje potvrzují pověst o Přemyslu Oráčovi jako legendu, pomník z roku 1841 z podnětu Nosticů, architekta F. Staumanna, reliéfy Josefa Maxe a status národní kulturní památky od 1962. Nepotvrzená legenda je v textu výslovně označena jako pověst, nikoli historický fakt. Obsahově podloženo. Nedostupný duplicitní odkaz Brána do Čech byl odstraněn; městské zdroje pokrývají tvrzení přímo.
4. **fact_004 — kostel sv. Barbory v Dubicích:** oficiální obecní stránka a Památkový katalog potvrzují stavbu z roku 1579, luterský původ, přestavbu po rekatolizaci v roce 1643, požár roku 1820, zvon z roku 1595 od Brikcího z Cimperka, dochované stavební prvky a vyhlídkovou polohu nad Labem/Portou Bohemicou. Obsahově podloženo.

### Správní údaje a poštovní obsluha

- RÚIAN export pro PSČ 40002 potvrzuje platné PSČ s 3 264 adresními místy a pokrytím více obcí, včetně Zubrnic, Stadic a Dubic. Rozsah faktů napříč několika obcemi proto odpovídá skutečnému územnímu rozsahu kódu.
- Pobočka „Ústí nad Labem 2“ je doložena na adrese Předmostí 1545/5 v Ústí nad Labem. Adresu potvrzují dokumenty v Registru smluv; RÚIAN/adresní zdroj ji lokalizuje do Ústí nad Labem-centrum. Seznam poboček uvádí pro tuto provozovnu PSČ 40002.
- Aktuální detailní stránka České pošty pro identifikátor 40002 nebyla dostupná; proto zůstává administrativní část označena PASS WITH NOTE, nikoli bezvýhradným PASS. Nejsou zjištěny důvody pro změnu city/county/state/district; hodnoty zůstávají Ústí nad Labem / Ústí nad Labem / Ústecký kraj / Ústí nad Labem-centrum.
- Root sources byly doplněny o přímý odkaz provozovatele železnice a dokument Registru smluv k pobočce Ústí nad Labem 2; duplicitní a neověřitelný odkaz Brána do Čech byl odstraněn.

### Read-back a validace

- 4/4 faktů v každém z jazyků cs/de/en/es/fr/it/nl.
- 0 českých master textů pod 350 znaků; 0 prázdných překladových polí.
- 0 faktových zdrojů chybějících v root_sources; 0 duplicitních root URL.

**Výsledek PSČ 40002:** faktová část uzavřena PASS; správní/poštovní část PASS WITH NOTE kvůli nedostupnosti aktuálního detailu České pošty pro 40002. Záznam zůstává validated / data_version=1.

**Další PSČ pro věcnou kontrolu zdrojů:** 40003.


## 40. Věcná kontrola zdrojů — 40003

**Stav:** 40003 — PASS WITH NOTE. Všechny faktové řady mají přímou oporu v dohledaných zdrojích; u mostu Edvarda Beneše zůstávají zdokumentované rozpory mezi některými institucemi.

### Výsledek po jednotlivých faktových řadách

1. **fact_001 — hrad Střekov a osobnosti:** město a NPÚ potvrzují vznik hradu v letech 1316–1319, jeho vazbu na Jana Lucemburského a strážní funkci nad labskou cestou; Lobkowicz potvrzuje vlastnictví od 1563 a návrat po roce 1989. Lobkowicz výslovně připisuje Goethovi hodnocení výhledu z hradu na labské údolí, nikoli samotného hradu jako jednoho z nejkrásnějších hradů. Český master i všech šest překladů byly proto opraveny: Goethe oceňoval výhled z hradu na labské údolí jako jeden z nejkrásnějších v Evropě.
2. **fact_002 — Masarykovo zdymadlo:** Povodí Labe a městský turistický zdroj potvrzují stavbu v letech 1923–1936, projektové řešení, vodní elektrárnu se třemi Kaplanovými turbínami a pěší propojení Střekova s Vaňovem. Obsahově podloženo.
3. **fact_003 — parní vodárna:** město, NPÚ a odborný zdroj potvrzují vodárnu z roku 1874, její napojení na železniční provoz, zachované technologické vybavení, cisternu a kulturní ochranu. Obsahově podloženo.
4. **fact_004 — most Edvarda Beneše:** NPÚ, městský architektonický přehled a ÚSTÍ///AUSSIG potvrzují Melanovu konstrukci, výstavbu 1934–1936, rozpětí 123,6 m, nýtovanou konstrukci a poválečné události. Původní zdroj Muzea města Ústí, který uváděl přejmenování po Adolfu Hitlerovi, byl z faktových zdrojů odstraněn: městský architektonický přehled, NPÚ a odborná karta uvádějí Hermann-Göring-Brücke. Rozpor však existuje i v dalším městském článku z roku 2024, který opakuje Hitlera; aktuální fakt ponechává Hermanna Göringa podle shody NPÚ, městského architektonického přehledu a odborné karty.
   - **Datování jména Nikos Belojannis:** městský zdroj a muzeum uvádějí období 1952–1989 a návrat původního jména v prosinci 1989; NPÚ a odborná karta používají širší kalendářní rozsah 1952–1990. Aktuální text 1952–1989 je zachován jako přesnější vyjádření data návratu v prosinci 1989; rozdíl je evidován jako datovací nuance.
5. **fact_005 — Schichtovy závody a průmyslový Střekov:** město, KODA a NPÚ potvrzují počátky výroby od 1882, průmyslový růst, tisíce zaměstnanců, obytné kolonie, architekta Paula Brockardta, povýšení Střekova na město v roce 1936 a násilné připojení k Ústí 1. 5. 1939. NPÚ datuje nejstarší severozápadní část správní budovy v Žukovově ulici do roku 1908; odborná karta širšího komplexu uvádí další stavební etapu 1911–1913. Český master i všech šest překladů byly zpřesněny tak, aby rok 1908 vztahovaly pouze k nejstarší severozápadní části a nepřipisovaly jej celému pozdějšímu komplexu.

### Správní údaje a zdrojová integrita

- Oficiální Česká pošta potvrzuje pobočku 40003 na adrese Žukovova 546/15, Ústí nad Labem–Střekov. Metadata city/county/state/district (Ústí nad Labem / Ústí nad Labem / Ústecký kraj / Střekov) jsou správná.
- Do zdrojů byly doplněny NPÚ – Památkový katalog mostu Edvarda Beneše, městská historie Kramol a Novosedlic a odborný záznam KODA o Schichtově továrně. Z faktu o mostu byl odstraněn zdroj Muzea města Ústí, který uváděl odlišné jméno mostu.
- Agregovaný read-back: 5/5 faktů v každém jazyce cs/de/en/es/fr/it/nl; 0 českých master textů pod 350 znaků; 0 prázdných překladových polí; 0 chybějících root_sources; 0 duplicitních root URL.

**Výsledek PSČ 40003:** zdrojová kontrola uzavřena PASS WITH NOTE; dvě veřejně dohledatelné historické datovací/pojmenovací nuance jsou výše zdokumentovány a hlavní texty byly zpřesněny tam, kde zdrojový rozpor odhalil skutečné nepřesné tvrzení. Záznam zůstává validated / data_version=1.

**Další PSČ pro věcnou kontrolu zdrojů:** 40004.


## 41. Věcná kontrola zdrojů — 40004

**Stav:** 40004 — PASS WITH NOTE. Všechny čtyři faktové řady mají dohledatelnou věcnou oporu; u datace zámku a rozsahu přestavby kostela jsou zaznamenány rozdílné časové rozsahy různých zdrojů.

### Výsledek po jednotlivých faktových řadách

1. **fact_001 — zámek Trmice:** město potvrzuje vznik novogotického/romanticky historizujícího sídla a období výstavby 1856–1863; odborná karta ÚSTÍ///AUSSIG uvádí širší období 1852–1867 a připisuje návrh Heinricha von Ferstela a Friedricha Augusta Stacheho. Rozdíl může odrážet širší přípravnou a dokončovací fázi oproti hlavní výstavbě; aktuální městský rozsah 1856–1863 je ponechán, rozdíl evidován. Zdroje potvrzují také rod Wolfrumů, městské využití zámku a regionální průmyslové expozice.
2. **fact_002 — kostel Narození Panny Marie a fara:** archivní inventář města potvrzuje farnost nejpozději v roce 1384; odborná karta potvrzuje přestavbu podle Jiřího Stibrala v letech 1897–1898 a novorenesanční podobu, včetně lavic přenesených z kostela v Mostě. Městský program rozvoje uvádí širší období stavebních úprav 1898–1924; jde o rozdílné vymezení hlavní přestavby a následných prací, nikoli o chybějící oporu. NPÚ – Památkový katalog potvrzuje barokní areál fary z let 1720–1723; přímý odkaz byl doplněn do fact_002 a root_sources.
3. **fact_003 — Teplárna Trmice:** ČEZ potvrzuje vznik společnosti v roce 1911, zahájení stavby 1914, první provoz v roce 1916 se čtyřmi kotli a 6MW turbosoustrojím. Brožura ČEZ uvádí, že poslední kotel z období první republiky byl uveden do provozu v roce 1939, zatímco údaj 59,8 MW a přibližně sedm procent instalovaného výkonu elektráren v Čechách se vztahuje k roku 1945. Český master a všech šest překladů byly opraveny: oddělují poslední kotel z roku 1939 od instalovaného výkonu dosaženého v roce 1945. ČEZ dále potvrzuje přechod k teplárenskému provozu v roce 1976 a dnešní dodávky tepla.
4. **fact_004 — dějiny Trmic:** oficiální městská časová osa potvrzuje připojení Trmic k Ústí nad Labem 1. 5. 1939; Program rozvoje města Trmice dokládá první zmínku 1264, převod tržního práva 1664, počátky těžby uhlí od 1742, začlenění do Ústí od 1950, obnovení samostatnosti 1. 1. 1994 a návrat statutu města v roce 1996. Přímý městský odkaz k události z roku 1939 byl doplněn do fact_004 a root_sources.

### Správní údaje a zdrojová integrita

- Česká pošta potvrzuje pobočku 40004 na adrese Tyršova 869, Trmice; okres Ústí nad Labem a Ústecký kraj. Metadata city/county/state (Trmice / Ústí nad Labem / Ústecký kraj) jsou správná; district zůstává null, protože pobočka leží v samostatném městě Trmice.
- Root sources byly doplněny o NPÚ – Památkový katalog fary Trmice a oficiální městskou časovou osu Ústí nad Labem.
- Agregovaný read-back: 4/4 faktů v každém jazyce cs/de/en/es/fr/it/nl; 0 českých master textů pod 350 znaků; 0 prázdných překladových polí; 0 chybějících root_sources; 0 duplicitních root URL.

**Výsledek PSČ 40004:** zdrojová kontrola uzavřena PASS WITH NOTE; dvě rozdílná datovací vymezení jsou evidována, zatímco chybný rok výkonu teplárny byl opraven v masteru i překladech. Záznam zůstává validated / data_version=1.

**Další PSČ pro věcnou kontrolu zdrojů:** 40007.


## 42. Věcná kontrola zdrojů — 40007

**Stav:** 40007 — PASS WITH NOTE. Všech pět faktových řad má přímou oporu v oficiálních nebo odborných zdrojích; dvě drobné rozdílné datace/rozsahy jsou evidovány níže.

### Výsledek po jednotlivých faktových řadách

1. **fact_001 — renesanční zámek Krásné Březno:** oficiální město a NPÚ potvrzují první zmínku Březnice v roce 1057, renesanční zámek před rokem 1600, Rudolfa z Býnova, stavitele Hanse Boga z Pirny, sluneční hodiny z roku 1603, barokní přestavbu Ludvíkem Richardem Cavrianim v roce 1730 a sídlo pracoviště NPÚ od listopadu 2011. Obsahově podloženo.
2. **fact_002 — kostel sv. Floriána:** vlastní oficiální web kostela potvrzuje vznik v letech 1597–1606, původní luterské určení, zasvěcení Panně Marii, Rudolfa z Býnova, Hanse Boga, saskou renesanci, oltář z roku 1604 se Stromem Jesseho a farní zasvěcení sv. Floriánovi od 1897. NPÚ potvrzuje národní kulturní památku od 2008 a obnovu. Městský obvod Neštěmice uvádí užší stavební etapu 1601–1603; aktuální fakt používá širší období z vlastního webu kostela, rozdíl je evidován jako datovací nuance.
3. **fact_003 — Zoo Ústí nad Labem a Lumpepark:** oficiální zoo potvrzuje založení soukromé ptačí rezervace Heinrichem Lumpem v roce 1908, původní rozlohu 6 ha, otevření veřejnosti v roce 1914 a poválečný přechod do státní správy. Město uvádí současný areál přibližně 26 ha; historická stránka zoo hovoří o téměř 30 ha, což může odrážet odlišný časový rozsah nebo vymezení areálu. Text ponechává přibližných 26 ha podle městského zdroje. Zřizovací listina a materiály zoo dokládají chov ohrožených druhů a zapojení do mezinárodních záchranných programů. Obsahově podloženo.
4. **fact_004 — průmyslové Krásné Březno:** oficiální městská historie a městský obvod Neštěmice potvrzují původní název Březnice, zmínky 1186/1188, české jméno od 1876, pivovar Viktora Ruße z roku 1867, cukerní rafinerii z roku 1883 s více než 700 dělníky, zimní přístav s železniční vlečkou, tramvaj od 1899 a sloučení s Ústím v roce 1900. Ústecký deník dokládá značku Zlatopramen a ukončení výroby v areálu v roce 2011. Obsahově podloženo.
5. **fact_005 — výbuch muničního skladu a masakr 31. 7. 1945:** město potvrzuje výbuch v bývalém cukrovaru, 27 obětí exploze, nejméně 40 obětí následných násilností a neobjasněnou příčinu. Regionální učebnice Muzea města Ústí doplňuje kontext násilí na Benešově mostě a uvádí širší odhad 40–100 obětí; památkový záznam potvrzuje pamětní desku v ulici U Cukrovaru. Obsahově podloženo.

### Správní údaje a zdrojová integrita

- Česká pošta potvrzuje pobočku 40007 na adrese Krčínova 841/9, Ústí nad Labem–Krásné Březno. Metadata city/county/state/district (Ústí nad Labem / Ústí nad Labem / Ústecký kraj / Krásné Březno) jsou správná.
- Agregovaný read-back: 5/5 faktů v každém jazyce cs/de/en/es/fr/it/nl; 0 českých master textů pod 350 znaků; 0 prázdných překladových polí; 0 chybějících root_sources; 0 duplicitních root URL.
- Přímé otevření učebnice Muzea města Ústí vracelo 403, ale její indexovaný obsah je dostupný a tvrzení o počtu obětí se shoduje s oficiálním městským zdrojem.

**Výsledek PSČ 40007:** zdrojová kontrola uzavřena PASS WITH NOTE; bez nutnosti obsahové opravy. Záznam zůstává validated / data_version=1.

**Další PSČ pro věcnou kontrolu zdrojů:** 40010.


## 43. Věcná kontrola zdrojů — 40010

**Stav:** 40010 — PASS WITH NOTE. Všechny čtyři faktové řady mají oporu v oficiálních nebo odborných zdrojích; dvě formulace byly zpřesněny podle zdrojů.

### Výsledek po jednotlivých faktových řadách

1. **fact_001 — Všebořice, kostel sv. Mikuláše a zaniklý zámek:** NPÚ – Památkový katalog a Státní archeologický seznam potvrzují kostel připomínaný od 1352, raně barokní přestavbu 1694, věž z let 1698–1702 a další přestavbu 1858; archeologický záznam potvrzuje renesanční zámek s pivovarem přestavěný kolem 1590 a zbořený v roce 1983. Přímý odkaz NPÚ na kostel byl doplněn, obecná stránka městského seznamu kostelů byla nahrazena konkrétním záznamem.
2. **fact_002 — Střížovická obecní studna:** oficiální město Chlumec potvrzuje vznik Střížovic v 11. století, písemnou zmínku 1429, studnu z roku 1695, kamennou osmibokou podezdívku, dřevěný přístřešek s rumpálem a zvoničkou, hloubku 26,5 m a přenesení nadzemní části do Zubrnic v roce 1986. Příběh o hraběti Janu Františku Kolovratovi-Krakovském je na městském webu výslovně označen jako pověst; český master i všech šest překladů byly upraveny tak, aby jej nepodávaly jako doloženou historickou skutečnost. Duplicitní odkaz na městskou stránku byl odstraněn.
3. **fact_003 — Střížovický vrch:** odborný článek Muzea města Ústí potvrzuje kótu 342 m n. m., tefritový tuf a hauyntefrit i botanické hodnoty území. Knihovna Ústeckého kraje ve svém regionálním kvízu rozlišuje pojmenovanou kótu 342 m od vlastního hlavního vrcholu asi půl kilometru východně, který dosahuje přibližně 348 m. Český master a všech šest překladů byly zpřesněny tak, aby obě výšky a jejich vztah nezaměňovaly. Městský zdroj z roku 2023 potvrzuje tři vycházkové okruhy, výhledy a informační panely o místní fauně, flóře a pověstech.
4. **fact_004 — zaniklá osada Koleč:** oficiální stránka města Chlumec potvrzuje osadu Koleč (Kolcz) u soutoku Ždírnického a Podhorského potoka, samostatnou farnost v registru papežských desátků, chudobu farnosti v roce 1352, poutní význam kostela sv. Vavřince, opravu 1932, demolici 1966 kvůli rozšíření těžby a osm náhrobníků z 16. a počátku 17. století, převážně rodiny Kelblů, přenesených do Valtířova. Nedostatečně potřebný sekundární odkaz Kurzy Wiki byl odstraněn; oficiální městská stránka pokrývá tvrzení přímo.

### Správní údaje a zdrojová integrita

- Česká pošta potvrzuje pobočku 40010 na adrese Všebořická 389/53, Všebořice, Ústí nad Labem. Metadata city/county/state/district (Ústí nad Labem / Ústí nad Labem / Ústecký kraj / Všebořice) jsou správná.
- Root sources byly doplněny o přímý záznam NPÚ pro kostel sv. Mikuláše ve Všebořicích a o regionální zdroj Knihovny Ústeckého kraje pro rozlišení kóty 342 m a hlavního vrcholu 348 m. Duplicitní a nerelevantní zdrojové odkazy byly odstraněny.
- Agregovaný read-back: 4/4 faktů v každém jazyce cs/de/en/es/fr/it/nl; 0 českých master textů pod 350 znaků; 0 prázdných překladových polí; 0 chybějících root_sources; 0 duplicitních root URL.

**Výsledek PSČ 40010:** zdrojová kontrola uzavřena PASS WITH NOTE; opraveno označení pověsti a zpřesněna výška hlavního vrcholu. Záznam zůstává validated / data_version=1.

**Další PSČ pro věcnou kontrolu zdrojů:** 40011.


## 44. Věcná kontrola zdrojů — 40011

**Stav:** 40011 — PASS. Všechny tři faktové řady mají přímou oporu v oficiálních městských, obvodních a odborných zdrojích; nebyla nutná věcná oprava.

### Výsledek po jednotlivých faktových řadách

1. **fact_001 — Erbenova vyhlídka:** město potvrzuje polohu na Brandtově výšině v 420 m n. m., otevření kamenné věže v roce 1933, její pojmenování po Alexandru Erbenovi (nikoli po K. J. Erbenovi) a zvýšení při obnově v roce 2006. Český rozhlas doplňuje historii předchozích rozhleden: první z roku 1888, zřícení dřevěné nástavby 1898, zničení druhé věže vichřicí 1903 a zásah bleskem do provizorní podezdívky 1911. ÚMO Severní Terasa potvrzuje celkovou výšku 15 m a oficiální zpřístupnění po navýšení 15. 10. 2006. Obsahově podloženo.
2. **fact_002 — sídliště Severní Terasa:** odborná karta ÚSTÍ///AUSSIG potvrzuje soutěž vyhlášenou v roce 1962, 31 soutěžních týmů a vítěznou trojici Václav Krejčí, Josef Gabriel a Mojmír Böhm. ÚMO Severní Terasa potvrzuje podrobný územní plán z roku 1965 a zahájení první etapy v roce 1969. Oficiální stránka Centrálního parku potvrzuje původní název Park Družba od konce 60. let a dokončení poslední fáze v roce 1983 pod názvem Sady míru. Obsahově podloženo.
3. **fact_003 — Bertino údolí:** ÚMO Severní Terasa potvrzuje pojmenování po Bertě/ Berthě Schaffnerové, její iniciativu k úpravě údolí na příměstský lesopark v 80. letech 19. století, historickou těžbu stříbra doloženou od roku 1438, pozůstatky štol, umělý vodopád vysoký 3,5 m a revitalizaci stezky v roce 2003. Oficiální městská brožura Vodopády potvrzuje vznik vodopádu v roce 1890; městská naučná stezka a místní zdroj doplňují přírodní a geologické informace. Obsahově podloženo.

### Správní údaje a zdrojová integrita

- Česká pošta potvrzuje pobočku 40011 na adrese Stříbrnická 3034/10, Ústí nad Labem–Severní Terasa; okres Ústí nad Labem a Ústecký kraj. Metadata city/county/state/district (Ústí nad Labem / Ústí nad Labem / Ústecký kraj / Severní Terasa) jsou správná.
- Agregovaný read-back: 3/3 faktů v každém jazyce cs/de/en/es/fr/it/nl; 0 českých master textů pod 350 znaků; 0 prázdných překladových polí; 0 chybějících root_sources; 0 duplicitních root URL.

**Výsledek PSČ 40011:** zdrojová kontrola uzavřena PASS bez obsahových oprav. Záznam zůstává validated / data_version=1.

**Další PSČ pro věcnou kontrolu zdrojů:** 40301.


## 45. Věcná kontrola zdrojů — 40301

**Stav:** 40301 — PASS. Všechny čtyři faktové řady mají oporu v oficiálních nebo odborných zdrojích; nebyla nutná věcná oprava.

### Výsledek po jednotlivých faktových řadách

1. **fact_001 — nádražní budova Dolní Zálezly:** NPÚ – Památkový katalog potvrzuje nádražní budovu z roku 1850, památkovou ochranu od 1958 a nejisté autorství. Památkový katalog připouští Antona Jünglinga nebo jeho asistenta Antonína Brandnera a výslovně nepodporuje časté připisování Aloisi Negrellimu či Bedřichu Schnirchovi. Atlas drah a obec potvrzují původní názvy Zalesl/Salesel/Zálezly, současný název od 1949 a vazbu na hlavní trať Praha–Drážďany. Obsahově podloženo.
2. **fact_002 — Mlynářův kámen:** obecní Program rozvoje Dolních Zálezel potvrzuje vyhlídku nad obcí a její využití jako lezecké stěny; Obcí.cz, Drobné památky a Turistika doplňují čedičový skalní výchoz, kovový kříž s deskou padlým 1914–1918, výhled na labský meandr a zelenou turistickou trasu. Označení „Hláska“ a pravěké signalizační využití je v textu správně uvedeno jako místní tradice, nikoli doložená archeologická skutečnost. Do fact_002 a root_sources byl doplněn přímý obecní PDF zdroj.
3. **fact_003 — kaple sv. Anny a zvonička „vidlák“:** obec potvrzuje tradiční dataci kaple rokem 1780 a místní označení zvoničky; obecní text výslovně upozorňuje, že přímý doklad letopočtu se nepodařilo dohledat. Městský přehled církevních památek a obecní stránka dokládají sochu sv. Anny Samotřetí kolem roku 1500, její restaurování a převoz do muzejních sbírek v roce 1967 i opravy kaple v letech 1992 a 1996. Formulace v masteru správně rozlišuje tradiční dataci od doloženého letopočtu.
4. **fact_004 — dějiny Dolních Zálezel:** obecní program a oficiální stránky potvrzují polohu nad levým břehem Labe, archeologické osídlení, zmínku v zakládací listině litoměřické kapituly z roku 1057, pěší poštu Praha–Drážďany z roku 1633, označení „České Merano“, německý název letoviska „Sommerfrische Salesel an der Elbe“ a změny sídla při stavbě železnice 1847–1850. Z fact_004 byl odstraněn obecný městský odkaz na církevní památky, který nepodporoval dějiny obce.

### Správní údaje a zdrojová integrita

- Česká pošta potvrzuje provozovnu Balíkovny 40301 na adrese Rudé armády 128, Dolní Zálezly; okres Ústí nad Labem a Ústecký kraj. Řídící poštou je Ústí nad Labem 1 (40001). Metadata city/county/state/district (Dolní Zálezly / Ústí nad Labem / Ústecký kraj / null) jsou správná.
- Root sources byly deduplikovány a doplněny o obecní Program rozvoje Dolních Zálezel. Read-back potvrdil 4/4 faktů v každém jazyce cs/de/en/es/fr/it/nl; 0 českých master textů pod 350 znaků; 0 prázdných překladových polí; 0 chybějících root_sources; 0 duplicitních root URL.

**Výsledek PSČ 40301:** zdrojová kontrola uzavřena PASS bez věcných oprav. Záznam zůstává validated / data_version=1.

**Další PSČ pro věcnou kontrolu zdrojů:** 40331.


## 46. Dodatečný tematický průzkum a doplnění — 40001 (2026-11-29)

**Stav:** tematická kontrola A uzavřena pro celý rozsah 400xx–403xx; tři skutečné obsahové mezery nalezeny a doplněny do Supabase 40001.

### Rozsah a metoda
- Znovu porovnány všechny existující názvy faktů v přesném inventáři 24 PSČ (jedno cílené čtení názvů pro každé PSČ) s oficiálním turistickým a historickým přehledem města a odbornými zdroji.
- Neprováděna plošná nová rešerše každého faktu; hledány pouze zásadní chybějící dominanty, události a osobnosti podle oddílu 3A prompt_audit.md.
- Potvrzeno pokrytí hlavních příběhů: Stadice/Přemysl Oráč; Zubrnice; Střekov; Krásné Březno a 31. 7. 1945; bitvy 1126, 1426 a 1813 včetně samostatného střetnutí u Varvažova; Tiské stěny; Milada; Velké Březno; Fridrich Veliký a další regionální příběhy. Porta Bohemica je již věcně zmíněna v příběhu dubického kostela a vyhlídky, proto nebyla vytvořena duplicitní položka.

### Potvrzené mezery a opravy
1. **40001 / fact_001 — ústecká defenestrace 1617:** doplněny nepokoje a zabití primátora/primas Johana Ernsta Schössera; formulace výslovně uvádí, že událost předcházela pražské defenestraci 1618, ale podrobnosti pozdějších podání se rozcházejí. Český master a všech šest překladů de/en/es/fr/it/nl rozšířeny. Zdroj: https://www.usti.cz/cz/volny-cas/turistum/historicke-zajimavosti/historie-mesta.html
2. **40001 / fact_010 — Mariánský most:** nový fakt, priorita A, kategorie architecture_and_urbanism, map_category technical_heritage. Text pokrývá návrh Romana Kouckého, výstavbu 1994–1997, otevření 1998, parametry mostu a mezinárodní ocenění/zařazení mezi deset nejkrásnějších staveb světa 90. let. Přidáno všech 7 jazyků a poloha 50.6604308, 14.0534933 (bridge, exact). Zdroje: https://www.usti.cz/cz/volny-cas/turistum/turisticke-zajimavosti-cile/technicke-zajimavosti/ustecke-mosty.html ; https://www.usti-aussig.net/stavby/karta/nazev/24-mariansky-most
3. **40001 / fact_011 — Mariánská skála:** nový fakt, priorita C, kategorie nature_and_landscape, map_category nature. Text pokrývá znělcový masiv, výšku 265 m, třetihorní původ, Ústeckou bránu a historickou kapli Navštívení Panny Marie po moru 1680 (zbořena 1976). Přidáno všech 7 jazyků a poloha vrcholu 50.6618456, 14.0473442 (rock_formation, exact). Zdroje: https://www.usti.cz/cz/volny-cas/turistum/turisticke-zajimavosti-cile/prirodni-zajimavosti/skalni-utvary.html ; https://www.muzeumusti.cz/info/naucne-stezky/naucna-stezka-marianska-skala/ ; https://karolinum.cz/data/cascislo/4801/Praehist_2_32_2015.pdf

### Ověření po zápisu
- 40001: počet faktů zvýšen z 9 na 11; původní ID zachována, nová ID fact_010 a fact_011.
- Read-back potvrdil oba nové fakty v českém masteru, všech sedm jazykových verzí u obou nových faktů a přítomnost všech doplněných zdrojů.
- Read-back rozšíření fact_001 potvrdil shodu českého masteru a cs/de/en/es/fr/it/nl (7/7).
- Všechna tři doplnění jsou uložena pouze v existujícím českém řádku 40001; status zůstává validated a data_version=1. Žádná publikace, záloha ani Neon import neprovedeny.
- **Nový součet rozsahu:** 24 PSČ / 116 faktů. Další krok věcné kontroly zdrojů: 40313; po jejím dokončení pokračovat dalšími dosud otevřenými kontrolami podle prompt_audit.md.


## 47. Věcná kontrola zdrojů a tematické doplnění — 40302 (2026-11-29)

**Stav:** faktový audit 40302 — PASS WITH NOTE. Původní čtyři faktové řady byly ověřeny; po doplnění dvou nových faktů obsahuje záznam šest faktů.

### Ověření a opravy existujících faktů
1. **fact_001 — kostel Nanebevzetí Panny Marie v Církvicích:** opraveno rozlišení datací: kostel je v městské Umělecké stezce doložen od roku 1352, zatímco první zmínka o samotné vsi Církvice je 1357 (historický přehled MO Střekov). Doplněna kamenná křtitelnice ze 16. století, hlavní oltář z roku 1701, titulní obraz z roku 1853 a samostatná hrázděná zvonice, kterou městská brožura označuje za jedinou svého druhu v Čechách. Zachován zvon z roku 1712 podle Noc kostelů. Aktualizován český master a všech šest překladů; přímé zdroje: https://www.usti.cz/files/turistum/umelecka-stezka-cz-tisk.pdf ; https://www.strekov.cz/files/cz/kresby-historicke-architektury-strekov_2019.pdf ; https://nockostelu.cz/kostel/7370/
2. **fact_002 — přívoz Církvice–Dolní Zálezly:** historické obnovení v roce 2014 opřeno o městské noviny; aktuální provoz a sezonní režim o oficiální stránku MO Střekov. Ponechána přibližná poloha přístaviště, protože dostupný souřadnicový zdroj je sekundární; zdroje: https://www.strekov.cz/cz/urad/provoz-privozu/ ; https://www.usti.cz/files/mestske_noviny/mn8990.pdf
3. **fact_003 — kaple sv. Vincence Ferrerského:** odstraněny nedostatečně doložené rozměry 6 × 4,7 m a 11 m. Popis nahrazen přesným architektonickým popisem podle NPÚ: obdélný půdorys, půlkruhový závěr, sedlová střecha se sanktusníkem a cibulovou bání, profilované pilastry, volutový štít a socha Bolestného Krista. Faktové zdroje nově tvoří NPÚ a oficiální podklady MO Střekov; všech sedm jazykových verzí aktualizováno.
4. **fact_004 — Krkavčí skála:** odstraněna nedostatečně doložená paleolitická tvrzení převzatá ze sekundárního turistického zdroje. Příběh zpřesněn na vyhlídkovou lokalitu a doložený výskyt jeřábu českého (*Sorbus bohemica*), endemitu Českého středohoří. AOPK potvrzuje endemický areál; odborná studie dokládá nálezy přímo na Krkavčí skále. Souřadnice opraveny podle oficiální městské brožury na 50.5866139, 14.0848175 a přesnost změněna na exact. Zdroje: https://www.usti.cz/cz/volny-cas/turistum/turisticke-zajimavosti-cile/rozhledny-vyhlidkova-mista/vyhlidkova-mista.html ; https://www.usti.cz/images/turistum/tiskoviny/2018_rozhledny_cz.pdf ; https://portal.nature.cz/w/druh-39856 ; https://www.preslia.cz/mapy/Sorbus_bohemica_report.pdf

### Nové faktové řady
5. **fact_005 — Ludwig Richter a sebuzínský památník:** nový fakt priority B, kategorie people, map_category personality. Richter (1803–1884) opakovaně navštěvoval Sebuzín a okolní Labské údolí; oficiální městská Umělecká stezka potvrzuje jeho vazbu na Sebuzín a obraz *Přívoz pod Střekovem* z roku 1837, jehož originál je v drážďanském Albertinu. Městský obvod Střekov dokládá památník vztyčený roku 1929 z kamene vyloveného z Labe a pozdější opravu. Poloha u domu čp. 127 je vedena jako approximate, nikoli exact. Všech 7 jazykových verzí ověřeno read-backem.
6. **fact_006 — Rytina soutěska:** nový fakt priority B, kategorie nature_and_landscape, map_category nature. Oficiální městská turistická brožura popisuje soutěsku jako divoké skalní údolí s kaskádami; odborný příspěvek Muzea města Ústí nad Labem dokládá ve spodní části čtyři druhy orchidejí na ploše přibližně 500 × 100 m. Poloha je záměrně null, protože dostupné zdroje neumožňují určit dostatečně přesný bod pro celé údolí. Všech 7 jazykových verzí ověřeno read-backem. Zdroje: https://www.usti.cz/images/turistum/tiskoviny/2016_Rozhledny_CZ.pdf ; https://www.muzeumusti.cz/wp-content/uploads/2021/08/Prispevky-k-ustecke-vlastivede_18_2018.pdf

### Osobnostní kontrola a správní poznámka
- **Frank Planer nebyl přidán.** Městská brožura spojuje jeho svatbu roku 1923 s Církvicemi, ale filmový zdroj výslovně uvádí Církvice u Kutné Hory; bez primárního matričního dokladu by přiřazení k místnímu PSČ 40302 mohlo být chybné.
- Správní údaje zůstaly: city Ústí nad Labem, district Sebuzín, county Ústí nad Labem, state Ústecký kraj. Pole `access_point_verified` zůstává false: dohledaný záznam uvádí VM Sebuzín 279 (výdejní místo), nikoli jednoznačně ověřenou klasickou poštu. Bez oficiálního potvrzení nebyla provedena změna těchto polí.
- Read-back: 40302 má nyní 6 faktů a 6 položek v každé jazykové faktové řadě (CS/DE/EN/ES/FR/IT/NL); žádný český master text není kratší než 350 znaků. Nové ID fact_005 a fact_006 jsou přítomna ve všech sedmi jazycích.
- Stav záznamu a data_version nebyly měněny; žádná publikace, záloha ani Neon import neprovedeny.
- **Nový součet rozsahu:** 24 PSČ / 118 faktů. Pokračovat věcnou kontrolou zdrojů u 40321.


## 48. Věcná kontrola zdrojů a tematické doplnění — 40313 (2026-11-29)

**Stav:** faktový audit 40313 — PASS WITH NOTE. Původní tři faktové řady byly ověřeny; doplněn jeden významný osobnostní fakt.

### Ověření a opravy existujících faktů
1. **fact_001 — kostel Nejsvětější Trojice:** ponechána starší věž z roku 1383 a předchozí kostel doložený 1352. Zpřesněn zvon z roku 1535: autorem je Tomáš z Litoměřic a dokumentace Ústavu dějin umění AV ČR potvrzuje, že zvon byl odvezen k válečné rekvizici a v restituci roku 1946 vrácen. V textu transparentně zaznamenán rozdíl v dataci barokní stavby: architektonické přehledy uvádějí dokončení lodi a presbytáře roku 1717, zatímco záznam NPÚ uvádí novou stavbu roku 1741. Nevybrán jeden údaj bez vysvětlení. Zdroje: https://www.pamatkovykatalog.cz/kostel-nejsvetejsi-trojice-12117660 ; https://isad.npu.cz/stredoveke-a-novoveke-jadro-obce-rehlovice-321 ; https://www.archmap.cz/cs/kraj/27212?page=12 ; https://www.udu.cas.cz/archiv/content_cz/1613477120-umlcene_hlasy_1.pdf
2. **fact_002 — řehlovický statek a tvrz:** opraveno sloučení dvou osob téhož rodu. Roku 1527 přešel statek na Dětřicha z Bílé; po dědictví a dělení roku 1587 připadly Řehlovice Fridrichovi (Bedřichovi) z Bílé, účastníkovi stavovského povstání popravenému 21. 6. 1621. Doplněn převod konfiskovaného statku do dědičného držení Oty z Nostic roku 1628. Zdroje: https://isad.npu.cz/stredoveke-a-novoveke-jadro-obce-rehlovice-321 ; https://www.rehlovice.cz/assets/File.ashx?id_dokumenty=1349&id_org=14503
3. **fact_003 — zvonička vidlák a kamenný most přes Bílinu:** zdroje vyčištěny od obecného agregátoru Kultura.cz; ponechán Atlas české architektury, oficiální stránka obce a přímý záznam NPÚ pro silniční most. Původ zvoničky v Hliňanech a její přenesení do Řehlovic zůstává zachováno; obecní zdroj potvrzuje její místní památkovou prezentaci.

### Nový osobnostní fakt
4. **fact_004 — Jan Tomáš Vojtěch Berghauer:** nový fakt priority B, category people, map_category personality. Historik a teolog (1684–1760) působil od roku 1716 jako farář v Řehlovicích; roku 1728 se stal kanovníkem vyšehradské kapituly, roku 1749 jejím děkanem. Jeho nejznámějším dílem je *Protomartyr poenitentiae* (1736–1761) o sv. Janu Nepomuckém; patřil k olomoucké Societas incognitorum. Umístění je na kostel Nejsvětější Trojice, kde působil. Všech 7 jazykových verzí ověřeno read-backem. Hlavní zdroj: https://biography.hiu.cas.cz/wiki/BERGHAUER_Jan_Tom%C3%A1%C5%A1_Vojt%C4%9Bch_1684%E2%80%931760 ; doplněk: https://katalog.recek.nkp.cz/titles/1838a95d-311b-40e6-97c6-a5839dd788e2

### Kontrola rozsahu a správních údajů
- Radejčínská rozhledna nebyla přidána k 40313: ověřený zdroj ji umisťuje do katastrálního území Prackovice nad Labem, nikoli do řehlovického PSČ 40313.
- Česká pošta uvádí adresu Řehlovice 56 jako Pošta Balíkovna. Správní údaje zůstávají city Řehlovice, district null, county Ústí nad Labem, state Ústecký kraj. `access_point_verified` zůstává false, protože přesný vstupní bod nebyl nezávisle ověřen.
- Read-back: 40313 má 4 fakty a 4 položky v každé jazykové faktové řadě (CS/DE/EN/ES/FR/IT/NL); žádný český master text není kratší než 350 znaků. Nové fact_004 je přítomno ve všech sedmi jazycích.
- Stav záznamu a data_version nebyly měněny; žádná publikace, záloha ani Neon import neprovedeny.
- **Nový součet rozsahu:** 24 PSČ / 117 faktů. Pokračovat věcnou kontrolou zdrojů u 40317.


## 49. Věcná kontrola zdrojů a tematické doplnění — 40317 (2026-11-29)

**Stav:** faktový audit 40317 — PASS WITH NOTE. Původních pět faktů bylo ověřeno; doplněn šestý fakt pro část Unčín, která patří do geografického rozsahu tohoto PSČ.

### Ověření a opravy existujících faktů
1. **fact_001 — historické jádro Chabařovic:** zdroje města, NPÚ a církevní evidence podporují kostel, starou radnici a Mariánský sloup. Do faktového textu nebyl přidán další nesouvisející příběh; při následné revizi lze zvážit doplnění městského privilegia z roku 1549.
2. **fact_002 — těžba a hornická stávka:** opraveno příliš kategorické tvrzení, že šlo o první masovou stávku přímo v Chabařovicích. Text nyní popisuje Chabařovice jako součást hlavního dění velké stávky v severočeském hnědouhelném revíru roku 1882 a uvádí přibližně 11 000 horníků podle historických studií. Zpřesněno, že vládní rozhodnutí z roku 1991 zrušilo plán demolice města; těžba v okolí pokračovala a v letech 1977–1997 pohltila šest sousedních obcí a stovky domů. Zdroje doplněny o akademickou studii a odbornou historickou publikaci.
3. **fact_003 — jezero Milada:** chronologie napouštění a zpřístupnění zůstává podložena oficiálním webem jezera a podklady DIAMO; bez věcné změny.
4. **fact_004 — památníky bitvy u Chlumce a Přestanova:** opraveno autorství ruského pomníku: architektonický návrh Pietro Nobile, sochařská výzdoba Josef Max. Ztráta ruky ruského velitele Alexandra Ostermanna-Tolstého je nyní výslovně označena jako místní pověst, nikoli jistá historická skutečnost. Hromadný hrob je popsán jako hrob tisíců padlých, bez nepodložené přesné cifry 10 000.
5. **fact_005 — kostel a raně středověké pohřebiště v Roudníkách:** odstraněn obecný wiki/sekundární zdroj; faktové zdroje omezeny na Státní archeologický seznam NPÚ a dokumentační záznam IISPP.

### Nový fakt
6. **fact_006 — hrad Kyšperk nad Unčínem:** nový fakt priority B, category history, map_category historical_monument. Hrad je v katastru Unčín u Krupky, tedy v geografickém rozsahu PSČ 40317. První písemná zpráva 1318/1319 spojuje hrad s Otou z Bergova; střežil obchodní cestu do Saska, kolem roku 1390 jej přestavěl Jan z Jenštejna a roku 1433 jej dobyl Jakoubek z Vřesovic. Datace požáru je v pramenech rozdílná: NPÚ uvádí 1526, archeologický archiv 1519; text proto používá „první polovina 16. století“ a rozdíl výslovně uvádí. Kulturní památka chráněná od 3. 5. 1958, zároveň ÚAN I. Oficiální web Krupky uvádí zákaz vstupu do areálu od 3. 7. 2024; tato informace je zachována jako návštěvní upozornění. Poloha je approximate, ne exact. Všech 7 jazykových verzí ověřeno read-backem.
   - NPÚ ISAD: https://isad.npu.cz/hrad-kysperk-zricenina-261
   - NPÚ Památkový katalog: https://pamatkovykatalog.cz/pravni-ochrana/zricenina-hradu-kysperk-155063
   - Visit Krupka: https://www.visitkrupka.cz/cs/tipy-na-vylet/hrad-kysperk.html
   - Archeologický archiv: https://digiarchiv.aiscr.cz/print/BIB-0000188?lang=cs

### Kontrola hranic a správních údajů
- Unčín je výslovně uveden v geografické autoritě PSČ 40317; Kyšperk proto není sousední lokalita přidaná omylem.
- Rozhledna Radejčín nebyla zařazena: ověřený zdroj ji umisťuje do katastrálního území Prackovice nad Labem, mimo PSČ 40317.
- Správní údaje zůstaly city Chabařovice, district null, county Ústí nad Labem, state Ústecký kraj. `access_point_verified` zůstává false; oficiální poštovní záznam a přesný vstupní bod nebyly v tomto kroku znovu geodeticky ověřeny.
- Read-back: 40317 má nyní 6 faktů a 6 položek v každé jazykové faktové řadě (CS/DE/EN/ES/FR/IT/NL); žádný český master text není kratší než 350 znaků.
- Stav záznamu a data_version nebyly měněny; žádná publikace, záloha ani Neon import neprovedeny.
- **Nový součet rozsahu:** 24 PSČ / 118 faktů. Pokračovat věcnou kontrolou zdrojů u 40321.


## 50. Věcná kontrola zdrojů a tematické doplnění — 40321 (2026-11-29)

**Stav:** faktový audit 40321 — PASS WITH NOTE. Původní čtyři faktové řady byly ověřeny; po oddělení příběhu Karla Maye od přírodního popisu Průčelské rokle a doplnění osobnostního faktu obsahuje záznam pět faktů.

### Ověření a opravy existujících faktů
1. **fact_001 — kaple sv. Anny a Brná:** ponechána místní sakrální památka a její historický kontext; bez zásadní věcné změny.
2. **fact_002 — Průčelská rokle:** oddělen přírodní popis rokle od příběhu Karla Maye, který je nyní samostatným fact_005. Zachován rozdíl mezi výškami vodopádu uváděnými různými zdroji (městský popis přibližně 15 m, popis naučné stezky přibližně 6 m); Výří vodopád je uváděn s celkovou výškou přibližně 48 m. Tím se předešlo falešné jistotě u rozdílných měření a duplicitě osobnostního příběhu.
3. **fact_003 — přírodní rezervace Sluneční stráň:** ochranný status a botanické údaje zůstávají opřeny o AOPK a odborné botanické zdroje.
4. **fact_004 — Vysoký Ostrý:** výškový a geografický popis ponechán; bez zjištěné zásadní věcné chyby.

### Nový osobnostní fakt
5. **fact_005 — Karel May v Brné a hostinec Srdíčko:** nový fakt priority B, category people, map_category personality. Městský obvod Střekov v publikaci o historické architektuře potvrzuje hostinec Herzig čp. 28, jeho založení roku 1728, přestavbu Ernstem Herzigem po roce 1883 a pobyt Karla Maye roku 1897. Goethe-Institut a Český rozhlas potvrzují přibližně pětitýdenní pobyt a práci na románu *Vánoce* (*Weihnacht*). Spojení krajiny Průčelské rokle s inspirací pro Vinnetoua je výslovně označeno pouze za hypotézu, nikoli doložený přímý fakt. Všech 7 jazykových verzí ověřeno read-backem.
   - Městský obvod Střekov: https://www.strekov.cz/files/cz/kresby-historicke-architektury-strekov_2019.pdf
   - Goethe-Institut: https://www.goethe.de/ins/cz/cs/m/kul/the/thr/mkm/21380842.html
   - Český rozhlas Sever: https://sever.rozhlas.cz/nej-usteckeho-kraje-nejromantictejsi-restaurace-karel-may-a-inspirace-pro-7713060
   - Město Ústí nad Labem – Umělecká stezka: https://www.usti.cz/images/turistum/tiskoviny/2014_TNK_Umelecka.pdf

### Kontrola polohy a správních údajů
- Adresa historického hostince je doložena jako Srdíčko čp. 28, ulice K Srdíčku, Brná. Poloha nového fact_005 je záměrně null: dostupné zdroje potvrzují adresu a budovu, ale neumožnily bezpečně ověřit přesný reprezentativní souřadnicový bod. Nebyla použita souřadnice sousedního domu.
- Průčelská rokle zůstává v 40321; spojení s Karlem Mayem je odděleno a formulováno opatrně.
- Správní údaje zůstaly: city Ústí nad Labem, district Brná, county Ústí nad Labem, state Ústecký kraj. `access_point_verified` zůstává false; pošta v Brné byla uzavřena a nebyla nahrazena neověřeným místem.
- Read-back: 40321 má nyní 5 faktů a 5 položek v každé jazykové faktové řadě (CS/DE/EN/ES/FR/IT/NL); žádný český master text není kratší než 350 znaků. Nový fact_005 je přítomen ve všech sedmi jazycích.
- Stav záznamu a data_version nebyly měněny; žádná publikace, záloha ani Neon import neprovedeny.
- **Nový součet rozsahu:** 24 PSČ / 119 faktů. Pokračovat věcnou kontrolou zdrojů u 40322.


## 51. Věcná kontrola zdrojů a tematické doplnění — 40322 (2026-11-29)

**Stav:** faktový audit 40322 — PASS WITH NOTE. Původní čtyři faktové řady byly ověřeny; doplněn pátý fakt o místním historikovi a knězi.

### Ověření a rozšíření existujících faktů
1. **fact_001 — kostel sv. Jakuba Většího ve Svádově:** nález gotického náhrobku pod kazatelnou z roku 1378 a renesanční stavební fáze jsou podloženy odbornou studií Muzea města Ústí nad Labem a NPÚ. Datace první písemné zmínky je v pramenech rozdílná: muzejní studie identifikuje zápis v soupisu kostelů ústeckého děkanátu z roku 1352, zatímco inventář svádovské fary uvádí rok 1384. V master textu zůstává rok 1352 s vysvětlením, že jde o konkrétní soupis papežských desátků.
2. **fact_002 — Hradiště nad Svádovem:** rozšířen o bronzový depot z roku 1897, raně středověké slovanské pohřebiště a nález kachle se sv. Václavem a kalichem z roku 1896. Možná souvislost kachle s husitskou tradicí a bitvou na Běhání roku 1426 je výslovně označena jako hypotéza. Doplněna první písemná zmínka o Svádovu z roku 1188 a darování Hroznatou řádu johanitů; pozdější hrad a držba Vartenberky a Salhauseny zůstávají v textu. Zdroje: https://www.usti.cz/dejiny/obce/ul-9-14.htm ; https://isad.npu.cz/stredoveke-a-novoveke-jadro-oce-svadov-extravilan-609
3. **fact_003 — Svádovské jahody:** pěstitelská tradice a její pokračování jsou podloženy oficiálními materiály města a místním pěstitelským zdrojem; bez věcné změny.
4. **fact_004 — přívoz Svádov–Neštěmice:** ověřeno obnovení v roce 2015 a ukončení provozu v srpnu 2023 kvůli nízké hladině a technickým problémům. Text nepředstírá, že přívoz je v provozu.

### Nový osobnostní fakt
5. **fact_005 — Anton Tscherney:** nový fakt priority B, category people, map_category personality. Tscherney (1845–1927) se narodil ve Svádově 24. května 1845, od roku 1883 do smrti působil jako kněz ve Sněžné u Krásné Lípy a svému rodišti věnoval dvousvazkové dějiny panství *Geschichte von Schwaden*, vydané v Ústí nad Labem v letech 1894 a 1900. Hlavní zdroje jsou oficiální dějiny města a inventář svádovské fary. Poloha je záměrně null, protože přesné místo narození není doloženo. Všech 7 jazykových verzí ověřeno read-backem.

### Kontrola geografického rozsahu a správních údajů
- RÚIAN pro 40322 zahrnuje části Svádov a Olešnice. Pro Olešnici nebyla v autoritativních zdrojích zjištěna samostatná významná památka, událost nebo osobnost, která by splnila práh priority; její historická vazba na Svádov a začlenění do města jsou popsány v oficiální historii obce. Nebyly přebírány stejnojmenné památky z Olešnice v jižních Čechách.
- Správní údaje zůstaly city Ústí nad Labem, district Svádov, county Ústí nad Labem, state Ústecký kraj. Oficiální přehled uvádí poštovní provozovnu Ústí nad Labem 20 na adrese Vítězná 96, Svádov; RÚIAN potvrzuje PSČ 40322. `access_point_verified` zůstává false, protože přesný vstupní bod nebyl nezávisle ověřen.
- Read-back: 40322 má nyní 5 faktů a 5 položek v každé jazykové faktové řadě (CS/DE/EN/ES/FR/IT/NL); žádný český master text není kratší než 350 znaků.
- Stav záznamu a data_version nebyly měněny; žádná publikace, záloha ani Neon import neprovedeny.
- **Nový součet rozsahu:** 24 PSČ / 120 faktů. Pokračovat věcnou kontrolou zdrojů u 40323.


## 52. Věcná kontrola zdrojů a tematické doplnění — 40323 (2026-11-29)

**Stav:** faktový audit 40323 — PASS WITH NOTE. Původní čtyři faktové řady byly ověřeny; doplněn pátý fakt o Starém zámku a dětství Žofie Chotkové.

### Ověření existujících faktů
1. **fact_001 — Nový zámek Velké Březno a anglický park:** potvrzena stavební historie let 1842–1845, vazba na rod Chotků, park a osobnost Žofie Chotkové. Zdroje státního zámku a NPÚ podporují hlavní tvrzení.
2. **fact_002 — pivovar Březňák a Victor Cibich:** ověřena starší pivovarnická tradice doložená roku 1606, vznik moderního pivovaru v 18. století, Cibichovo působení a registrace jeho portrétu na etiketě roku 1906. Příběh o třiceti pivech týdně zůstává výslovně označen jako tradované vyprávění. Adresa pivovaru Pivovarská 116 byla ověřena proti oficiálnímu RSO/ČSÚ a patří do PSČ 40323; jeden turistický portál uvádí chybně 40322, proto nebyl použit jako autorita pro PSČ.
3. **fact_003 — železniční stanice a muzejní trať do Zubrnic:** ponechána historická železniční vazba a muzejní provoz; bez zjištěné zásadní věcné chyby.
4. **fact_004 — zaniklá kaple Nejsvětějšího Srdce Páně:** ověřena výstavba v letech 1892–1893 a demolice roku 1966. Text správně odlišuje zaniklou kapli od dochovaného Nového zámku a parku.

### Nový fakt
5. **fact_005 — Starý zámek Velké Březno:** nový fakt priority B, category history, map_category historical_monument. Doplněna starší vrstva šlechtického sídla: první písemná zmínka o obci 1167, barokní přestavba Harrachy ve 30. letech 18. století, převzetí panství Karlem Chotkem roku 1841 a role Starého zámku před výstavbou Nového zámku. Významná osobnost Žofie Chotková zde vyrůstala; dnes budova slouží jako domov seniorů a není běžně přístupná. Jde o samostatnou kulturní památku, nikoli o druhé označení Nového zámku. Všech 7 jazykových verzí ověřeno read-backem.
   - NPÚ ISAD: https://isad.npu.cz/stredoveke-a-novoveke-jadro-obce-velke-brezno-617
   - NPÚ Památkový katalog: https://pamatkovykatalog.cz/zamek-12192030
   - Státní zámek Velké Březno: https://www.zamek-velkebrezno.cz/cs/o-zamku/historie/ze-zivota-na-zamku
   - Obec Velké Březno: https://www.velke-brezno.cz/pro-navstevniky/fotogalerie/historicke-fotografie/centrum-obce-139cs.html?lang=cs&mapa-webu=1

### Kontrola hranic a správních údajů
- Valtířovský kostel sv. Václava a hrobka Chotků nebyly přidány: leží v části Valtířov, která podle geografické autority nepatří do PSČ 40323.
- Historická povodeň z roku 1926 byla zaznamenána jako lokální událost, ale v tomto průchodu nebyla vyhodnocena jako samostatný fakt priority B; může být případně doplněna v dalším tematickém rozšíření.
- Správní údaje zůstaly city Velké Březno, district null, county Ústí nad Labem, state Ústecký kraj. Oficiální poštovní detail uvádí Poštu/Balíkovnu 40323 na Děčínské 136; `access_point_verified` zůstává false, protože přesný vstupní bod nebyl nezávisle potvrzen.
- Read-back: 40323 má nyní 5 faktů a 5 položek v každé jazykové faktové řadě (CS/DE/EN/ES/FR/IT/NL); žádný český master text není kratší než 350 znaků.
- Stav záznamu a data_version nebyly měněny; žádná publikace, záloha ani Neon import neprovedeny.
- **Nový součet rozsahu:** 24 PSČ / 121 faktů. Pokračovat věcnou kontrolou zdrojů u 40327.


## 50. Následný zdrojový a lokační recheck – dávka 40317, 40321, 40322 a 40323 (29. 11. 2026)

Tento blok je následná kontrola již dříve auditovaných záznamů; nemění počet uzavřených PSČ v E3 ani celkový počet faktů. Ověření se zaměřilo na přesnost formulací, přímou podporu tvrzení, zdrojové odkazy, polohy a správnost překladu ve všech sedmi jazycích.

### 40317 – Chabařovice
- fact_002 – hornická stávka 1882: text nyní transparentně rozlišuje odhady podle rozsahu započítaných účastníků. Jedna studie uvádí přibližně 11 000 horníků, širší syntéza severočeského revíru kolem 20 000 stávkujících při zapojení dalších profesí. Městský zdroj nadále dokládá význam Chabařovic pro stávku.
- fact_005 – kostel sv. Václava v Roudníkách: text nyní uvádí rozdílné vrstvy datace. Státní archeologický seznam NPÚ datuje pozdně gotický kostel do roku 1480; oficiální městský popis uvádí románský původ ve 2. polovině 14. století a přestavbu do dnešní gotické podoby roku 1711. Doplněn přímý městský zdroj. Nepoužívaný sekundární wiki odkaz byl odstraněn.
- Z root zdrojů byl odstraněn nevyužitý wiki záznam a odstraněn nesouvisející odkaz na naučnou stezku Pod Vysokým Ostrým. Zdroje faktů jsou bez duplicit a všechny jsou přítomny v root sources.

### 40321 – Brná
- fact_001 – kaple sv. Anny: NPÚ Památkový katalog uvádí rok 1750, regionální turistický portál 1756. V textu zůstává rok 1750 podle přímého záznamu NPÚ; rozdíl je zaznamenán jako pramenná nuance.
- fact_002 – Průčelská rokle: text rozlišuje dvě různé výškové charakteristiky Průčelského vodopádu – městský turistický popis uvádí přibližně 15 m, popis naučné stezky přibližně 6 m pro viditelný stupeň. Výří vodopád je uveden samostatně s celkovou výškou přibližně 48 m a doplněn přímý specializovaný zdroj. Nadmořské pásmo rokle je sjednoceno s městským přírodovědným přehledem.
- fact_005 – hostinec Herzig a pobyt Karla Maye: původně chybějící poloha byla doplněna jako přibližný orientační bod u kaple sv. Anny. Bod není vydáván za přesné místo bývalého hostince; accuracy=approximate.
- Opraveny dva nepovolené typy root sources na hodnoty povolené schématem.

### 40322 – Svádov
- fact_001 – kostel sv. Jakuba: upřesněno, že náhrobní deska patří Václavu Bílému z Vartenberka († 1378). Opraven chybný odkaz na muzejní sborník: místo nesprávného čísla 6/2001 je nyní použit správný soubor 03/2001; doplněna městská publikace Historie a památky města Ústí nad Labem z roku 2007.
- fact_002 – Hradiště: odstraněna chybná formulace „raně středověké pohřebiště“. NPÚ dokládá pohřebiště z 12.–13. století v poloze Za hřbitovem, prozkoumané roku 1932; odkryto bylo 9 kostrových hrobů a nalezeny 3 bronzové esovité záušnice. Text zároveň rozlišuje tento nález od bronzového depotu lužické kultury z roku 1897 a od kachle se sv. Václavem nalezeného roku 1896.
- fact_003 – svádovské jahody: vypuštěna nepodložená přesná hranice pěstování ředkviček „do 70. let“. Začátek pěstování jahod v roce 1968 je doložen rozhovorem s pěstitelskou rodinou; regionální ocenění v letech 2019, 2020 a 2022 dokládá regionální katalog výrobců.
- fact_004 – přívoz a loděnice: doplněno přesné období loděnice 1850–1880; zachováno rozlišení obnovení přívozu v roce 2015 a ukončení provozu v srpnu 2023.
- fact_005 – Anton Tscherney: původně chybějící poloha byla doplněna jako přibližný orientační bod u kostela sv. Jakuba ve Svádově. Nejde o tvrzení, že se narodil přímo v kostele; přesný rodný dům nebyl doložen.
- Pošta Ústí nad Labem 20 na adrese Vítězná 96 byla trvale uzavřena k 1. 7. 2023. Záznam tuto skutečnost výslovně uvádí; access_point zůstává null a access_point_verified=false.

### 40323 – Velké Březno
- fact_003 – železnice do Zubrnic: text nyní výslovně rozlišuje obnovení veřejného železničního provozu na úseku Velké Březno–Zubrnice dne 28. 10. 2010 od pravidelného turistického provozu linky T3 od roku 2016. Doplněn přímý zdroj obce Malé Březno.
- fact_005 – Starý zámek: odstraněn sekundární wiki zdroj; doplněn přímý zdroj Domova Velké Březno pro současné využití objektu. Doplněn také chybějící zdroj ČSÚ RSO pro geografický údaj.

### Společný technický read-back dávky
- 40317: 6 faktů; 40321: 5; 40322: 5; 40323: 5. Každý záznam má shodný počet faktů v CS/DE/EN/ES/FR/IT/NL.
- U všech 4 PSČ: žádný český master text kratší než 350 znaků; žádný nesoulad českého masteru s českým překladem; žádné duplicitní root URL ani duplicitní faktové zdroje; žádný faktový zdroj chybějící v root sources; žádná chybějící poloha faktu ani chybějící zdroj polohy.
- U všech 4 PSČ: 0 neplatných typů zdrojů a 0 neplatných location.type / location.accuracy hodnot podle schema.json.
- Vstupní body pošty/výdejních míst zůstávají u všech čtyř záznamů neověřené; access_point je proto správně null. Tato skutečnost není zaměňována za polohu samotných faktů.
- Celkový rozsah zůstává 24 PSČ / 121 faktů. E3 zůstává uzavřena pro 14/24 PSČ; další pokračování je 40327.
- Stav záznamů, data_version, publikace, záloha, read-only lock ani Neon import nebyly tímto recheckem měněny.


## 53. Věcná kontrola zdrojů a tematické doplnění — 40327 (2026-11-29)

**Stav:** faktový audit 40327 — PASS. Původní čtyři faktové řady byly ověřeny; doplněn pátý fakt o druhém samostatně chráněném lidovém domě v Malečově.

### Ověření existujících faktů
1. **fact_001 — Babinské louky:** ochrana od 15. 11. 1993 na ploše 40,87 ha a významná populace zvonovce liliolistého potvrzeny AOPK ČR a oficiální mapovou vrstvou. Jde o mimořádně hodnotnou botanickou lokalitu, priority A.
2. **fact_002 — zaniklá obec Babiny I:** místní historický projekt dokládá první zmínku 1337, demografii v letech 1880/1930, poválečné vysídlení, vojenský výcvikový prostor, demolice od roku 1967, úřední zánik obce k 1. 7. 1980 a odchod armády v roce 2004. Zdroje jsou regionální odborné zpracování a archivní dokumentace spolku Malečovský rozhled.
3. **fact_003 — Tschubertova kaple a kamenný kříž:** potvrzeno postavení kaple Georgem Försterem roku 1813, inventární záznam z roku 1839, obnova kaple roku 2023 a příprava obnovy kříže od konce roku 2024. Odborné pokyny NPÚ byly ponechány jako podklad obnovy.
4. **fact_004 — Malečov čp. 8:** chráněný poloroubený dům s hrázděným patrem, jádro z 18. století; NPÚ a Atlas české architektury podporují konstrukční popis i dataci.

### Nový fakt
5. **fact_005 — Malečov čp. 30:** nový fakt priority B, category architecture_and_urbanism, map_category architecture. Dům je samostatnou kulturní památkou a druhým chráněným lidovým domem v Malečově vedle čp. 8. Jádro z konce 18. století, zděné přízemí, roubené patro a vtažená pavlač se třemi ozdobně tesanými sloupky. Oficiální územní plán obce jej uvádí mezi kulturními památkami; NPÚ a Atlas české architektury podrobně popisují konstrukci. Adresní bod Malečov 30 je potvrzen v RÚIAN, PSČ 40327. Všech 7 jazykových verzí ověřeno read-backem.
   - NPÚ Památkový katalog: https://pamatkovykatalog.cz/dum-12138045
   - Atlas české architektury: https://www.archmap.cz/cs/objekt/49794
   - Územní plán Malečov: https://mapy.usti.cz/uzemniplany/UP/UP_OBCE/Malecov/TEXT_Malecov.pdf
   - RÚIAN – Malečov 30: https://regiony.kurzy.cz/katastr/o9260455/

### Kontrola hranic a správních údajů
- Přesná geografická autorita RÚIAN pro PSČ 40327 zahrnuje pouze části Malečov a Babiny I. Ostatní části obce (Čeřeniště, Proboštov, Březí, Horní Zálezly, Němčí, Pohoří, Rýdeč a Řetouň) nebyly do tohoto PSČ přenášeny.
- Drobnější zaniklá kaplička pod hasičskou zbrojnicí v Malečově, zbořená roku 1970, byla zaznamenána, ale nebyla vyhodnocena jako samostatný fakt priority B: jde o malou zaniklou sakrální stavbu bez dochovaného objektu. Hlavní dochované a chráněné památky Malečova jsou nyní pokryty domy čp. 8 a 30.
- Správní údaje zůstaly city Malečov, district null, county Ústí nad Labem, state Ústecký kraj. Česká pošta uvádí Poštu Partner Balíkovna 40327 na adrese Malečov 36; `access_point_verified` zůstává false, protože přesný vstupní bod nebyl samostatně ověřen.
- Read-back: 40327 má nyní 5 faktů a 5 položek v každé jazykové faktové řadě (CS/DE/EN/ES/FR/IT/NL); žádný český master text není kratší než 350 znaků.
- Stav záznamu a data_version nebyly měněny; žádná publikace, záloha ani Neon import neprovedeny.
- **Nový součet rozsahu:** 24 PSČ / 122 faktů. Pokračovat věcnou kontrolou zdrojů u 40331.


## 54. Věcná kontrola zdrojů a oprava chronologie — 40331 (2026-11-29)

**Stav:** faktový audit 40331 — PASS WITH NOTE. Všech pěti faktů bylo ověřeno proti jejich zdrojům; jedna konkrétní chronologická nepřesnost ve faktu o ryjickém sanatoriu byla opravena v českém master textu i ve všech šesti překladech.

### Ověření faktů
1. **fact_001 — kostel sv. Šimona a Judy v Mojžíři:** městský turistický přehled potvrzuje první zprávu z roku 1352, starší existenci kostela a fary, úpravu pro luteránské bohoslužby v letech 1593–1598, přestavbu 1846, restauraci 1877, sochu sv. Donáta z roku 1640 a barokní faru. Samostatná městská studie varhan potvrzuje stavbu nástroje bratry Fellerovými roku 1850 a rekvizici cínového prospektového principálu roku 1918 s náhradou roku 1928. Zdroje: https://www.usti.cz/cz/volny-cas/turistum/turisticke-zajimavosti-cile/kulturne-historicke-zajimavosti/cirkevni-pamatky/usti-nad-labem.html ; https://www.usti.cz/dejiny/19stol/ul-5-40.htm
2. **fact_002 — lidová architektura Mojžíře:** městský přehled popisuje domy čp. 24 a 20 i další dochované příklady; NPÚ eviduje historický intravilán Mojžíře jako území s archeologickými nálezy. Použitá reprezentativní poloha označuje historické jádro, nikoli jediný konkrétní dům. Zdroje: https://www.usti.cz/cz/volny-cas/turistum/turisticke-zajimavosti-cile/kulturne-historicke-zajimavosti/lidova-architektura/mojzir.html ; https://pamatkovykatalog.cz/dum-12138753 ; https://isad.npu.cz/mojzir-historicky-intravil-34939
3. **fact_003 — povodeň a pohřebiště v Neštěmicích:** oficiální historie města potvrzuje povodeň 29. 3. 1845, téměř desetimetrový vzestup Labe, odkrytí pohřebiště lužické kultury, záchranu nádob Franzem Böhmem a jejich předání Václavu Hankovi. Tentýž zdroj potvrzuje další archeologické nálezy v prostoru Tonasa včetně slovanského pohřebiště z 9.–10. století. Zdroje: https://www.usti.cz/dejiny/obce/ul-9-8.htm ; https://nestemice.cz/historicke/strucna-historie.html ; https://isad.npu.cz/nestemice-610
4. **fact_004 — cukrovar, Solvayova továrna a labský přístav:** historické stránky Neštěmic potvrzují cukrovar z let 1890–1893, soukromý přístav z roku 1892 s osmi stanovišti, předválečnou produkci kolem 110 000 tun a přibližně 800 zaměstnanců, vznik Solvayových závodů roku 1905 a první výrobu sody v únoru 1908. Současný areál a jeho adresu dokládá provozovatel Tonaso. Zdroj: https://nestemice.cz/historicke/strucna-historie.html ; https://tonaso.cz/o-zone/ ; https://esonul.cz/kontakt/
5. **fact_005 — dělnické sanatorium v Ryjicích:** obec Ryjice potvrzuje přípravu projektu roku 1895, otevření pavilonu Hellenenheim roku 1902, navýšení kapacity z 26 na 50 lůžek, zapojení Ústřední bratrské pokladny roku 1906, pozdější kapacitu 160 lůžek, památkovou ochranu a současné využití. Odborný přehled ÚSTÍ///AUSSIG datuje počátky péče o pacienty do roku 1898 a vlastní výstavbu sanatoria pro horníky do roku 1905; uvádí také autora Antona Kunerta a secesní sloh. Původní tvrzení o položení základního kamene roku 1897 a otevření prvního pavilonu roku 1898 nebylo těmito zdroji podloženo a zaměňovalo počátek péče s otevřením Hellenenheimu. Text proto nově rozlišuje přípravu projektu (1895), počátek péče (1898), otevření prvního pavilonu (1902) a vlastní výstavbu sanatoria (1905). Zdroje: https://www.ryjice.cz/historie-obce ; https://usti-aussig.net/stavby/karta/nazev/275-sanatorium-v-ryjicich

### Oprava a read-back
- Opraven 40331 / fact_005: odstraněna nepodložená posloupnost „základní kámen 1897 – první pavilon 1898“; český master nyní rozlišuje doložené milníky 1895, 1898, 1902, 1905 a 1906.
- Aktualizováno všech 6 cizojazyčných textů DE/EN/ES/FR/IT/NL. Po dvou sekvenčních zápisech proběhl cílený read-back.
- Read-back PASS: 40331 zůstává status=validated, data_version=1; 5/5 faktů ve všech 7 jazykových řadách; translations.cs přesně odpovídá českému masteru; opravený český text má 831 znaků; žádné ID, zdroje, polohy, kategorie ani ostatní fakta nebyly změněny.
- Správní údaje: Česká pošta potvrzuje pobočku Ústí nad Labem 16 na adrese Seifertova 567, Neštěmice, s obsluhou zásilek pro PSČ 40331. ČSÚ potvrzuje Ryjice jako obec s dominantním PSČ 40331 a adresní místa v Mojžíři i Neštěmicích s PSČ 40331. city=Ústí nad Labem, district=Neštěmice, county=Ústí nad Labem, state=Ústecký kraj ponecháno; přesný vstupní souřadnicový bod pobočky nebyl samostatně ověřen, proto se access_point nemění.
- Tematická úplnost A pro 40331: žádná další nová památka, událost nebo osobnost splňující auditní práh nebyla doložena. Stávajících pět faktů pokrývá hlavní historické, archeologické, architektonické, průmyslové a zdravotnické téma PSČ.
- Aktuální součet rozsahu: 24 PSČ / 122 faktů. E3 uzavřena pro 16/24 PSČ. Další PSČ: 40332. Bez publikace, zálohy, read-only locku a Neon importu.


## 55. Věcná kontrola zdrojů a nové muzeum — 40332 (2026-11-29)

**Stav:** faktový audit 40332 — PASS WITH NOTE. Ověřeno všech šest původních faktů, doplněn sedmý fakt o nově otevřeném muzeu v historické kovárně v Povrlech. Nové muzeum bylo otevřeno 1. července 2026, tedy po původním tematickém průzkumu; jde o významnou novou návštěvnickou a kulturně-historickou atrakci, která do záznamu patří.

### Ověření původních faktů
1. **fact_001 — měďárna Povrly:** oficiální historie Povrly Copper Industries potvrzuje Moritze Bondyho, založení hutní továrny roku 1898, první výrobu roku 1901, mosaz od roku 1907, hliník od roku 1909, likvidaci židovské společnosti roku 1940 a nucené ukončení živnosti roku 1943 při pokračování válečné výroby v továrně. Potvrzuje také více než tisíc zaměstnanců v 60. a 70. letech a dnešní název podniku. Zdroj: https://pci.cz/o-nas/historie
2. **fact_002 — štola Anna u Roztok:** odborný přehled hornické lokality potvrzuje písemné doklady těžby až od první poloviny 16. století, štolu v poslední dekádě 18. století, délku kolem 235 m roku 1793, opuštění dolů 1797, pokusy o obnovu 1853–1856 a 1907, turistické zpřístupnění 1929–1935 a průzkum 1953–1956 s konečnou známou délkou přibližně 350 m. Starší těžba ve 12. století je v textu správně označena pouze jako hypotéza. Zdroj: https://web.kurzy.cz/wiki/%C5%A0tola_Anna_%28Povrly-Roztoky%29 ; https://www.velebil.net/clanky/roztoky/ ; https://www.turistika.cz/mista/stola-anna-v-ceskem-stredohori/detail
3. **fact_003 — kostel Narození sv. Jana Křtitele v Roztokách:** NPÚ potvrzuje rok výstavby 1857, podobu osmiboké jednolodní stavby, hřbitov s náhrobky a pomníkem obětem první světové války i přístupové pískovcové schodiště. Památková ochrana platí od 25. 7. 1995. Zdroje: https://pamatkovykatalog.cz/kostel-narozeni-sv-jana-krtitele-12155366 ; https://www.vets.cz/vpm/mista/obec/8277-roztoky/
4. **fact_004 — kostel Navštívení Panny Marie v Povrlech:** NPÚ a oficiální turistický přehled města potvrzují stavbu z roku 1936 na místě starší dřevěné kaple z roku 1808, expresionistické a historizující prvky a adresu Mírová 190/2. Text správně neoznačuje kostel za samostatnou kulturní památku. Zdroje: https://pamatkovykatalog.cz/kostel-navstiveni-panny-marie-11156941 ; https://www.usti.cz/cz/volny-cas/turistum/turisticke-zajimavosti-cile/kulturne-historicke-zajimavosti/cirkevni-pamatky/okoli.html
5. **fact_005 — středověké Povrly:** oficiální obecní historie a městský přehled potvrzují první zprávu z roku 1186, vazbu na johanity, střídání církevních a šlechtických držitelů a středověký výběr cla. Pošta zůstává pouze veřejným orientačním bodem pro polohu historického jádra; její URL byla odstraněna ze seznamu obsahových zdrojů faktu, protože nedokládá historická tvrzení. Zdroj: https://www.povrly.cz/historie-obce-povrly-1 ; https://www.usti.cz/cz/volny-cas/turistum/turisticke-zajimavosti-cile/kulturne-historicke-zajimavosti/cirkevni-pamatky/okoli.html
6. **fact_006 — Neštědice po roce 1945:** archivní inventář MNV Neštědice potvrzuje 603 obyvatel v prosinci 1945, 560 obyvatel a 81 domů v roce 1948, papírnu Severočeské papírny se 14 pracovními místy a zánik samostatné samosprávy sloučením s Povrly k 20. 5. 1957. Zdroj: https://www.usti.cz/images/archiv_knihy/MNV_Nestedice.pdf

### Nový fakt
7. **fact_007 — Jenatschkeho Kovárna – Muzeum Povrly:** nový fakt priority B, category architecture_and_urbanism, map_category museum. Areál v Kovářské 27/2 tvoří historická kovárna, dvoupodlažní hrázděný obytný dům, stodola a kůlna; obecní územní studie datuje hlavní budovy do třetí čtvrtiny 18. století a uvádí letopočet 1778 nad vstupem. Franz Jenatschke se do Povrlů přiženil roku 1823 a jeho rod zde provozoval kovářské řemeslo do 20. let 20. století. Obec areál odkoupila roku 2019 před hrozící demolicí a po obnově zde 1. 7. 2026 otevřela muzeum s funkční výhní, ručním měchem, kovadlinami, kovářským nářadím, historicky vybavenými světnicemi a expozicemi o dějinách Povrlů a místní měďárně. Poloha Kovářská 27/2, 40332 Povrly je ověřena podle adresního bodu RÚIAN. Zdroje: https://www.povrly.cz/jenatschkeho-kovarna-muzeum-povrly ; https://mapy.usti.cz/uzemniplany/UP/UZEMNI_STUDIE/Povrly/Povrly/US_Povrly_OV4_TEXT.pdf ; https://sever.rozhlas.cz/v-povrlech-otevreli-nove-muzeum-navstevnici-uvidi-historickou-kovarnu-i-dobove ; https://regiony.kurzy.cz/povrly/kovarska/27-2/

### Read-back a geografické údaje
- Read-back PASS: 40332 má 7 faktů a 7 položek v každé jazykové řadě CS/DE/EN/ES/FR/IT/NL; nový český master má 821 znaků a přesně odpovídá translations.cs; fact_007 má platné ID, kategorii, map_category, location.type=museum a accuracy=exact.
- Odstraněn nesouvisející odkaz na poštu 40332 z obsahových zdrojů fact_005; zůstal pouze jako root zdroj pro orientační polohu historického jádra.
- Správní údaje ponechány: city Povrly, district null, county Ústí nad Labem, state Ústecký kraj. Adresní rozsah 40332 zahrnuje Povrly, Roztoky a Neštědice; všechna tři sídla jsou v záznamu tematicky pokryta. Přesný vstupní bod pošty nebyl samostatně ověřen a nebyl měněn.
- Stav záznamu zůstává status=validated, data_version=1. Celkový rozsah nyní 24 PSČ / 123 faktů. E3 uzavřena pro 17/24 PSČ. Další PSČ: **40338**. Bez publikace, zálohy, read-only locku a Neon importu.


## 44. E3 — věcná kontrola zdrojů: 40334–40337

**Dávka:** 4 PSČ načtena jedním cíleným databázovým dotazem; faktové texty, přiřazené zdroje a root zdroje vyhodnoceny společně. Kontrola uzavřena pro všechna čtyři PSČ.

### 40334 — Velké Chvojno — PASS
- 4/4 faktů ověřeny proti obecnímu historickému přehledu a Programu rozvoje obce. Obecní zdroj přímo potvrzuje vznik vsi ve 13. století, zmínku 1352, Kölbly, tvrz z roku 1591, školu 1717, kostel sv. Martina (1713, Petr Versa, zboření 1977), kapli sv. Antonína (1767, zboření 1973–1974) a požár 31. 8. 1842 s výjimkou čp. 6, 7 a 8 a ztrátou 34 stavení.
- Poštovní URL byla odstraněna z faktových zdrojů fact_001, fact_003 a fact_004, protože dokládá poštovní provoz/adresu, nikoli historická tvrzení. Zůstává pouze v root sources pro poštovní a geografickou evidenci.
- Hlavní zdroje: https://www.obecvelkechvojno.cz/o-obci/informace-o-obci/historie/ ; https://www.obecvelkechvojno.cz/e_download.php?file=data%2Feditor%2F326cs_1.pdf&original=Pl%C3%A1n+rozvoje+obce+2024_2030.pdf

### 40335 — Libouchec — PASS
- 5/5 faktů ověřeno. Oficiální obecní historie potvrzuje Solnou stezku, celnici, poštovní úřad a finanční stráž od roku 1856, průmyslové obory a výrobce včetně sametu Botschen (1870), strojírny Pehr (cca 1880) a pohonu mlýnským kolem ještě v roce 1945; obecní zdroj uvádí také stavbu místní dráhy v letech 1871–1872.
- Oficiální web zámku a jeho historicko-architektonický přehled potvrzují založení nového panského dvora a renesanční tvrze Günterem z Bünau po dělení majetku roku 1579, saskou renesanci, krátké rezidenční využití a pozdější hospodářské využití. Definitivní podoba dvora je doložena nejspíše až rokem 1611; záznam používá opatrné datování.
- Kostel sv. Tří králů a varhany Fellerů jsou doloženy obecním zdrojem, Nocí kostelů a odbornými/archivními záznamy. Kozí dráha je doložena obecními materiály, KŽC a Českými drahami.
- Poštovní URL odstraněna z faktových zdrojů fact_004; zůstává v root sources pouze pro poštovní evidenci.
- Hlavní zdroje: https://www.libouchec.cz/obec/o-obci/historie/ ; https://www.zameklibouchec.cz/historie-panskych-sidel-v-obci-libouchec/ ; https://www.zameklibouchec.cz/architektonicky-vyvoj-panskeho-dvora-nove-tvrze-zamku-v-libouchci/

### 40336 — Tisá — PASS
- 5/5 faktů ověřeno proti obecním, odborným a regionálním zdrojům. Tiské stěny: turistické a horolezecké využití, první doložené výstupy 1907 a filmové využití doloženy obecními/turistickými a regionálními zdroji. Knoflíkářská tradice: 800 pracovníků koncem 19. století doloženo TYSSA; počátky výroby, 1783 první továrna, rozvoj provozů a ukončení výroby 2001 doloženy historickým průvodcem obce a dalšími zdroji. Kostel sv. Anny je doložen Nocí kostelů, NPÚ a archivem.
- **Oprava věcné chronologie fact_005:** původní formulace spojovala nepřesně období 1554–1557 a „polovinu 17. století“. Obecní historický průvodce potvrzuje, že část panství se Schönsteinem připadla Güntherovi z Bünau roku 1554; tvrz a dvůr byly vybudovány v jeho éře. Roku 1631 schönsteinské objekty zničil císařský oddíl Chorvatů a při následném švédském vpádu byly vypáleny obě vsi. Text byl opraven, český master má 799 znaků a všech šest překladů DE/EN/ES/FR/IT/NL bylo synchronizováno. Do fact_005 a root sources byl doplněn přímý oficiální zdroj obce: https://www.tisa.cz/assets/File.ashx?id_dokumenty=108088&id_org=16711
- Poštovní URL odstraněna z faktových zdrojů fact_002; zůstává v root sources pouze pro poštovní evidenci.
- Hlavní zdroje: https://www.tisa.cz/assets/File.ashx?id_dokumenty=108088&id_org=16711 ; https://tyssa.cz/nas-pribeh/ ; https://www.usti.cz/cz/volny-cas/turistum/tipy-vylet/pesi-vylety/tiske-steny.html

### 40337 — Petrovice / Krásný Les — PASS WITH NOTE
- 5/5 faktů ověřeno. Sammellager Schönwald: lexikon Terezínské iniciativy potvrzuje existenci tábora 1941–1945, přibližně 103 osob a 55 úmrtí v terezínském ghettu; další zdroje potvrzují nucené soustředění a poválečné demolice. Povodeň 8.–9. 7. 1927: SOVA Krásný Les výslovně potvrzuje Rybný potok, 32 domů, dvě oběti, více než dvě desítky hospodářských zvířat, 209 mm srážek a škodu 10 milionů korun. Kostel sv. Mikuláše v Petrovicích: archivní pomůcka farnosti potvrzuje první písemnou zmínku 1382 a požár 1639; další odborný zdroj potvrzuje novostavbu 1793, poškození střechy 1988 a prosklené zastřešení 2015. Kostel Nanebevzetí Panny Marie a dějiny Krásného Lesa potvrzují NPÚ, odborná studie a místní historické zdroje.
- Z faktových zdrojů fact_003 byl odstraněn chybný odkaz na historii obce Povrly, který se netýká kostela v Petrovicích. Zůstaly relevantní archivní, památkové a regionální zdroje; root source byl odstraněn, protože nebyl použit jinde.
- Poznámka: oficiální stránka EDPP pro historické povodně zmiňuje 209 mm srážek na toku Řasnice, zatímco místní historický zdroj SOVA výslovně popisuje povodeň v Krásném Lese na Ryb­ném potoce. Evidenční list EDPP potvrzuje samostatný profil Rybný potok v Krásném Lese. Pro tvrzení o průběhu povodně je proto jako hlavní podklad použit místní historický zdroj SOVA; rozdíl v názvu toku na obecné stránce EDPP je zaznamenán, nikoli přenesen do faktového textu.
- Hlavní zdroje: https://ghetto-theresienstadt.de/lexikon/schoenwald-sammellager ; https://www.sovaobnova.cz/index.php?id=178&type=Post ; https://archiv.usti.cz/files/fondy-pomucky/elektronicke-archivni-pomucky/cirkevni-fondy/cf_fara-petrovice.pdf ; https://pamatkovykatalog.cz/kostel-sv-mikulase-3070289

### Souhrnný read-back dávky
- 4/4 PSČ, 19/19 faktů; žádný český master kratší než 350 znaků.
- 0 faktů bez zdrojů; 0 faktových URL chybějících v root sources; 0 duplicitních root URL.
- 7/7 jazykových řad má správný počet faktů u všech čtyř PSČ; 0 rozdílů počtu mezi jazyky.
- 0 zbývajících poštovních URL ve faktových zdrojích; poštovní zdroje zůstávají na root úrovni.
- 40336/fact_005: český master a překlady cs/de/en/es/fr/it/nl načteny zpět a ověřeny po opravě.
- 40337/fact_003: chybný zdroj Povrly odstraněn z faktu i root sources; read-back potvrzen.
- Záznamy zůstávají `status=validated`, `data_version=1`. Bez publikace, zálohy, read-only locku a Neon importu.

**Aktuální postup:** E3 věcná kontrola zdrojů uzavřena pro 24/24 PSČ; závěrečný technický read-back celého bloku PASS. Zůstávají pouze výslovně evidované poznámky k samostatnému ověření vstupních bodů pošt/výdejních míst; bez publikace a zálohy.


## 56. Oprava přiřazení Lučního Chvojna a doplnění památek — 40002 a 40334 (2026-11-29)

**Stav:** doplňková kontrola obou záznamů — PASS. Záznamy zůstávají validated, data_version=1. V obou záznamech je nyní šest faktů; všechny jazykové řady mají shodné počty a nové české texty odpovídají translations.cs.

### Oprava poštovního přiřazení: Luční Chvojno patří do 40002
- Původní 40334/fact_003 popisoval kapli sv. Antonína Paduánského na návsi v Lučním Chvojně. Oficiální historie obce výslovně řadí kapli i pivovar pod samostatnou místní část Luční Chvojno; přehled PSČ pro tuto část obce uvádí PSČ **40002**, nikoli 40334. Zdroj PSČ uvádí také všechny adresy části obce pod 40002. Zdroje: https://www.obecvelkechvojno.cz/o-obci/informace-o-obci/historie/ ; https://regiony.kurzy.cz/psc/velke-chvojno/lucni-chvojno-cast/ulice/
- Chybný fakt byl odstraněn z 40334 a znovu založen v 40002 jako **fact_005**. Jeho lokalita byla nově určena na skutečné místo zaniklé kaple (historical_approximate); Ministerstvo obrany potvrzuje návrat pamětní desky na původní místo. V 40334 nebyl pro původní fact_003 žádný explorer_map_point, takže nebylo nutné měnit mapové body.
- 40002/fact_005: kaple sv. Antonína, vystavěná roku 1767 na místě kostela připomínaného roku 1384; pamětní deska padlým v první světové válce byla odhalena 10. 6. 1923, kaple zbořena 1973–1974 a deska později vrácena na původní místo. Priorita D. Zdroje: https://www.obecvelkechvojno.cz/o-obci/informace-o-obci/historie/ ; https://www.obecvelkechvojno.cz/e_download.php?file=data%2Feditor%2F326cs_1.pdf&original=Pl%C3%A1n+rozvoje+obce+2024_2030.pdf ; https://valecnehroby.mo.gov.cz/aktuality/valecne-hroby-pietni-mista-v-obci-velke-chvojno ; https://www.znicenekostely.cz/objekt/detail/14056?limit=100&offset=11&page=49
- 40002/fact_006: historický pivovar v areálu panského dvora, počátky roku 1387, provoz do roku 1924; doplněny doložené majetkové změny v letech 1860, 1871, 1874 a 1884. Poloha je navázána na statek čp. 29 v Lučním Chvojně, s přesností historical_approximate. Priorita B. Zdroje: https://www.obecvelkechvojno.cz/o-obci/informace-o-obci/historie/ ; https://www.pivovary.info/?p=110259 ; https://www.podnikatel.cz/rejstrik/adresa/velke-chvojno-29-40002-9309136/

### Nové a doplněné skutečnosti v 40334
- 40334/fact_005: doplněn **kostel Všech svatých v Arnultovicích** a oba smírčí kříže. Kostel je původně pozdně gotický, stojí na místě starší stavby zmiňované roku 1352, dochované kněžiště pochází ze 16. století a v jižní stěně je náhrobník Alžběty Kölblové z roku 1584; roku 1798 byl kostel zbarokizován. Oba smírčí kříže i areál jsou chráněnými kulturními památkami. Poloha kostela exact dle Noci kostelů. Zdroje: https://www.obecvelkechvojno.cz/o-obci/informace-o-obci/historie/ ; https://pamatkovykatalog.cz/kostel-vsech-svatych-1250475 ; https://www.nockostelu.cz/kostel/859/ ; https://www.obecvelkechvojno.cz/modules/file_storage/download.php?file=7880b2c9%7C318&inline=1 ; https://www.maslabskeskaly.cz/e_download.php?file=data%2Fmultipage%2Feditor%2Feditor-24-274-cs_21.pdf&original=aktualizovan%C3%BD+PRO+kv%C4%9Bten+2022+na+str%C3%A1nky.pdf
- 40334/fact_006: doplněna barokní socha sv. Jana Nepomuckého z roku 1748 u hranice Žďáru, restaurovaná roku 1998 akademickým sochařem Michaelem Bílkem. Poloha je výslovně approximate: souřadnice odkazují k blízké bývalé vile Sommer, nikoli k přesně zaměřenému podstavci sochy. Zdroje: https://www.obecvelkechvojno.cz/o-obci/informace-o-obci/historie/ ; https://pamatkovykatalog.cz/socha-sv-jana-nepomuckeho-12187273 ; https://www.archmap.cz/cs/objekt/50906 ; https://zanikleobce.cz/misto/19311-vila-sommer-zamecek/
- 40334/fact_007: doplněna historie Žďáru, doloženého roku 1227, vypáleného Míšňany roku 1634 a zasaženého morem roku 1599; zahrnuta i informace o rozprodeji panského dvora roku 1794. Poloha je area_representative podle definičního bodu katastrálního území, nikoli přesným bodem historického požáru. Zdroje: https://www.obecvelkechvojno.cz/o-obci/informace-o-obci/historie/ ; https://www.obecvelkechvojno.cz/e_download.php?file=data%2Feditor%2F326cs_1.pdf&original=Pl%C3%A1n+rozvoje+obce+2024_2030.pdf ; https://regiony.kurzy.cz/katastr/ku/795160/

### Read-back a souhrn
- 40002: 6/6 faktů ve všech sedmi jazycích; 0 duplicitních ID; 0 prázdných title/text v CS/DE/EN/ES/FR/IT/NL; nové české texty fact_005 a fact_006 přesně odpovídají translations.cs; priority fact_005=D a fact_006=B.
- 40334: 6/6 faktů ve všech sedmi jazycích; 0 duplicitních ID; 0 prázdných title/text v CS/DE/EN/ES/FR/IT/NL; české master texty fact_005, fact_006 a fact_007 přesně odpovídají translations.cs. Původní fact_003 již není v 40334.
- Nové faktové lokality používají povolené typy a odpovídající přesnosti: kostel exact, socha approximate, Žďár area_representative, kaple historical_approximate, pivovar historical_approximate. Žádné jiné existující souřadnice nebyly měněny.
- Celkový součet: 24 PSČ / 127 faktů. E3 zůstává uzavřena pro 21/24 PSČ; zbývá dávka **40338–40340**. Bez publikace, zálohy, read-only locku a Neon importu.


## 57. E3 — závěrečná dávka věcné kontroly zdrojů: 40338–40340

**Dávka:** 3 PSČ načtena a kontrolována společně; 16/16 faktů ověřeno. E3 tímto uzavřena pro celý rozsah 24/24 PSČ.

### 40338 — Telnice / Varvažov — PASS
- 7/7 faktů ověřeno proti obecním, městským, památkovým a regionálním zdrojům. Telnice a Varvažov: historie těžby a rod Ledebourů, porcelánka, kostel sv. Josefa, observatoř a vývoj sídel potvrzeny obecními a odbornými zdroji.
- Bitva u Varvažova 16.–17. 9. 1813 je samostatnou událostí, nikoli součástí bitvy u Chlumce/Přestanova 29.–30. 8. 1813. Oficiální zdroje Ústí a Chlumce potvrzují odlišné časové i místní vymezení.
- **Oprava fact_004:** původní text nesprávně uváděl, že pruský pomník z roku 1817 i rakouský pomník z roku 1825 připomínají tutéž bitvu u Chlumce. Text a všech šest překladů byly opraveny: pruský pomník připomíná srpnovou bitvu u Chlumce, rakouský pomník samostatné střetnutí u Varvažova 17. 9. 1813.
- Fact_007 popis bitvy u Varvažova a rakouského pomníku odpovídá oficiálnímu historickému vymezení. Zdroje: https://www.telnice.cz/obec/historie/ ; https://www.usti.cz/dejiny/obce/ul-9-1.htm ; https://www.mesto-chlumec.cz/o-chlumci/mesto-tri-bitev/

### 40339 — Chlumec / Stradov / Žandov — PASS
- 5/5 faktů ověřeno. Oficiální město Chlumec potvrzuje bitvu 18. 2. 1126 (smrt Oty II. a zajetí Lothara III.), husitskou bitvu 16. 6. 1426 na návrší Na Běhání a hlavní střetnutí 29.–30. 8. 1813.
- Jubilejní památník na Horce: NPÚ a město potvrzují rok 1913, architekta Julia Schmiedla/Schmiedela, sochaře Johanna Adolfa Mayerla a fresky Karla Krattnera. Kostel sv. Havla: městský zdroj potvrzuje stavbu 1847–1852, varhany bratří Fellerů z roku 1823 a náhrobky Kölblů z let 1606–1619.
- Zdroje: https://www.mesto-chlumec.cz/o-chlumci/mesto-tri-bitev/ ; https://www.mesto-chlumec.cz/o-chlumci/historie-a-pamatky/pamatky/ ; https://pamatkovykatalog.cz/jubilejni-pamatnik-bitvy-r-1813-12137097

### 40340 — Božtěšice / Skorotice / Strážky / Habrovice — PASS WITH NOTE
- 4/4 faktů ověřeno. Město Ústí potvrzuje, že v noci 28. 9. 1756 přespal v Božtěšicích pruský král Fridrich Veliký. Územní studie města potvrzuje ve Strážkách požár roku 1836, po němž zůstalo pět domů, kapli sv. Floriána z roku 1846 a opravu v roce 2005.
- Skorotice: prameny se rozcházejí v přesném datování dnešního kostela sv. Václava. Městský turistický přehled a databáze Cimiterium uvádějí 1748–1755; archivní inventář farnosti uvádí nový kostel v roce 1763; místní kronikářský výzkum uvádí položení základního kamene 1749 a dokončení 1754. Český master i překlady proto používají bezpečné „v polovině 18. století“, bez falešné přesnosti.
- Habrovice: odborný přehled Hrady.cz uvádí, že se ves v 16. století dostala ke Kelblům z Geisingu a Bernard Kelbl si pravděpodobně po roce 1561 nechal postavit sídlo; připouští možnost staršího původu stavby. Master i překlady byly zpřesněny tak, aby netvrdily neprokázané přesné datum stavby.
- Zdroje: https://www.usti.cz/dejiny/obce/ul-9-1.htm ; https://www.usti.cz/dejiny/obce/ul-9-11.htm ; https://archiv.usti.cz/files/fondy-pomucky/elektronicke-archivni-pomucky/cirkevni-fondy/cf_fara-skorotice.pdf ; https://www.skoroticejinak.cz/kronika-obce-skorotice/ ; https://mapy.usti.cz/uzemniplany/UP/UZEMNI_STUDIE/UstinadLabem/Strazky/US_Strazky_Z2-11_TEXT.pdf ; https://www.hrady.cz/tvrz-habrovice

### Read-back závěrečné dávky
- 3/3 PSČ, 16/16 faktů; 0 krátkých master textů; 0 faktů bez zdrojů.
- 0 chybějících faktových zdrojů v root sources; 0 duplicitních root URL; 0 duplicitních faktových URL.
- 7/7 jazykových řad má správný počet faktů; české master texty odpovídají translations.cs.
- 0 null poloh; 0 chybějících root zdrojů pro location.source; všechny použité location.type a accuracy jsou povolené podle schema.json.
- 40338/fact_004: český master a všech šest překladů opraveny a synchronizovány.
- 40340/fact_002 a fact_004: český master a všech šest překladů upraveny kvůli zdrojovým nuancím a ověřeny.
- Všechny tři záznamy zůstávají `status=validated`, `data_version=1`.

## 58. Závěrečný souhrnný read-back a technické opravy celého rozsahu

Při agregované kontrole všech 24 PSČ byla zjištěna a opravena další vrstva nesouladů, která nebyla viditelná při jednotlivých dávkách:

- 7 českých překladů mělo starší text než odpovídající master: 40001/fact_008, 40003/fact_001 a fact_005, 40004/fact_003, 40010/fact_002 a fact_003, 40302/fact_002. Všech 7 položek bylo synchronizováno přímo z master textů a cíleně ověřeno.
- Bylo odstraněno 8 duplicitních root source entries: 6 předchozích duplicit v 40002, 40302 a 40313 a 2 opakované položky v 40334, které byly po doplnění znovu sloučeny; finální počet duplicit je 0.
- Doplněna chybějící root source metadata pro faktový zdroj v 40313; u 40334 byly ověřeny a sjednoceny dvě faktové URL s existujícími root položkami.
- U čtyř lokalit byly doplněny chybějící vazby location.source do faktových i root zdrojů: 40001/fact_002 (Spolchemie), 40001/fact_005 (Městské lázně), 40002/fact_003 (Královské pole) a 40010/fact_004 (zaniklý kostel sv. Vavřince).
- 40302/fact_006 — Rytina soutěska: původní null location nahrazena obhajitelným reprezentativním bodem soutěsky 50.5988694, 14.0826508; accuracy `area_representative`, typ `natural_feature`, zdroj GPS: https://itras.cz/souteska-rytina/. Souřadnice reprezentují dlouhé údolí, nejsou vydávány za přesný bod celého přírodního útvaru.

### Finální agregovaná kontrola Supabase — PASS
Rozsah obsahuje 24/24 PSČ a 127 faktů. Následující kontroly v agregaci celého bloku vrátily nulu:

- české master texty kratší než 350 znaků;
- fakta bez vlastního zdroje;
- faktové URL chybějící v root sources;
- duplicitní root URL a duplicitní faktové URL;
- rozdíly počtu faktů mezi sedmi jazykovými řadami;
- nesynchronizované české překlady vůči master textům;
- prázdné překlady a rozdíly ID mezi jazykovými řadami;
- null locations a neúplné location objekty;
- location.source URL chybějící v root sources;
- nepovolené category, priority, location.type a location.accuracy podle schema.json.

Všech 24 záznamů zůstává `status=validated`, `data_version=1`. Sekvence a skupiny zůstávají 24/24 bez rozdílu. Nebyla provedena publikace, záloha, read-only lock ani Neon import.

**Konečný stav:** E2 překlady 24/24 PASS; E3 věcná kontrola zdrojů 24/24 PASS (u 40337 a 40340 evidovány výše popsané nuance); souhrnný technický read-back 24/24 PASS. Auditní status je **PASS WITH NOTE**. Devět záznamů ponechává `access_point=null` a `access_point_verified=false`, protože přesné vstupní dveře/výdejní místo nebyly samostatně ověřeny; podle schema.json je `access_point` volitelný a null je korektní. Faktové polohy jsou kompletní (0 null). Publikaci ani zálohu nespouštět bez výslovného pokynu.


## 59. Dodatečné zdrojové opravy po finálním auditu — 40338 (2026-11-29)

**Stav:** PASS. Po dokončení E3 24/24 byla při doplňkovém ověření nových primárních a archivních zdrojů zpřesněna tři existující fakta v 40338. Počet faktů se nemění (7); žádné nové ID ani poloha nebyly vytvořeny.

- **fact_001 — Rudný vrch a zámek Ledebour:** doplněn výnos stříbra v Liboňově roku 1692. Hrabě Jan František Kolowrat, hejtman litoměřického kraje, zde vytěžil 5 000 lotů stříbra, přibližně 80 kg. Upřesněno také, že z loveckého areálu Ledebourů zůstaly kaple a stáje, které dnes využívají lesníci. Zdroj: https://www.obec-telnice.cz/obec/historie-obce/
- **fact_005 — Liboňovská hvězdárna:** opraveny zásadní nepřesnosti podle historické kroniky hvězdárny. Text nyní rozlišuje provizorní stanici z roku 1924 u Telnice a kamenný meridiánový areál v Liboňově z roku 1929; 16cm Steinheilův refraktor byl v samostatném dřevěném domku, nikoli v meridiánové budově. Doplněni pozorovatelé Josef Mrázek a Rudolf Tschilschke, projektant František Eis a stavitel Richard Wagner. Univerzitní vědecký provoz skončil roku 1941; přístroje byly převezeny do Ondřejova na podzim 1945. Odstraněna nepodložená místní pověst o přístrojích ukrytých pod senem. Doplněna obnova areálu zahájená novými vlastníky roku 2022 a stratosférický projekt PRIM z roku 2024. Zdroje: https://usteckahvezdarna.cz/historicka-kronika ; https://usteckahvezdarna.cz/ ; https://www.obec-telnice.cz/obec/historie-obce/ ; https://zanikleobce.cz/misto/10131-libonovska-hvezdarna/
- **fact_006 — Varvažov a tramvajová trať:** konec provozu na úseku Telnice–Varvažov–Užín–Všebořice opraven na **31. 12. 1954** podle přesného přehledu městského archivu. Oficiální historie obce Telnice uvádí obecně rok 1956 a některé sekundární zdroje rok 1955; konkrétní archivní tabulka pro daný úsek a nezávislý regionální přehled shodně uvádějí 1954, proto byla zvolena tato přesnější datace. Z faktových zdrojů odstraněny dva konfliktní sekundární odkazy a přidán městský archivní přehled. Zdroje: https://www.usti.cz/dejiny/1945-95/ul-8-69.htm ; https://www.vyletnik.cz/clanek/zmizele-ustecke-tramvaje/ ; https://www.obec-telnice.cz/obec/historie-obce/ ; https://www.zanikleobce.cz/misto/1010-varvazov/

### Read-back po opravách
- 40338: 7/7 faktů v každé z jazykových řad CS/DE/EN/ES/FR/IT/NL; 0 rozdílů českého masteru vůči translations.cs; 0 prázdných titulů/textů; 0 duplicitních ID; status=validated, data_version=1.
- Finální agregovaný read-back celého rozsahu po těchto opravách: 24 řádků, 127 faktů; 0 chyb statusu/verze, 0 rozdílů počtu překladů, 0 prázdných masterů či překladů, 0 duplicitních fact ID, 0 duplicitních root URL, 0 faktových URL chybějících v root sources, 0 null faktových poloh a 0 chybějících vazeb location.source do root sources.
- E2 24/24 PASS; E3 24/24 PASS; technický read-back 24/24 PASS. Konečný stav zůstává **PASS WITH NOTE** kvůli devíti záměrně nevyplněným vstupním bodům pošt/výdejních míst. Bez publikace, zálohy, read-only locku a Neon importu.
