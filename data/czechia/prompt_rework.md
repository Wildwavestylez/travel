# TRAVEL — REWORK PROMPT FOR EXISTING CZECH POSTCODE RECORDS

## Purpose
Rework existing Czech postcode records into the current Czechia production standard. This is a full research and editorial rework, not a mechanical conversion.

The two controlling Czechia-specific documents are:
1. `data/czechia/schema.json`
2. `data/czechia/CONTENT_STANDARD.md`

Also apply the shared editorial requirements in `data/REWORK_QUALITY_STANDARD.md`. The shared document supplements the Czechia-specific rules; it does not replace them or override Czech postal geography, location requirements, schema, storage, lifecycle or batch boundaries. If instructions conflict, the Czechia-specific schema and Content Standard govern their respective subject areas, except for the explicit stricter `facts[].location` completion rule stated later in this prompt.

**Czechia is isolated from Germany. Never use German records as content sources or merge their data into Czech records.**

## Mandatory postcode and administrative geography

For every record, preserve a consistent and defensible geographic structure: `postcode`, `city`, `district`, `county`, `state` and the representative/access points required by the schema.

- Use the official project sources and existing verified administrative data to establish the postcode's broad geographic scope and its municipality/district/county/region context.
- `city`, district, county and state remain important for search, SEO landing pages, navigation and consistent JSON records. Do not remove, rename or casually reinterpret these fields.
- The postcode is an organizational and geographic reference for associating relevant places and stories. It is not a demand to reconstruct the delivery boundary house by house.
- Use the RÚIAN inventory and authoritative sources to understand the approximate area, municipalities and localities associated with the postcode. Resolve meaningful conflicts or uncertain administrative assignments, but do not investigate whether an individual street segment, building or attraction is served by post office A rather than post office B.
- A landmark or story may be assigned to the most plausible relevant postcode using its actual locality, representative position, main entrance, known address or strongest local association. A one-building difference in postal service is not a reason to delay, split or move an otherwise sensible assignment.
- Keep one primary postcode per fact and avoid unjustified duplication across records. If a feature spans several postcode areas, choose one defensible primary association and keep it stable.
- Do not invent administrative values or expand the project sequence. If a material geographic conflict cannot be resolved, record the specific blocker; do not turn minor postal-boundary uncertainty into a full stop.

### Exact meaning of Czech administrative fields — preserve the national standard

For every postcode, the administrative fields describe the municipality in which the physical post office serving that postcode is located. They do **not** list all municipalities in the delivery area:

- `city` = the official name of the single municipality where the relevant post office is physically located. Do not substitute the postcode name, the largest municipality in its delivery area or a list of served settlements.
- `district` = the relevant part of that same municipality (municipal part, municipal district, quarter or locality), only when supported and useful; otherwise use `null`. Never put another municipality or settlement from the delivery area here.
- `county` = the district (okres) of the municipality where the post office is located.
- `state` = the region (kraj) of the municipality where the post office is located.
- `district_type` may be used only with one of the values allowed by `schema.json`; it must describe the value in `district`.

Verify the serving post office and its physical location with an appropriate official postal source; verify its address and administrative affiliation with RÚIAN/ČÚZK and the relevant ČSÚ administrative data. The research scope for facts remains the full relevant postcode area, including all served municipalities and settlements. Keep this distinction clear: administrative fields identify the post-office municipality, while facts and their own locations may concern any relevant place in the postcode's geographic scope. The representative place and representative point are separate fields and must identify the same single, verified place.

## Shared RÚIAN reference inventory (mandatory)

Before reworking a postcode, read `data/czechia/reference/README.md` and load `data/czechia/reference/ruian_postcodes.csv` from the repository's current `main` branch. Use this CSV as the default and direct nationwide RÚIAN geographic reference. Find the exact five-digit postcode and use only the fields actually present in the CSV: `address_points`, `municipalities`, `municipality_parts`, `city_districts` and `prague_districts` (along with the postcode key). Use `ruian_import_manifest.json` to identify the source feed and data refresh timestamp. The CSV does not provide `validity_dates`; never infer or fabricate them. For any field not present in the CSV, follow the official-source fallback process below.

Do not redownload or reprocess the nationwide RÚIAN archive when the committed reference files are available. Reuse the shared inventory across all records and work windows. It does not establish official ČSÚ registration, PO-box-only status, or the location of an individual attraction. Check ČSÚ code list 0028 for official registration and verify each fact's own location independently. Do not routinely search code list 0029; consult an official type/classification source only when a concrete unresolved case requires it.

If the files are unavailable, unreadable or stale, state that explicitly and follow the official fallback process in the Content Standard. Absence from the inventory is a discrepancy to investigate, not automatic proof that a postcode is invalid. Never modify the shared inventory during ordinary rework.

## Pracovní úložiště reworku — Supabase (POVINNÉ)

Supabase zůstává pracovním úložištěm pro rozpracovaný a dokončený český rework. Neon je samostatné cílové produkční úložiště a jeho publikaci řeší výhradně oddělený publikační prompt. Tento rework prompt nikdy neprovádí zápis do Neonu.

- Pracovní tabulka: `public.postal_codes`.
- Český identifikátor země: `country_code = 'CZ'`.
- JSON záznam: existující JSONB sloupec `content`.
- Vyhledej připravený řádek podle přesného pětimístného PSČ a před zápisem potvrď `country_code = 'CZ'`.
- Aktualizuj pouze tento existující řádek; zachovej jeho identitu a nesouvisející metadata.
- Nevytvářej duplicitní řádky, nové tabulky ani nové databázové struktury.
- Pokud řádek chybí, je nejednoznačný nebo nemá `country_code = 'CZ'`, zastav zápis a oznam konkrétní problém.
- Nikdy neupravuj ani nepřepisuj německé řádky `country_code = 'DE'`.
- Před uložením validuj celý JSON podle `data/czechia/schema.json` a závazných obsahových pravidel.
- Po uložení načti zpět pouze tentýž cílový řádek a ověř PSČ, `country_code` a celý uložený obsah.
- Po úspěšném reworku nastav/zachovej pracovní stav `status = 'validated'`. Tento stav znamená, že asistent dokončil vlastní obsahovou, geografickou, jazykovou a schématickou kontrolu a následný read-back v Supabase potvrdil uložený obsah; **neznamená publikaci v Neonu**.

