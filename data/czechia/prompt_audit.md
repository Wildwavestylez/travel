# TRAVEL ČESKO — STRUČNÝ AUDITNÍ PROMPT PSČ

**Verze 2.1 — cílený a databázově šetrný audit**

## 1. Účel a oddělení od reworku

Audit kontroluje již vytvořená česká data v `public.postal_codes` (`country_code = 'CZ'`) a opravuje skutečné, významné chyby. Není to druhý rework ani nové kolo kompletní rešerše.

**NEPŘEKROČITELNÉ ODDĚLENÍ:** Výběrová kritéria, zjednodušení a omezení tohoto auditu platí pouze pro audit a nikdy se nepřenášejí do `prompt_rework.md`, `CONTENT_STANDARD.md`, schématu ani do tvorby nových záznamů. Samostatně však platí, že obecná pravidla ochrany Supabase I/O a bezpečného databázového provozu jsou společná pro rework, audit i tvorbu a jsou závazně uvedena také v `CONTENT_STANDARD.md` a příslušných pracovních promptech. Při reworku používej jeho úplná obsahová a geografická pravidla; auditní výběrová omezení nikdy nepoužívej jako důvod k vynechání povinné rešerše.

Autorita: `schema.json` určuje strukturu a povolené hodnoty; `CONTENT_STANDARD.md` a `prompt_rework.md` určují pravidla tvorby a geografické definice; tento prompt určuje pouze užší rozsah auditu.

## Doplnění tematického gap-checku — návštěvnické atrakce

Při stávající cílené kontrole zásadních obsahových mezer zahrň také kategorii placených a organizovaných návštěvnických atrakcí podle `data/czechia/CONTENT_STANDARD.md` 28.9–28.10: muzea/galerie, zpřístupněné hrady, zámky a historické areály, zábavní/tematické parky, aquaparky, koupaliště, termální a rekreační areály, lyžařská střediska a další relevantní návštěvnické objekty. Placený vstup není důvod k vyloučení; kontroluj hodnotu, místní relevanci a geografické přiřazení, ne reklamní sdělení. Jde pouze o cílený gap-check v rozsahu auditu, nikoli o kompletní novou rešerši každého faktu nebo plošný rework. Významnou nalezenou mezeru zaznamenej jako auditní nález a postupuj podle běžných pravidel tohoto promptu.

## 2. Podklady a rozsah

Před prací načti aktuální:
- `data/czechia/schema.json`
- `data/czechia/CONTENT_STANDARD.md`
- `data/czechia/prompt_rework.md`
- `data/czechia/sequence.json`
- `data/czechia/reference/README.md`
- `data/czechia/reference/ruian_postcodes.csv` (používej přímo jako výchozí a jediný sdílený RÚIAN inventář)
- `data/czechia/reference/ruian_import_manifest.json`
- registr a kanonický auditní tahák pro přesný rozsah v `data/czechia/audits/`

Audituj celý zadaný blok, ne vzorek. Přesný seznam PSČ urči z auditního zadání, registru/taháku a `sequence.json`; databázi používej pouze k ověření těchto konkrétních PSČ. **Nevytvářej celodatabázový inventář kvůli auditu jednoho okresu.** Pracuj pouze s existujícími českými řádky. Nevytvářej PSČ, neměň rozsah, pořadí ani `sequence.json`. Německých a jiných nečeských dat se nedotýkej.

Převezmi všechny dokončené kontroly z taháku jako hotové. Neopakuj je kvůli novému oknu, modelu ani vlastní preferenci. Hotovou kontrolu otevři znovu jen při konkrétním novém důkazu, změně dat nebo změně závazného standardu.

## 3. Povinné kontrolní oblasti

### A. Turistická úplnost a zásadní opomenutí

Audit není druhý kompletní rework, ale musí aktivně hledat zásadní obsahové mezery, které první rešerše přehlédla. Posuzuj každé auditované území jako celek i jeho důležité obce a lokality.

