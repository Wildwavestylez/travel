# Finální audit slovenských PSČ 902xx–906xx

- Datum auditu: 2026-11-30
- Rozsah zadaný uživatelem: 902xx až 906xx
- Inventář podle aktuálního `data/slovakia/sequence.json`: 27 záznamů v rozsahu
- Auditní výsledek: **REVIEW REQUIRED**
- Otevřené důvody: (1) 90641 je v požadovaném číselném rozsahu, ale chybí v sekvenci i adresáři záznamů; (2) u 90645 zůstává neuzavřené adresní přiřazení osady U Hríchú.
- GitHub archiv: opravy zapsány; přesné soubory byly po zápisu znovu načteny a ověřeny.
- Neon: bez změn; nebyla udělena výslovná autorizace V5 + published.
- Dropbox: záloha neprovedena; čeká na samostatný výslovný pokyn.

## Inventář a stav

Všech 27 existujících JSON záznamů mělo při zahájení `status=validated`. Po auditu zůstává všech 27 ve stavu `validated`. U všech 27 záznamů bylo `data_version` nepřítomné a zůstalo nepřítomné. Žádný záznam nebyl publikován.

| PSČ | Fakta po auditu | Lokace null | Počáteční stav | Konečný stav | data_version před/po |
|---|---:|---:|---|---|---|
| 90201 | 13 | 0 | validated | validated | absent / absent |
| 90203 | 8 | 1 | validated | validated | absent / absent |
| 90301 | 9 | 1 | validated | validated | absent / absent |
| 90501 | 9 | 2 | validated | validated | absent / absent |
| 90602 | 6 | 2 | validated | validated | absent / absent |
| 90603 | 7 | 2 | validated | validated | absent / absent |
| 90604 | 10 | 5 | validated | validated | absent / absent |
| 90605 | 13 | 1 | validated | validated | absent / absent |
| 90606 | 9 | 2 | validated | validated | absent / absent |
| 90607 | 4 | 2 | validated | validated | absent / absent |
| 90611 | 6 | 2 | validated | validated | absent / absent |
| 90612 | 9 | 1 | validated | validated | absent / absent |
| 90613 | 8 | 1 | validated | validated | absent / absent |
| 90614 | 5 | 0 | validated | validated | absent / absent |
| 90615 | 7 | 2 | validated | validated | absent / absent |
| 90621 | 6 | 2 | validated | validated | absent / absent |
| 90622 | 6 | 2 | validated | validated | absent / absent |
| 90623 | 6 | 4 | validated | validated | absent / absent |
| 90631 | 7 | 0 | validated | validated | absent / absent |
| 90632 | 7 | 2 | validated | validated | absent / absent |
| 90633 | 8 | 2 | validated | validated | absent / absent |
| 90634 | 7 | 0 | validated | validated | absent / absent |
| 90635 | 8 | 2 | validated | validated | absent / absent |
| 90636 | 7 | 0 | validated | validated | absent / absent |
| 90637 | 8 | 1 | validated | validated | absent / absent |
| 90638 | 8 | 1 | validated | validated | absent / absent |
| 90645 | 5 | 2 | validated | validated | absent / absent |

**Souhrn:** 27 záznamů, 206 faktů, 7 jazykových větví, 164 faktů s mapovou lokalitou a 42 záměrně ponechaných `location=null`. Všech 27 záznamů zůstává validated; 0 published; 0 placeholder.

## Zásadní obsahová rešerše a doplnění