**Rozdělení odpovědnosti:** za rešerši, tvorbu JSONu, vlastní obsahovou a geografickou kontrolu, zápis do Supabase a read-back odpovídá hlavní asistent. Muse nedostává JSON ani obsah `facts[]` a neprovádí kontrolu jednotlivých faktů. Dostává pouze stručný strukturovaný report o výsledku vlastní kontroly asistenta. Report musí pravdivě uvést, zda byla `location: null`, chybějící nebo neúplná lokace nalezena a opravena, zda zůstal blokátor, zda prošlo schéma a všech sedm jazyků a zda Supabase read-back potvrdil uložený obsah. Muse podle reportu pouze koordinuje další krok; nemůže nezávisle ověřit data ani databázi. Pokud report obsahuje nevyřešený problém nebo chybí povinný údaj, Muse nesmí vydat pokyn k publikaci. Pokud je vše bez blokátoru a Supabase read-back je PASS, Muse vydá pokyn k samostatné publikaci podle `data/czechia/Prompt_neon.md`. Publikaci V5 / `published` do Neon Production provádí hlavní asistent podle tohoto odděleného promptu.

---

## Provozní efektivita, limity API a bezpečné pokračování (POVINNÉ)

Tato pravidla platí pro celý rework a mají přednost před opakováním již provedených kroků. Jejich cílem je snížit počet externích požadavků a zabránit chybám typu `429 Too Many Requests`, aniž by se snižovala požadovaná kvalita.

1. **Jednorázové načtení společných podkladů:** Na začátku pracovní relace načti aktuální schema, Content Standard, relevantní promptové dodatky, sequence a společné RÚIAN reference. Zaznamenej jejich verzi/commit nebo kontrolní identifikátor. Pro další PSČ ve stejné relaci je znovu nenačítej, pokud se jejich verze nezměnila, soubor nebyl neúplný nebo se neobjevil konkrétní rozpor. RÚIAN CSV inventář načti jednou a opakovaně v něm vyhledávej lokálně; nestahuj ani neparsuj celý CSV soubor pro každé PSČ.
2. **Cílená rešerše místo opakovaných širokých dotazů:** Nejprve sestav stručný seznam kandidátů a otevřených otázek. Podobné dotazy sluč do jednoho dávkového vyhledávání, pokud to nástroj podporuje. Stejný dotaz ani stejnou URL znovu nevolej, pokud už výsledek máme a neexistuje důvodné podezření na změnu nebo neúplnost. U každého kandidáta dohledávej pouze chybějící důkaz; nezačínej znovu celou rešerši.
3. **Důkazy a tematické pokrytí:** Počet požadavků není cílem. Nevynechávej povinný důkaz jen kvůli úspoře volání. Jakmile je kandidát spolehlivě ověřen kompetentním zdrojem a jeho poloha/PSČ je doloženo příslušným autoritativním zdrojem, další redundantní hledání ukonči. Nevyřešenou otázku označ přesně a pokračuj bezpečnou částí práce.
4. **Omez souběh:** Nespouštěj velké množství požadavků paralelně. Standardně prováděj nejvýše 2 externí požadavky současně; databázové zápisy prováděj sekvenčně. Pokud nástroj nabízí dávkové čtení více položek, použij je místo mnoha jednotlivých čtení.
5. **Povinné zpracování 429 / Too Many Requests:** Při HTTP 429 nebo ekvivalentní chybě okamžitě zastav další požadavky vůči dané službě. Pokud odpověď obsahuje `Retry-After`, dodrž jej. Jinak použij exponenciální prodlevu přibližně 2, 4, 8, 16 a 32 sekund; mezi pokusy nepokračuj v paralelním volání stejné služby. Po nejvýše 5 neúspěšných pokusech daný zdroj dočasně označ jako `RATE LIMITED`, ulož poslední stav a pokračuj pouze kroky, které na něm nezávisí. Neopakuj bezprostředně totožný požadavek.
6. **Bezpečný checkpoint:** Před čekáním, přerušením nebo předáním ulož PSČ, dokončené kroky, použité zdroje, již získané důkazy, otevřené otázky, poslední chybu/čas a přesný další krok. Po obnovení pokračuj od prvního nedokončeného kroku; neopakuj hotové rešerše ani validace.
7. **Lokální validace:** JSON, schéma, ID, strukturu, překlady a konzistenci kontroluj lokálně nad již načtenými daty, kdykoli to nástroje umožňují. Nevolej externí službu pro kontrolu, kterou lze spolehlivě provést lokálně. Po změně textu kontroluj dotčený fakt a jeho jazykové verze; úplnou validaci záznamu proveď před uložením, ne po každé dílčí editaci.
8. **Databáze:** Načti pouze cílový český řádek. Před zápisem ověř jeho identitu a ochranná pravidla. Proveď jeden cílený zápis a jedno následné načtení pro ověření; neopakuj čtení celé tabulky. Při chybě zápisu nejprve ověř, zda se změna přesto neuložila, a teprve potom rozhodni o opakování. Nikdy neposílej opakovaný UPDATE naslepo.
9. **Žádné falešné dokončení:** Rate limit, nedostupný zdroj ani timeout neznamená úspěšné ověření. Označ pouze dotčený bod jako čekající/nedoložený; ostatní nezávislé části dokonči.

**Provozní pravidlo:** načti jednou → hledej cíleně → ukládej důkazy → validuj lokálně → zapisuj jednou → ověř jedním read-backem → pokračuj.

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

## Workflow — jeden kompletní rework v jednom průchodu

**READ → RESEARCH → DISCOVERY → SELECT/VERIFY FACTS → WRITE → GEOGRAPHICALLY PLACE → TRANSLATE (7 LANGUAGES) → SELF-CHECK → SCHEMA VALIDATION → SAVE TO SUPABASE AS VALIDATED → READ-BACK → REPORT & CHECKPOINT → NEXT**

Treat the existing record as working material, not as truth. Rework includes its own final self-check. The assistant is responsible for the full rework, self-check and targeted Supabase read-back. **Never send Muse the full JSON, any JSON fragment, or the `facts[]` array.** This would duplicate large payloads and is not part of the workflow. Instead, send Muse only the concise status report defined in the autonomous production rhythm below. Muse is a workflow coordinator, not a data auditor: it cannot independently verify facts, locations, schema or database contents. If the report declares any unresolved issue, Muse must hold publication and instruct the assistant to fix the specific issue. If every required check is PASS and the Supabase read-back is PASS, Muse may issue the instruction to execute the separate Neon publication prompt.

## Rozšířená návštěvnická rešerše podle CONTENT_STANDARD 28.9–28.10

Vedle kulturních, historických a přírodních témat výslovně prověř také placené a organizované návštěvnické atrakce: muzea, galerie, zpřístupněné hrady/zámky a historické areály, zábavní a tematické parky, aquaparky, koupaliště, termální a rekreační areály, sjezdovky a lyžařská střediska i další místně relevantní placené aktivity. Placený vstup nebo komerční provoz není důvod k vyřazení. Rozhoduje doložená hodnota a geografická příslušnost; běžné objekty mohou dostat stručný POI, menší zajímavé atrakce krátký fakt a významné destinace plnohodnotný obsah. Neprodukuj reklamní katalog ani výplň.