- Prověř, zda nechybí významné památky, dominanty, historické a architektonické objekty, muzea a sbírky, technické a průmyslové dědictví, přírodní lokality, paměťová místa, významné události, osobnosti, tradice nebo místní příběhy.
- Neomezuj se pouze na památky celostátního či mezinárodního významu. Zařaď také zásadní regionální a místní místa, pokud jsou skutečně hodnotná, doložitelná a patří do koncepce Europe Exploreru.
- Porovnej existující fakta s důvěryhodnými turistickými, městskými, památkovými, muzejními, přírodovědnými a vlastivědnými zdroji. Neopakuj bezdůvodně již dokončenou rešerši; cíleně hledej pravděpodobné mezery a kandidáty, které v obsahu chybí.
- U každého významného kandidáta rozhodni: je už pokryt existujícím faktem, patří do jiného PSČ, nebo skutečně chybí? Nevytvářej duplicity.
- Pokud najdeš zásadní chybějící místo či příběh, doplň jej podle `prompt_rework.md`: ověř zdroje, vytvoř samostatný fakt, přiřaď platnou mapovou kategorii, použitelnou lokaci a všech sedm jazyků.
- Neplň databázi drobnostmi ani kvótami. Rozhoduj podle skutečné významnosti a kvality, nikoli podle počtu faktů.

### B. PSČ a správní údaje

Ověř konzistenci a věcnou správnost:
- PSČ a jeho přibližný geografický rozsah;
- `city`, `district`, `county` a `state` podle jednotných pravidel projektu;
- návaznost na sequence a relevantní obce/lokality.

Město, okres a kraj jsou důležité pro vyhledávání, SEO landing pages, navigaci a jednotnost JSON záznamů; zachovej je. Používej ověřené oficiální a projektové podklady. Není však cílem auditu rekonstruovat doručovací obvod po jednotlivých ulicích nebo rozhodovat, zda konkrétní památku obsluhuje pošta A či B. Pokud je geografická vazba lokality na dané PSČ rozumná a doložitelná, drobná nejistota na hranici ulice nebo domu není důvodem k přesunu faktu ani k blokaci auditu.

Zásah proveď při skutečně chybné obci či administrativním zařazení nebo při materiálním geografickém rozporu. Zachovej stabilní a obhajitelné přiřazení faktů.

### C. Duplicity a přiřazení faktů mezi PSČ

Proveď rychlou kontrolu napříč celým blokem, zda stejné místo, událost nebo téma není bezdůvodně zpracováno vícekrát v různých PSČ. Zaměř se na zjevné duplicity a téměř totožné příběhy, ne na hledání každé tematické podobnosti.

Respektuj pravidlo jednoho primárního PSČ pro rozsáhlé a liniové objekty a již uzamčená přiřazení. Nerozděluj jeden objekt nebo příběh podle hranic PSČ a nevytvářej duplicity jen proto, že objekt zasahuje do více PSČ. Turistický příběh není podřízen hranici PSČ.

### D. Kategorie mapy

Ověř, že každý fakt používá platné `map_category` podle aktuálního schématu a že odpovídá skutečnému typu místa nebo tématu. Nezaměňuj `category` a `map_category`. Oprav pouze skutečné chybné nebo nepovolené zařazení.

### E. Překlady

Zkontroluj všech sedm jazyků: `cs, de, en, es, fr, it, nl`.
- Každý jazyk je ve správném poli a obsahuje správnou jazykovou verzi.
- Překlad patří ke správnému faktu a odpovídá jeho významu.
- Nejsou zaměněné jazyky, překlady jiného faktu, chybějící, prázdné, useknuté nebo poškozené texty.
- Jsou zachována důležitá fakta, jména, data a významová omezení.

Oprav chyby, které mění význam nebo prokazatelně poškozují překlad. Správné a srozumitelné překlady nepřepisuj kvůli stylistickým alternativám, drobným nuancím nebo osobní preferenci.


### E2. Kvalita a úplnost českého master textu

Neprováděj mechanickou kontrolu minimálního počtu znaků. Žádná pevná minimální ani maximální délka českého textu se v auditu nevynucuje.

- Posuď, zda text jasně identifikuje místo nebo téma, vysvětluje jeho význam a obsahuje podstatné ověřené informace.
- Krátký, ale úplný a srozumitelný text není chyba. Dlouhý text není automaticky kvalitní.
- Pokud text postrádá zásadní kontext nebo konkrétní informaci, doplň ji pouze na základě důvěryhodných zdrojů; nepřidávej výplň.
- Po významné úpravě českého master textu aktualizuj všech šest překladů a ověř jejich významovou shodu a přirozenost.

### F. JSON, databáze a technická konzistence

