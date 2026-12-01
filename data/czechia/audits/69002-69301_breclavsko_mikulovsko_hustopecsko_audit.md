# Finální audit PSČ 69002–69301 — Břeclavsko, Mikulovsko a Hustopečsko

**Stav:** IN PROGRESS — tematický průzkum dokončen, vlastní kontrolní oblasti B–H otevřené  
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

### Potenciální zásadní doplnění — ověřeno externími zdroji, zatím NEZAPSÁNO
1. **69002 — Ladislav Velen ze Žerotína (1579–1638):** rodák z Břeclavi, moravský zemský hejtman a vůdce stavovského povstání. Aktuální titulkový inventář 69002 jej neobsahuje. Zdroje: https://breclav.eu/ladislav-velen-ze-zerotina ; https://www.opava-city.cz/cz/mesto-urad/o-meste/osobnosti/vojevudci/velen-ladislav-zerotina.html
2. **69201 — Jan Evangelista Purkyně (1787–1869):** studoval v Mikulově na piaristické škole a gymnáziu v letech 1798–1804; v aktuálních deseti faktech není. Zdroje: https://pamatkovykatalog.cz/gymnazium-3136377 ; https://ziva.avcr.cz/files/ziva/pdf/jan-evangelista-purkyne-a-piariste.pdf
3. **69201 — Balthasar Hubmaier (1480–1528):** významný novokřtěnecký teolog a reformátor, působil v Nikolsburgu od roku 1526; v aktuálních deseti faktech není. Zdroje: https://academic.oup.com/edited-volume/58970/chapter-abstract/494434761 ; https://www.cambridge.org/core/journals/church-history/article/abs/nicolsburg-articles-a-problem-of-eary-anabaptist-history/F4B881EA9ED4C109D36073951B572732
4. **69201 — rabi Jehuda Löw ben Becalel (Maharal):** významný židovský učenec; jeho dlouhodobé působení na Moravě je spojeno s Mikulovem. Přesné vymezení formálního úřadu a výlučného sídla je odborně diskutované, text musí zachovat tuto nuanci. Zdroje: https://academic.oup.com/liverpool-scholarship-online/book/40416/chapter-abstract/347403019 ; https://encyclopedia.yivo.org/article/2308 ; https://kems.upol.cz/fileadmin/userdata/FF/katedry/kae/veda/sborniky/Vino_jako_multikulturni_fenomen_2011.pdf
5. **69301 — Tomáš Garrigue Masaryk (1850–1937):** v letech 1861–1863 studoval německou reálku v Hustopečích a jeho matka Terezie pocházela z Hustopečí; v aktuálních sedmi faktech není. Zdroje: https://www.hrad.cz/cs/prezident-cr/prezidenti-v-minulosti/tomas-garrigue-masaryk/zivotopis ; https://dml.cz/bitstream/handle/10338.dmlcz/402271/DejinyMat_51-2011-1_9.pdf#page=3 ; https://www.hustopece.cz/sobotu-uplynulo-165-od-narozeni-t-g-masaryka?menu=true

Tyto kandidáty je nutné při obsahové kontrole A definitivně potvrdit, přiřadit pouze k primárnímu PSČ a zapsat s úplnými zdroji, sedmi jazykovými verzemi a doloženou polohou. Zatím nebyly provedeny žádné databázové zápisy.

## 3. Otevřené kontrolní oblasti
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

## 5. Přesný další krok
Pokračovat cílenou kontrolou prvního PSČ 69002 podle kontrolních oblastí B–H, potvrdit nebo opravit obsahové kandidáty a poté pokračovat vzestupně podle `sequence.json`. Po každém kompletně dokončeném PSČ uložit stručný checkpoint.


## 6. Pokračování auditu — dílčí práce na 69002 (2026-12-01)
**Stav 69002: IN PROGRESS — neuzavírat.**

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

### 69002 — potvrzené dílčí kontroly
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