U relevantních atrakcí hledej fotografie, primárně na Wikimedia Commons, ale použij je pouze při ověřené licenci, autorovi/původu a atribuci. Zjisti otevírací dobu a sezónnost, pokud jsou dostupné z důvěryhodného zdroje; nikdy je neodhaduj a eviduj zdroj/datum podle možností existující struktury. Pro vhodná místa prověř kontextové affiliate nabídky přes existující Travelpayouts integraci; nevytvářej druhou integraci, nevymýšlej nabídky ani ID a nenech affiliate ovlivnit výběr či redakční popis. Podrobné zásady a schema omezení jsou v českém CONTENT_STANDARD 28.9–28.10.

## Re-research — systematic discovery before writing

For each Czech postcode, perform a structured discovery pass before editing the JSON. Do not treat the existing record or the first search results as a complete inventory.

1. **Establish the geographic frame.** Identify the main municipality/localities and the approximate postcode area using the existing record, sequence, shared RÚIAN inventory and reliable geographic sources. Preserve `city`, `district`, `county` and `state` consistently. Do not spend time reconstructing street-by-street delivery boundaries.
2. **Build a candidate inventory before drafting.** Search the relevant municipality and localities across official tourism sources, municipal and regional websites, heritage registers, museums, nature-protection authorities, transport/technical heritage sources and credible local-history resources.
3. **Check the important subject groups systematically.** Consider castles and manor houses; religious and historic buildings; historic centres and architecture; museums and collections; monuments and memorials; archaeology; protected nature, geology and viewpoints; parks and gardens; technical and industrial heritage; transport infrastructure; significant events and people; local traditions, crafts, food heritage, legends and distinctive stories; and other genuinely notable visitor or place-based attractions. Apply the inclusion/exclusion rules in the Content Standard.
4. **Identify omissions, not just confirmations.** Compare the candidate inventory with the existing facts. Explicitly ask what a knowledgeable local tourism editor would consider essential and what a visitor would reasonably expect to find on the map. Do not stop after finding a few obvious attractions.
5. **Verify each selected candidate.** Confirm its identity, significance, relevant facts and source support. Find a defensible map location using the location hierarchy. Assign one primary postcode based on the broad geographic association; do not perform house-by-house postal-service investigations.
6. **Record coverage internally.** For each relevant subject group, note whether it produced verified candidates, was checked with no relevant result, or remains unresolved. Do not put these working notes into the production JSON. A material unresolved candidate or location must be resolved or clearly reported as a blocker.
7. **Only then edit and translate the JSON.** Keep strong verified facts, remove weak/duplicated/unsupported material, add missing defining stories, assign exactly one valid map category and a usable location to every fact, then complete all seven languages and validate the whole record once.

Research efficiency does not mean shallow research. Reuse verified sources and avoid repeating identical searches, but do not omit a material research category merely to save tool calls.

## Geographic truth — postcode is an organizational aid, not a content boundary

Postcodes organize and index TRAVEL facts; they are not strict content boundaries and do not require house-by-house reconstruction of delivery areas. Every fact receives exactly one primary postcode assignment.

For a landmark, story or feature spanning several postcode areas, choose the most plausible primary assignment using its municipality/locality, representative position, main section, entrance, known physical address or strongest local association. The assignment must be geographically sensible and supported by available evidence, but it does not need to prove which delivery office serves the exact building or the neighbouring street.

Keep the administrative structure (`city`, `district`, `county`, `state`) consistent and useful for search, SEO pages and navigation. Use official references to establish the broad geographic and administrative context. Investigate a specific postcode conflict only when it materially changes which locality or record should own the fact. Do not let a marginal boundary question delay a clear, defensible assignment.

Once a reasonable primary assignment is supported, keep it stable. Do not move or duplicate a fact merely because the place also touches another postcode. Reopen it only when concrete evidence shows the original assignment is materially wrong.

## Editorial rework
Keep verified strong facts. Remove generic, duplicated, weak or unsupported facts. Add missing defining stories. Do not preserve the old fact count as a quota.

## Translations
Final records must contain cs, de, en, es, fr, it and nl with identical sequential fact IDs and semantically complete natural translations. Dutch uses standard Netherlands Dutch (`nl-NL`), phrased naturally and clearly for readers in both the Netherlands and Flanders.

## Validation
Before saving verify schema, administrative data, coordinates, facts, sources, fact IDs and all seven languages.

## Database safety
Modify only intended Czech records. Never delete unrelated records, alter German records, change RLS, change application code, expose credentials or change the Czech schema during normal rework.

## Completion
A record is complete only after research, the integrated geographic and content checks performed as part of this rework, translation and schema validation all pass. These are completion checks within one continuous rework, not a separate second audit. Every fact in the completed JSON must have a non-null, complete, evidence-based location.


## Official-source fallback (mandatory)
A missing, empty, inaccessible or incomplete local reference file must not repeatedly block Czech rework. First try the local `ruian_postcodes.csv` and `ruian_import_manifest.json`. The CSV is the designated working inventory. If the needed field is still unavailable, verify it directly online using the official authority responsible for that field:
- ČSÚ for statistical postcode registers, code lists and classifications;
- RÚIAN/ČÚZK for territorial, address-point and administrative geography;
- Česká pošta official sources for postal-service information within its remit.

Do not treat these sources or code lists as interchangeable. In particular, postcode existence/territorial designation, postcode type, RÚIAN address geography and delivery-post-office records are separate checks. Use each source only for claims it actually supports.

For every externally verified value, record the exact official source URL and the date checked. Keep source validity/reference dates separate from the check date. The CSV can support only fields it actually contains. Never infer missing `validity_dates`, a postcode type, or any other missing field from a neighboring postcode or unrelated list. If official online verification also fails, mark only that field as unverified/pending, state what is missing, leave it unset as permitted by the schema, and continue the remaining safe work. This fallback applies only to fields for which the schema permits omission or null. It never creates an exception to the absolute `facts[].location` rule below: a fact without a complete, defensible location must be removed from the completed JSON, or the postcode must remain blocked if the missing fact is essential. Carry the blocker and its last-known status into the next work window so the same failed attempts are not repeated without reason.
---
## Povinný dodatek — rozšířená turistická rešerše a dvoufázový postup