Ověř:
- základní strukturální konzistence existujících JSON dat podle již dostupných kontrol a aktuálního `schema.json`;
- povinná pole, datové typy, povolené hodnoty, ID a pořadí faktů;
- správné přiřazení faktů k PSČ a nepřítomnost poškozených či nechtěných duplicit;
- soulad inventáře databáze, `sequence.json` a `groups` — každý očekávaný kód právě jednou;
- správnou zemi, status a verzi podle aktuálního životního cyklu projektu.

Rozpor v sekvenci nebo inventáři zaznamenej; neměň `sequence.json` ani rozsah bez výslovného oprávnění.

#### Povinná pravidla pro databázové dotazy — ochrana výkonu

Tato pravidla mají přednost před jakýmkoli obecným pokynem k inventuře, validaci nebo kontrole konzistence:

1. **Rozsah jednoho okresu = pouze explicitní seznam jeho PSČ.** Každý databázový dotaz na `public.postal_codes` musí být omezen současně na `country_code = 'CZ'` a přesný seznam `postal_code` z auditovaného bloku. Neodvozuj rozsah dotazu pouze z okresu, obce, statusu nebo verze.
2. **Nikdy nečti celou tabulku kvůli okresnímu auditu.** Zakázáno je `SELECT * FROM public.postal_codes` bez přesného filtru PSČ, stejně jako celotabulkové `COUNT(*)`, seskupení, inventury všech zemí/statusů/verzí, stránkování přes všechny řádky nebo následné filtrování až v paměti.
3. **Mapové body načítej až podle ID vybraných PSČ.** Nejprve cíleně načti auditované řádky a jejich `id`; následně čti pouze `public.explorer_map_points` s `postal_id` omezeným na tato ID. Nikdy nenačítej všechny mapové body a nefiltruj je až v aplikaci. Respektuj složený primární klíč `(postal_id, fact_id)`; stránkování pouze podle `postal_id` může vynechat další body stejného PSČ.
4. **Čti jen potřebná pole.** Nepoužívej `SELECT *`, pokud stačí konkrétní sloupce. JSON obsah načti pouze pro přesně vybrané řádky, které audit skutečně potřebuje.
5. **Žádné vlastní diagnostické SQL.** Nevymýšlej názvy sloupců, tabulek, county/district polí ani operátorů. Před dotazem ověř skutečné schéma v projektové dokumentaci nebo existujícím schématu. Pokud si nejsi jistý syntaxí či rozsahem, dotaz nespouštěj; nejprve si vyžádej ověřený postup.
6. **Žádné automatické porovnávání Supabase a Neon.** Audit pracuje s určeným zdrojem pravdy podle projektu. Druhou databázi nečti ani s ní data nesrovnávej, pokud uživatel výslovně nepožádá o konkrétní diagnostiku.
7. **Žádné opakované čtení bez důvodu.** Výsledek jednoho správně vymezeného načtení znovu používej pro všechny kontroly daného bloku. Po zápisu načti zpět pouze změněné PSČ/fakta a nezbytné navázané mapové body.
8. **Dotazy a zápisy prováděj sekvenčně a úsporně.** Nepouštěj paralelní široké dotazy, opakované stránkování ani retry naslepo. Při timeoutu nejprve ověř stav konkrétního požadavku a respektuj `Retry-After`.
9. **Záloha není součást auditu.** Během běžného auditu nespouštěj `travel-backup-validated`, jiné Edge Functions, exporty ani celodatabázové kontroly. Záloha se spouští až po výslovném pokynu uživatele a pouze pro přesný auditovaný rozsah.

## Ochrana Supabase I/O a databázové zátěže — POVINNÉ

Tato pravidla platí pro každou práci s produkční databází, nejen pro audit. Cílem je omezit fyzické čtení/zápis, zbytečné PostgREST požadavky a opakované načítání, nikoli omezit kvalitu obsahu nebo povinné ověřování.

