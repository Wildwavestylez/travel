# Finální audit Děčínska a Šluknovska — 405xx–408xx

**Kanonické ID:** CZ-DECINSKO-SLUKNOVSKO-405XX-408XX  
**Rozsah:** přesně 39 PSČ podle aktuální `data/czechia/sequence.json` (ověřeno 2026-12-01)  
**Rozsah PSČ:** 40502, 40505, 40701, 40702, 40703, 40711, 40713, 40714, 40715, 40716, 40717, 40721, 40722, 40723, 40724, 40725, 40729, 40741, 40742, 40744, 40745, 40746, 40747, 40751, 40752, 40753, 40755, 40756, 40757, 40760, 40761, 40777, 40778, 40779, 40780, 40781, 40782, 40784, 40801  
**Auditní pravidla:** `data/czechia/prompt_audit.md` V2.1  
**Provozní limity:** `data/czechia/QUERY_LIMITS.md`  
**Zdroj pravdy:** Supabase `ipnkjcpewtdaikiyzktv`, `public.postal_codes`, pouze `country_code='CZ'` a přesný jednotlivý kód  
**Stav:** PASS — tematický průzkum proveden; všech 39/39 PSČ v rozsahu obsahově, překladově, správně i technicky uzavřeno PASS k 2026-12-01. Poslední záznam 40801 dokončen; žádné otevřené nálezy ani blokátory. Žádná publikace, změna verze/statusu, záloha, read-only lock ani Neon import nebyly provedeny.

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


## 10. Aktualizace po obsahových a technických opravách — 2026-12-01

**Tato část je aktuálním stavem; starší pracovní baseline v oddílech 3 a 7 je historický stav před opravami.**

### Obsahové doplnění a délky

- **40502:** přidán `fact_009` — Miroslav Tyrš, narození na děčínském zámku, spoluzaložení Sokola a Tyršova světnička. 626 znaků; kategorie `people`, priorita A, map_category `personality`; doloženo oficiálním zdrojem zámku. Přidána přesná poloha v zámeckém areálu. Všech 7 jazyků doplněno; CS master = translations.cs; 9/9 faktů v každém jazyce; read-back PASS.
- **40747:** `fact_002` rozšířen na 465 znaků o vznik Missy solemnis (1819–1823) a dedikaci arcivévodovi Rudolfovi Janovi. Všech 7 jazyků aktualizováno; přidán oficiální zdroj města Varnsdorf; read-back PASS.
- **40760:** `fact_001` a `fact_002` rozšířeny na 444 a 453 znaků o doložené archeologické osídlení okolí a podrobnosti areálu Křížového vrchu. Všech 7 jazyků aktualizováno; CS master = translations.cs; 7/7 faktů ve všech jazycích; žádné prázdné překlady; read-back PASS.
- Aktuální počet faktů: **242** (původní baseline 241 + nový fakt Tyrš).

### Opravené technické a redakční vady

- **40747:** top-level city/district opraveny na Varnsdorf/null; read-back PASS.
- **40761:** šest zastaralých českých překladů bylo nahrazeno přesnou kopií odpovídajících českých master textů; ID a pořadí zachovány; následná kontrola CS/master mismatch = 0.
- **Neplatné `location.type`:** opraveno 9 hodnot v PSČ 40502 (3), 40711 (1), 40714 (1), 40744 (1), 40746 (3). Použity odpovídající povolené hodnoty aktuálního schématu. Následný cílený read-back: invalid_location_type = 0 u všech pěti PSČ.
- **Chybějící vazby faktových zdrojů do root `content.sources`:** doplněny pro 40756 (1), 40779 (3), 40780 (1), 40781 (7). Následný cílený read-back: source_orphans = 0 u všech čtyř PSČ.
- Kategorie a map_category: v 39/39 záznamech bez neplatných hodnot.
- Duplicitní fact ID: 0 v 39/39 záznamech.

### Jediný otevřený strukturální/obsahový rozpor

- **40717 / fact_008 — Hřensko za druhé světové války:** český master uvádí připojení Hřenska k Říši v roce 1939, zatímco česká překladová varianta uvádí 1938. Ostatní jazykové verze odpovídají roku 1939. Oficiální stránka obce Hřensko uvádí rok 1939, jiný místní historický přehled uvádí 1938; obecné dějiny záboru Sudet kladou připojení pohraničí k Říši na podzim 1938. Jde o možný rozdíl mezi záborem území a pozdější správní integrací, nikoli bezpečnou mechanickou chybu. **REVIEW REQUIRED** — ponechat beze změny do přesnějšího ověření, nepřepisovat automaticky.
- Zbývající strukturální kontrola CS/master: 1 mismatch pouze tento případ; ostatních 38 PSČ bez mismatch.

### Aktuální agregovaný stav 39/39

- 39/39 přesných PSČ načteno a nalezeno.
- **242 faktů**.
- Všech 7 jazyků má odpovídající počet faktů v každém záznamu; žádné prázdné title/text položky.
- Krátké české master texty pod 350 znaků: **0** (původně 3, všechny doplněny).
- Duplicitní ID: 0.
- Neplatné category/map_category/location.type/location.accuracy: 0.
- Chybějící root zdroje pro fact.sources: 0.
- CS/master mismatch: 1 otevřený případ 40717/fact_008.
- Null faktové polohy: 42; všechny zůstávají individuálně otevřené podle pravidla G. Nejsou automaticky chybou a nesmějí být doplňovány odhadem.
- Všechny řádky zůstávají `status='validated'`, `data_version=1`; žádná publikace V5 ani změna životního cyklu.

### Provozní poznámka

Jeden sekvenční update pro dvě fakta v 40760 měl 8 987 znaků SQL a překročil cílový limit 8 KB z `QUERY_LIMITS.md`; nástroj jej přijal a následný read-back potvrdil kompletní změnu. Další zápisy musí být při podobné velikosti rozděleny na menší operace. Žádné paralelní zápisy nebyly provedeny.

### Další krok

Dokončit zbývající obsahovou kontrolu a geografické posouzení 42 null poloh, uzavřít nebo ponechat jako REVIEW REQUIRED historický rozpor 40717/fact_008 a poté provést finální kontrolu celého bloku. Bez výslovného pokynu nepublikovat, nezálohovat, nezamykat a neimportovat do Neon.


## 11. Uzavření historického rozporu 40717/fact_008 — 2026-12-01

- Historický rozpor je **UZAVŘEN**. Zábor pohraničí na základě Mnichovské dohody proběhl v říjnu **1938**: dohoda byla podepsána 29. 9. 1938, německé obsazování začalo 1. 10. a podle dohody mělo být dokončeno do 10. 10. 1938. Primární opora: Ministerstvo zahraničních věcí ČR, text Mnichovské dohody: https://mzv.gov.cz/jnp/cz/o_ministerstvu/historie_a_osobnosti_ceske_diplomacie/druha_svetova_valka_a_jeji_dusledky/dokumenty/mnichovska_dohoda.mobi?force_format=mobile
- Rok **1939** se vztahuje k následnému správnímu uspořádání: zákon z 25. 3. 1939 vytvořil Říšskou župu Sudety z většiny již okupovaného pohraničí. Národní archivní kontext: https://www.nacr.cz/wp-content/uploads/2024/06/PH_16_2008_Pazout.pdf#page=1
- Oficiální stránka Hřenska uvádí u připojení obce rok 1939, ale v kontextu samotného záboru je to nepřesné datování; místní historický přehled uvádí 1938: https://hrensko.eu/obec-hrensko/z-historie-hrenska/
- V Supabase byl u **40717 / ID 9495 / fact_008** opraven český master text a šest překladů (de, en, es, fr, it, nl) z roku 1939 na 1938. Česká překladová verze již uváděla 1938 a zůstala beze změny. Read-back potvrdil shodu roku **1938 ve všech 7 jazycích i v českém masteru**.
- Status validated a data_version 1, ID faktu, pořadí faktů a ostatní obsah zůstaly zachovány. Žádná publikace, změna verze, záloha, read-only lock ani Neon import nebyly provedeny.
- Původní poznámka v oddílu 10 o otevřeném mismatch je historický stav před opravou; aktuální stav je **0 CS/master mismatch** pro tento případ. Tento historický rozpor již není důvodem pro REVIEW REQUIRED.


## 12. Geografické doplnění původních 42 null poloh — 2026-12-01

### Výsledek

- Z původních **42 faktů s `location=null`** bylo doplněno **41 poloh** v 18 záznamech. Aktuálně zůstává **1 null poloha**: `40713 / fact_004` — Sluneční brána.
- Všech 41 nově doplněných poloh má vyplněné `name`, souřadnice, povolený `location.type`, povolené `accuracy` a `location.source`; zdrojové URL byly zapsány také do root `content.sources`.
- Přesnost je rozlišena podle povahy bodu: `exact` pro konkrétní objekt/adresní bod, `area_representative` pro veřejný orientační bod obce či rozlehlé lokality, `approximate` pro blízký doložený orientační bod a `historical_approximate` pro místo zaniklého objektu.
- Nejsou používány souřadnice odhadnuté pouze podle názvu PSČ. U historických a plošných témat byly vybrány dohledatelné veřejné orientační body; u zaniklého kostela sv. Martina v Brtníkách je doloženo skutečné historické místo.

### Doplněné polohy podle PSČ a faktu

- **40502:** fact_006 Mariina vyhlídka jako reprezentativní bod Jetřichovických vyhlídek; fact_007 Dolský mlýn; fact_008 rozhledna Děčínský Sněžník.
- **40505:** fact_002 zámek Bynov jako historické jádro Bynova a orientační bod příběhu Bynova/Nové Vsi.
- **40701:** fact_003 železniční stanice Jílové u Děčína; fact_004 pamětní kámen Josefa Prokopa jako přibližný bod dvojice místních památníků.
- **40702:** fact_001 železniční zastávka Modrá u Děčína jako reprezentativní bod místní části Modrá.
- **40703:** fact_001 veřejný bod Dobkovic u obecního úřadu; fact_002 kostel sv. Prokopa v Javorech; fact_003 reprezentativní bod Choratic.
- **40711:** fact_001 reprezentativní bod Boletic nad Labem; fact_002 Haardtova vila ve Vítězství 70.
- **40713:** fact_001 historické jádro Ludvíkovic / orientační bod tvrziště; fact_003 reprezentativní bod osady Kámen. Fact_004 zůstává otevřený.
- **40714:** fact_001 kostel Nanebevzetí Panny Marie; fact_004 přibližná poloha sochy Panny Marie Assumpty na návsi; fact_005 podstávkový dům čp. 31.
- **40715:** fact_002 kostel sv. Václava v Srbské Kamenici; fact_003 skalní reliéf Korunování Panny Marie; fact_005 výchozí bod naučné stezky opevněním u zastávky Ferdinandova soutěska.
- **40742:** fact_005 kamenný most přes Bystrou u Červeného dvora v Markvarticích — označeno jako přibližná poloha.
- **40746:** fact_001 Křinické náměstí jako reprezentativní bod historického centra Krásné Lípy.
- **40747:** fact_001 veřejný orientační bod u náměstí E. Beneše ve Varnsdorfu pro téma textilního průmyslu.
- **40752:** fact_004 reprezentativní bod přírodní rezervace Světlík.
- **40757:** fact_001 veřejný střed Horního Podluží; fact_002 reprezentativní bod historie textilní výroby; fact_005 podstávkový dům čp. 40 jako reprezentativní příklad; fact_006 orientační bod souboru barokních soch; fact_007 orientační bod zvoničky.
- **40760:** fact_003 reprezentativní bod tradiční podstávkové zástavby Brtníků; fact_004 skutečné místo zaniklého kostela sv. Martina.
- **40761:** fact_001 veřejný střed Starých Křečan; fact_004 reprezentativní bod historie sparterie; fact_005 usedlost čp. 265.
- **40777:** fact_001 reprezentativní bod místní části Císařský; fact_004 náměstí Míru ve Šluknově; fact_008 budova dnešní lesnické školy, původně tkalcovské školy.
- **40778:** fact_001 místo bývalé manské tvrze u čp. 133; fact_004 orientační bod u kostela sv. Bartoloměje pro sousoší a pomník Raněný; fact_005 reprezentativní bod Leopoldky; fact_007 veřejný střed Velkého Šenova jako orientační bod pro rodáky.

### Jediná ponechaná null poloha