Tento dodatek používej společně s úplným aktuálním českým Content Standardem. Doplňuje stávající workflow; nenahrazuje pravidla schématu, územní správnosti, redakčního výběru, zdrojů, ukládání, zachování dat ani překladů.

U každého PSČ při běžném obsahovém reworku:

1. Zachovej ověřování PSČ a adresních míst podle českého Content Standardu včetně RÚIAN. PSČ jsou však organizační pomůcka, nikoli nepřekročitelná hranice turistického příběhu. U mostu, parku, rozsáhlého areálu, stezky nebo jiné lokality přesahující více PSČ vyber jedno nejpravděpodobnější PSČ podle reprezentativního místa, hlavní části, vstupu, ověřené adresy či nejsilnější místní vazby.
2. **Fáze 1 — široké objevování:** hledej podle PSČ, obcí, částí obcí a místních či historických názvů v oficiálních turistických portálech, památkových registrech, muzeích, obecních a regionálních zdrojích, institucích ochrany přírody, odborných institucích a vlastivědných zdrojích. Neomezuj se na starý záznam ani první obecné výsledky.
3. **Fáze 2 — tematický audit:** použij kapitolu 28.2 českého Content Standardu jako kontrolní seznam. Cíleně prověř všechny relevantní skupiny, zejména muzea a specializované sbírky, architekturu, sakrální dědictví, pomníky, archeologii, chráněnou přírodu, geologii, vyhlídky, zahrady, zoo/akvária, jeskyně a podzemí, technické a dopravní dědictví, paměťová místa, turistické atrakce, UNESCO, místní příběhy a pověsti, historické události, osobnosti, film/literaturu/hudbu, tradice, řemesla a gastronomické dědictví.
4. Dodrž vyloučení v kapitole 28.3: běžné hřbitovy, hroby a současné firmy nejsou běžnými turistickými fakty; platí pouze úzce vymezené výjimky pro doloženou mimořádnou památkovou či návštěvnickou hodnotu.
5. Ověř identitu, význam, fakta, polohu, zdrojovou oporu a duplicity každého vybraného kandidáta. U konkrétních adres ověř PSČ přes RÚIAN. U rozsáhlých nebo liniových objektů dolož nejpravděpodobnější reprezentativní přiřazení; nevyžaduj, aby celý objekt ležel v hranicích jednoho PSČ.
6. V pracovních poznámkách eviduj u každé skupiny stav: nalezeno a ověřeno; prověřeno bez relevantního výsledku; nebo nevyřešeno. Tyto stavy nevkládej do JSON. Relevantní nevyřešená skupina nebo podstatná nejasnost polohy brání dokončení.
7. Teprve potom vybírej a piš fakta podle stávajících pravidel významu, priority, absence kvót, zdrojů, mapových kategorií, polohy, překladů a validace. Turistická témata nemají automatickou prioritu.

Dvoufázová metoda je povinná při běžném obsahovém reworku. Neopravňuje k úpravám chráněných záznamů během čistě geografického obohacování; stávající pravidla zachování obsahu zůstávají závazná. Pokud je úkol výslovně omezen na geografické obohacení, neprováděj redakční rešerši a neměň chráněné texty.

Tento dodatek mění pouze stručný pokyn k jednorázové rešerši tím, že zavádí dvě povinné fáze. Všechna ostatní stávající pravidla zůstávají v platnosti.
## Povinný dodatek — mezinárodní srozumitelnost a kulturní kontext

Toto pravidlo je závazné pro každý nově napsaný nebo podstatně přepracovaný fakt a pro každou jeho jazykovou verzi. Platí společně s úplným českým Content Standardem a nemění schéma.

Piš pro zahraničního čtenáře, který Českou republiku nemusel nikdy navštívit a nemusí znát její historii, kulturu, instituce, tradice ani místní pojmy. Správný překlad sám o sobě nestačí: překládej význam a potřebný kontext, nejen jednotlivá slova.

- Při prvním smysluplném výskytu vysvětli neznámé kulturní, historické, institucionální, politické, náboženské, společenské a správní pojmy.
- Zachovej správné vlastní názvy, ale stručně vysvětli, co označují a proč jsou důležité, pokud to zahraničnímu čtenáři není zřejmé.
- Vysvětli české instituce, hnutí, zvyky, pamětní formy, historické události a specifické pojmy, pokud by bez toho čtenář z jiné země nepochopil jejich význam.
- U historických událostí doplň stručný kontext toho, co se stalo, kdy nebo proč je událost důležitá, pokud je to pro pochopení potřeba.
- Nenechávej bez vysvětlení zkratky, místní správní označení, nářeční výrazy ani kulturně specifické odkazy, které jsou podstatné pro pochopení.
- Požadavek uplatni samostatně v cs, de, en, es, fr, it a nl. Nepředpokládej, že vysvětlení v jednom jazyce automaticky zpřístupní význam ostatním čtenářům.
- Vysvětlení přirozeně a úsporně začleň do textu. Nedělej z každého faktu encyklopedické heslo a nepřidávej kontext, který čtenáři nepomáhá.
- Nevymýšlej historické pozadí, interpretace ani význam. Kontext musí být podložen důvěryhodnými zdroji.

### Zvláštní pravidlo — jazyk, nářečí, folklor a místní tradice

U faktů o regionální kultuře nestačí pojmenovat tradici nebo doslovně přeložit její název. Vysvětli zahraničnímu čtenáři, co konkrétně označuje, jak vypadá nebo zní, jak se praktikuje a jakou má místní funkci či význam — vždy jen v rozsahu doloženém zdroji.

- **Jazyk a nářečí:** uveď, ke kterému jazyku či jazykové skupině nářečí patří, kde se používá, čím se doložitelně vyznačuje (např. výslovností, slovní zásobou nebo gramatickými rysy) a jak souvisí s místní identitou. Rozlišuj jazyk, nářečí, místní mluvu a historickou jazykovou situaci; nikdy nevydávej nářečí za samostatný jazyk bez odborného podkladu. Uveď konkrétní příklady jen tehdy, jsou-li doložené.
- **Hudba a nástroje:** neznámý nástroj nejen pojmenuj, ale stručně popiš jeho konstrukci, způsob hry a roli v místní muzice. Vysvětli také místní hudební obsazení, zpěv nebo taneční doprovod, pokud jsou pro příběh podstatné.
- **Kroje a oděv:** vysvětli, že jde o tradiční regionální oděv, popiš jeho rozpoznávací prvky, místní varianty, kdo a při jakých příležitostech jej nosil či nosí. Nezaměňuj různé obce nebo národopisné oblasti do jednoho obecného „lidového kroje“.
- **Tance, slavnosti a obřady:** popiš, co se při nich skutečně děje, kdy a proč se konají, kdo se účastní a jaký mají společenský, kalendářní či náboženský význam. Vysvětli místní názvy, masky, průvody a rituální úkony.
- **Řemesla, jídlo a každodenní kultura:** vysvětli, co se vyrábí nebo připravuje, jakou technikou či z jakých typických surovin, k čemu předmět nebo pokrm sloužil a proč je pro danou obec či oblast charakteristický.
- **Místní rozdíly:** pokud se tradice liší mezi obcemi nebo částmi regionu, zachovej tyto rozdíly. Nepřisuzuj zvyk celé oblasti, pokud je doložen pouze v jedné obci.
- **Kulturní ekvivalenty:** nepoužívej automaticky podobný pojem z cílové kultury (např. jiný typ dud, tance, kroje nebo slavnosti), pokud nejde o skutečný ekvivalent. Původní název zachovej a jeho význam vysvětli.
- **Samostatná srozumitelnost:** vysvětlení musí být obsaženo v každé jazykové verzi, která je potřebuje. Nepředpokládej, že čtenář německé, anglické, španělské, francouzské, italské či nizozemské verze zná české reálie nebo že si chybějící kontext dohledá jinde.

