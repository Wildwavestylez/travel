# Finální audit slovenských PSČ 915xx–917xx

**Stav auditu: FINAL PASS — 26/26 záznamů prošlo kontrolou; 0 REVIEW REQUIRED.**  
**Rozsah:** přesně 26 PSČ uvedených v `data/slovakia/sequence.json`.  
**Zdrojová větev:** GitHub `main`.  
**Produkce:** žádné zápisy do Neonu, Supabase ani Dropboxu; všechny záznamy zůstávají `validated`.

## Inventář a výsledek

- Počet záznamů: **26**
- Počet faktů po auditu: **188**
- Fakta s mapovou polohou: **171**
- Fakta s úmyslně prázdnou polohou: **17**
- Záznamy se stavem `validated`: **26/26**
- Záznamy s chybou JSON/schema/source/translation alignment: **0**
- `data_version`: nebyl doplněn ani změněn.
- `database_index.json`: všech 26 položek již odpovídá městům a stavu záznamů; nebyla nutná změna.
- `sequence.json`: beze změny.

| PSČ | Reprezentativní obec | Fakta | Fakta s polohou |
|---|---|---:|---:|
| 91501 | Nové Mesto nad Váhom | 8 | 8 |
| 91601 | Stará Turá | 20 | 20 |
| 91611 | Bzince pod Javorinou | 7 | 7 |
| 91612 | Lubina | 7 | 7 |
| 91613 | Kostolné | 7 | 7 |
| 91614 | Hrašné | 4 | 4 |
| 91616 | Krajné | 8 | 8 |
| 91621 | Čachtice | 9 | 9 |
| 91622 | Podolie | 7 | 7 |
| 91623 | Pobedim | 7 | 6 |
| 91624 | Horná Streda | 7 | 4 |
| 91625 | Potvorice | 6 | 4 |
| 91626 | Považany | 7 | 6 |
| 91627 | Častkovce | 6 | 5 |
| 91631 | Kočovce | 7 | 7 |
| 91632 | Hôrka nad Váhom | 7 | 5 |
| 91633 | Hrádok | 4 | 4 |
| 91635 | Modrová | 7 | 5 |
| 91637 | Kálnica | 5 | 1 |
| 91638 | Beckov | 8 | 8 |
| 91641 | Dolné Srnie | 5 | 4 |
| 91642 | Moravské Lieskové | 12 | 12 |
| 91701 | Trnava | 11 | 11 |
| 91702 | Trnava | 6 | 6 |
| 91705 | Trnava | 3 | 3 |
| 91708 | Trnava | 3 | 3 |
| **Celkem** |  | **188** | **171** |

## Provedené kontroly

- Všech 26 přesných cest `data/slovakia/records/{postcode}.json` bylo načteno z GitHubu a parsováno jako JSON.
- Ověřena shoda názvu souboru a hodnoty `postcode`, povinný `status`, jedinečnost ID faktů a přítomnost reprezentativního bodu.
- Ověřeny povolené hodnoty `category`, `priority`, `map_category`, `location.type` a `location.accuracy` podle aktuálního `schema.json`.
- Ověřena struktura všech položek `sources[]`, povolené typy zdrojů, jedinečnost URL a vazba každého `facts[].sources[]` na právě jednu položku registru.
- Ověřena úplnost jazykových větví `cs, de, en, es, fr, it, nl`, počet faktů, shoda ID a pořadí ve všech jazycích a přesná shoda `translations.cs` s českým originálem.
- Ověřeny povolené typy a číselné souřadnice všech vyplněných mapových poloh.
- Provedena kontrola významných památek, osobností, historických událostí, archeologických témat a přírodního dědictví v celém bloku. Osm chybějících významných faktů bylo doplněno v předchozí fázi auditu; další jednoznačné vysoce hodnotné opomenutí nebylo potvrzeno.
- Provedena kontrola křížových duplicit mezi sousedními PSČ. Jediná potvrzená duplicita Pseudoterasy Váhu byla odstraněna z 91633 a ponechána v 91632.
- Prázdné `access_point` nebylo automaticky doplňováno: schema jej nevyžaduje a tam, kde nebyl spolehlivě doložen samostatný přístupový bod, zůstalo pole vynecháno.

## Doplněné významné fakty

V předchozí fázi auditu bylo přidáno osm faktů v pěti záznamech. Všechna mají zdroje, mapové polohy a sedm jazykových verzí:

- **91501 / fact_008:** válečné vpády a požáry Nového Mesta nad Váhom v 17. století.
- **91601 / fact_020:** August Roy a jeho působení ve Staré Turé.
- **91612 / fact_007:** Jozef Ľudovít Holuby, narozený na evangelické faře v Lubině.
- **91621 / fact_009:** Čachtický hrad – středověká pevnost nad Malými Karpaty.
- **91701 / fact_008–011:** městské hradby Trnavy, bazilika sv. Mikuláše, historická Trnavská univerzita a Mikuláš Schneider-Trnavský.