### 90605 — Hrad Branč
- V záznamu 90605 chyběla jedna z hlavních historických dominant širšího území: **Hrad Branč** nad místní částí Podzámok v obci Podbranč.
- Doplněn nový `fact_012`: vznik pravděpodobně ve druhé polovině 13. století, pohraniční funkce při cestách z Moravy ke karpatským průsmykům, písemné doklady na přelomu 13. a 14. století, postupný zánik od konce 17. století a dochované části hradu.
- Lokalita má vlastní přesný bod u zříceniny: 48.733281, 17.467037.
- Geografické přiřazení: hrad stojí nad Podzámkom. Oficiální obecní dokumenty dokládají adresy v Podzámku (např. č. 329 a 340) pod 906 05. Obec Podbranč používá PSČ podle konkrétních adres; některé obecní kontaktní/poštovní zdroje uvádějí také 906 41. Do 90605 je hrad přiřazen podle fyzické místní části Podzámok, nikoli pouze podle korespondenční adresy obecního úřadu. Přesný polygon doručovací oblasti se netvrdí.
- Podklady: https://www.podbranc.sk/9959/zrucanina-hradu-branc ; https://slovakia.travel/hrad-branc ; https://www.pamiatkynaslovensku.sk/branc ; https://www.podbranc.sk/zverejnovanie/detail/434083/zamenna-zmluva

### 90605 — věznění protestantských duchovních na Branči
- Doplněn nový samostatný `fact_013` o věznění protestantských duchovních na hradě od 30. května 1674 do 10. dubna 1675 a jejich odsouzení bratislavským mimořádným soudem na galeje.
- Uvedena jména Juraj Láni, Štefan Bátorkeszy, Peter Czeglédy, Michal Miskolczy a Štefan Selley.
- Doplněna historie památníku odhaleného roku 1939 a jeho bronzové desky; lokalita památníku je označena jako přibližný bod v rámci hradního areálu.
- Zdroje: https://www.ecav.sk/aktuality/spravodajstvo/historia-sluzieb-bozich-na-branci ; https://www.shop.pam.epocha.sk/pamatniky-zahorie/okres-senica/evanjelickym-martyrom-podbranc ; https://www.mosr.sk/slavnosti-na-hrade-branc-2017/

### Kontrola sousedního 90636 — Plavecký hrad
- Plavecký hrad byl prověřen jako možná chybějící památka v sousedním 90635.
- Ověřeno, že hrad leží nad Plaveckým Podhradím a je již správně obsažen v **90636, fact_002**. Do 90635 nebyl přidán; duplicita nevznikla.

### Další významné osobnosti a události
- Samuel Jurkovič, Ján Repta, M. R. Štefánik, J. M. Hurban a události roku 1848 byly zkontrolovány napříč dotčenými PSČ. Opakování jména nebo historického období odpovídá odlišným místním příběhům (např. rodiště, památník, konkrétní místní událost), nikoli zjevné duplicitě téhož faktu.
- Nebyla nalezena další jasná zásadní památka, událost nebo osobnost, která by vyžadovala nový fakt. Plavecký hrad zůstává pouze v 90636.

## Provedené opravy

### Jazyk a překlady
- **90201:** český master byl opraven z chybně slovenského textu do češtiny; `translations.cs` byl zarovnán přesně na český master.
- **90203:** stejná oprava českého masteru a `translations.cs`.
- Kontrola ostatních českých masterů nezjistila další jasné slovenské věty ani běžnou slovenskou gramatiku omylem ponechanou v češtině.
- U všech 27 záznamů zůstává sedm jazykových větví `cs,de,en,es,fr,it,nl`; počty, ID a pořadí faktů souhlasí. `translations.cs` přesně odpovídá masteru. Nové fakty 90605 byly přeloženy do všech sedmi jazyků.

### Zdrojové registry a schéma
- Opraveny duplicitní položky URL ve zdrojových registrech záznamů **90602, 90623 a 90636**.
- V **90501** opraven neplatný typ zdroje u Slovakia.travel na povolenou hodnotu `official`.
- Všechny faktové reference se rozřeší na právě jednu položku v top-level registru; v rámci jednotlivých registrů nezůstaly duplicitní URL.
- Všechna `category`, `priority`, `map_category`, typy zdrojů, typy lokalit a přesnosti lokalit odpovídají aktuálnímu slovenskému schématu. Nebyla přidána nepovolená pole.