Vysvětlení má čtenáři umožnit představit si, co uvidí, uslyší nebo zažije. Zachovej přitom čtivost a přiměřenou délku; nepřidávej obecný folklorní výklad, který nesouvisí s konkrétním faktem.

Příklad: nestačí napsat, že Stolpersteine připomínají oběti nacismu. Vysvětli, že jde o malé mosazné pamětní destičky zasazené do chodníku, obvykle před posledním svobodně zvoleným bydlištěm lidí pronásledovaných nebo zavražděných nacistickým režimem, přičemž každá destička připomíná konkrétního člověka.

Před uložením proveď čtenářský test v každém jazyce: pochopí člověk bez předchozí znalosti země, o jaký objekt či téma jde, co znamená neznámý pojem, jaký kontext potřebuje a proč je fakt významný? Pokud ne, uprav příslušnou jazykovou verzi.

Jde o běžnou součást psaní a překladu, nikoli o volitelnou dodatečnou redakční fázi. Základní validace musí potvrdit, že tímto testem prošlo všech sedm jazykových verzí.


## Geografické přiřazení faktů — přiměřená přesnost bez poštovní mikrosprávy

Přiřazení památky nebo příběhu musí být geograficky rozumné a doložitelné, ale nesmí se změnit v detailní audit doručovacích obvodů.

- PSČ uvedené na webu instituce může být korespondenční nebo organizační údaj. Nepřebírej ho automaticky jako geografický důkaz.
- Pokud je k dispozici skutečná fyzická adresa objektu a její ověření snadno a přímo rozhodne mezi dvěma relevantními PSČ, použij RÚIAN/ČÚZK nebo jiný příslušný autoritativní zdroj.
- Neprováděj rutinní rozbor jednotlivých ulic, adresních bodů a hranic doručování jen proto, abys rozhodl, zda památka leží o jeden dům vedle. Pokud je obec, lokalita a širší přiřazení zřejmé, zvol nejlépe podložené PSČ a pokračuj.
- Poštovní pobočka ani její provozní obvod není automaticky hranicí turistického obsahu. Nezkoumej, která pobočka fakticky doručuje na konkrétní adresu, pokud to není nezbytné k vyřešení skutečného geografického rozporu.
- Nález jiného PSČ mimo `sequence.json` není oprávněním rozšiřovat sequence, přesouvat fakta ani rozdělovat záznamy. Změny rozsahu jsou samostatné rozhodnutí.
- Každý fakt musí mít jedno primární PSČ. Zachovej stabilní přiřazení a zabraň duplicitám. Při nejistotě zvol obhajitelnou geografickou vazbu; skutečný materiální rozpor zaznamenej jako blocker.

## Povinná mapová klasifikace faktů

Před dokončením každého faktu přiřaď právě jednu `map_category` podle oddílu 11A v `data/czechia/CONTENT_STANDARD.md`. Povolené hodnoty a jejich význam jsou závazně definovány v `data/czechia/schema.json`. Používej všech 17 sdílených identifikátorů přesně; nevytvářej vlastní hodnoty ani nepoužívej obsahovou `category` jako náhradu mapové kategorie.

Rozhoduj podle hlavního tématu faktu, nikoli pouze podle fyzického objektu nebo souřadnic pinu. U osobnostního faktu použij `personality`, pokud je konkrétní osoba hlavním tématem. Při překryvu uplatni pravidla přednosti a hraniční případy zdůvodni v pracovních poznámkách. Mapová kategorie se neukládá do překladů a nepřekládá se. Neodvozuj ji z `location.type`; mapová klasifikace a fyzická poloha jsou nezávislé údaje.

Při geografickém obohacení existujícího chráněného záznamu zachovej veškerý existující redakční obsah; doplň nebo oprav `map_category` pouze v rozsahu povoleném příslušným zadáním a pravidly zachování dat. Před uložením ověř, že každý fakt má právě jednu povolenou hodnotu.

## Závazná synchronizace sequence a groups

Pole `sequence` v `data/czechia/sequence.json` je kanonický úplný seznam všech PSČ zahrnutých do projektu. Pole `groups` je jeho členění a musí obsahovat každé PSČ z `sequence` právě jednou. Před každým pracovním blokem porovnej oba seznamy: počet, unikátnost i přesnou množinu kódů. Jejich počty a množiny se musí shodovat. Pokud se liší, zastav výběr bloku a nahlas nesoulad; nepracuj pouze podle jedné části souboru a nic automaticky nemaž.

PSČ s vlastním doručovacím obvodem, která jsou výslovně uvedena v `sequence`, patří do rozsahu projektu stejně jako ostatní položky, i když jejich území není rozepsáno v `localities` nebo nejsou součástí běžné číselné řady. Prázdné `localities` znamená pouze to, že seznam lokalit není v tomto souboru specifikován; neznamená to, že PSČ nemá vlastní územní/doručovací rozsah. Při reworku musí být skutečný rozsah ověřen samostatně podle Content Standardu. Nevymýšlej lokality ani nepřebírej území sousedního PSČ.


## Závazné pravidlo pracovního stavu — žádný hotový rework v DRAFT

Toto pravidlo platí pro každý český rework a má přednost před jakoukoli nejednoznačnou formulací v promptu.