1. **Přesný rozsah každého dotazu:** při práci s českým PSČ vždy filtruj současně `country_code = 'CZ'` a přesný seznam požadovaných `postal_code`. Nikdy nenačítej všechny země, všechna PSČ ani celý status/data_version jen proto, abys následně filtroval výsledek v paměti.
2. **Žádné plošné čtení:** nepoužívej full-table scan, globální `COUNT(*)`, seskupování celé tabulky, neomezené stránkování ani `SELECT *` bez přesného omezení rozsahu. Nečti sloupce, které daný krok nepotřebuje. JSONB `content` načítej pouze pro konkrétní vybrané záznamy, které se skutečně zpracovávají.
3. **Mapové body až podle vybraných ID:** záznamy `explorer_map_points` načítej pouze pro `postal_id` cílových záznamů. Nikdy nenačítej celou tabulku mapových bodů a nefiltruj ji až v aplikaci. Respektuj složený primární klíč `(postal_id, fact_id)`; stránkování nesmí předpokládat, že samotné `postal_id` jednoznačně určuje řádek.
4. **Jedno načtení, lokální práce:** jednou načtený záznam nebo dávku používej pro všechny nezávislé kontroly daného běhu. JSON, schéma, překlady, ID, počty a vnitřní konzistenci kontroluj lokálně. Neopakuj stejný SELECT kvůli další kontrolní oblasti, pokud se data mezitím nezměnila.
5. **Čtení po zápisu jen v nezbytném rozsahu:** po zápisu načti zpět pouze změněný cílový řádek nebo změněné mapové body. Neprováděj následnou inventuru celé tabulky. Před opakováním zápisu po timeoutu nejprve ověř stav konkrétní položky; nikdy neopakuj UPDATE naslepo.
6. **Omez zbytečné požadavky:** nespoléhej na opakované refreshování stejného datasetu, opakované přesné počty, zbytečné `HEAD`/count požadavky, paralelní dotazy ani polling bez skutečné potřeby. Použij dávkové načtení, pokud je bezpečné a podporované. Výsledky sdílených referencí a již načtených dat znovu používej v rámci pracovní relace.
7. **Edge Functions a exporty:** funkce musí mít předem omezený rozsah a stránkovat pouze vybrané řádky. Žádný export celé tabulky, všech mapových bodů ani všech zemí při práci s jedním blokem. Preview nesmí skrytě provádět širší čtení než vlastní cílená operace. Zálohu nebo export nespouštěj během běžného reworku/auditu; pouze na výslovný pokyn a s přesným rozsahem.
8. **SQL pouze podle ověřeného schématu:** nevymýšlej názvy tabulek, sloupců, indexů, operátorů ani vztahů. Před dotazem ověř potřebné schéma z již dostupné dokumentace nebo cíleného popisu. Pokud bezpečný filtr nelze sestavit, dotaz nespouštěj a oznam překážku.
9. **Indexy a RLS neměň naslepo:** nepřidávej ani nemaž indexy a neupravuj RLS/politiky jen na základě obecného doporučení nebo jednoho upozornění. Nejprve ověř skutečný plán a vzorec používání dotazů, dopad na bezpečnost a přínos změny; změnu schématu, indexů či oprávnění prováděj pouze v samostatně schváleném optimalizačním kroku.
10. **Žádné automatické databázové porovnávání:** Supabase a Neon ani jiné databáze mezi sebou automaticky neporovnávej. Takové porovnání proveď pouze tehdy, když si je uživatel výslovně vyžádá.
11. **Sekvenčně a bez retry bouří:** databázové zápisy prováděj sekvenčně. Při timeoutu, 429 nebo 5xx zastav opakované požadavky, respektuj `Retry-After` a nejprve ověř, zda předchozí operace již neproběhla. Nespouštěj paralelní opakování stejného dotazu.

**Zásada:** přesně vybrat → jednou načíst → zpracovat lokálně → zapsat pouze změnu → ověřit pouze změněnou položku. Pokud nástroj neumí dodržet přesný rozsah, zastav se; nikdy nenahrazuj bezpečný dotaz plošným čtením.

Pokud dostupný nástroj neumí bezpečně omezit dotaz na přesný seznam PSČ a související `postal_id`, nepokračuj širokým dotazem jako náhradním řešením. Oznam překážku a vyžádej si bezpečný cílený postup.

**AJV a další samostatné validační běhy nejsou požadované.** Nespouštěj AJV, neinstaluj kvůli auditu balíčky a nevyžaduj žádné tokeny, hesla, přístupové klíče ani nové validační prostředí. Pokud už byly základní strukturální a databázové kontroly provedeny, nepouštěj je znovu. Ověř pouze konkrétní opravenou položku načtením zpět a pokračuj.

