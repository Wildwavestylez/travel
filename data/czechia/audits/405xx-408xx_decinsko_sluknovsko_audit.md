# Finální audit Děčínska a Šluknovska — 405xx–408xx

**Kanonické ID:** CZ-DECINSKO-SLUKNOVSKO-405XX-408XX  
**Rozsah:** přesně 39 PSČ podle aktuální `data/czechia/sequence.json` (ověřeno 2026-12-01)  
**Rozsah PSČ:** 40502, 40505, 40701, 40702, 40703, 40711, 40713, 40714, 40715, 40716, 40717, 40721, 40722, 40723, 40724, 40725, 40729, 40741, 40742, 40744, 40745, 40746, 40747, 40751, 40752, 40753, 40755, 40756, 40757, 40760, 40761, 40777, 40778, 40779, 40780, 40781, 40782, 40784, 40801  
**Auditní pravidla:** `data/czechia/prompt_audit.md` V2.1  
**Provozní limity:** `data/czechia/QUERY_LIMITS.md`  
**Zdroj pravdy:** Supabase `ipnkjcpewtdaikiyzktv`, `public.postal_codes`, pouze `country_code='CZ'` a přesný jednotlivý kód  
**Stav:** IN PROGRESS — nejprve proveden tematický průzkum; následně zahájena kontrola databázových záznamů. Žádná publikace, změna verze/statusu, záloha, read-only lock ani Neon import nebyly provedeny.

## 1. Závazný rozsah a pracovní pravidla

- Rozsah obsahuje **39 PSČ**, nikoli 40. Přesný seznam je převzat z `sequence.json`; rozsah ani pořadí se nemění.
- Každá databázová operace se provádí pro **jedno PSČ** a jeden logický účel. Cílový dotaz musí filtrovat současně `country_code='CZ'` a přesné `postal_code`.
- Cílem je audit existujících dat, nikoli nový rework. Zachovat kvalitní obsah, ID, stabilní geografická přiřazení a správné překlady.
- Kontrolovat sedm jazyků: cs, de, en, es, fr, it, nl.
- Délková hranice se vztahuje pouze na český master text: méně než 350 znaků je nález; 350 a více se z hlediska délky nemění. Žádná horní hranice.
- Neprovádět plošnou kontrolu již neprázdných souřadnic; zkoumat pouze skutečně null polohy podle pravidel promptu.
- Neprovádět AJV běh, celodatabázové inventury, porovnání Supabase/Neon, zálohu ani publikaci.

## 2. Tematický průzkum území — kandidáti k porovnání

**Požáry:** na výslovné přání uživatele nejsou zařazovány do turisticko-historického obsahu ani do seznamu kandidátů.

| Kandidát | Význam / důvod kontroly | Pracovní stav |
|---|---|---|
| Miroslav Tyrš (1832–1884) | Narodil se na děčínském zámku; spoluzakladatel Sokola, významný historik umění a pedagog. | Prověřit existující fakta v celém bloku; nezakládat duplicitu. |
| Rumburská vzpoura (21. 5. 1918) | Významná vojenská vzpoura za první světové války; spojena s Rumburkem a popravenými účastníky. | Prověřit existující pokrytí a primární PSČ. |
| Loreta Rumburk | Významný barokní poutní areál, výstavba 1704–1707, architektonická souvislost s J. L. von Hildebrandtem. | Prověřit existující pokrytí. |
| Beethovenova Missa solemnis ve Varnsdorfu (1830) | Významná hudební a kulturní souvislost města. | Prověřit historický pramen i existující fakta. |
| Textilní průmysl Varnsdorfu | Zásadní hospodářská identita města, průmyslové dějiny a podniky. | Prověřit, zda existuje dostatečně konkrétní a neduplicitní fakt. |
| Křížová hora, Jiřetín pod Jedlovou | Významné poutní místo a historická křížová cesta. | Prověřit existující pokrytí. |
| Hrad Tolštejn | Významná středověká zřícenina a historická ochrana obchodní cesty. | Prověřit existující pokrytí. |
| Zámek Děčín | Regionální dominanta, historické sídlo Thun-Hohensteinů. | Předběžně potvrzeno v 40502/fact_001. |
| Zámek Benešov nad Ploučnicí | Výjimečný soubor saské renesance. | Předběžně potvrzeno v 40502/fact_002. |
| Pravčická brána | Ikonická přírodní dominanta Českého Švýcarska. | Předběžně potvrzeno v 40502/fact_003. |

Další prověřované významné příběhy již nalezené v 40502: Edmundova soutěska, podzemní továrna Rabštejn a nucená práce/pobočný tábor Flossenbürgu, Jetřichovické vyhlídky, Dolský mlýn, Děčínský Sněžník.

## 3. Dosavadní kontrola

- **40502:** v předchozím načtení záznamu zjištěno 8 faktů. Obsahuje zámek Děčín, Benešovské zámky, Pravčickou bránu, Edmundovu soutěsku, Rabštejn, Jetřichovické vyhlídky, Dolský mlýn a Děčínský Sněžník.
- **40502:** předběžný tematický nález — Miroslav Tyrš v načtené osmičce faktů chybí; je třeba zkontrolovat, zda jeho vazba není pokryta jinde v rozsahu a zda je jeho primární PSČ skutečně 40502.
- **Sekvence:** 39 kódů v rozsahu; žádný další kód nebyl přidán.
- Zatím nebyla provedena žádná změna produkčních záznamů.