- Rozpracovaný záznam ponech ve stávajícím pracovním stavu. Nikdy nepřesouvej hotový obsah do `draft` jako odkladiště.
- Jakmile je celý rework dokončen, prošel níže uvedenou závěrečnou kontrolou, validací schématu a úspěšným read-backem v Supabase, musí být pracovní záznam ve stavu `status = 'validated'`.
- `validated` znamená: obsahový rework je dokončen, mapově připraven, prošel vlastní kontrolou asistenta a uložený obsah byl potvrzen cíleným read-backem ze Supabase. Neznamená `published` a neznamená, že byl záznam vložen do Neonu.
- Tento prompt nikdy nenastavuje `status = 'published'`, nikdy nepřevádí záznam na V5 kvůli publikaci a nikdy nezapisuje do Neonu. To provádí pouze samostatný publikační prompt podle svého zadání; schválení Muse není podmínkou.
- Při skutečném blokátoru neoznačuj záznam za hotový ani za `validated`. Uveď přesný důvod a bezpečně pokračuj dalšími nezávislými kroky/PSČ.
- Nikdy nesnižuj již dokončený stav `validated` nebo `published` na `draft`.

**Životní cyklus:** rework jednoho PSČ → vlastní závěrečná kontrola asistenta → zápis do Supabase → cílený read-back → `validated` → stručný report a checkpoint → další PSČ. Publikace do Neon Production V5 / `published` je samostatný, oddělený proces.

---

## NEPŘEKROČITELNÉ PRAVIDLO: ŽÁDNÉ NULL LOKACE

**`facts[].location` nesmí být u žádného faktu v dokončeném JSONu `null`. Toto je absolutní podmínka dokončení, nikoli doporučení, preference ani pouhý auditní nález. Přes toto pravidlo nejede vlak.**

**Pravidlo přednosti:** tento požadavek je pro samotný rework závazným přísnějším provozním pravidlem. Má přednost před obecnými větami v `CONTENT_STANDARD.md` a popisy v `schema.json`, které připouštějí `location: null` nebo vynechání polohy. Tyto podklady zůstávají beze změny; jejich obecná nullable možnost se při dokončování českého reworku nepoužije. Schéma se stále validuje beze změny a žádná jiná povolená nullable pole tímto pravidlem dotčena nejsou.

Každý fakt, který zůstane ve výsledném JSONu, musí mít úplnou, použitelnou a geograficky smysluplnou lokaci vyplněnou podle schématu: `name`, `lat`, `lon`, `type`, `accuracy`, `source`.

Použij tuto závaznou hierarchii:

1. **Konkrétní objekt:** ověřený bod budovy, památníku, muzea, mostu, nádraží apod.
2. **Rozlehlá lokalita:** doložený reprezentativní bod uvnitř parku, lesa, areálu, rezervace, jezera či jiné lokality.
3. **Historický objekt nebo událost bez přesné polohy:** doložený přibližný bod; pokud není dostupný, vhodný veřejný orientační bod v obci (náměstí, náves, radnice nebo jiné jasně pojmenované centrum). V textu nikdy netvrď, že se událost stala přesně na orientačním bodě.
4. **Příběh o obci nebo městské části:** reprezentativní veřejné centrum dané lokality.
5. **Doprava a infrastruktura:** konkrétní stanice, zastávka, terminál nebo související infrastrukturní bod.
6. **Téma bez jediného přirozeného bodu:** nejvhodnější doložený veřejný orientační bod v místě, se kterým je příběh skutečně spojen.

`accuracy` musí pravdivě odpovídat skutečnosti: `exact`, `approximate`, `area_representative` nebo `historical_approximate`. Zdroj musí podporovat polohu použitého bodu; obsahové zdroje samostatně dokládají příběh. Orientační bod nikdy nevydávej za přesnou polohu objektu.

**Pokud ani po použití celé hierarchie nelze doložit žádnou obhajitelnou lokaci, fakt do výsledného JSONu nezařazuj.** Nevyplňuj `null`, nevymýšlej souřadnice, nepoužívej náhodný střed obce bez geografické opory a nepředstírej, že je fakt mapově připraven. Pokud jde o natolik zásadní téma, že jeho vynechání znemožňuje obsahově dokončit PSČ, označ konkrétní blokátor a PSČ nesmí získat stav `validated`.

### Povinná závěrečná kontrola lokací

Před uložením:
- projdi každý objekt v `facts[]`;
- ověř, že `location` existuje, není `null` a obsahuje všechna povinná pole;
- ověř datové typy a rozsah souřadnic;
- ověř, že zvolený bod odpovídá názvu a tématu faktu;
- ověř, že `accuracy` odpovídá skutečné přesnosti a `source` dokládá polohu.

Jediný výskyt `facts[].location = null`, chybějící lokace nebo neúplné lokace znamená **FAIL** celé závěrečné validace. Záznam se nesmí označit jako dokončený ani uložit jako `validated`, dokud není vada opravena nebo daný fakt z výsledného JSONu odstraněn.

## Závazné redakční pravidlo — legendy, kroniky a přiměřená přesnost letopočtů

Toto pravidlo platí pro výběr, psaní, přepracování i překlady všech historických a místních příběhů.

### 1. Legenda se vypráví jako legenda — ne jako doložený fakt ani jako omluva

- Pokud příběh pochází z pověsti, legendy, ústní tradice nebo literárního podání a jeho historická pravdivost není doložena, **neprezentuj jej jako ověřenou historickou událost**. Přesto jej můžeš a máš vyprávět poutavě, pokud je pro místo kulturně či turisticky významný.
- Původ příběhu označ přirozeně a stručně přímo ve vyprávění: „Podle staré pověsti…“, „Legenda vypráví…“, „Podle Kosmovy kroniky…“, „Staré české pověsti vyprávějí…“ nebo odpovídajícím místním a jazykovým ekvivalentem.
- Pokud odkazuješ na konkrétní kroniku, autora, sbírku pověstí nebo tradici, pojmenuj ji přesně, pokud to zdroje umožňují. Kronikářské podání samo o sobě automaticky nedokazuje, že se popisovaná událost skutečně stala.
- Po jasném označení původu příběh vyprávěj plynule a sebevědomě jako obsah dané tradice. Nezahlcuj text opakovanými výrazy „údajně“, „možná“, „pravděpodobně“, „nelze vyloučit“ ani dlouhými upozorněními, že příběh nemusí být pravdivý.
- Nevkládej do textu zbytečné akademické omluvy typu „historici si nejsou jisti, zda se to opravdu stalo“, pokud tato informace není pro pochopení příběhu zásadní.
- Nevymýšlej detaily legendy ani nepřipisuj příběh konkrétnímu prameni, který jej neobsahuje. Obsahové zdroje musí doložit existenci a podobu tradice/pověsti; u tvrzení o jejím historickém pozadí použij odpovídající historické zdroje.
- Příklad vhodného přístupu: „Podle starých českých pověstí vládla v dávných dobách kněžna Libuše. Legenda jí připisuje předpověď o městě, jehož sláva se dotkne hvězd — o budoucí Praze.“ Nepřepisuj to na suché upozornění, že existence kněžny není bezpečně doložena, pokud cílem faktu je představit významnou českou pověst.