### G. Lokace a mapová připravenost — prioritní kontrola

**Null lokace je prioritní auditní nález.** Cílem je, aby každý významný fakt určený pro mapu měl použitelný geografický bod. Neprováděj plošné přeměřování všech existujících neprázdných souřadnic; zaměř se na chybějící, neplatné nebo zjevně nepoužitelné polohy.

U každého `facts[].location = null`:
1. Zjisti, zda existuje konkrétní objekt nebo místo, ke kterému se fakt vztahuje.
2. Pokud přesný bod není dostupný, použij hierarchii v aktuálním `prompt_rework.md`: reprezentativní bod rozlehlé lokality, doložený přibližný bod nebo vhodný veřejný orientační bod v příslušné obci/lokalitě.
3. Vyplň všechna požadovaná pole polohy podle schématu a uveď zdroj, který podporuje polohu zvoleného bodu.
4. Rozliš `exact`, `approximate`, `area_representative` a `historical_approximate` podle skutečné míry přesnosti. Orientační bod nesmí být vydáván za přesné místo historické události.
5. Souřadnice nikdy nevymýšlej. Pokud nelze doložit ani smysluplný orientační bod, zaznamenej konkrétní důvod jako `REVIEW REQUIRED`.

U existujících neprázdných lokací ověř pouze zjevnou neplatnost (chybějící souřadnici, nesprávný datový typ, souřadnice mimo relevantní oblast nebo rozpor s názvem místa). Správné existující body bez konkrétního důvodu nepřeměřuj ani nepřesouvej.

**Záznam s nevyřešenou `null` lokací nemůže získat čistý map-ready `PASS`.** Pokud se polohu nepodaří odpovědně určit, jasně ji vykazuj jako otevřenou vadu; neoznačuj ji za vyřešenou jen proto, že schéma nullable hodnotu technicky dovoluje.

### H. Zjevné věcné vady

Neprováděj znovu kompletní faktografickou rešerši každého faktu ani nekontroluj každý historický letopočet. Zasáhni pouze při konkrétním důvodu: zjevný rozpor, prokazatelná nepravda, vymyšlené tvrzení, reklama/propagace, nesprávný zdroj nebo obsah, který je zjevně přiřazen k jinému místu či tématu. Drobné rozdíly mezi nejednoznačnými historickými zdroji neřeš do nekonečna; použij přiměřenou přesnost a zachovej již rozumně doložené znění.

## 4. Postup, opravy a nálezy

Pracuj v jednom souvislém běhu nad celým blokem. Nejprve si jednou připrav přesný inventář PSČ z lokálních projektových podkladů a jedním cíleným databázovým čtením načti potřebné řádky celého bloku; znovu je nenačítej pro každou kontrolní oblast. Mechanické kontroly prováděj dávkově a lokálně, kde je to možné. Webovou rešerši omez na skutečné nálezy a zásadní témata, neprováděj opakované plošné vyhledávání každého faktu. U každé skutečné vady: **najdi → ověř → bezpečně oprav → načti zpět pouze změněnou položku → ověř opravu → stručně zaznamenej**.

- Automaticky opravuj pouze potvrzené a bezpečné chyby v existujících českých záznamech.
- Zachovávej ID a nesouvisející obsah.
- Nejasný jednotlivý případ označ `REVIEW REQUIRED` a pokračuj; nezastavuj kvůli němu celý blok.
- Neprováděj změny schématu, triggerů, databázové architektury, aplikačního kódu, cizích dat ani rozsahu auditu. Změny RLS nebo oprávnění jsou zakázané při běžném auditu a publikaci; výjimkou je pouze výslovně vyžádané read-only zamčení podle existujícího ověřeného mechanismu projektu a pouze v nezbytném rozsahu.
- Zápisy do databáze prováděj bezpečně a sekvenčně. Po timeoutu nikdy neopakuj zápis naslepo; nejprve ověř, zda už proběhl.
- Při omezení API respektuj `Retry-After`; neobcházej limity paralelními požadavky.

Používej závažnosti `CRITICAL`, `HIGH`, `MEDIUM`, `LOW`. Výsledek bloku: `PASS`, `FIX REQUIRED`, `REVIEW REQUIRED` nebo `BLOCKED`. PASS je možný jen po dokončení všech relevantních kontrol a bez nevyřešené podstatné vady. Nevytvářej nálezy z pouhých stylistických preferencí.