## Opravy struktury, zdrojů a křížových přiřazení

### Stavové a zdrojové opravy

- **91622:** doplněn chybějící povinný `status: "validated"`. Položka v `database_index.json` již měla správné město a stav.
- **91612, 91623, 91626, 91631:** odstraněny duplicitní položky URL v registru zdrojů.
- **91627 a 91632:** interní identifikátory typu `s1` byly převedeny na přímé URL ve `facts[].sources[]`; nepovolené pole `id` bylo odstraněno ze záznamů zdrojů.
- **91621:** nepovolený typ zdroje `folklore` byl normalizován na povolené `other`; legenda o Železné panně zůstává jasně oddělena od doložené historie hradu.

### Křížová duplicita Pseudoterasy Váhu

- Stejný přírodní útvar byl uveden v 91632 a 91633.
- Odborný zdroj CHKO potvrzuje polohu chráněného území na rozhraní katastrů Hôrky nad Váhom a Hrádku; reprezentativní mapový bod Mapcarty leží v Hôrce.
- Fakt `fact_007` zůstává jako primární záznam v **91632**.
- Duplicitní `fact_005` byl odstraněn z **91633** v kořenovém `facts[]` i ve všech sedmi jazykových větvích. ID ostatních faktů nebyla přečíslována.
- Záznam 91633 má po odstranění duplicity čtyři samostatné fakty.
- Podklady: [CHKO Biele Karpaty – maloplošná chráněná území](https://chkobielekarpaty.sopsr.sk/priroda/maloplosne-chranene-uzemia/) a [Pseudoterasa Váhu – mapová poloha](https://mapcarta.com/W81004431).

### Doplněné a zpřesněné mapové polohy

Během této fáze bylo doplněno nebo zpřesněno 30 poloh. Orientační body jsou v názvu výslovně označené; nejsou vydávány za přesnou polohu objektu.

| PSČ | Fakta s nově doplněnou nebo zpřesněnou polohou |
|---|---|
| 91501 | fact_001 |
| 91613 | fact_003, fact_004, fact_005 |
| 91623 | fact_007 |
| 91625 | fact_002, fact_006 |
| 91626 | fact_001, fact_002, fact_004, fact_006, fact_007 |
| 91627 | fact_006 |
| 91631 | fact_002 |
| 91632 | fact_001 |
| 91635 | fact_001 |
| 91638 | fact_002, fact_005, fact_008 |
| 91641 | fact_001, fact_002, fact_003, fact_004 |
| 91642 | fact_001, fact_005, fact_009, fact_010, fact_012 |
| 91702 | fact_001 |
| 91705 | fact_003 |

Všechny nové polohy mají přímý zdroj v `facts[].location.source` a odpovídající URL v registru `sources[]`. Tam, kde souřadnice označují blízký orientační bod, je přesnost nastavena na `approximate` nebo `area_representative` a název polohy vysvětluje, co bod skutečně označuje.

## Úmyslně ponechané prázdné polohy

Zůstalo 17 faktů s `location: null`. Nejde o zapomenuté body: po kontrole nebylo možné stanovit dostatečně spolehlivou polohu, aniž by se vymýšlely souřadnice nebo se mapa posunula na nesprávné místo.

| PSČ | Fakt | Důvod ponechání `null` |
|---|---|---|
| 91623 | fact_005 – pogrom v Pobedimi 1928 | Historická rómská osada byla u vstupu do obce od Horné Stredy; místo nemá pamětní označení a přesný georeferencovaný bod nebyl doložen. |
| 91624 | fact_001 – původní Horná Streda | Zaniklá zástavba ležela východně od dnešní hydrocentrály při starém korytě Váhu; přesná poloha původní vsi není určena. |
| 91624 | fact_003 – jezuitský klášter | Areál zanikl při povodni roku 1813; dostupné prameny potvrzují blízkost Váhu, nikoli přesný bod areálu. |
| 91624 | fact_005 – archeologické vrstvy | Jde o soubor nálezových poloh z různých období rozptýlených v katastru, nikoli o jeden doložený bod. |
| 91625 | fact_001 – pohřebiště Potvoric | Nález byl učiněn při stavbě rodinného domu; přesná adresa/parcela domu není v dostupných zdrojích identifikována. |
| 91625 | fact_004 – krajka Bety Kúničky | Je doložen vzorník z roku 1894 a místní krajkářská tradice, nikoli konkrétní dům či veřejné pamětní místo. |
| 91626 | fact_005 – historické mlýny ve Viesce | Prameny popisují mlýny podél Váhu, ale neumožňují spolehlivě určit konkrétní původní objekty. |
| 91627 | fact_002 – bronzový hrob „Medzi cestami“ | Archeologický podklad vymezuje polohu v mapě, ale neposkytuje spolehlivý georeferencovaný bod. |
| 91632 | fact_003 – historická pálenice | Příběh je doložen pro obec, avšak přesná poloha konkrétního provozu není ověřena. |
| 91632 | fact_005 – Hôrčanská dolina | Jde o širší údolí bez spolehlivě doloženého reprezentativního bodu pro popsaný příběh. |
| 91635 | fact_005 – papírny a sklárny v Dastíně a Novej Lehote | Historické provozy nejsou v dostupných zdrojích přiřazeny k přesným parcelám nebo dochovaným objektům. |
| 91635 | fact_006 – Mokvavý prameň | Chráněné území je doloženo, ale dostupné podklady neposkytly dostatečně přesný souřadnicový bod. |
| 91637 | fact_001 – pravěké a raně středověké nálezy | Jde o více nálezových míst, ne o jedinou lokalitu s doloženými souřadnicemi. |
| 91637 | fact_002 – středověké ruiny v lokalitě Kňažia | Zdroj uvádí místní název a nadmořskou výšku, nikoli ověřený mapový bod. |
| 91637 | fact_003 – Hurbanovy vazby na Kálnicu | Jde o rodinné a společenské vazby bez spolehlivě identifikovaného konkrétního místa. |
| 91637 | fact_004 – Krajna dolina | Širší údolní celek nemá v použitých zdrojích ověřený reprezentativní bod pro tento fakt. |
| 91641 | fact_005 – Turecký vrch | Regionální biocentrum a hlavní chráněné lokality leží převážně v sousedních katastrech; nebyl doložen bod uvnitř Dolného Srnia. Pin mimo hranici PSČ by byl zavádějící. |

## Závěrečný stav

- **26/26 záznamů:** `validated`, bez strukturálních nebo zdrojových chyb.
- **188 faktů**, z toho **171 s odpovědnou mapovou polohou**.
- **17 úmyslných `location: null`** s výše uvedeným důvodem; žádný bod nebyl domyšlen.
- Všech sedm jazykových větví je úplných a ID/pořadí souhlasí.
- `database_index.json` souhlasí s městy a stavy všech 26 záznamů.
- `data_version` nebyl změněn; žádný záznam nebyl publikován.
- GitHub archiv na větvi `main` je jediným upraveným úložištěm v této fázi.

**Výsledek: FINAL PASS — oblast 915xx–917xx je auditně uzavřena a připravena k samostatnému rozhodnutí o V5/publikaci.**


## Uzavření oblasti a publikace V5 — 3. 12. 2026

- Na výslovný pokyn uživatele bylo všech 26 záznamů v rozsahu 915xx–917xx nastaveno na `status: "published"` a `data_version: 5`.
- Všechny kanonické soubory `data/slovakia/records/{postcode}.json` byly aktualizovány na GitHub `main`. Obsah faktů, ID, zdroje, souřadnice a překlady nebyly při publikaci měněny.
- GitHub Database Viewer cache `data/slovakia/database_index.json` byla synchronizována pro přesně těchto 26 PSČ; `status` je `published`, názvy obcí a ostatní položky zůstaly zachovány.
- Neon production: projekt `Europe Explorer` (`dry-rain-69965329`), výchozí větev `production` (`br-wispy-glade-bgorspmq`), databáze `neondb`, tabulka `public.slovakia_cap_records`.
- Provedeny idempotentní upserty všech 26 přesných PSČ. Každý záznam byl uložen s `workflow_status = 'published'`, JSON `status = 'published'` a `data_version = 5`.
- Cílený read-back z Neonu vrátil přesně **26/26** požadovaných PSČ. Všechna mají správný workflow status, JSON status a V5. Počty faktů v Neonu odpovídají GitHub archivu: 188 faktů celkem.
- Počty faktů ověřené v Neonu: 91501 (8), 91601 (20), 91611 (7), 91612 (7), 91613 (7), 91614 (4), 91616 (8), 91621 (9), 91622 (7), 91623 (7), 91624 (7), 91625 (6), 91626 (7), 91627 (6), 91631 (7), 91632 (7), 91633 (4), 91635 (7), 91637 (5), 91638 (8), 91641 (5), 91642 (12), 91701 (11), 91702 (6), 91705 (3), 91708 (3).
- Žádné zápisy do Supabase. Dropbox záloha nebyla provedena.
- Konečný stav rozsahu: **26 published + V5, 0 validated, 0 placeholder**; 188 faktů.

**Výsledek: AREA CLOSED — 26/26 PASS, V5 PUBLISHED, NEON VERIFIED 26/26.**