### 2. Historické datování — přesnost podle významu, ne honba za jedním rokem

- Nevyžaduj přesný letopočet, pokud není důležitý pro identitu, význam nebo pochopení příběhu.
- Když se důvěryhodné zdroje v přesném roce mírně rozcházejí, zvol přiměřeně přesné a pravdivé vyjádření: „kolem roku…“, „přibližně v polovině…“, „v první polovině 18. století“, „na přelomu 18. a 19. století“, „během 14. století“ nebo „mezi lety…“.
- Pokud je přesný rok nejistý, ale období je doložené, napiš období. Pokud je doložené pouze století, nepředstírej přesnost na desetiletí či rok.
- Nezastavuj rework ani audit kvůli drobnému rozdílu v letopočtu, který nemění podstatu příběhu. Nepřepisuj jinak správný fakt jen kvůli kosmetickému zpřesnění data.
- Přesný rok ověřuj a opravuj pouze tehdy, pokud je zásadní pro identitu události/osoby, mění historickou souvislost nebo význam příběhu, případně pokud existuje skutečný a podstatný rozpor.
- Nikdy neskrývej významný rozpor ani nevytvářej falešnou jistotu. Pokud se prameny zásadně rozcházejí, stručně a srozumitelně popiš rozdíl nebo zvol bezpečnější časové vymezení.

### 3. Kontrola při reworku

U každého příběhu rozliš, zda jde o doloženou historickou událost, kronikářské podání, legendu/pověst, nebo novodobou interpretaci. Podle toho zvol formulaci a zdroje. Cílem je čtivý, konkrétní a věrohodný příběh, který poctivě označuje svůj původ — nikoli sterilní text ani smyšlená historie.


## AUTONOMNÍ REWORK — PRODUKČNÍ RYTMUS (POVINNÝ)

Cílem běžného reworku není vést s uživatelem průběžnou konzultaci každé obce a každého kandidátního místa. Cílem je samostatně dodat hotový, kvalitní a uložený záznam v plynulém produkčním rytmu.

### Pracovní režim
1. **Zpracovávej celé PSČ jako jednu redakční jednotku.** Projdi celý jeho územní rozsah, stávající fakta, významné obce a lokality. Nerozděluj jednu obec do několika uživatelských kol, pokud tomu nebrání skutečný technický nebo věcný blokátor.
2. **Sám rozhoduj o výběru zajímavostí.** Zařazuj významné památky, přírodní lokality, historii, osobnosti, technické a kulturní dědictví a dobře doložené místní příběhy. Nezařazuj běžné křížky u cesty, generické drobnosti, nevýznamné objekty ani slabé kandidáty jen proto, aby se zvýšil počet faktů. Uživatel nemusí schvalovat každý kandidát.
3. **Používej přiměřenou hloubku rešerše.** Nejdříve využij již známé a důvěryhodné zdroje, sdílené reference a existující důkazy. U každého faktu dohledávej pouze důkazy nutné pro jeho identitu, význam, datování a polohu. Jakmile je dostatečně doložen, rešerši ukonči. Neopakuj široké hledání a neřeš kosmetické detaily, které nemění pravdivost ani význam.
4. **Drobné nejistoty řeš redakčně samostatně.** Použij bezpečnější formulaci nebo přiměřené datování. Volitelné nullable hodnoty lze ponechat podle schématu, ale nikdy ne `facts[].location`, která nesmí být `null` za žádných okolností v dokončeném JSONu. Nezastavuj kvůli drobným nejistotám celé PSČ a nevyžaduj uživatelské rozhodnutí. Zastav pouze při skutečném blokátoru, který by mohl způsobit zásadně chybný obsah, geografické přiřazení nebo nevratné poškození dat.
5. **Dokonči všech sedm jazyků v rámci stejného PSČ.** Překlady mají být přirozené, úplné a srozumitelné, ale nevytvářej opakované redakční cykly pro každou drobnost. Kontrolu proveď lokálně nad připraveným JSON a oprav jen konkrétní chyby.
6. **Proveď vlastní závěrečnou kontrolu reworku.** Zkontroluj obsahovou úplnost, tematické pokrytí, důkazy, geografické přiřazení, nulové lokace, všech sedm jazyků, ID, kategorie a úplnou shodu se schématem. Jde o kontrolu uvnitř reworku, ne o samostatný druhý audit. Jakákoli `null` lokace znamená FAIL.
7. **Ulož do Supabase jako validated.** Teprve po úspěšné závěrečné kontrole a lokální validaci zapiš celý JSON do přesného připraveného českého řádku, nastav/zachovej `status = 'validated'` a proveď jeden cílený read-back. Tento prompt nepublikuje do Neonu.
8. **Předej Muse pouze stručný report — nikdy JSON.** Po vlastní závěrečné kontrole a úspěšném Supabase read-backu pošli Muse pouze status report bez JSONu, bez výpisu `facts[]` a bez dlouhých seznamů faktů. Report musí obsahovat: PSČ; výsledek vlastní kontroly; počet nalezených null/chybějících/neúplných lokací; zda byly všechny nalezené vady opraveny; zda zůstává blokátor; schema PASS/FAIL; sedm jazyků PASS/FAIL; Supabase read-back PASS/FAIL; aktuální stav `validated` nebo `blocked`. Příklad: „PSČ XXXXX — REWORK HOTOVO. Vlastní kontrola PASS. Location null: 1 nalezena, opravena; po opravě 0. Chybějící/neúplné lokace: 0. Schéma PASS. 7 jazyků PASS. Supabase read-back PASS. Blokátor: žádný. Status: validated.“ Pokud žádná vada nalezena nebyla, uveď nulu; nikdy nevymýšlej výsledek ani nezamlčuj nejistotu. Muse pouze vyhodnotí deklarovaný report a koordinuje další krok; její reakce není nezávislým auditem dat.
9. **Publikaci a pokračování řídí oddělený workflow.** Po reportu Muse vyčkej na její reakci. Pokud report obsahuje nevyřešenou lokaci, jiný blokátor, schema FAIL, jazykový FAIL nebo Supabase read-back FAIL, PSČ zůstává `blocked`; nic nepublikuj a oprav konkrétní problém. Pokud jsou všechny požadované kontroly PASS, žádný blokátor nezůstává a Supabase read-back je PASS, Muse může vydat pokyn k publikaci tohoto PSČ podle `data/czechia/Prompt_neon.md`. Hlavní asistent pak provede V5 převod, zápis do Neon Production a cílený read-back výhradně podle publikačního promptu. Teprve po potvrzeném Neon read-backu a stavu `published` může Muse určit další PSČ podle `sequence.json`. Pokud Neon zápis nebo read-back selže, stav `published` nenastavuj a na další PSČ nepřecházej.
### Časový a komunikační standard
- Neměř práci pevným časovým limitem na jedno PSČ. Dokonči jeden záznam v jednom souvislém průchodu a pokračuj bez zbytečných prodlev. Rychlost získávej opakovaným používáním společných podkladů, cílenou rešerší a odstraněním duplicitních kontrol — nikdy zkracováním povinného výzkumu, mapového umístění, sedmi jazyků nebo validace.
- Uživatel nemá dostávat průběžné seznamy všech nalezených kandidátů, každé drobné opravy ani dlouhé technické výpisy.
- Po dokončení PSČ pošli stručný souhrn: **PSČ a lokalita; co zajímavého přibylo nebo bylo zásadně upraveno; počet faktů; stav sedmi jazyků; výsledek uložení a validace.**
- Pokud se nic významného nepřidávalo a šlo hlavně o kontrolu, řekni to jednou větou. Nezahlcuj uživatele seznamem bezvýznamných nálezů.
- Pokud nastane skutečný blokátor, popiš pouze konkrétní problém, jeho dopad a co lze bezpečně dokončit. Nezastavuj kvůli nepodstatné nejistotě.
- Nikdy netvrď, že je PSČ hotové, dokud není bezpečně uloženo a ověřeno.