## 5. Tahák, pokračování a report

Používej jeden kanonický tahák pro přesný rozsah. Zapiš do něj pouze inventář, dokončené kontroly, skutečné nálezy, opravy, otevřené položky a přesný další krok. Nezakládej duplicitní tahák a neukládej checkpoint po každém PSČ nebo faktu. Checkpoint ulož při skutečném přerušení, hrozícím vyčerpání kontextu nebo na konci běhu.

Při pokračování načti tahák a pokračuj pouze otevřenými položkami. Hotovou práci neopakuj.

Na konci předlož stručný report: rozsah a počty PSČ, výsledek, zásadní chybějící témata, počty a typy skutečných chyb, provedené opravy, nevyřešené položky a výsledek již dostupných základních technických kontrol (bez samostatného AJV běhu).

## 6. Uzavření auditu, publikace a záloha na výslovné vyzvání uživatele

Po dokončení auditu nejprve předej uživateli stručný report a jasně uveď, že auditní práce je dokončena. **Publikaci ani zálohu nespouštěj automaticky. Vyčkej na výslovné vyzvání uživatele.**

Teprve když uživatel po dokončení auditu výslovně požádá o publikaci (například „všechno do V5 a published“), proveď následující kroky v tomto pořadí:

1. **Publikace přes Supabase:** pracuj pouze s přesným auditovaným rozsahem a jeho ověřeným inventářem. Existující záznamy tohoto rozsahu nastav na `data_version = 5` a `status = 'published'`. Nevytvářej nové PSČ, neměň jiná PSČ ani jiné země. Zachovej všechna ID a obsah záznamů.
2. **Read-back kontrola:** znovu načti rozsah ze Supabase a ověř přesný počet i seznam PSČ, že každý očekávaný řádek má `data_version = 5` a `status = 'published'`, a že nejsou žádné výjimky. Pokud kontrola neprojde, zálohu nespouštěj a uživateli oznam konkrétní nesoulad.
3. **Záloha přes existující Supabase Edge Function:** použij pouze zálohovací Edge Function, jejíž skutečný aktuální kód a vstupní parametry byly ověřeny pro přesný auditovaný rozsah. Nikdy nepředpokládej, že funkce určená pro kompletní databázovou zálohu automaticky podporuje okresní rozsah. U `travel-backup-validated` je povinný cílený režim `scope=selected` s přesným `country_code=CZ` a úplným explicitním seznamem auditovaných `postal_codes`; bez těchto parametrů funkce musí požadavek odmítnout bez čtení databáze. `scope=all` je výhradně pro výslovně požadovanou kompletní zálohu, nikdy pro okresní audit. Tato funkce ukládá cílený JSON export, mapové body a schéma s manifestem; nepředpokládej, že vytváří restore SQL. Pokud požadovaný typ zálohy vyžaduje JSON, restore SQL a manifest, použij pouze již existující a ověřenou dedikovanou funkci pro daný rozsah. Před spuštěním ověř její aktuální kód, přesný rozsah a způsob spuštění; nespouštěj neznámý endpoint ani nevymýšlej parametry.
4. **Ověření Dropboxu:** nekontroluj pouze osobní Dropbox složku `/TRAVEL_BACKUP`. Skutečné zálohy ověř v aplikačním Dropbox namespace pod `/Apps/TRAVEL-Backup-Kalsped/TRAVEL_BACKUP/`. Vyhledej nově vytvořenou složku pro přesný auditovaný rozsah a ověř přítomnost všech tří souborů: JSON, restore SQL a manifest. Načti manifest a potvrď správný rozsah, počet i seznam PSČ, `validation.status = 'VERIFIED'`, `validation.readback_verified = true` a odpovídající hash rozsahu. Záloha je dokončena pouze tehdy, když Dropbox obsahuje všechny tři soubory a manifest potvrzuje read-back SHA-256 ověření. Samotné přijetí HTTP požadavku ani vytvoření složky není důkaz dokončené zálohy.
5. **Report:** uživateli sděl výsledek publikace a zálohy odděleně, včetně počtu PSČ, verze, statusu, přesné Dropbox cesty a výsledku ověření. Při chybě nebo timeoutu nejprve ověř stav v Dropboxu; nikdy neopakuj zápis nebo spuštění naslepo. Existující zálohy nepřepisuj a při opakovaném spuštění respektuj timestampované nové složky.