### Mapové lokality
- Doplněno **33 dříve chybějících mapových lokalit** u existujících faktů, včetně historických orientačních bodů, památníků, hřbitovů, muzeí, kostelů a reprezentativních bodů pro historii obcí.
- Nové fakty `90605/fact_012` a `90605/fact_013` mají vlastní lokalizaci.
- Každá neprázdná lokalita má číselné souřadnice WGS84, povolený `type` a `accuracy` a přímý URL zdroj polohy.
- Zbývajících 42 null lokalit bylo ponecháno jen tam, kde dostupné podklady nedávají jeden odpovědný bod: plošné krajinné příběhy, lineární vodní toky, více samostatných lokalit, neznámé historické adresy/rodiště nebo zaniklé objekty bez doložené polohy. Konkrétní ID:
  - 90203: fact_008
  - 90301: fact_009
  - 90501: fact_001, fact_009
  - 90602: fact_001, fact_002
  - 90603: fact_003, fact_007
  - 90604: fact_001, fact_002, fact_007, fact_008, fact_010
  - 90605: fact_010
  - 90606: fact_002, fact_009
  - 90607: fact_002, fact_003
  - 90611: fact_005, fact_006
  - 90612: fact_002
  - 90613: fact_004
  - 90615: fact_004, fact_005
  - 90621: fact_003, fact_005
  - 90622: fact_005, fact_006
  - 90623: fact_003, fact_004, fact_005, fact_006
  - 90632: fact_001, fact_007
  - 90633: fact_005, fact_008
  - 90635: fact_001, fact_007
  - 90637: fact_005
  - 90638: fact_008
  - 90645: fact_003, fact_004

## Geografické a poštovní otevřené body

### 90641 — chybějící záznam v inventáři
- Číselný rozsah zadaný uživatelem zahrnuje také 90641, ale `sequence.json` ani adresář `data/slovakia/records/` neobsahují `90641.json`.
- Platnost kódu je potvrzena samostatným oficiálním seznamem Slovenské pošty: Podbranč — 906 41 (`https://tandt.posta.sk/en/files/1305/list-of-non-automated-post-offices.pdf`). Tím je potvrzeno, že nejde o neplatné nebo smyšlené PSČ; stále však chybí jeho databázový záznam a položka v sekvenci.
- Oficiální a turistické adresní podklady používají 90641 pro některé adresy v obci Podbranč, zatímco obecní dokumenty dokládají adresy v Podzámku pod 90605. Jde o adresní rozdělení v jedné rozsáhlé obci, nikoli o důvod přesouvat Hrad Branč bez ověření.
- Nový záznam 90641 nebyl vytvořen a sekvence nebyla měněna, protože jde o audit existujících JSONů, nikoli o nové vytvoření sekvence. Před uzavřením celého rozsahu je třeba rozhodnout, zda má být 90641 samostatným geografickým záznamem.

### 90645 — U Hríchú
- U Hríchú je administrativně osadou Štefanova. OSM-odvozené adresní a polygonové přehledy jej spojují s oblastí 90645 i se sousední oblastí 90877; bez konkrétního adresního bodu a potvrzení Slovenské pošty nelze určit, zda jde o dvě rozdílné adresní skupiny, nebo o nepřesnost prostorového modelu.
- Bez přímého adresního důkazu Slovenské pošty nelze rozhodnout, zda jde o rozdílné adresy uvnitř osady, nebo o nepřesnost prostorového modelu. Do 90645 nebyl přidán samostatný fakt o U Hríchú; `verification.postcode_conflict=true` zůstává a záznam je validated.
- Podklady: https://allslovakia.info/psc/90645 ; https://allslovakia.info/mesto/u-hrichu ; https://www.zahorskemuzeum.sk/ivan-thebery-osada-u-hrichu-pri-stefanove/

### 90635 — dvě obce ve dvou krajích
- PSČ 90635 zahrnuje Plavecký Mikuláš a Plavecký Peter, které spadají do různých okresů/krajů. Reprezentativní obec zůstává Plavecký Mikuláš; širší geografický rozsah je popsán ve verification. Nejde o chybnou duplicitu ani o důvod měnit okres/kraj reprezentativní obce.
- Přírodní rezervace Kamenec zůstává faktem 90635; její přesný mapový bod nebyl z dostupných zdrojů spolehlivě doložen.