## 4. Otevřené kontroly

1. Porovnat všechny tematické kandidáty s fakty ve všech 39 záznamech a ověřit geografické/primární PSČ přiřazení.
2. Projít každý záznam dle promptu: PSČ a správní údaje, duplicity, map_category, sedm jazyků, český master 350+, JSON/ID/source integrita, zjevné věcné vady.
3. Mapové body načítat pouze po získání cílových ID a pouze pro tato ID.
4. Každou skutečnou opravu provést cíleně, sekvenčně, s read-backem.
5. Na konci aktualizovat tento tahák a registr `audits/README.md`.

## 5. Další krok

Pokračovat přesným jednorázovým načtením 40502 dle `QUERY_LIMITS.md`, dokončit jeho audit včetně sedmi jazyků a teprve poté přejít na 40505 a další PSČ v pořadí.

## 6. Aktualizace po prvním porovnání kandidátů a databáze

### Kandidáti již pokrytí v existujících záznamech

- **40801:** existují samostatné fakty pro Loretu Rumburk (fact_001), Rumburskou vzpouru 1918 (fact_003), Křížovou horu (fact_004) a Tolštejn (fact_006). Tyto kandidáty tedy nepřidávat znovu.
- **40747:** existují Varnsdorf: textilní centrum (fact_001) a kostel sv. Petra a Pavla s Beethovenovou Missa solemnis (fact_002). Varnsdorfské téma proto není obsahovou mezerou.
- **40752:** pokrývá Studánku a Světliny 1. díl, nikoli vlastní městské jádro Varnsdorfu; jeho čtyři fakty jsou zaměřeny na Studánku/Světliny.
- **40760:** existuje Křížová cesta na Křížovém vrchu (fact_002), ale nejde o náhradu za Křížovou horu v 40801.

### Potvrzená tematická mezera k dalšímu posouzení

- **Miroslav Tyrš:** oficiální stránka děčínského zámku potvrzuje narození 17. 9. 1832 přímo na děčínském zámku a jeho vazbu na Sokol. V osmi faktech záznamu 40502 tato osobnost není. Je to silný kandidát na doplnění do 40502; před zápisem ještě dokončit kontrolu, zda není zpracován v jiném záznamu rozsahu, a připravit sedm jazyků i zdroje. Zdroj: https://www.zamekdecin.cz/info/o-zamku/tyrsuv-dum

### Oprava skutečné správní chyby — 40747

- Před opravou: Supabase top-level `city='Dolní Poustevna'`, `district='Dlouhý Důl'`; vnitřní JSON však správně uváděl `city='Varnsdorf'`, `district=null`.
- Oficiální Česká pošta potvrzuje pobočku PSČ 40747 jako Varnsdorf, T. G. Masaryka 1587. Zdroj: https://www.postaonline.cz/detail-pobocky/-/pobocky/detail/40747
- Bezpečná oprava v Supabase, přesně `country_code='CZ'`, `postal_code='40747'`, `id=9507`: top-level `city='Varnsdorf'`, `district=null`. Ostatní pole, JSON obsah, ID, status a verze zachovány.
- Cílený read-back potvrdil: `city='Varnsdorf'`, `district=null`, `content.city='Varnsdorf'`, `content.district=null`, `status='validated'`, `data_version=1`. **Oprava PASS.**

## 7. Databázový strukturální baseline — 39/39

Jeden přesně filtrovaný souhrnný dotaz na jedno PSČ; žádná celotabulková inventura.

- 39/39 očekávaných PSČ má odpovídající český řádek v Supabase.
- Všechny řádky jsou `status='validated'`, `data_version=1`.
- Všech 39 řádků má jazykové klíče cs/de/en/es/fr/it/nl a shodný počet faktů ve všech sedmi jazykových řadách.
- Celkem **241 faktů**.
- 0 prázdných českých master title/text položek v souhrnném screeningu.
- **3 české master texty kratší než 350 znaků:** 40747 (1), 40760 (2). Nutno otevřít konkrétní fakta a rozhodnout podle pravidla E2.
- **42 faktů s location=null** v baseline; jde o otevřený geografický úkol podle pravidla G, nikoli automaticky o 42 chyb. Je třeba individuálně posoudit, zda lze doložit polohu.
- 40502: 8 faktů, 0 krátkých master textů, 3 null polohy.
- 40747: 11 faktů, 1 krátký master text, 1 null poloha; top-level správní chyba opravena a ověřena.
- 40760: 7 faktů, 2 krátké master texty, 2 null polohy.
- 40801: 9 faktů, 0 krátkých master textů, 0 null poloh.

## 8. Sekvence a groups

- `sequence.json`: 39 kódů v rozsahu.
- `groups[].postcodes[]`: 39 kódů.
- Rozdíly: 0 chybějících, 0 nadbytečných.
- Duplicity: 0 v sequence, 0 v groups.
- `sequence.json` nebyl změněn.

## 9. Další krok

Pokračovat úplnou kontrolou jednotlivých záznamů a jejich obsahu podle pořadí sequence. Přednostně prověřit tři krátké české master texty (40747 a 40760), null polohy podle pravidla G, správní údaje pošt a případné doplnění Miroslava Tyrše do 40502. Poté dokončit věcnou a překladovou kontrolu všech 39 záznamů. Žádná publikace, záloha, read-only lock ani Neon import.