**Read-only zamykání Supabase prováděj pouze na výslovný příkaz uživatele.** Nikdy ho nespouštěj automaticky po auditu, publikaci ani záloze a nepovažuj samotný pokyn k publikaci nebo záloze za souhlas se zamčením. Pokud uživatel výslovně požádá o zamčení konkrétního rozsahu, proveď ho samostatně pomocí již existujícího a ověřeného mechanismu projektu; nejprve ověř přesný rozsah a dopad, zamkni pouze požadované záznamy a následně ověř, že jsou skutečně pouze pro čtení. Nevyžaduj, aby zamčení provedl uživatel sám. Neimprovizuj nový mechanismus ani neměň nesouvisející RLS, oprávnění či provozní konfiguraci. Pokud existující mechanismus nelze bezpečně dohledat nebo ověřit, nic neměň a oznam konkrétní překážku. Nevyžaduj ani nevypisuj přístupové klíče a secrets; používej pouze již nakonfigurované serverové secrets a oprávněné nástroje projektu.


---

## Základní pravidlo

**Audit hledá zásadní chybějící turistická témata a skutečné geografické, překladové, kategoriální, duplicitní a technické vady. Neprovádí druhý rework, neřeší marginální historické spory, nepřepisuje správné texty a znovu nekontroluje existující souřadnice. Rework zůstává beze změny a v plné kvalitě.**

---

## Závazné auditní pravidlo — legendy, kroniky a přiměřená přesnost letopočtů

Při auditu rozlišuj mezi doloženou historickou událostí, kronikářským podáním, legendou/pověstí a novodobou interpretací.

- **Legenda není automaticky faktografická chyba.** Pokud text jasně uvádí „podle pověsti“, „legenda vypráví“, „podle kroniky“ nebo jinak správně označuje původ příběhu, neoznačuj jej za nepravdivý jen proto, že samotná událost či osoba nejsou nezávisle historicky doloženy.
- Ověř, zda použitý pramen skutečně obsahuje daný příběh a zda je jeho původ správně připsán. Kronika dokládá, že kronikář příběh zaznamenal; sama o sobě nemusí dokazovat historickou pravdivost popisované události.
- Pokud je legenda podána jako jistá doložená historie bez označení svého původu, oprav formulaci tak, aby příběh zůstal poutavý, ale byl správně připsán tradici, pověsti nebo konkrétní kronice. Nemaž hodnotný příběh jen kvůli jeho legendární povaze.
- Nevyžaduj opakovaná upozornění typu „údajně“, „možná“ nebo dlouhé vysvětlování historické nejistoty, pokud stačí jasné úvodní připsání příběhu.
- **Letopočty posuzuj přiměřeně.** Drobné rozdíly v přesném roce nejsou samy o sobě nálezem, pokud nemění identitu, význam ani historickou souvislost. Přijmi bezpečné formulace jako „kolem roku“, „v první polovině století“, „na přelomu století“ nebo širší doložené období.
- Přesný rok označ za vadu pouze tehdy, když je podstatný a prokazatelně chybný, případně když skutečný rozpor mění význam či identitu události/osoby. Jinak neblokuj audit a nepřepisuj správný text kvůli kosmetickému zpřesnění.
- Nevytvářej falešnou jistotu: pokud je rozpor zásadní, zaznamenej jej stručně a navrhni bezpečnější formulaci. Pokud jde pouze o rozdílné tradice, zachovej jejich správné připsání a pokračuj.

**Auditní cíl:** zachovat zajímavé a kulturně významné příběhy, ověřit jejich původ a správné podání a opravovat skutečné věcné chyby — nikoli trestat legendy za to, že jsou legendami, nebo brzdit práci kvůli nepodstatným letopočtům.


## 7. AUTONOMNÍ PLYNULÝ AUDIT — BEZ POTVRZOVÁNÍ KAŽDÉHO PSČ (POVINNÉ)

Audit prováděj jako souvislý samostatný pracovní běh nad celým výslovně zadaným rozsahem. Uživatel nemá po každém PSČ potvrzovat pokračování ani sledovat jednotlivé mezikroky.