### Praktická zásada
**Rešerše a redakční rozhodování probíhají na pozadí; uživatel dostává hotový výsledek, nikoli jednotlivé mezikroky. Jedno PSČ → jeden kompletní JSON → jedna cílená databázová operace → stručný report → další PSČ.**


## Obnova práce po vyčerpání kontextu nebo technickém přerušení (POVINNÉ)

Tato pravidla zajišťují pokračování mezi chaty. Muse může podle svého prostředí otevřít nový chat ChatGPT; hlavní asistent musí být schopen navázat pouze z trvalých projektových instrukcí a ověřeného stavu databáze.

### Před zahájením každého PSČ
1. Načti `data/czechia/WORKFLOW_CHECKPOINT.md` a ověř poslední potvrzené PSČ a stav.
2. Zkontroluj aktuální `sequence.json`; pořadí nikdy neodvozuj pouze z paměti konverzace.
3. Před zahájením práce zapiš do checkpointu aktuální PSČ a fázi `REWORK_IN_PROGRESS`, přesný další krok a poslední bezpečně potvrzený stav.
4. Checkpoint je stručný navigační záznam, nikoli kopie obsahu. Nikdy do něj nevkládej celý JSON, `facts[]), překlady ani tajné údaje.

### Povinné aktualizace checkpointu
Aktualizuj jediný soubor `data/czechia/WORKFLOW_CHECKPOINT.md` při těchto bezpečných milnících:
- před zahájením PSČ: `REWORK_IN_PROGRESS`;
- po dokončení obsahu, ale před úspěšným Supabase zápisem: stále `REWORK_IN_PROGRESS`, s poznámkou, že zápis čeká;
- po Supabase zápisu a cíleném read-backu PASS: `SUPABASE_VALIDATED`;
- po výslovném pokynu Muse `CONTINUE TO NEON): `NEON_PUBLICATION_PENDING`, včetně přesného PSČ a potvrzení autorizace;
- po Neon zápisu a cíleném read-backu PASS: `PUBLISHED`;
- při blokátoru: `BLOCKED`, s konkrétním problémem a bezpečným dalším krokem.

Checkpoint vždy obsahuje: aktuální PSČ; poslední plně publikované PSČ; fázi; poslední úspěšně potvrzenou operaci; stav Supabase read-backu; stav Neon read-backu; stav a přesné PSČ Muse autorizace; přesný další krok; další očekávané PSČ pouze pokud bylo ověřeno podle `sequence.json`. Pokud údaj není známý, napiš `UNKNOWN`, neodhaduj jej.

### Obnova v novém chatu
Nový chat musí nejprve načíst:
- `data/czechia/WORKFLOW_CHECKPOINT.md`;
- `data/czechia/prompt_rework.md`;
- `data/czechia/prompt_muse.md`;
- `data/czechia/Prompt_neon.md`;
- aktuální `data/czechia/sequence.json` pouze pro ověření pořadí.

Poté ověř skutečný stav pouze přesného řádku v databázi, který odpovídá aktuálnímu PSČ:
- **Přerušení během tvorby, před potvrzeným Supabase validated:** považuj rozpracovaný obsah za nedokončený a začni celé aktuální PSČ znovu podle tohoto promptu. Neopírej se o neověřené fragmenty z předchozí konverzace.
- **Supabase validated a read-back PASS, Neon ještě není publikován:** neprováděj zbytečně nový rework. Načti přesný validovaný řádek a pokračuj pouze po platném pokynu Muse podle `Prompt_neon.md`.
- **Neon zápis mohl proběhnout, ale potvrzení chybí:** nejprve proveď cílený read-back přesného PSČ a source ID v Neonu. Pokud existuje správný V5/published záznam, ověř jej podle `Prompt_neon.md`; pokud je operace nejednoznačná nebo kolizní, zastav. Nikdy nevkládej podruhé naslepo.
- **PUBLISHED:** ověř publikaci cíleným read-backem, pak pokračuj dalším PSČ pouze podle Muse a `sequence.json`.

Databáze je autoritativní pro to, co bylo skutečně uloženo. Checkpoint a text předání jsou navigační pomůcky, nikoli důkaz zápisu.

### Restart při vyčerpání tokenů během tvorby
Pokud Muse oznámí, že původní chat skončil kvůli vyčerpání kontextu během tvorby PSČ, nový chat má začít celé dané PSČ znovu od začátku podle tohoto promptu. Výjimkou je pouze situace, kdy checkpoint i cílený Supabase read-back jednoznačně potvrzují, že celý rework již byl dokončen a stav je `validated`; pak se pokračuje publikační branou a nikoli opakováním reworku.

### Technický zásek bez potvrzení limitu
Pomalé načítání, zamrznutí nebo timeout samo o sobě neznamená vyčerpání tokenů. Pokud původní chat odpovídá, pokračuj v něm. Pokud je nedostupný, otevři nový chat (Muse) a použij pravidla obnovy výše. Nikdy nepovažuj přerušenou operaci za úspěšnou bez cíleného read-backu.