## Technická kontrola

- Všech 27 JSON souborů se parsuje a odpovídá aktuálnímu slovenskému schématu.
- Unikátní ID faktů; žádné nepovolené položky; všechny povinné hodnoty přítomny.
- Všech sedm jazykových větví u všech 27 záznamů má shodný počet, ID a pořadí.
- `translations.cs` přesně odpovídá českému masteru.
- Zdrojové reference jsou přímé URL a každá odpovídá právě jedné položce registru; URL registrů jsou jedinečné.
- Všechny existující mapové lokality mají platné WGS84 souřadnice, povolený typ/přesnost a přímý URL zdroj polohy.
- Kontrola zdrojů je strukturální a cílená: nové významné fakty a klíčové geografické spory byly ověřeny konkrétními zdroji; netvrdí se, že byl ručně znovu otevřen každý historický externí odkaz u všech 206 faktů.
- `database_index.json` nebyl měněn, protože reprezentativní města ani statusy nebyly změněny.
- `sequence.json` nebyl měněn; chybějící 90641 je uvedeno jako otevřená inventární položka.

## Záznamy změněné v GitHub archivu — read-back blob SHA

Po každém zápisu byl načten přesný soubor zpět a ověřen JSON, status, počet faktů, jazykové ID/pořadí a nezměněné `data_version`.

| PSČ | Read-back blob SHA |
|---|---|
| 90201 | 6f232c9f82645995d0953c39ca1e29f793988553 |
| 90203 | 06bfacc97f533dfffc693c6c42bc7ecab1054607 |
| 90501 | b3a9475c16067381cadf34665063021932ada386 |
| 90602 | dae2aba6342edb48d91d6c245835b20128945a4a |
| 90605 | 3ae8881f43eae528516916b4c2a2be7b53cf7df8 |
| 90606 | d7697fe315ff6ae0d50cd298890751ffadb39c7c |
| 90607 | 69a10e8d88de66ce5ea334fe6110577a1b5a1124 |
| 90611 | daed263d56d367d20165951e234f2a5db20e1de9 |
| 90612 | 6cabf844cecfb204f9eced9cf51a44d24dc9f902 |
| 90613 | 66310b67a64bcf86688d78f534a28295f0aae9b8 |
| 90614 | eb33ccbd9f86d2903248e9bb39405ca15409e3cf |
| 90615 | e4c1833451d742916de6d648f0103a4cdbc24f77 |
| 90621 | 76882d05d2878ed494c185a9ac3c0d414a15b1bf |
| 90622 | bb092caaafd9dfbaf626e8ef96f7b1e3059ad1b9 |
| 90623 | 0512c0ac53b0a31188bd2d9d7d57bc687cdf6b58 |
| 90631 | bf416f20495d59ff094cbaf53f9ff9f98fc718d9 |
| 90632 | 544f794ca6c4ec2413bebb9117e962052f7667f3 |
| 90633 | cd6f8695d03fbbc39e50f5c03929b142f0d95eb7 |
| 90636 | a016d809f4861744d4484e203e74e088fece19f3 |
| 90637 | 1381da16b3d7a91ac3c24ae73b5761e838bba05c |
| 90638 | 8b7b5abc576e0173ffd1e44dfbabef8a860003f5 |

Nezměněné záznamy: 90301, 90603, 90604, 90634, 90635 a 90645.

## Další krok

1. Rozhodnout, zda se má chybějící 90641 doplnit jako samostatný geografický záznam a zařadit do sekvence.
2. Získat adresní potvrzení Slovenské pošty pro U Hríchú a uzavřít geografický konflikt 90645.
3. Poté zopakovat závěrečný inventář a cross-postcode kontrolu.
4. Zachovat `validated` až do samostatného výslovného pokynu V5 + published.
5. Neon synchronizaci a Dropbox backup provést pouze po odpovídající autorizaci.