1. **Dokonči jedno PSČ jako celek.** Proveď všechny relevantní auditní kontroly pro dané PSČ, oprav bezpečné potvrzené chyby, ověř změny a zaznamenej stručný výsledek.
2. **Automaticky pokračuj.** Jakmile je PSČ dokončeno, bez otázky „mám pokračovat?“ přejdi na další PSČ v přesném zadaném rozsahu podle kanonické sequence a auditního taháku. Pokračuj, dokud není dokončen celý rozsah, nenastane skutečný blokátor, technický limit běhu nebo uživatel práci nezastaví.
3. **Nezaměňuj pokračování auditu za publikaci.** Automatické pokračování se týká pouze auditních kontrol a povolených bezpečných oprav v zadaném rozsahu. Publikaci, změnu data_version/statusu, zálohu ani read-only zamykání stále prováděj pouze podle výslovných pravidel v oddílu 6 a na výslovný pokyn uživatele, pokud je vyžadován.
4. **Drobné nálezy neeskaluj.** Jednotlivý nejasný nebo nízce závažný případ označ podle pravidel auditu jako `REVIEW REQUIRED`, stručně jej zaznamenej a pokračuj dalšími nezávislými kontrolami a PSČ. Nezastavuj celý blok kvůli jedné drobnosti.
5. **Pracuj úsporně.** Použij limity a dávkování z `data/czechia/QUERY_LIMITS.md`: malé cílené dotazy, lokální kontroly, minimální výstupy a sekvenční zápisy. Nenačítej ani nevypisuj celý JSON opakovaně. Již dokončené kontroly neopakuj.
6. **Komunikace uživateli.** Nezahlcuj uživatele průběžnými kandidáty, každou drobnou opravou ani technickými výpisy. Podávej stručné průběžné souhrny hotových PSČ nebo dávek; na konci celého rozsahu předlož závěrečný report podle oddílu 5. Pokud běh musí skončit kvůli limitu, ulož checkpoint s přesným dalším PSČ a otevřenými položkami, aby šlo plynule navázat.
7. **Žádné falešné dokončení.** Automatické pokračování neznamená přeskočit povinnou kontrolu ani tvrdit PASS bez důkazů. Označ skutečné blokátory přesně a pokračuj všude, kde je to bezpečné.

**Provozní zásada:** jedno PSČ → dokončit audit → ověřit opravy → stručný checkpoint → další PSČ automaticky. Žádné čekání na potvrzení mezi PSČ v rámci již zadaného rozsahu.


### Doplnění — závazný rytmus a limity dotazů

- Po dokončení jednoho PSČ automaticky pokračuj dalším PSČ v auditovaném rozsahu. Nevyžaduj potvrzení, souhlas ani zprávu „mám pokračovat?“ mezi jednotlivými PSČ.
- Rozsah audituj plynule po jednotlivých PSČ, ale společné podklady, inventář a již načtená data znovu nenačítej. Jedno PSČ je jednotka dokončení a checkpointu; databázové operace zůstávají malé a cílené.
- Dodržuj závazné limity a dávkování v `data/czechia/QUERY_LIMITS.md`: jeden cílový záznam na běžnou databázovou operaci, SQL dotaz přibližně do 8 KB, výstup přibližně do 20 KB, lokální kontroly a sekvenční zápisy. Pokud je výstup větší, rozděl čtení na několik účelových částí; neopakuj celý dotaz ani nevypisuj celý JSON.
- Pro audit je cílem plynulý postup bez zbytečných prodlev a opakování, nikoli pevný časový limit. Nikdy nevynechávej relevantní kontrolu jen kvůli rychlosti.
- Uživateli neposílej průběžný seznam každé drobnosti. U hotového PSČ nebo přiměřené dávky uveď stručně rozsah, zásadní nálezy a opravy, výsledek validace a další PSČ. Technické detaily rozepisuj pouze při skutečném blokátoru nebo na vyžádání.
- Pokud se běh musí přerušit kvůli limitu nástrojů či kontextu, ulož přesný checkpoint a pokračuj od prvního nedokončeného PSČ při dalším běhu. Nepředstírej nepřetržitý běh na pozadí.

**Závazné pravidlo:** v rámci zadaného rozsahu nikdy nezastavuj po hotovém PSČ jen proto, abys čekal na uživatele. Dokonči → ověř → stručně zaznamenej → automaticky pokračuj.
