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