- **40713 / fact_004 — Sluneční brána:** oficiální web obce Kámen potvrzuje, že útvar leží západně od obce při zeleně značené turistické cestě (https://www.kamen-obec.cz/obec/turistika/), ale dostupný oficiální podklad neuvádí přesný bod ani souřadnice. Bez spolehlivého mapového bodu nelze určit přesnou polohu pouze z popisu „západně od obce“. `location=null` je proto ponecháno záměrně; nesmí se nahradit souřadnicemi obecního úřadu ani definičním bodem PSČ. K uzavření je potřeba nezávislý mapový bod/terénní zaměření.

### Read-back a technická kontrola

- Cílené read-backy všech 18 dotčených PSČ potvrdily: **41 vyplněných poloh, 1 zbývající null**.
- Pro všechna kontrolovaná nová umístění: **0 neplatných `location.type`, 0 neplatných `accuracy`, 0 chybějících vazeb `location.source` do root `content.sources`**.
- Při doplňující kontrole byly zároveň doplněny chybějící root zdroje pro již existující location.source v 40725, 40729, 40741, 40760, 40779 a 40781; jejich existující souřadnice se neměnily.
- Status všech řádků zůstává `validated`, `data_version=1`. Nebyla provedena publikace, záloha, read-only lock ani Neon import.


### Upřesnění po závěrečném ověření mapových zdrojů — 2026-12-01

- 40713/fact_001: poloha byla zpřesněna jako reprezentativní bod obce Ludvíkovice podle publikovaných GPS souřadnic Místopisů; typ `historic_settlement`, přesnost `area_representative`. NPÚ zůstává zdrojem historického jádra/tvrziště, nikoli zdrojem souřadnic.
- 40714/fact_004: souřadnice sochy Panny Marie Assumpty byly převedeny z nepřesného sousedního adresního bodu na reprezentativní bod návsi Arnoltic podle Místopisů; přesnost `area_representative`. Umístění sochy na severovýchodním okraji návsi dokládá samostatný památkový zdroj.
- 40711/fact_002, 40742/fact_005 a 40747/fact_001: `location.source` nyní odkazuje přímo na zdroj souřadnic/adresního bodu (Kurzy.cz pro Vítězství 70, Atlaso pro okolí Červeného dvora, ČVUT FA pro náměstí E. Beneše), zatímco historické zdroje zůstávají v `fact.sources`.
- 40757/fact_002, fact_004, fact_006 a fact_007: pro reprezentativní bod obce je jako `location.source` použita stránka Místopisů s GPS; pro usedlost čp. 40 je zdrojem adresní bod Podnikatel.cz. Památkové a obecní zdroje zůstávají zachovány.
- Všechna tato upřesnění zachovávají počty **41 doplněných poloh / 1 záměrný null**; žádné nové souřadnice nebyly odhadnuty bez mapového či adresního podkladu.


### Uzavření poslední null polohy a oprava názvu — 2026-12-01

- Uživatel upřesnil správný název přírodního útvaru: **Slunečná brána** (nikoli „Sluneční brána“).
- Pro **40713 / fact_004** byla doplněna poloha podle uživatelem poskytnutého mapového bodu Mapy.com: **50.8096081 N, 14.2570342 E**.
- `location`: `name='Slunečná brána'`, `type='rock_formation'`, `accuracy='exact'`; `location.source` a `fact.sources` odkazují na Mapy.com (https://mapy.com/cs/turisticka?x=14.2570342&y=50.8096081&z=17). Stejný zdroj byl přidán do root `content.sources`.
- Opraven název v českém masteru i `translations.cs` (title i text). Ostatní jazykové překlady zůstaly významově přeložené a beze změny.
- Cílený read-back potvrdil souřadnice, název, typ, přesnost a přítomnost mapového zdroje v root registru; český překlad nyní používá správný název.
- Geografický úkol je tímto uzavřen: **42/42 původních null poloh doplněno, 0 null poloh zbývá**. Všech 39 řádků zůstává `validated` / `data_version=1`; bez publikace, zálohy, read-only locku a Neon importu.


## 13. Obsahový a správní audit PSČ 40502 — 2026-12-01

**40502 / Supabase ID 9485 je po dokončení kontroly uzavřeno jako PASS.** Záznam obsahuje 9 faktů a všech sedm jazyků.

### Správní a poštovní údaje
- Oficiální detail České pošty potvrzuje pobočku Děčín 2 na adrese Podmokelská 148/1, Děčín IV-Podmokly, obec Děčín: https://www.postaonline.cz/en/detail-pobocky/-/pobocky/detail/40502
- RÚIAN inventář ruian_postcodes.csv, přesný řádek 40502, uvádí 14 775 adresních míst a zahrnuje Děčín IV-Podmokly i další obce a sídla poštovního obvodu.
- Opravena dosud chybějící místní část sídla pošty: top-level district a content.district nyní Děčín IV-Podmokly, district_type='municipal_part'. city='Děčín', county='Děčín', state='Ústecký kraj' zůstaly správné. Cílený read-back potvrdil shodu.

### Obsahové a překladové opravy
- **fact_001 — Děčínský zámek:** doplněn diplomatický kongres panovníků Rakouska, Pruska a Saska v roce 1854 a Chopinův pobyt v září 1835 včetně prvního uvedení Děčínského valčíku As-dur op. 34 č. 1 a dedikace hraběnce Josefině Thunové. Všech 7 jazyků aktualizováno podle oficiální historie zámku.
- **fact_004 — Edmundova soutěska:** opravena chronologie znovuotevření: 18. 6. 2026, nikoli 2025; provozní sezona 2026 skončila 1. 11., nikoli 8. 11. Z textu odstraněna samostatná zmínka o požáru v souladu s obsahovým přáním uživatele. Všech 7 jazyků sjednoceno; doplněny zdroje města Děčín a Office Hřensko.
- **fact_005 — Rabštejn:** zpřesněna chronologie. Weserflugzeugbau Bremen využila tovární objekty a přesunula výrobu do Rabštejnského údolí koncem roku 1942; 34 pracovních táborů sloužilo nuceně nasazeným a dva další zajatecké tábory zajatým ruským a britským pilotům. Pobočný tábor Flossenbürgu vznikl koncem srpna 1944. Upřesněn rozsah podzemních chodeb (cca 4,5 km / 17 500 m²) a oběti při jejich budování. Všech 7 jazyků opraveno.
- **fact_006 — Jetřichovické vyhlídky:** opravena chybná česká gramatika v titulku; upřesněno, že současný dřevěný přístřešek na Mariině skále nahradil starší stavbu v roce 2006. Všech 7 jazyků sémanticky aktualizováno.

### Závěrečný read-back 40502
- 9 faktů; všech 7 jazyků má 9/9 odpovídajících faktů.
- 0 prázdných title/text; 0 duplicitních fact ID; 0 rozdílů facts vs translations.cs.
- 0 českých master textů pod 350 znaků.
- 0 neplatných category, map_category, location.type nebo location.accuracy.
- 0 chybějících vazeb fact.sources / location.source do root content.sources; 0 null faktových poloh.
- status='validated', data_version=1, ID 9485 zachováno.
- **40502 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40505**.

Žádná publikace, V5, záloha, read-only lock, změna životního cyklu ani Neon import nebyly provedeny.


## 14. Obsahový a správní audit PSČ 40505 — 2026-12-01

**40505 / Supabase ID 9486 je uzavřeno jako PASS.** Záznam obsahuje 3 fakta a všech sedm jazyků.

### Správní a poštovní údaje
- Archivovaný oficiální seznam České pošty potvrzuje, že pobočka Děčín 5 (40505) sídlila na adrese Lesní cesta 291, Děčín IX-Bynov: https://www.ceskaposta.cz/oteviraci-doby-provozoven-2020/#page=3
- Děčínský deník dne 30. 6. 2023 potvrdil zrušení pobočky Děčín 5 k 1. 7. 2023: https://decinsky.denik.cz/zpravy_region/zrusene-pobocky-posty-na-decinsku-v-zelenicich-vilsnici-a-v-bynove.html
- Top-level district byl již Děčín IX-Bynov; chybějící content.district byl synchronizován na Děčín IX-Bynov a district_type nastaven na municipal_part. city Děčín, okres Děčín a kraj Ústecký kraj jsou správné. Neexistující přepážka ani access_point nebyly doplňovány; access_point zůstává null.
- RÚIAN inventář pro přesné PSČ 40505 uvádí 437 adresních míst v částech Děčín IX-Bynov a Děčín XX-Nová Ves; všechna tři fakta se vztahují k těmto dvěma ověřeným částem.

### Obsahové a překladové opravy
- **fact_003 — kostel Jména Panny Marie:** zpřesněna chronologie. Projektování začalo v květnu 1932, základní kámen byl položen 1. 8. 1932 a kostel byl dokončen a vysvěcen 30. 7. 1933. Původní formulace mohla nesprávně vyvolat dojem, že celý vznik stavby spadá až do roku 1933. Opraven český master a všech šest cizojazyčných překladů podle oficiální farní stránky.
- **fact_001:** v překladech doplněna důležitá návaznost po roce 1628 — odchod protestantských Bünauů a přechod panství k rodu Thunů.
- **fact_002:** v překladech doplněno správní období 1850–1909, kdy Bynov náležel k obci Bělá; následovala samostatnost od roku 1909 a integrace do Děčína v roce 1950. Český master zůstal beze změny.
- Žádný nový fakt nebyl přidán; ID, pořadí faktů a lokace zůstaly zachovány.

### Závěrečný read-back 40505
- 3 fakta; všech 7 jazyků má 3/3 odpovídajících faktů.
- 0 null položek v překladových polích; 0 prázdných title/text; 0 duplicitních ID.
- 0 chybějících nebo nadbytečných překladových ID; 0 rozdílů facts vs translations.cs.
- 0 českých master textů pod 350 znaků.
- 0 neplatných category, map_category, location.type nebo location.accuracy.
- 0 chybějících vazeb fact.sources / location.source do root content.sources; 0 null faktových poloh.
- status='validated', data_version=1, ID 9486 zachováno.
- **40505 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40701**.

Žádná publikace, V5, záloha, read-only lock, změna životního cyklu ani Neon import nebyly provedeny.


## 15. Obsahový a správní audit PSČ 40701 — 2026-12-01

**40701 / Supabase ID 9487 je uzavřeno jako PASS.** Záznam obsahuje 4 fakta a všech sedm jazyků.

### Správní a poštovní údaje
- Aktuální oficiální detail České pošty potvrzuje aktivní pobočku Jílové u Děčína, 40701, na adrese Mírové náměstí 295, Jílové: https://www.postaonline.cz/detail-pobocky/-/pobocky/detail/40701
- RÚIAN inventář uvádí 838 adresních míst v místních částech Jílové a Kamenná. Pobočka je v místní části Jílové.
- Sjednocen content.district s top-level district na Jílové a district_type nastaven na municipal_part. Okres Děčín a Ústecký kraj jsou správné.
- Reprezentativní bod Mírové náměstí 280 zůstává centrálním orientačním bodem (radnice), nikoli adresou pošty. Přesné souřadnice vchodu pobočky nebyly nezávisle ověřeny, proto access_point zůstává null.

### Obsahové a překladové opravy
- **fact_001 — zámek Jílové:** upřesněna nejistota vztahu vodního hradu z roku 1370 ke starší tvrzi; opraven konec pobytu Thunů v Jílovém na jaro 1946 (ne 1945); zpřesněno poškození zámku leteckým bombardováním 19. 4. 1945, jehož cílem bylo nádraží; doplněna doložená poválečná konfiskace a využití objektu jako dětského domova a zemědělského učiliště. Všech 7 jazyků aktualizováno.
- **fact_002 — kostel Nejsvětější Trojice:** odstraněna zmínka o požáru z názvu i textu v souladu s obsahovým přáním uživatele; zachována doložená přestavba z roku 1859 a její architektonický výsledek. Všech 7 jazyků aktualizováno.
- **fact_003 — Kozí dráha:** opraveno „slavnostní otevření“ na zahájení provozu 2. 10. 1871; upřesněn současný turistický provoz: návrat Děčín–Telnice v roce 2022, prodloužení linky T11 do Krupky města na podzim 2024, Jílové leží na současné trase a úsek za Krupkou směrem k Jeníkovu-Oldřichovu zůstává mimo provoz. Všech 7 jazyků aktualizováno podle dopravce a Ústeckého kraje.
- **fact_004 — Jahnstein a doktor Prokop:** zpřesněn název a popis obou pomníků, obnova Jahnsteinu v roce 2015 a návrat původní dedikace kamene Dr. Prokopa v roce 2016. Doplněny primární městské zdroje a všech 7 jazyků sémanticky aktualizováno.
- Žádné nové fakty ani souřadnice nebyly přidány nebo změněny; existující přibližná lokalizace fact_004 zůstala zachována.

### Závěrečný read-back 40701
- 4 fakta; všech 7 jazyků má 4/4 odpovídajících faktů.
- 0 null překladových položek; 0 prázdných title/text; 0 duplicitních fact ID; 0 chybějících nebo nadbytečných překladových ID.
- 0 rozdílů facts vs translations.cs; 0 českých master textů pod 350 znaků.
- 0 neplatných category, map_category, location.type nebo location.accuracy.
- 0 chybějících vazeb fact.sources / location.source do root content.sources; 0 null faktových poloh.
- 0 duplicitních root source URL; 0 zmínek o požáru v obsahu faktů.
- status='validated', data_version=1, ID 9487 zachováno.
- **40701 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40702**.

Žádná publikace, V5, záloha, read-only lock, změna životního cyklu ani Neon import nebyly provedeny.


## 16. Obsahový a správní audit PSČ 40702 — 2026-12-01

**40702 / Supabase ID 9488 je uzavřeno jako PASS.** Po obsahové revizi zůstává jeden relevantní fakt v sedmi jazycích.

### Správní a poštovní údaje
- Oficiální detail České pošty potvrzuje, že aktivní doručovací pobočka pro Jílové u Děčína sídlí na Mírovém náměstí 295 v místní části Jílové: https://www.postaonline.cz/detail-pobocky/-/pobocky/detail/40701
- RÚIAN inventář pro 40702 uvádí 157 adresních míst v částech Modrá a Kamenec. Samostatná pobočka v Modré není doložena.
- Protože doručovací pošta fyzicky sídlí v místní části Jílové, byl top-level district opraven z Modré na Jílové a content.district synchronizován na Jílové; district_type='municipal_part'. Reprezentativní bod Modrá zůstává zachován jako orientační bod obsluhovaného území. access_point zůstává null.

### Obsahová revize
- **fact_001 — Modrá a Kamenec:** lokální historie obou sídel zůstala zachována. Priorita byla snížena z A na D, protože jde o lokální historický příběh, nikoli o hlavní turistickou atrakci; map_category byla změněna z historic_city na local_culture.
- **fact_002 — zanikající hřbitov v Modré:** odstraněn ze všech sedmi jazyků. Šlo o opuštěný běžný hřbitov bez doložené mimořádné památkové hodnoty, významných hrobů nebo návštěvnického využití; jeho zařazení proto odporovalo CONTENT_STANDARD.md. Odstraněna i jeho nepoužívaná zdrojová vazba z root content.sources.
- Žádné souřadnice nebyly měněny. Reprezentativní poloha Modré zůstává označena jako area_representative.

### Závěrečný read-back 40702
- 1 fakt; všech 7 jazyků má 1/1 odpovídající fakt.
- 0 null překladových položek; 0 prázdných title/text; 0 duplicitních ID; 0 chybějících překladových ID.
- 0 rozdílů facts vs translations.cs; 0 českých master textů pod 350 znaků.
- 0 neplatných category, map_category, priority, location.type nebo location.accuracy.
- 0 chybějících vazeb fact.sources / location.source do root content.sources; 0 null faktových poloh; 0 duplicitních root source URL.
- status='validated', data_version=1, ID 9488 zachováno.
- **40702 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40703**.

Žádná publikace, V5, záloha, read-only lock, změna životního cyklu ani Neon import nebyly provedeny.


## 17. Obsahový a správní audit PSČ 40703 — 2026-12-01

**40703 / Supabase ID 9489 je uzavřeno jako PASS.** Záznam obsahuje 3 fakta a všech sedm jazyků.

### Správní a poštovní údaje
- Oficiální detail České pošty potvrzuje Poštu Partner Balíkovna 40703 na adrese Dobkovice 123, Dobkovice: https://www.postaonline.cz/detail-pobocky/-/pobocky/detail/40703
- RÚIAN inventář uvádí 193 adresních míst v obcích Dobkovice a Malšovice a místních částech Choratice, Dobkovice a Malšovice.
- Opraven top-level district z Choratice na Dobkovice a synchronizován content.district; district_type='municipal_part'. Místní část Choratice zůstává součástí obsahového rozsahu a faktu fact_003, ale není sídlem pošty.
- Reprezentativní bod Dobkovice 123 odpovídá lokalizaci pobočky; přesný vstupní bod nebyl nezávisle ověřen, access_point zůstává null.

### Obsahová a překladová revize
- **fact_001 — průmyslová historie Dobkovic:** priorita snížena z A na D; jde o významný lokální příběh průmyslového rozvoje, nikoli mimořádnou turistickou atrakci. Mapová kategorie technical_heritage zůstala.
- **fact_002 — kostel sv. Prokopa:** opraveno místní určení v názvu i všech jazycích — kostel stojí v Javorech, místní části Malšovic, nikoli přímo v centru Malšovic. Priorita snížena z A na B; lokalizace a zdroje zůstaly zachovány.
- **fact_003 — Choratice:** priorita snížena z B na D jako lokální správně-historický příběh; map_category změněna z historic_city na local_culture, protože nejde o historické městské centrum.
- Žádný fakt nebyl přidán ani odstraněn; souřadnice nebyly měněny.

### Závěrečný read-back 40703
- 3 fakta; všech 7 jazyků má 3/3 odpovídajících faktů.
- 0 null překladových položek; 0 prázdných title/text; 0 duplicitních fact ID; 0 chybějících nebo nadbytečných překladových ID.
- 0 rozdílů facts vs translations.cs; 0 českých master textů pod 350 znaků.
- 0 neplatných category, map_category, priority, location.type nebo location.accuracy.
- 0 chybějících vazeb fact.sources / location.source do root content.sources; 0 null faktových poloh; 0 duplicitních root source URL.
- status='validated', data_version=1, ID 9489 zachováno.
- **40703 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40711**.

Žádná publikace, V5, záloha, read-only lock, změna životního cyklu ani Neon import nebyly provedeny.


## 18. Obsahový a správní audit PSČ 40711 — 2026-12-01

**40711 / Supabase ID 9490 je uzavřeno jako PASS.** Záznam obsahuje 3 fakta a všech sedm jazyků.

### Správní a poštovní údaje
- Oficiální detail České pošty potvrzuje aktivní poštu Děčín 9 na adrese Studniční 414, Děčín XXXII-Boletice nad Labem.
- Top-level district byl již Děčín XXXII-Boletice nad Labem; content.district byl synchronizován na stejnou místní část a district_type nastaven na municipal_part.
- Reprezentativní bod odpovídá adrese pobočky; přesné souřadnice vstupního bodu nebyly nezávisle ověřeny, access_point zůstává null.

### Obsahová a překladová revize
- **fact_001 — historie Boletic:** priorita snížena z A na B jako významný lokální příběh průmyslového rozvoje.
- **fact_002 — Haardtova vila:** upřesněno, že od října 1947 zde nejprve sídlil Domov mladých pro učně z nebočadské přádelny vlny; teprve později se objekt stal součástí školského a výchovného zařízení. Všech 7 jazyků aktualizováno podle oficiální historie Výchovného ústavu Boletice.
- **fact_003 — boletické komíny:** odstraněn nedokončený název „Hermann Eh…“; druhý komín je popsán jako bývalý komín chemické továrny, zkrácený na 26 metrů a přestavěný na funkční vodojem. Doplněny přesné zdroje KODA a aktuálního sortimentu Chemotexu. Všech 7 jazyků aktualizováno.
- Priority všech tří faktů sníženy z A na B. Souřadnice a ID faktů zůstaly beze změny.

### Závěrečný read-back 40711
- 3 fakta; všech 7 jazyků má 3/3 odpovídajících faktů.
- 0 null překladových položek; 0 prázdných title/text; 0 duplicitních fact ID; 0 chybějících nebo nadbytečných překladových ID.
- 0 rozdílů facts vs translations.cs; 0 českých master textů pod 350 znaků.
- 0 neplatných category, map_category, priority, location.type nebo location.accuracy.
- 0 chybějících vazeb fact.sources / location.source do root content.sources; 0 null faktových poloh; 0 duplicitních root source URL.
- 0 výskytů nedokončeného názvu „Hermann Eh…“ v překladech; všech 7 překladů fact_002 zachovává rok 1947 a všech 7 překladů fact_003 údaj o 26m vodojemu.
- status='validated', data_version=1, ID 9490 zachováno.
- **40711 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40713**.

Žádná publikace, V5, záloha, read-only lock, změna životního cyklu ani Neon import nebyly provedeny.


## 19. Obsahový a správní audit PSČ 40713 — 2026-12-01

**40713 / Supabase ID 9491 je uzavřeno jako PASS.** Záznam obsahuje 4 fakta a všech sedm jazyků.

### Správní a poštovní údaje
- Aktuální oficiální detail České pošty potvrzuje Poštu Partner Balíkovna 40713 na adrese Ludvíkovice 71, Ludvíkovice: https://www.postaonline.cz/detail-pobocky/-/pobocky/detail/40713
- RÚIAN inventář uvádí 428 adresních míst v obcích Kámen a Ludvíkovice a místních částech Kámen a Ludvíkovice.
- Opraveny top-level city a municipality z Kámen na Ludvíkovice, protože právě v Ludvíkovicích fyzicky sídlí doručovací pošta. District je null, neboť obec Ludvíkovice má jedinou místní část; Kámen je samostatná obec v územním rozsahu PSČ, nikoli část Ludvíkovic.
- content.city již uváděl Ludvíkovice; top-level údaje jsou nyní synchronizovány. Reprezentativní bod Ludvíkovice 71 zůstává, access_point zůstává null.

### Obsahová a překladová revize
- **fact_001 — Ludvíkovice:** priorita snížena z A na B; zachována historie obce a zbytky tvrze nad Loubským potokem.
- **fact_002 — Kudlichův pomník:** priorita snížena z A na B jako významná regionální památka, nikoli celostátní highlight.
- **fact_003 — Kámen / Heidenstein:** priorita snížena z A na B, map_category změněna z historic_city na local_culture. Titulek byl zpřesněn: osada založená Thuny a tvrz doložená od 16. století; již netvrdí, že osada vznikla na místě staršího panského sídla, což NPÚ nepovažuje za spolehlivě doložené. Všech 7 jazyků aktualizováno.
- **fact_004 — Slunečná brána:** zachován již dříve opravený název a poloha 50.8096081, 14.2570342 podle Mapy.com; žádná změna souřadnic.
- Žádný fakt nebyl přidán ani odstraněn.

### Závěrečný read-back 40713
- 4 fakta; všech 7 jazyků má 4/4 odpovídajících faktů.
- 0 null překladových položek; 0 prázdných title/text; 0 duplicitních fact ID; 0 chybějících nebo nadbytečných překladových ID.
- 0 rozdílů facts vs translations.cs; 0 českých master textů pod 350 znaků.
- 0 neplatných category, map_category, priority, location.type nebo location.accuracy.
- 0 chybějících vazeb fact.sources / location.source do root content.sources; 0 null faktových poloh; 0 duplicitních root source URL.
- status='validated', data_version=1, ID 9491 zachováno.
- **40713 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40714**.

Žádná publikace, V5, záloha, read-only lock, změna životního cyklu ani Neon import nebyly provedeny.


## 20. Obsahový a správní audit PSČ 40714 — 2026-12-01

**40714 / Supabase ID 9492 je uzavřeno jako PASS.** Záznam obsahuje 5 faktů a všech sedm jazyků.

### Správní a poštovní údaje
- Oficiální detail České pošty potvrzuje pobočku Arnoltice u Děčína na adrese Arnoltice 34.
- RÚIAN inventář uvádí jedinou obec Arnoltice a jedinou místní část Arnoltice. District proto zůstává null; nejde o samostatnou městskou část uvnitř větší obce.
- Top-level a content údaje jsou nyní konzistentní; district_type zůstává null. Přesná poloha vstupních dveří nebyla nezávisle ověřena, access_point zůstává null.

### Obsahová a překladová revize
- **fact_001 — kostel Nanebevzetí Panny Marie:** název i text byly zaměřeny na barokní areál a křížovou cestu; událost požáru byla odstraněna z názvu i textu v souladu s přáním uživatele. Zachovány stavební roky 1757–1758, čtrnáct zastavení, znovuotevření 1907 a obnova 1959. Všech 7 jazyků aktualizováno.
- Priority faktů fact_001, fact_002, fact_003 a fact_005 sníženy z A na B; jde o významné místní památky, nikoli celostátní highlighty. Fact_004 již měl prioritu B.
- Žádný fakt nebyl přidán ani odstraněn; mapové kategorie a souřadnice zůstaly zachovány.

### Závěrečný read-back 40714
- 5 faktů; všech 7 jazyků má 5/5 odpovídajících faktů.
- 0 null překladových položek; 0 prázdných title/text; 0 duplicitních fact ID; 0 chybějících nebo nadbytečných překladových ID.
- 0 rozdílů facts vs translations.cs; 0 českých master textů pod 350 znaků.
- 0 neplatných category, map_category, priority, location.type nebo location.accuracy.
- 0 chybějících vazeb fact.sources / location.source do root content.sources; 0 null faktových poloh; 0 duplicitních root source URL.
- 0 zmínek o požáru v názvech a textech faktů.
- status='validated', data_version=1, ID 9492 zachováno.
- **40714 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40715**.

Žádná publikace, V5, záloha, read-only lock, změna životního cyklu ani Neon import nebyly provedeny.


## 21. Obsahový a správní audit PSČ 40715 — 2026-12-01

**40715 / Supabase ID 9493 je uzavřeno jako PASS.** Záznam obsahuje 5 faktů a všech sedm jazyků.

### Správní a poštovní údaje
- Obec Srbská Kamenice provozuje Poštu Partner na adrese Srbská Kamenice 54.
- RÚIAN pro 40715 uvádí jedinou obec a jedinou místní část Srbská Kamenice. Top-level district i content.district proto zůstávají null; district_type není vyplněn.
- Reprezentativní bod vychází z definičního bodu adresního místa; přesná poloha vstupních dveří nebyla nezávisle ověřena, access_point zůstává null.

### Obsahová a překladová revize
- **fact_001 — katastrofa letu JAT 367:** titulek již netvrdí sporný pád z deseti kilometrů; nově uvádí Vesnu Vulović jako jedinou přeživší. Text výslovně připisuje výbuch nálože tehdejšímu vyšetřování. Všech 7 jazyků aktualizováno.
- **fact_002 — kostel sv. Václava:** překlady doplněny o detail, že rokokový oltář byl pro chrám příliš vysoký a jeho nástavec se Svatým Duchem byl umístěn nad sakristii.
- **fact_003 — skalní reliéf Korunování Panny Marie:** map_category změněna z religious_site na historical_monument, protože jde o samostatný skalní reliéf, nikoli kostel či sakrální areál.
- Priority fact_002, fact_003 a fact_004 sníženy z A na B jako významné místní památky a přírodní lokalita. Fact_001 zůstává A vzhledem k mezinárodnímu historickému významu události.
- Žádný fakt nebyl přidán ani odstraněn; souřadnice zůstaly beze změny.

### Závěrečný read-back 40715
- 5 faktů; všech 7 jazyků má 5/5 odpovídajících faktů.
- 0 null překladových položek; 0 prázdných title/text; 0 duplicitních fact ID; 0 chybějících nebo nadbytečných překladových ID.
- 0 rozdílů facts vs translations.cs; 0 českých master textů pod 350 znaků.
- 0 neplatných category, map_category, priority, location.type nebo location.accuracy.
- 0 chybějících vazeb fact.sources / location.source do root content.sources; 0 null faktových poloh; 0 duplicitních root source URL.
- 0 zmínek o požáru v názvech a textech faktů; 0 výskytů sporného „pádu z deseti kilometrů“ v titulcích.
- status='validated', data_version=1, ID 9493 zachováno.
- **40715 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40716**.

Žádná publikace, V5, záloha, read-only lock, změna životního cyklu ani Neon import nebyly provedeny.


## 22. Obsahový a správní audit PSČ 40716 — 2026-12-01

**40716 / Supabase ID 9494 je uzavřeno jako PASS.** Záznam obsahuje 7 faktů a všech sedm jazyků.

### Správní a poštovní údaje
- Pošta Partner Jetřichovice sídlí na adrese č.p. 24.
- RÚIAN vymezuje obec Jetřichovice se čtyřmi místními částmi: Jetřichovice, Rynartice, Všemily a Vysoká Lípa.
- Protože pošta fyzicky sídlí v místní části Jetřichovice, byl content.district sjednocen s top-level district na Jetřichovice a district_type nastaven na municipal_part.
- Reprezentativní bod zůstává centrem obce; přesná poloha vstupních dveří pošty nebyla nezávisle ověřena, access_point zůstává null.

### Obsahová a překladová revize
- **fact_004 — historie Jetřichovic:** map_category změněna z historic_city na local_culture, protože jde o historii obce a její místní identity, nikoli o souvislé historické městské centrum. Doplněny regionální zdroje k obchodní cestě, lázním a událostem roku 1778.
- **fact_006 — dětská ozdravovna:** zpřesněno, že podnět vzešel od místních německých sociálních demokratů, ale stavbu v letech 1926–1927 zajistilo děčínské okresní zastupitelstvo. Masaryk se zúčastnil otevření, nebyl však zakladatelem ani přímým investorem. Doplněno současné využití areálu pro kempování a ubytování podle aktuálního webu provozovatele.
- **fact_007 — kříž Johanky Michelové:** titulek zjemněn na památku rodinné tragédie z roku 1819; priorita snížena z B na D jako drobná lokální památka s historickým příběhem. Doplněn oficiální zdroj města Děčín.
- Zdroje fact_004, fact_006 a fact_007 byly rozšířeny; zachovány dřívější relevantní zdroje. Root source URL deduplikovány.
- Žádný fakt nebyl přidán ani odstraněn; souřadnice faktů nebyly měněny. Access_point byl opraven na aktuální pobočku.

### Závěrečný read-back 40716
- 7 faktů; všech 7 jazyků má 7/7 odpovídajících faktů.
- 0 null překladových položek; 0 prázdných title/text; 0 duplicitních fact ID; 0 chybějících nebo nadbytečných překladových ID.
- 0 rozdílů facts vs translations.cs; 0 českých master textů pod 350 znaků.
- 0 neplatných category, map_category, priority, location.type nebo location.accuracy.
- 0 chybějících vazeb fact.sources / location.source do root content.sources; 0 null faktových poloh; 0 duplicitních root source URL.
- status='validated', data_version=1, ID 9494 zachováno.
- **40716 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40717**.

Žádná publikace, V5, záloha, read-only lock, změna životního cyklu ani Neon import nebyly provedeny.


## 23. Obsahový a správní audit PSČ 40717 — 2026-12-01

**40717 / Supabase ID 9495 je uzavřeno jako PASS.** Záznam obsahuje 8 faktů a všech sedm jazyků.

### Správní a poštovní údaje
- Česká pošta eviduje pobočku Hřensko na adrese Hřensko 71, PSČ 40717.
- RÚIAN inventář uvádí 114 adresních míst v místní části Hřensko; druhá místní část obce, Mezná, patří do jiného poštovního rozsahu.
- content.district byl sjednocen s top-level district na Hřensko a district_type nastaven na municipal_part.
- Přesná poloha vstupních dveří pobočky nebyla nezávisle ověřena, access_point zůstává null.

### Obsahová a překladová revize
- **fact_003 — Edmundova soutěska:** doplněno, že plavba byla znovu obnovena v červnu 2026 a provoz je sezonní; všech 7 jazyků aktualizováno. Text neuvádí požár jako samostatné téma.
- **fact_004 — historie Hřenska:** priorita snížena z A na B a map_category změněna z historic_city na local_culture; jde o historii obce a její říční a obchodní identitu, nikoli historické městské centrum.
- **fact_005 — kostel sv. Jana Nepomuckého:** priorita snížena z A na B jako významná místní sakrální památka.
- **fact_006 — Clarova hrobka a Hiebelova kaple:** titulek a text přepracovány tak, aby hlavními tématy byly dvě konkrétní památky, nikoli běžný hřbitov. map_category nastavena na historical_monument a location.type na historic_monument.
- **fact_007 — acetylénová plynárna:** titulek nově zdůrazňuje technickou památku před elektrifikací; místní pověst zůstává v textu výslovně označena jako legenda, nikoli ověřený historický záznam.
- **fact_008 — válečná výroba:** opraven rok přeměny textilní továrny na pobočný provoz letecké výroby na 1939; map_category změněna na local_culture, protože jde o lokální historický příběh bez přesně identifikovaného dochovaného objektu.
- Žádný fakt nebyl přidán ani odstraněn; žádné souřadnice nebyly měněny.

### Závěrečný read-back 40717
- 8 faktů; všech 7 jazyků má 8/8 odpovídajících faktů.
- 0 null překladových položek; 0 prázdných title/text; 0 duplicitních fact ID; 0 chybějících nebo nadbytečných překladových ID.
- 0 rozdílů facts vs translations.cs; 0 českých master textů pod 350 znaků.
- 0 neplatných category, map_category, priority, location.type nebo location.accuracy.
- 0 chybějících vazeb fact.sources / location.source do root content.sources; 0 null faktových poloh; 0 duplicitních root source URL.
- 0 zmínek o požáru v názvech a textech faktů.
- status='validated', data_version=1, ID 9495 zachováno.
- **40717 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40721**.

Žádná publikace, V5, záloha, read-only lock, změna životního cyklu ani Neon import nebyly provedeny.


## 24. Obsahový a správní audit PSČ 40721 — 2026-12-01

**40721 / Supabase ID 9496 je uzavřeno jako PASS.** Záznam obsahuje 10 faktů a všech sedm jazyků.

### Správní a poštovní údaje
- Oficiální detail České pošty potvrzuje Balíkovnu Česká Kamenice na adrese Kostelní 138.
- ČSÚ iRSO pro adresní místo Kostelní 138 potvrzuje místní část Česká Kamenice, nikoli Dolní Kamenice. Top-level district byl proto opraven z Dolní Kamenice na Česká Kamenice; content.district je synchronizován a district_type nastaven na municipal_part.
- RÚIAN inventář uvádí 1 061 adresních míst v částech Česká Kamenice, Dolní Kamenice a Horní Kamenice. Reprezentativní bod Městského úřadu zůstává v části Česká Kamenice; přesný vstupní bod pošty nebyl nezávisle ověřen, access_point zůstává null.

### Obsahová a překladová revize
- **fact_002 — zámek:** opraven chybný titulek, který uváděl Salhauseny; nově správně vyzdvihuje Vartenberky a Kinské a vazbu Viléma Kinského na Valdštejna. Všech 7 jazyků aktualizováno.
- **fact_003 — kostel sv. Jakuba:** odstraněna zmínka o požáru; text zachovává středověké počátky, obrannou funkci věže a krytou chodbu k zámku. Priorita snížena z A na B.
- **fact_005 — náměstí a radnice:** titulek i text přepracovány na historické jádro města, bez požáru jako tématu; zachovány středověké kořeny, přestavba radnice v roce 1591 a ocenění Historické město roku 2005.
- **fact_006 — Preidlova přádelna:** odstraněna zmínka o požáru; zachována historie mlýna, brusírny skla, přádelny od roku 1863 a Preidlovo mecenášství. Priorita snížena z A na B.
- **fact_008 — laténská spona:** priorita snížena z A na B jako významný regionální archeologický nález, nikoli samostatný celostátní highlight.
- Ostatní fakta a jejich souřadnice zůstaly beze změny. Všech sedm jazyků bylo kontrolováno; požáry nejsou tématem žádného faktu.

### Závěrečný read-back 40721
- 10 faktů; všech 7 jazyků má 10/10 odpovídajících faktů.
- 0 null překladových položek; 0 prázdných title/text; 0 duplicitních fact ID; 0 chybějících nebo nadbytečných překladových ID.
- 0 rozdílů facts vs translations.cs; 0 českých master textů pod 350 znaků.
- 0 neplatných category, map_category, priority, location.type nebo location.accuracy.
- 0 chybějících vazeb fact.sources / location.source do root content.sources; 0 null faktových poloh; 0 duplicitních root source URL.
- 0 zmínek o požáru v názvech a textech všech jazyků.
- status='validated', data_version=1, ID 9496 zachováno.
- **40721 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40722**.

Žádná publikace, V5, záloha, read-only lock, změna životního cyklu ani Neon import nebyly provedeny.


## 25. Obsahový a správní audit PSČ 40722 — 2026-12-01

**40722 / Supabase ID 9497 je uzavřeno jako PASS.** Záznam obsahuje 10 faktů a všech sedm jazyků.

### Správní a poštovní údaje
- Oficiální detail České pošty potvrzuje pobočku Benešov nad Ploučnicí na adrese Mírové náměstí 1.
- RÚIAN inventář uvádí 823 adresních míst v místní části Benešov nad Ploučnicí; Ovesná patří do PSČ 40502.
- content.district byl sjednocen s top-level district na Benešov nad Ploučnicí a district_type nastaven na municipal_part. Reprezentativní bod Městského úřadu i pobočka leží v této místní části; access_point zůstává null.

### Obsahová a překladová revize
- **fact_002 — kostel Narození Panny Marie:** odstraněna zmínka o vypálení původního dřevěného kostela; zachována datace 1352 a 1483–1557, obranná věž, Salhausenská kaple a umělecká výbava.
- **fact_006 — Mírové náměstí:** titulek i text přepracovány na Mariánský sloup, radnici a historické jádro města. Odstraněny všechny zmínky o požárech; zachovány městská práva, sloup z roku 1740, vývoj radnice a městský celek.
- **fact_007 — Mattauschova přádelna** a **fact_008 — papírna a vodní elektrárna:** priority sníženy z A na B jako významné lokální technické a průmyslové dědictví.
- Žádný fakt nebyl přidán ani odstraněn; žádné souřadnice nebyly měněny.

### Závěrečný read-back 40722
- 10 faktů; všech 7 jazyků má 10/10 odpovídajících faktů.
- 0 null překladových položek; 0 prázdných title/text; 0 duplicitních fact ID; 0 chybějících nebo nadbytečných překladových ID.
- 0 rozdílů facts vs translations.cs; 0 českých master textů pod 350 znaků.
- 0 neplatných category, map_category, priority, location.type nebo location.accuracy.
- 0 chybějících vazeb fact.sources / location.source do root content.sources; 0 null faktových poloh; 0 duplicitních root source URL.
- 0 zmínek o požáru v názvech a textech všech jazyků.
- status='validated', data_version=1, ID 9497 zachováno.
- **40722 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40723**.

Žádná publikace, V5, záloha, read-only lock, změna životního cyklu ani Neon import nebyly provedeny.


## 26. Obsahový a správní audit PSČ 40723 — 2026-12-01

**40723 / Supabase ID 9498 je uzavřeno jako PASS.** Záznam obsahuje 4 fakta a všech sedm jazyků.

### Správní a poštovní údaje
- Pošta Partner Františkov nad Ploučnicí sídlí na adrese č.p. 79.
- RÚIAN inventář uvádí 129 adresních míst v místní části Františkov nad Ploučnicí; Oldřichov je zde vedeno jako ZSJ. Mlatce je samostatná část obce přiřazená k PSČ 40502 a do 40723 nepatří.
- content.district byl sjednocen s top-level district na Františkov nad Ploučnicí a district_type nastaven na municipal_part. Reprezentativní bod obecního úřadu odpovídá adrese č.p. 79; access_point zůstává null.

### Obsahová a překladová revize
- **fact_001 — hrad Ostrý:** titulek i text přepracovány na královskou pevnost a sídlo Vartenberků; odstraněna zmínka o vypálení hradu. Zachovány první zmínka 1268, královský majetek, obléhání roku 1445 a stav pustého hradu roku 1515.
- **fact_002 — Terezínské údolí:** priorita snížena z A na B jako významné lokální průmyslové dědictví.
- **fact_004 — poplužní dvůr Ostrý:** titulek i text přepracovány na panský dvůr a pozdější výletní hostinec; odstraněna zmínka o požáru. Zachovány vznik roku 1589, přestavba stáje na hostinec roku 1929 a zánik po roce 1945.
- Žádný fakt nebyl přidán ani odstraněn; žádné souřadnice nebyly měněny.

### Závěrečný read-back 40723
- 4 fakta; všech 7 jazyků má 4/4 odpovídajících faktů.
- 0 null překladových položek; 0 prázdných title/text; 0 duplicitních fact ID; 0 chybějících nebo nadbytečných překladových ID.
- 0 rozdílů facts vs translations.cs; 0 českých master textů pod 350 znaků.
- 0 neplatných category, map_category, priority, location.type nebo location.accuracy.
- 0 chybějících vazeb fact.sources / location.source do root content.sources; 0 null faktových poloh; 0 duplicitních root source URL.
- Jazykově specifická kontrola výslovných výrazů pro požár/vypálení: 0 nálezů ve všech sedmi jazycích.
- status='validated', data_version=1, ID 9498 zachováno.
- **40723 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40724**.

Žádná publikace, V5, záloha, read-only lock, změna životního cyklu ani Neon import nebyly provedeny.


## 27. Obsahový a správní audit PSČ 40724 — 2026-12-01

**40724 / Supabase ID 9499 je uzavřeno jako PASS.** Záznam obsahuje 6 faktů a všech sedm jazyků.

### Správní a poštovní údaje
- Pošta Partner Valkeřice sídlí na adrese Valkeřice 207; řídící poštou je Ústí nad Labem 1.
- RÚIAN inventář uvádí 236 adresních míst v místní části Valkeřice. Sluková je samostatná část obce přiřazená k PSČ 40502 a do 40724 nepatří.
- content.district byl sjednocen s top-level district na Valkeřice a district_type nastaven na municipal_part. Reprezentativní bod zůstává historickým jádrem Valkeřic; access_point zůstává null.

### Obsahová a překladová revize
- **fact_002 — ztracený obraz sv. Barbory:** priorita snížena z A na B; jde o významný regionální příběh záchrany a znovuobjevení uměleckého díla, nikoli o samostatně přístupnou hlavní atrakci.
- Ostatních pět faktů obsahově zachováno; nebyl přidán ani odstraněn žádný fakt a žádné souřadnice nebyly měněny.
- Záznam neobsahuje samostatné téma požáru; jazykově specifická kontrola výslovných výrazů pro požár/vypálení má 0 nálezů ve všech sedmi jazycích.

### Závěrečný read-back 40724
- 6 faktů; všech 7 jazyků má 6/6 odpovídajících faktů.
- 0 null překladových položek; 0 prázdných title/text; 0 duplicitních fact ID; 0 chybějících nebo nadbytečných překladových ID.
- 0 rozdílů facts vs translations.cs; 0 českých master textů pod 350 znaků.
- 0 neplatných category, map_category, priority, location.type nebo location.accuracy.
- 0 chybějících vazeb fact.sources / location.source do root content.sources; 0 null faktových poloh; 0 duplicitních root source URL.
- status='validated', data_version=1, ID 9499 zachováno.
- **40724 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40725**.

Žádná publikace, V5, záloha, read-only lock, změna životního cyklu ani Neon import nebyly provedeny.


## 28. Obsahový a správní audit PSČ 40725 — 2026-12-01

**40725 / Supabase ID 9500 je uzavřeno jako PASS.** Záznam obsahuje 6 faktů a všech sedm jazyků.

### Správní a poštovní údaje
- Česká pošta eviduje pobočku Verneřice na adrese Českolipská 294.
- ČSÚ iRSO potvrzuje, že Českolipská 294 leží v místní části Verneřice; RÚIAN inventář uvádí 236 adresních míst v této části. Ostatní části obce jsou přiřazeny k jiným PSČ.
- content.district byl sjednocen s top-level district na Verneřice a district_type nastaven na municipal_part. Reprezentativní bod Mírového náměstí zůstává; access_point zůstává null.

### Obsahová a překladová revize
- **fact_001 — kostel sv. Anny:** odstraněny zmínky o požárech z 18. století; zachovány středověké počátky, goticko-renesanční přestavba, věž a přenesené vybavení z okolních zbořených kostelů.
- **fact_004 — Mírové náměstí:** odstraněna zmínka o ochraně před požáry; zachován popis kašny sv. Floriána a empírové terasy. Opravena poloha: adresa nyní odpovídá Mírovému náměstí ve Verneřicích a location.source vede na oficiální katalog NPÚ ke kašně; chybný odkaz na faru ve Valkeřicích byl odstraněn z root sources.
- Doplněn oficiální ČSÚ iRSO zdroj pro adresní místo pošty Českolipská 294.
- **fact_002 — poutní kostel na Božím vrchu:** priorita snížena z A na B jako významné, ale zaniklé lokální poutní místo.
- Žádný fakt nebyl přidán ani odstraněn; žádné souřadnice nebyly měněny.

### Závěrečný read-back 40725
- 6 faktů; všech 7 jazyků má 6/6 odpovídajících faktů.
- 0 null překladových položek; 0 prázdných title/text; 0 duplicitních fact ID; 0 chybějících nebo nadbytečných překladových ID.
- 0 rozdílů facts vs translations.cs; 0 českých master textů pod 350 znaků.
- 0 neplatných category, map_category, priority, location.type nebo location.accuracy.
- 0 chybějících vazeb fact.sources / location.source do root content.sources; 0 null faktových poloh; 0 duplicitních root source URL.
- Jazykově specifická kontrola výslovných výrazů pro požár/vypálení: 0 nálezů ve všech sedmi jazycích.
- status='validated', data_version=1, ID 9500 zachováno.
- **40725 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40729**.

Žádná publikace, V5, záloha, read-only lock, změna životního cyklu ani Neon import nebyly provedeny.


## 29. Obsahový a správní audit PSČ 40729 — 2026-12-01

**40729 / Supabase ID 9501 je uzavřeno jako PASS.** Záznam obsahuje 5 faktů a všech sedm jazyků.

### Správní a poštovní údaje
- Pošta Partner Velká Bukovina sídlí na adrese Velká Bukovina 178.
- RÚIAN inventář uvádí 258 adresních míst v částech Karlovka, Malá Bukovina a Velká Bukovina; adresa pošty je vedena v místní části Velká Bukovina.
- Top-level district i content.district byly nastaveny na Velká Bukovina a district_type na municipal_part. Reprezentativní bod zůstává centrem obce; access_point zůstává null.

### Obsahová a geografická revize
- Priority **fact_001 — tvrz**, **fact_002 — kostel sv. Václava** a **fact_003 — Karlovské rybníky** sníženy z A na B jako významné lokální památky a místa, nikoli hlavní celostátní highlighty.
- **fact_001:** location.source změněn z geotagované fotografie na odborný katalog Archmap.
- **fact_005 — Dub u Franců:** location.source změněn na oficiální obecní územní plán; přesnost polohy snížena z exact na approximate, protože oficiální dokument potvrzuje chráněný strom a parcelu, nikoli přesný bod souřadnic.
- Root sources byly doplněny o územní profil RISY a adresní záznam pro poštu; odstraněn nepoužívaný odkaz na fotografii tvrze. Duplicitní root URL odstraněny.
- Žádný fakt nebyl přidán ani odstraněn; žádné souřadnice nebyly měněny.

### Závěrečný read-back 40729
- 5 faktů; všech 7 jazyků má 5/5 odpovídajících faktů.
- 0 null překladových položek; 0 prázdných title/text; 0 duplicitních fact ID; 0 chybějících nebo nadbytečných překladových ID.
- 0 rozdílů facts vs translations.cs; 0 českých master textů pod 350 znaků.
- 0 neplatných category, map_category, priority, location.type nebo location.accuracy.
- 0 chybějících vazeb fact.sources / location.source do root content.sources; 0 null faktových poloh; 0 duplicitních root source URL.
- status='validated', data_version=1, ID 9501 zachováno.
- **40729 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40741**.

Žádná publikace, V5, záloha, read-only lock, změna životního cyklu ani Neon import nebyly provedeny.


## 30. Obsahový a správní audit PSČ 40741 — 2026-12-01

**40741 / Supabase ID 9502 je uzavřeno jako PASS.** Záznam obsahuje 5 faktů a všech sedm jazyků.

### Správní a poštovní údaje
- Pošta Partner Dobrná sídlí na adrese Dobrná 26.
- RÚIAN inventář uvádí 173 adresních míst v místních částech Dobrná a Brložec; pobočka na adrese Dobrná 26 leží v části Dobrná.
- Top-level district i content.district byly nastaveny na Dobrná a district_type na municipal_part. Reprezentativní bod zůstává centrem obce; access_point zůstává null.

### Obsahová a geografická revize
- **fact_003 — historie Dobrné:** map_category změněna z historic_city na local_culture, protože jde o historii venkovské obce, nikoli historického městského centra.
- **fact_001 — kaple sv. Jana Nepomuckého:** location.source je v root sources i v seznamu zdrojů faktu; doplněna přímá vazba na specializovaný zdroj polohy.
- **fact_005 — venkovské usedlosti:** doplněn location.source do seznamu zdrojů faktu, aby zdroj polohy byl propojen na úrovni faktu i root content.sources.
- Žádný fakt nebyl přidán ani odstraněn; žádné souřadnice nebyly měněny.

### Závěrečný read-back 40741
- 5 faktů; všech 7 jazyků má 5/5 odpovídajících faktů.
- 0 null překladových položek; 0 prázdných title/text; 0 duplicitních fact ID; 0 chybějících nebo nadbytečných překladových ID.
- 0 rozdílů facts vs translations.cs; 0 českých master textů pod 350 znaků.
- 0 neplatných category, map_category, priority, location.type nebo location.accuracy.
- 0 location.source chybějících v fact.sources; 0 chybějících vazeb fact.sources / location.source do root content.sources; 0 null faktových poloh; 0 duplicitních root source URL.
- status='validated', data_version=1, ID 9502 zachováno.
- **40741 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40742**.

Žádná publikace, V5, záloha, read-only lock, změna životního cyklu ani Neon import nebyly provedeny.


## 31. Obsahový a geografický audit PSČ 40742 — 2026-12-01

**40742 / Supabase ID 9503 je uzavřeno jako PASS.** Záznam obsahuje 5 faktů a všech sedm jazyků.

### Správní údaje
- Markvartice jsou v tomto záznamu vedeny jako jednopartová obec; proto zůstává top-level district i content.district null a district_type null. Nejde o chybějící údaj.
- Pošta Partner Markvartice sídlí na adrese Markvartice 280; reprezentativní bod zůstává v obci.

### Obsahová a geografická revize
- **fact_001 — historie Markvartic:** map_category změněna z historic_city na local_culture, protože jde o historii venkovské lánové vsi, nikoli historického městského centra.
- **fact_002 — Červený dvůr:** titulek opraven z „renesanční tvrze“ na přesnější „renesanční sídlo“; priorita snížena z A na B.
- **fact_005 — kamenný most přes Bystrou:** původní pin přebíral polohu Červeného dvora, přestože most stojí pouze těsně vedle něj. Souřadnice nebyly měněny, ale přesnost byla poctivě snížena na area_representative; adresa upravena na „U Červeného dvora, Markvartice“ a location.source převeden na popis mostu na Hrady.cz. Zdroje polohy jsou propojeny i v fact.sources a root content.sources.
- Žádný fakt nebyl přidán ani odstraněn; žádné souřadnice nebyly měněny.

### Závěrečný read-back 40742
- 5 faktů; všech 7 jazyků má 5/5 odpovídajících faktů.
- 0 null překladových položek; 0 prázdných title/text; 0 duplicitních fact ID; 0 chybějících nebo nadbytečných překladových ID.
- 0 rozdílů facts vs translations.cs; 0 českých master textů pod 350 znaků.
- 0 neplatných category, map_category, priority, location.type nebo location.accuracy.
- 0 location.source chybějících v fact.sources; 0 chybějících vazeb fact.sources / location.source do root content.sources; 0 null faktových poloh; 0 duplicitních root source URL.
- status='validated', data_version=1, ID 9503 zachováno.
- **40742 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40744**.

Žádná publikace, V5, záloha, read-only lock, změna životního cyklu ani Neon import nebyly provedeny.


## 32. Obsahový a správní audit PSČ 40744 — 2026-12-01

**40744 / Supabase ID 9504 je uzavřeno jako PASS.** Záznam obsahuje 7 faktů a všech sedm jazyků.

### Správní a poštovní údaje
- Česká pošta eviduje pobočku Chřibská 40744 na adrese Chřibská č.p. 178.
- RÚIAN inventář uvádí 737 adresních míst v obci a čtyřech částech: Chřibská, Dolní Chřibská, Horní Chřibská a Krásné Pole.
- Pobočka i reprezentativní bod kostela sv. Jiří leží v části Chřibská; top-level district i content.district byly nastaveny na Chřibská a district_type na municipal_part. access_point zůstává null.

### Obsahová revize
- Věcný obsah sedmi faktů a všech sedmi jazyků byl zkontrolován. Zvlášť ověřena opatrná formulace data založení sklárny v Horní Chřibské: rok 1414 není prezentován jako jistota, protože odborná studie z roku 2025 upozorňuje, že přesné datum není doloženo.
- U faktů o kostele sv. Jiří, Haenkem, akvaduktu, Marschnerově louce a lidové architektuře byly zkontrolovány zdroje poloh; všech sedm location.source je současně uvedeno v příslušném fact.sources i root content.sources.
- Žádný fakt nebyl přidán ani odstraněn; žádné souřadnice nebyly měněny.

### Závěrečný read-back 40744
- 7 faktů; všech 7 jazyků má 7/7 odpovídajících faktů.
- 0 null překladových položek; 0 prázdných title/text; 0 duplicitních fact ID; 0 chybějících nebo nadbytečných překladových ID.
- 0 rozdílů facts vs translations.cs; 0 českých master textů pod 350 znaků.
- 0 neplatných category, map_category, priority, location.type nebo location.accuracy.
- 0 location.source chybějících v fact.sources; 0 chybějících vazeb fact.sources / location.source do root content.sources; 0 null faktových poloh; 0 duplicitních root source URL.
- status='validated', data_version=1, ID 9504 zachováno.
- **40744 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40745**.

Žádná publikace, V5, záloha, read-only lock, změna životního cyklu ani Neon import nebyly provedeny.


## 33. Obsahový a správní audit PSČ 40745 — 2026-12-01

**40745 / Supabase ID 9505 je uzavřeno jako PASS.** Záznam obsahuje 7 faktů a všech sedm jazyků.

### Správní a poštovní údaje
- Fyzická pobočka Kytlice sídlí na adrese Kytlice č.p. 24; řídící pobočkou je Česká Lípa 1.
- Adresní místo Kytlice 24 je v místní části Kytlice, nikoli Dolní Falknov. Top-level district byl proto opraven na Kytlice, content.district synchronizován a district_type nastaven na municipal_part.
- Ověřený access_point zůstal beze změny.

### Obsahová a geografická revize
- **fact_001 — historie Kytlic a Falknova:** map_category změněna z technical_heritage na local_culture, protože jde o širší historii několika sídel, nikoli jediný technický areál.
- **fact_003 — Mlýny** a **fact_004 — přírodní památka Kytlice:** priority sníženy z A na B jako významné lokální průmyslové a přírodní lokality.
- Location.source u kostela sv. Antonína Paduánského a chráněného domu změněn na oficiální katalog NPÚ; u přírodní památky na oficiální AOPK. U faktu Mlýny byla chybějící vazba location.source doplněna do fact.sources.
- Všech sedm location.source je propojeno v příslušném fact.sources i root content.sources.
- Žádný fakt nebyl přidán ani odstraněn; žádné souřadnice nebyly měněny.

### Závěrečný read-back 40745
- 7 faktů; všech 7 jazyků má 7/7 odpovídajících faktů.
- 0 null překladových položek; 0 prázdných title/text; 0 duplicitních fact ID; 0 chybějících nebo nadbytečných překladových ID.
- 0 rozdílů facts vs translations.cs; 0 českých master textů pod 350 znaků.
- 0 neplatných category, map_category, priority, location.type nebo location.accuracy.
- 0 location.source chybějících v fact.sources; 0 chybějících vazeb fact.sources / location.source do root content.sources; 0 null faktových poloh; 0 duplicitních root source URL.
- status='validated', data_version=1, ID 9505 zachováno.
- **40745 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40746**.

Žádná publikace, V5, záloha, read-only lock, změna životního cyklu ani Neon import nebyly provedeny.


## 34. Obsahový a správní audit PSČ 40746 — 2026-12-01

**40746 / Supabase ID 9506 je uzavřeno jako PASS.** Záznam obsahuje 8 faktů a všech sedm jazyků.

### Správní a poštovní údaje
- Krásná Lípa je v RÚIAN vedena jako jednopartová obec; inventář PSČ 40746 uvádí 870 adresních míst pouze v části obce Krásná Lípa.
- Proto je top-level district i content.district záměrně null a district_type null — nejde o chybějící údaj.
- Fyzická pobočka České pošty je Krásná Lípa u Rumburka na adrese Masarykova 246/6; řídící pošta je Varnsdorf 1. Ověřený access_point zůstal beze změny.

### Obsahová a zdrojová revize
- Location.source u kostela sv. Máří Magdalény a Dittrichova mauzolea změněn na oficiální katalog NPÚ.
- U domu U Frinda, Domu Českého Švýcarska a pivovaru Falkenštejn byly zdroje polohy doplněny do příslušných fact.sources; u Křinického náměstí byl doplněn Mapy.com jako zdroj polohy do fact.sources.
- Vila Eduarda Hielleho a bývalá dílna Čechie–Böhmerland již měly zdroje polohy správně propojené.
- Žádný fakt nebyl přidán ani odstraněn; žádné souřadnice nebyly měněny.

### Závěrečný read-back 40746
- 8 faktů; všech 7 jazyků má 8/8 odpovídajících faktů.
- 0 null překladových položek; 0 prázdných title/text; 0 duplicitních fact ID; 0 chybějících nebo nadbytečných překladových ID.
- 0 rozdílů facts vs translations.cs; 0 českých master textů pod 350 znaků.
- 0 neplatných category, map_category, priority, location.type nebo location.accuracy.
- 0 location.source chybějících v fact.sources; 0 chybějících vazeb fact.sources / location.source do root content.sources; 0 null faktových poloh; 0 duplicitních root source URL.
- status='validated', data_version=1, ID 9506 zachováno.
- **40746 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40747**.

Žádná publikace, V5, záloha, read-only lock, změna životního cyklu ani Neon import nebyly provedeny.


## 35. Obsahový a správní audit PSČ 40747 — 2026-12-01

**40747 / Supabase ID 9507 je uzavřeno jako PASS.** Záznam obsahuje 11 faktů a všech sedm jazyků.

### Správní a poštovní údaje
- PSČ 40747 pokrývá 10 obcí a 37 částí obcí. Pole district ale označuje část obce, ve které fyzicky sídlí obsluhující pošta; proto jsou top-level district i content.district nastaveny na Varnsdorf a district_type na municipal_part.
- Fyzická pobočka pošty je ve Varnsdorfu na adrese T. G. Masaryka 1587. Top-level municipality byla opravena z chybné Dolní Poustevny na Varnsdorf; city Varnsdorf zůstává správně.
- **Opraven access_point:** původní bod ukazoval na bývalou pobočku ve Studánce, nikoli na aktuální Varnsdorf 1. Souřadnice access_point byly opraveny na ověřený adresní bod T. G. Masaryka 1587; access_point_verified=true.

### Obsahová a zdrojová revize
- **fact_005 — nejsevernější bod ČR:** location.source změněn na oficiální obecní PDF Lipoltice, které uvádí souřadnice bodu.
- **fact_006 — Köglerova geologická mapa:** location.source změněn na adresní bod Měšec pro dům č.p. 30 v Zahradách.
- **fact_001, fact_003 a fact_008:** doplněny chybějící vazby location.source do příslušných fact.sources; root content.sources doplněny o dva chybějící adresní zdroje pro Křinické náměstí.
- Všech 11 location.source je propojeno v příslušném fact.sources i root content.sources.
- Žádný fakt nebyl přidán ani odstraněn; žádné souřadnice nebyly měněny.

### Závěrečný read-back 40747
- 11 faktů; všech 7 jazyků má 11/11 odpovídajících faktů.
- 0 null překladových položek; 0 prázdných title/text; 0 duplicitních fact ID; 0 chybějících nebo nadbytečných překladových ID.
- 0 rozdílů facts vs translations.cs; 0 českých master textů pod 350 znaků.
- 0 neplatných category, map_category, priority, location.type nebo location.accuracy.
- 0 location.source chybějících v fact.sources; 0 chybějících vazeb fact.sources / location.source do root content.sources; 0 null faktových poloh; 0 duplicitních root source URL.
- status='validated', data_version=1, ID 9507 zachováno.
- **40747 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40751**.

Žádná publikace, V5, záloha, read-only lock, změna životního cyklu ani Neon import nebyly provedeny.


## 36. Obsahový a správní audit PSČ 40751 — 2026-12-01

**40751 / Supabase ID 9508 je uzavřeno jako PASS.** Záznam obsahuje 4 fakta a všech sedm jazyků.

### Správní a poštovní údaje
- Pošta 40751 je v Rybništi na adrese Rybniště 230; řídící pobočkou je Varnsdorf 40747.
- Obec má také samostatnou část Nová Chřibská, která do PSČ 40751 nepatří. RÚIAN snapshot eviduje 273 adresních míst pouze v části Rybniště.
- Top-level district i content.district byly sjednoceny na Rybniště a district_type nastaven na municipal_part. Ověřený access_point zůstal beze změny.

### Obsahová a zdrojová revize
- **fact_002 — železniční stanice Rybniště:** location.source změněn z obecného wiki záznamu na specializovanou železniční databázi Stellwerke; zdroj byl propojen také v fact.sources.
- Ostatní tři fakty a jejich polohy zůstaly beze změny.
- Žádný fakt nebyl přidán ani odstraněn; žádné souřadnice nebyly měněny.

### Závěrečný read-back 40751
- 4 fakta; všech 7 jazyků má 4/4 odpovídajících faktů.
- 0 null překladových položek; 0 prázdných title/text; 0 duplicitních fact ID; 0 chybějících nebo nadbytečných překladových ID.
- 0 rozdílů facts vs translations.cs; 0 českých master textů pod 350 znaků.
- 0 neplatných category, map_category, priority, location.type nebo location.accuracy.
- 0 location.source chybějících v fact.sources; 0 chybějících vazeb fact.sources / location.source do root content.sources; 0 null faktových poloh; 0 duplicitních root source URL.
- status='validated', data_version=1, ID 9508 zachováno.
- **40751 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40752**.

Žádná publikace, V5, záloha, read-only lock, změna životního cyklu ani Neon import nebyly provedeny.


## 37. Obsahový a poštovní audit PSČ 40752 — 2026-12-01

**40752 / Supabase ID 9509 je uzavřeno jako PASS.** Záznam obsahuje 4 fakta a všech sedm jazyků.

### Správní a poštovní údaje
- PSČ pokrývá dvě části Varnsdorfu: Studánku a Světliny 1.díl. Proto district i content.district zůstávají null a district_type null.
- Původní pobočka Varnsdorf 3 na adrese Studánka 347 byla trvale zrušena 1. 7. 2023. Aktuální poštovní obsluhu zajišťuje Varnsdorf 1 na adrese T. G. Masaryka 1587.
- **Opraven access_point:** souřadnice byly přesunuty z bývalé pobočky ve Studánce na ověřený adresní bod současné pobočky Varnsdorf 1. representative_point zůstává u kostela sv. Františka ve Studánce jako geografický reprezentant poštovního území.

### Obsahová revize
- Věcný obsah všech čtyř faktů a jejich sedmi jazykových verzí byl zkontrolován; fakta zůstala beze změny.
- Location.source všech čtyř faktů je propojeno v příslušném fact.sources i root content.sources.
- Žádné souřadnice faktů nebyly měněny.

### Závěrečný read-back 40752
- 4 fakta; všech 7 jazyků má 4/4 odpovídajících faktů.
- 0 null překladových položek; 0 prázdných title/text; 0 duplicitních fact ID; 0 chybějících nebo nadbytečných překladových ID.
- 0 rozdílů facts vs translations.cs; 0 českých master textů pod 350 znaků.
- 0 neplatných category, map_category, priority, location.type nebo location.accuracy.
- 0 location.source chybějících v fact.sources; 0 chybějících vazeb fact.sources / location.source do root content.sources; 0 null faktových poloh; 0 duplicitních root source URL.
- access_point_verified=true; status='validated', data_version=1, ID 9509 zachováno.
- **40752 PASS — obsah, překlady, správní údaje i aktuální poštovní přístupový bod uzavřeny.** Další PSČ dle sequence: **40753**.

Žádná publikace, V5, záloha, read-only lock, změna životního cyklu ani Neon import nebyly provedeny.


## 38. Obsahový a správní audit PSČ 40753 — 2026-12-01

**40753 / Supabase ID 9510 je uzavřeno jako PASS.** Záznam obsahuje 4 fakta a všech sedm jazyků.

### Správní a poštovní údaje
- Fyzická pobočka 40753 Jiříkov sídlí na adrese Náměstí 464/1 v místní části Starý Jiříkov.
- Top-level district byl opraven z chybného Filipova na Starý Jiříkov, v souladu s content.district; district_type=municipal_part. city i municipality zůstávají Jiříkov.
- access_point zůstává null a access_point_verified=false, protože přesný přístupový bod nebyl nezávisle ověřen.

### Obsahová revize
- Věcný obsah všech čtyř faktů a jejich sedmi jazykových verzí byl zkontrolován; fakta, priority, map_category ani souřadnice nebyly měněny.
- Všechny čtyři location.source jsou propojeny v příslušném fact.sources i root content.sources.

### Závěrečný read-back 40753
- 4 fakta; všech 7 jazyků má 4/4 odpovídajících faktů.
- 0 null překladových položek; 0 prázdných title/text; 0 duplicitních fact ID; 0 chybějících nebo nadbytečných překladových ID.
- 0 rozdílů facts vs translations.cs; 0 českých master textů pod 350 znaků.
- 0 neplatných category, map_category, priority, location.type nebo location.accuracy.
- 0 location.source chybějících v fact.sources; 0 chybějících vazeb fact.sources / location.source do root content.sources; 0 null faktových poloh; 0 duplicitních root source URL.
- status='validated', data_version=1, ID 9510 zachováno.
- **40753 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40755**.

Žádná publikace, V5, záloha, read-only lock, změna životního cyklu ani Neon import nebyly provedeny.


## 39. Obsahový a správní audit PSČ 40755 — 2026-12-01

**40755 / Supabase ID 9511 je uzavřeno jako PASS.** Záznam obsahuje 7 faktů a všech sedm jazyků.

### Správní a poštovní údaje
- Pošta Partner Dolní Podluží sídlí na adrese Dolní Podluží č.p. 6; od 2. 6. 2025 ji provozuje obec, řídící pošta je Varnsdorf 1.
- Dolní Podluží je jednopartová obec, proto je top-level district i content.district záměrně null a district_type null. access_point zůstává null, protože přesný přístupový bod nebyl ověřen.

### Obsahová a zdrojová revize
- **fact_001 — kostel sv. Kateřiny:** odstraněna zmínka o požáru roku 1867; zachován neutrální název kvůli rozporu v zasvěcení mezi obecním webem a NPÚ.
- **fact_001 — kostel**, **fact_003 — hrobka rodiny Brass**, **fact_006 — Pěnkavčí vrch** a **fact_007 — dům spojený s Josefem Ulbrichtem:** location.source převeden na oficiální katalog NPÚ nebo AOPK.
- Žádný fakt nebyl přidán ani odstraněn; žádné souřadnice nebyly měněny.

### Závěrečný read-back 40755
- 7 faktů; všech 7 jazyků má 7/7 odpovídajících faktů.
- 0 null překladových položek; 0 prázdných title/text; 0 duplicitních fact ID; 0 chybějících nebo nadbytečných překladových ID.
- 0 rozdílů facts vs translations.cs; 0 českých master textů pod 350 znaků.
- 0 neplatných category, map_category, priority, location.type nebo location.accuracy.
- 0 location.source chybějících v fact.sources; 0 chybějících vazeb fact.sources / location.source do root content.sources; 0 null faktových poloh; 0 duplicitních root source URL.
- Jazykově specifická kontrola výslovných výrazů pro požár/vypálení: 0 nálezů ve všech sedmi jazycích.
- status='validated', data_version=1, ID 9511 zachováno.
- **40755 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40756**.

Žádná publikace, V5, záloha, read-only lock, změna životního cyklu ani Neon import nebyly provedeny.


## 40. Obsahový a správní audit PSČ 40756 — 2026-12-01

**40756 / Supabase ID 9512 je uzavřeno jako PASS.** Záznam obsahuje 7 faktů a všech sedm jazyků.

### Správní a poštovní údaje
- Pošta 40756 sídlí na adrese Děčínská 103, Jiřetín pod Jedlovou; řídící poštou je Varnsdorf 40747.
- RÚIAN snapshot 2026-10-31 uvádí 403 adresních míst ve třech částech obce: Jiřetín pod Jedlovou, Lesné a Rozhled.
- Fyzická pobočka leží v části Jiřetín pod Jedlovou; top-level district i content.district byly sjednoceny na Jiřetín pod Jedlovou a district_type na municipal_part. access_point zůstává null, protože přesný vstupní bod nebyl nezávisle ověřen.

### Obsahová revize
- Věcný obsah sedmi faktů a všech sedmi jazykových verzí byl zkontrolován. Fakta, priority, map_category ani souřadnice nebyly měněny.
- Všech sedm location.source je propojeno v příslušném fact.sources i root content.sources.

### Závěrečný read-back 40756
- 7 faktů; všech 7 jazyků má 7/7 odpovídajících faktů.
- 0 null překladových položek; 0 prázdných title/text; 0 duplicitních fact ID; 0 chybějících nebo nadbytečných překladových ID.
- 0 rozdílů facts vs translations.cs; 0 českých master textů pod 350 znaků.
- 0 neplatných category, map_category, priority, location.type nebo location.accuracy.
- 0 location.source chybějících v fact.sources; 0 chybějících vazeb fact.sources / location.source do root content.sources; 0 null faktových poloh; 0 duplicitních root source URL.
- status='validated', data_version=1, ID 9512 zachováno.
- **40756 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40757**.

Žádná publikace, V5, záloha, read-only lock, změna životního cyklu ani Neon import nebyly provedeny.


## 41. Obsahový a správní audit PSČ 40757 — 2026-12-01

**40757 / Supabase ID 9513 je uzavřeno jako PASS.** Záznam obsahuje 7 faktů a všech sedm jazyků.

### Správní a poštovní údaje
- Pošta 40757 sídlí na adrese Žofín 2, Horní Podluží; řídící poštou je Varnsdorf 40747.
- RÚIAN snapshot 2026-10-31 uvádí 338 adresních míst ve čtyřech částech obce: Horní Podluží, Ladečka, Světlík a Žofín.
- Fyzická pobočka leží v části Žofín; top-level district i content.district byly sjednoceny na Žofín a district_type nastaven na municipal_part. access_point zůstává null, protože přesný vstupní bod nebyl nezávisle ověřen.

### Obsahová a zdrojová revize
- **fact_001 — historie Horního Podluží:** odstraněna zmínka o vypálených domech po třicetileté válce; zachována informace o zpustošení a opuštěných usedlostech. map_category změněna z historic_city na local_culture, protože jde o lánovou ves.
- Location.source u historie obce, textilní výroby, podstávkového domu, barokních soch a zvoničky převeden na zdroje, které jsou zároveň uvedeny v příslušném fact.sources: obecní historie, ÚAP Varnsdorf a NPÚ.
- Žádný fakt nebyl přidán ani odstraněn; žádné souřadnice nebyly měněny.

### Závěrečný read-back 40757
- 7 faktů; všech 7 jazyků má 7/7 odpovídajících faktů.
- 0 null překladových položek; 0 prázdných title/text; 0 duplicitních fact ID; 0 chybějících nebo nadbytečných překladových ID.
- 0 rozdílů facts vs translations.cs; 0 českých master textů pod 350 znaků.
- 0 neplatných category, map_category, priority, location.type nebo location.accuracy.
- 0 location.source chybějících v fact.sources; 0 chybějících vazeb fact.sources / location.source do root content.sources; 0 null faktových poloh; 0 duplicitních root source URL.
- Jazykově specifická kontrola výslovných výrazů pro požár/vypálení: 0 nálezů ve všech sedmi jazycích.
- status='validated', data_version=1, ID 9513 zachováno.
- **40757 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40760**.

Žádná publikace, V5, záloha, read-only lock, změna životního cyklu ani Neon import nebyly provedeny.


## 42. Opětovné dokončení sémantické kontroly 40502 — 2026-12-01

**40502 / Supabase ID 9485 — PASS.** Dokončena kontrola zbývajících faktů a všech sedmi jazyků; ověřeny také dříve revidované fakty 004 a 005. U faktu 005 zůstává provedená a ověřená oprava datace přesunu výroby Weserflug do Rabštejnského údolí na konec roku 1942 a oddělení od vzniku pobočného tábora na konci srpna 1944.

- Fact_001 až fact_009: sémanticky odpovídající českému masteru; překlady cs/de/en/es/fr/it/nl zachovávají význam bez zjištěné věcné záměny.
- Závěrečný read-back: 9 faktů; všech 7 jazyků 9/9; 0 krátkých českých master textů; 0 prázdných master polí; 0 CS/master mismatch; 0 duplicitních ID; 0 null poloh.
- Zjištěna a opravena chybějící top-level hodnota region: z content.state = Ústecký kraj doplněno region='Ústecký kraj'. Cílený read-back potvrdil region, city Děčín, municipality Děčín, district Děčín IV-Podmokly; status validated a data_version 1 zachovány.
- Žádné další obsahové, překladové ani geografické změny nebyly nutné.

## 43. Sémantická kontrola 40505 — 2026-12-01

**40505 / Supabase ID 9486 — PASS.**

- Zkontrolovány všechny 3 fakty a jejich překlady v jazycích cs/de/en/es/fr/it/nl. Významy odpovídají českým master textům; nebyla zjištěna nutnost opravy.
- Závěrečný read-back: 3/3 faktů ve všech sedmi jazycích; 0 krátkých českých master textů; 0 prázdných master polí; 0 CS/master mismatch; 0 duplicitních ID; 0 null poloh.
- Správní údaje: city/municipality Děčín, district Děčín IX-Bynov, region Ústecký kraj. Pobočka Děčín 5 v Bynově byla zrušena k 1. 7. 2023; access_point zůstává null a access_point_verified=false. Status validated a data_version 1 zachovány.
- Bez zápisů do záznamu; žádné změny faktů, poloh ani překladů.

**Další PSČ dle sequence a existujícího kontrolního bodu: 40760.** Již uzavřené záznamy 40701–40757 se znovu neotvírají bez konkrétního důvodu.


## 44. Obsahový a sémantický audit PSČ 40760 — 2026-12-01

**40760 / Supabase ID 9514 — PASS.** Zkontrolováno všech 7 faktů a jejich sedm jazykových verzí. Věcný význam překladů odpovídá českým master textům; nebyla zjištěna nutnost obsahové opravy. Historické údaje o Brtníkách, poutním areálu Křížového vrchu, podstávkových domech, zaniklém kostele sv. Martina, železniční zastávce, smírčím kříži a Brtnickém hrádku s Velkým pruským táborem jsou zachovány.

### Závěrečný read-back 40760
- 7 faktů; všech 7 jazyků má 7/7 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb fact.sources / location.source do root content.sources.
- Správní údaje: Staré Křečany, district Brtníky, Ústecký kraj; status validated, data_version 1, ID 9514 zachováno.
- Žádné zápisy do záznamu nebyly potřeba.

**40760 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40761**.


## 45. Obsahový a správní audit PSČ 40761 — 2026-12-01

**40761 / Supabase ID 9515 — PASS.** Zkontrolováno všech 7 faktů a všech sedm jazykových verzí.

### Provedené opravy
- **fact_001 / angličtina:** výraz „Resettlement began in 1686“ byl nepřesným překladem českého „Obnova sídel následovala od roku 1686“. Nahrazeno formulací „The settlements were rebuilt from 1686“; read-back potvrdil opravu. Ostatní jazykové verze významově odpovídají.
- **Správní údaj district:** top-level district chybně uváděl Nové Křečany, zatímco oficiální adresa pošty 40761 je Staré Křečany č.p. 555. Opraveno top-level district i content.district na Staré Křečany a district_type na municipal_part. Ověření: detail pobočky České pošty https://www.postaonline.cz/detail-pobocky/-/pobocky/detail/40761 a RIS Staré Křečany https://ris.gov.cz/cs/vyhledavace/uzemi/562823-stare-krecany. Cílený read-back potvrdil shodu obou district polí; city/municipality Staré Křečany a region Ústecký kraj zůstaly beze změny.

### Závěrečný read-back 40761
- 7 faktů; všech 7 jazyků má 7/7 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb fact.sources / location.source do root content.sources.
- status validated, data_version 1, ID 9515 zachováno.

**40761 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40777**.


## 46. Obsahový a sémantický audit PSČ 40777 — 2026-12-01

**40777 / Supabase ID 9516 — PASS.** Zkontrolováno všech 8 faktů a všech sedm jazykových verzí. Překlady významově odpovídají českým master textům; nebyla zjištěna nutnost obsahových oprav.

### Závěrečný read-back 40777
- 8 faktů; všech 7 jazyků má 8/8 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb fact.sources / location.source do root content.sources.
- Správní údaje: Šluknov, district Císařský, Ústecký kraj; status validated, data_version 1, ID 9516 zachováno.
- Žádné zápisy do záznamu nebyly potřeba.

**40777 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40778**.


## 47. Obsahový a sémantický audit PSČ 40778 — 2026-12-01

**40778 / Supabase ID 9517 — PASS.** Zkontrolováno všech 7 faktů a všech sedm jazykových verzí. Překlady významově odpovídají českým master textům; nebyla zjištěna nutnost obsahových oprav.

### Závěrečný read-back 40778
- 7 faktů; všech 7 jazyků má 7/7 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb fact.sources / location.source do root content.sources.
- Správní údaje: Velký Šenov, district Leopoldka, Ústecký kraj; status validated, data_version 1, ID 9517 zachováno.
- Žádné zápisy do záznamu nebyly potřeba.

**40778 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40779**.


## 48. Obsahový a sémantický audit PSČ 40779 — 2026-12-01

**40779 / Supabase ID 9518 — PASS.** Zkontrolováno všech 8 faktů a všech sedm jazykových verzí. Překlady významově odpovídají českým master textům; nebyla zjištěna nutnost obsahových oprav.

### Závěrečný read-back 40779
- 8 faktů; všech 7 jazyků má 8/8 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb fact.sources / location.source do root content.sources.
- Správní údaje: Mikulášovice, district Mikulášovice, Ústecký kraj; status validated, data_version 1, ID 9518 zachováno.
- Žádné zápisy do záznamu nebyly potřeba.

**40779 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40780**.


## 49. Obsahový a sémantický audit PSČ 40780 — 2026-12-01

**40780 / Supabase ID 9519 — PASS.** Zkontrolováno všech 7 faktů a všech sedm jazykových verzí. Překlady významově odpovídají českým master textům; nebyla zjištěna nutnost obsahových oprav. U faktu 001 je zachován popis rozdílu mezi původním zasvěcením kostela Zvěstování Panny Marie a současným turistickým označením Nanebevzetí Panny Marie, bez falešného sjednocení obou názvů.

### Závěrečný read-back 40780
- 7 faktů; všech 7 jazyků má 7/7 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb fact.sources / location.source do root content.sources.
- Správní údaje: Vilémov, district Dolina, Ústecký kraj; status validated, data_version 1, ID 9519 zachováno.
- Žádné zápisy do záznamu nebyly potřeba.

**40780 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40781**.


## 50. Obsahový a sémantický audit PSČ 40781 — 2026-12-01

**40781 / Supabase ID 9520 — PASS.** Zkontrolováno všech 6 faktů a všech sedm jazykových verzí. Překlady významově odpovídají českým master textům; nebyla zjištěna nutnost obsahových oprav. U faktu 001 zůstává rozlišen nový barokní zámek a starší panské sídlo; u faktu 005 jsou správně odlišeni Wenzel Anton Frind a Anton Ludwig Frind.

### Závěrečný read-back 40781
- 6 faktů; všech 7 jazyků má 6/6 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb fact.sources / location.source do root content.sources.
- Správní údaje: Lipová, district Lipová, Ústecký kraj; status validated, data_version 1, ID 9520 zachováno.
- Žádné zápisy do záznamu nebyly potřeba.

**40781 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40782**.


## 51. Obsahový a sémantický audit PSČ 40782 — 2026-12-01

**40782 / Supabase ID 9521 — PASS.** Zkontrolováno všech 7 faktů a všech sedm jazykových verzí. Překlady významově odpovídají českým master textům; nebyla zjištěna nutnost obsahových oprav. U faktu 004 je zachován rozdíl v uváděném počátku papírny (1569 v městské kronice, 1570 v regionální publikaci ČSÚ) a formulace proto bezpečně pracuje s koncem 16. století. Příběh zjevení u pramene ve faktu 002 je správně označen jako místní pověst, nikoli ověřená lékařská událost.

### Závěrečný read-back 40782
- 7 faktů; všech 7 jazyků má 7/7 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb fact.sources / location.source do root content.sources.
- Správní údaje: Dolní Poustevna, district Dolní Poustevna, Ústecký kraj; status validated, data_version 1, ID 9521 zachováno.
- Žádné zápisy do záznamu nebyly potřeba.

**40782 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40784**.


## 52. Obsahový a sémantický audit PSČ 40784 — 2026-12-01

**40784 / Supabase ID 9522 — PASS.** Zkontrolováno všech 6 faktů a všech sedm jazykových verzí.

### Provedené opravy
- **fact_002 / italština:** „grandi orecchioni“ označuje jinou skupinu netopýrů. Opraveno na „vespertili maggiori (Myotis myotis)“ a odpovídající název faktu. Read-back potvrdil.
- **fact_006 / všech 7 jazyků:** upřesněn rozpor mezi rokem 1449 (obecně uváděná první písemná zmínka o obci) a starší zprávou z roku 1346 vztahující se ke kostelu a církevnímu postavení místa. Doplněno rozlišení dochovaných urbářů z let 1445–1446 podle odborného popisu kostela. Texty všech sedmi jazyků upraveny a ověřeny; doplněn odborný zdroj Cokolivokoli do fact.sources i root content.sources.

### Závěrečný read-back 40784
- 6 faktů; všech 7 jazyků má 6/6 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb fact.sources / location.source do root content.sources.
- Správní údaje: Lobendava, district Lobendava, Ústecký kraj; status validated, data_version 1, ID 9522 zachováno.

**40784 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence: **40801**.


## 53. Závěrečný audit PSČ 40801 — 2026-12-01

**40801 / Supabase ID 9523 — PASS.** Zkontrolováno všech 9 faktů a všech sedm jazykových verzí. Všechny faktové texty a překlady zachovávají význam; zjištěné významné vady byly opraveny.

### Provedené opravy
- **Správní metadata:** podle oficiálního detailu České pošty je obsluhující poštou 40801 Rumburk, adresa Františka Nohy 1096/3, Rumburk 1, okres Děčín, Ústecký kraj. Top-level city a municipality opraveny z Jiřetína pod Jedlovou na Rumburk; district opraven z Jedlové na Rumburk 1. Read-back potvrdil Rumburk / Rumburk / Rumburk 1 / Ústecký kraj. Geografický rozsah PSČ se nemění: RÚIAN inventář eviduje adresní body ve třech obcích a fact_009 výslovně rozlišuje jižní Valdek v obci Staré Křečany od severní části v Království města Šluknov.
- **fact_005 / všech 7 jazyků:** původní formulace nesprávně vztahovala regionální prvenství přímo k Rumburku. Opravena tak, aby tvrzení odpovídalo městskému strategickému plánu: mezi tři nejlidnatější a nejprůmyslovější regiony Rakouska-Uherska patřil celý Šluknovský výběžek; Rumburk byl jeho významným průmyslovým a společenským centrem. Doplněn strategický plán města do fact.sources i root content.sources.
- **fact_001 až fact_009:** dokončena sémantická kontrola všech překladů; další významná oprava nebyla nutná.

### Závěrečný read-back 40801
- 9 faktů; všech 7 jazyků má 9/9 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb fact.sources / location.source do root content.sources.
- Správní údaje: Rumburk, municipality Rumburk, district Rumburk 1, Ústecký kraj; status validated, data_version 1, ID 9523 zachováno.

**40801 PASS — poslední PSČ rozsahu uzavřeno.**

## 54. Závěrečný výsledek celého rozsahu 405xx–408xx

- Přesný rozsah podle sequence: **39 PSČ**.
- Dokončeno: **39/39 PASS**.
- Otevřené nálezy: **0**.
- Opravy v tomto dokončovacím běhu: Rabštejn/Weserflug (40502), správní kraj (40502), správní údaje pošty (40761 a 40801), významový překlad (40761), překlad druhu netopýra (40784), historická chronologie Lobendavy (40784), rozsah regionálního tvrzení o průmyslu (40801), doplnění odpovídajících zdrojových vazeb.
- Základní technické kontroly: počty faktů a sedmi jazyků, česká minimální délka, prázdná pole, CS/master shoda, duplicitní ID, null polohy a vazby zdrojů — bez zjištěných nevyřešených vad. AJV nebyl spuštěn v souladu s promptem.
- Status validated a data_version 1 zachovány u všech záznamů; žádná publikace, V5, záloha, read-only lock ani Neon import nebyly provedeny.


## 45. Obsahový a sémantický audit PSČ 40761 — 2026-12-01

**40761 / Supabase ID 9515 — PASS.** Zkontrolováno všech 7 faktů a všech sedm jazykových verzí.

### Provedená oprava
- fact_001 — Solná stezka, válečné zpustošení a Nové Křečany: v anglickém překladu byla nepřesná formulace, která spojovala začátek obnovy sídel s první písemnou zmínkou Nových Křečan. Text opraven tak, aby rozlišoval obnovu od roku 1686 a písemné doložení Nových Křečan v témže období. Zápis ověřen cíleným read-backem. Ostatní jazykové verze významově odpovídaly českému masteru.

### Závěrečný read-back 40761
- 7 faktů; všech 7 jazyků má 7/7 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb fact.sources / location.source do root content.sources.
- Správní údaje po závěrečném načtení: Staré Křečany, okres Děčín, Ústecký kraj; district Staré Křečany. Status validated a data_version 1, ID 9515 zachováno.
- Žádné další opravy faktů, poloh ani překladů nebyly nutné.

**40761 PASS — obsah, překlady i technická konzistence uzavřeny.** Další PSČ dle sequence.json: **40777**.


## 46. Obsahový a sémantický audit PSČ 40777 — 2026-12-01

**40777 / Supabase ID 9516 — PASS.** Zkontrolováno všech 8 faktů a všech sedm jazykových verzí: Císařský a jeho historie, Šluknovský zámek, kostel sv. Václava, historické centrum a Zvědavá ulička, křížová cesta na Křížovém vrchu, Botzenská kaple, kaple sv. Jakuba a řemeslně-průmyslový vývoj Šluknova a Císařského. Překlady zachovávají hlavní sdělení českých master textů; nebyla zjištěna nutnost věcné opravy.

### Závěrečný read-back 40777
- 8 faktů; všech 7 jazyků má 8/8 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb fact.sources / location.source do root content.sources.
- Správní údaje: Šluknov, okres Děčín, Ústecký kraj; district Císařský. Status validated a data_version 1, ID 9516 zachováno.
- Bez zápisů do záznamu; žádné změny faktů, poloh ani překladů nebyly potřeba.

**40777 PASS — obsah, překlady i technická konzistence uzavřeny.** Další PSČ dle sequence.json: **40778**.


## 47. Obsahový a sémantický audit PSČ 40778 — 2026-12-01

**40778 / Supabase ID 9517 — PASS.** Zkontrolováno všech 7 faktů a všech sedm jazykových verzí: historie Velkého Šenova a Leopoldky, kostel sv. Bartoloměje, křížová cesta na Strážném vrchu, veřejné sochařské památky, historie Leopoldky a Malého Šenova, průmyslový rozvoj včetně knoflíkářství a železnice a osobnosti Augustina Bartoloměje Hilleho a Rudolfa Otty. Překlady zachovávají hlavní sdělení českých master textů; nebyla zjištěna nutnost věcné opravy.

### Závěrečný read-back 40778
- 7 faktů; všech 7 jazyků má 7/7 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb fact.sources / location.source do root content.sources.
- Správní údaje: Velký Šenov, okres Děčín, Ústecký kraj; district Leopoldka. Status validated a data_version 1, ID 9517 zachováno.
- Bez zápisů do záznamu; žádné změny faktů, poloh ani překladů nebyly potřeba.

**40778 PASS — obsah, překlady i technická konzistence uzavřeny.** Další PSČ dle sequence.json: **40779**.


## 48. Obsahový a sémantický audit PSČ 40779 — 2026-12-01

**40779 / Supabase ID 9518 — PASS.** Zkontrolováno všech 8 faktů a všech sedm jazykových verzí: nožířská tradice a muzeum, rozhledna Tanečnice, kostel sv. Mikuláše, trojboká kaple Nejsvětější Trojice, soukromá hvězdárna Adolfa Krause, kaple na Salmově, smírčí kříž v Tomášově a zaniklý větrný mlýn. Překlady zachovávají hlavní sdělení českých master textů; nebyla zjištěna nutnost věcné opravy.

### Závěrečný read-back 40779
- 8 faktů; všech 7 jazyků má 8/8 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb fact.sources / location.source do root content.sources.
- Správní údaje: Mikulášovice, okres Děčín, Ústecký kraj; district Mikulášovice. Status validated a data_version 1, ID 9518 zachováno.
- Bez zápisů do záznamu; žádné změny faktů, poloh ani překladů nebyly potřeba.

**40779 PASS — obsah, překlady i technická konzistence uzavřeny.** Další PSČ dle sequence.json: **40780**.


## 49. Obsahový a sémantický audit PSČ 40780 — 2026-12-01

**40780 / Supabase ID 9519 — PASS.** Zkontrolováno všech 7 faktů a všech sedm jazykových verzí: barokní poutní kostel a rodová hrobka Salm-Reifferscheidtů, kaplička nad pramenem a místní legenda, křížová cesta, železniční viadukt, přádelna F. X. Richter v Dolině, podstávkový dům čp. 71 a selské povstání roku 1680. Překlady zachovávají hlavní sdělení českých master textů; nebyla zjištěna nutnost věcné opravy.

### Závěrečný read-back 40780
- 7 faktů; všech 7 jazyků má 7/7 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb fact.sources / location.source do root content.sources.
- Správní údaje: Vilémov, okres Děčín, Ústecký kraj; district Dolina. Status validated a data_version 1, ID 9519 zachováno.
- Bez zápisů do záznamu; žádné změny faktů, poloh ani překladů nebyly potřeba.

**40780 PASS — obsah, překlady i technická konzistence uzavřeny.** Další PSČ dle sequence.json: **40781**.


## 50. Obsahový a sémantický audit PSČ 40781 — 2026-12-01

**40781 / Supabase ID 9520 — PASS.** Zkontrolováno všech 6 faktů a všech sedm jazykových verzí: barokní zámek Lipová, zámecký park a Andreas Birnbaum, zámecký rybník a jeho historicko-přírodní souvislosti, kostel sv. Šimona a Judy s Kostelní stezkou, hřbitovní kaple a biskup Wenzel Anton Frind a Třípanský kámen. Překlady zachovávají hlavní sdělení českých master textů; nebyla zjištěna nutnost věcné opravy.

### Závěrečný read-back 40781
- 6 faktů; všech 7 jazyků má 6/6 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb fact.sources / location.source do root content.sources.
- Správní údaje: Lipová, okres Děčín, Ústecký kraj; district Lipová. Status validated a data_version 1, ID 9520 zachováno.
- Bez zápisů do záznamu; žádné změny faktů, poloh ani překladů nebyly potřeba.

**40781 PASS — obsah, překlady i technická konzistence uzavřeny.** Další PSČ dle sequence.json: **40782**.


## 51. Obsahový a sémantický audit PSČ 40782 — 2026-12-01

**40782 / Supabase ID 9521 — PASS.** Zkontrolováno všech 7 faktů a všech sedm jazykových verzí: barokní Pieta u hranice, farní kostel sv. Michaela archanděla, nedokončený evangelický kostel přeměněný na Centrum setkávání, historická papírna, výroba umělých květin, přeshraniční železnice do Sebnitzu a původ názvu Dolní Poustevny. Překlady zachovávají hlavní sdělení českých master textů; nebyla zjištěna nutnost věcné opravy.

### Závěrečný read-back 40782
- 7 faktů; všech 7 jazyků má 7/7 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb fact.sources / location.source do root content.sources.
- Správní údaje: Dolní Poustevna, okres Děčín, Ústecký kraj; district Dolní Poustevna. Status validated a data_version 1, ID 9521 zachováno.
- Bez zápisů do záznamu; žádné změny faktů, poloh ani překladů nebyly potřeba.

**40782 PASS — obsah, překlady i technická konzistence uzavřeny.** Další PSČ dle sequence.json: **40784**.


## 52. Obsahový a sémantický audit PSČ 40784 — 2026-12-01

**40784 / Supabase ID 9522 — PASS.** Zkontrolováno všech 6 faktů a všech sedm jazykových verzí: barokní kostel Navštívení Panny Marie, kolonie netopýra velkého v kostele, poutní areál sv. Anny, barokní socha sv. Jana Nepomuckého, zaniklá celnice a hostinec Štern na Raupenbergu a středověké kořeny s textilní tradicí Lobendavy. Překlady zachovávají hlavní sdělení českých master textů; nebyla zjištěna nutnost věcné opravy.

### Závěrečný read-back 40784
- 6 faktů; všech 7 jazyků má 6/6 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb fact.sources / location.source do root content.sources.
- Správní údaje: Lobendava, okres Děčín, Ústecký kraj; district Lobendava. Status validated a data_version 1, ID 9522 zachováno.
- Bez zápisů do záznamu; žádné změny faktů, poloh ani překladů nebyly potřeba.

**40784 PASS — obsah, překlady i technická konzistence uzavřeny.** Další PSČ dle sequence.json: **40801**.


## 53. Obsahový a sémantický audit PSČ 40801 — 2026-12-01

**40801 / Supabase ID 9523 — PASS.** Zkontrolováno všech 9 faktů a všech sedm jazykových verzí: Loreta a kapucínský klášter, středověké jádro Rumburku a morový sloup, Rumburská vzpoura 1918, rozhledna Dymník a Strom života, textilní architektura a přezdívka Malá Paříž severu, Horní Jindřichov, Dolní Křečany, Jedlová s příběhem Františka Fišera a Valdek rozdělený mezi dvě obce. Překlady zachovávají hlavní sdělení českých master textů; nebyla zjištěna nutnost věcné opravy.

### Závěrečný read-back 40801
- 9 faktů; všech 7 jazyků má 9/9 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb fact.sources / location.source do root content.sources.
- Správní údaje pošty: Rumburk, okres Děčín, Ústecký kraj; district Rumburk 1. Status validated a data_version 1, ID 9523 zachováno.
- Bez zápisů do záznamu; žádné změny faktů, poloh ani překladů nebyly potřeba.

**40801 PASS — obsah, překlady i technická konzistence uzavřeny.** Tím je dokončena aktuální sekvence rozsahu 405xx–408xx. Následující práce se řídí dalším rozsahem v sequence.json.


## 54. Obsahový a sémantický audit PSČ 41002 — 2026-12-01

**41002 / Supabase ID 9524 — PASS.** Zkontrolováno všech 11 faktů a všech sedm jazykových verzí napříč obcemi a místními částmi poštovního obvodu: Lovosice a labský přístav, Lovoš, Borečský vrch, hrad Oparno, zámek Libochovice, přívoz Malé Žernoseky, Křesín a Levousy, Chotiměř a Dobkovičky, Slatina, Želechovice a Kletečná. Překlady zachovávají hlavní sdělení českých master textů; nebyla zjištěna nutnost věcné opravy.

### Provedené opravy správních a zdrojových údajů
- Top-level sloupce byly v rozporu s kanonickým JSON a doloženým sídlem obslužné pošty: `city`/`municipality` chybně uváděly Chotiměř a `district` Boreč, zatímco `content.city` uváděl Lovosice. Podle pravidla sídla pošty a ověření poštovní jednotky Lovosice 2 byly opraveny na `city='Lovosice'`, `municipality='Lovosice'`, `district=null`; top-level souřadnice byly sjednoceny s `content.representative_point` (50.515039, 14.05103). Potvrzeno read-backem.
- Ve fact_006 chyběla jedna použitá URL v root `content.sources`. Doplněna položka Kurzy.cz pro PSČ 41002 v části Chotiměř; read-back potvrdil vazbu ve faktu i v root zdrojích.

### Závěrečný read-back 41002
- 11 faktů; všech 7 jazyků má 11/11 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb fact.sources / location.source do root content.sources.
- Kanonické poštovní údaje: Lovosice, okres Litoměřice, Ústecký kraj; district null. Status validated a data_version 1, ID 9524 zachováno.

**41002 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence.json: **41101**.
