# Finální audit slovenských PSČ 902xx–906xx

- Datum auditu: 2026-11-30
- Rozsah zadaný uživatelem: 902xx až 906xx
- Inventář podle aktuálního `data/slovakia/sequence.json`: 28 záznamů v rozsahu
- Auditní výsledek: **CONTENT AUDIT PASS — READY FOR PUBLICATION**
- Po dodatečné kontrole duplicity zajímavostí mezi 90641/90605 a 90645/90877 nebyla zjištěna žádná duplicitní zajímavost. Uživatel výslovně rozhodl, že poštovní/geografické konflikty těchto dvojic se dále neřeší; jejich stávající metadata `postcode_conflict=true` zůstávají pouze informativní.
- GitHub archiv: opravy zapsány; přesné soubory byly po zápisu znovu načteny a ověřeny.
- Neon: celý rozsah byl publikován jako V5 + `published` do `Europe Explorer / production / neondb.public.slovakia_cap_records`; všech 28 JSON záznamů bylo porovnáno s GitHub archivem a shoda je 28/28.
- Dropbox: záloha neprovedena; čeká na samostatný výslovný pokyn.

## Inventář a stav

Původních 27 JSON záznamů mělo při zahájení `status=validated`. V rámci následného výslovného pokynu byl nově vytvořen záznam 90641 ve stavu `validated`; aktuálně je v rozsahu 28 záznamů a všech 28 má `status=validated`. U všech 28 záznamů je `data_version` nepřítomné. Žádný záznam nebyl publikován.

| PSČ | Fakta po auditu | Lokace null | Počáteční stav | Konečný stav | data_version před/po |
|---|---:|---:|---|---|---|
| 90201 | 13 | 0 | validated | validated | absent / absent |
| 90203 | 8 | 1 | validated | validated | absent / absent |
| 90301 | 9 | 1 | validated | validated | absent / absent |
| 90501 | 10 | 2 | validated | validated | absent / absent |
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
| 90641 | 2 | 0 | new | validated | absent / absent |
| 90645 | 5 | 2 | validated | validated | absent / absent |

**Souhrn po publikaci:** 28 záznamů, 209 faktů, 7 jazykových větví, 167 faktů s mapovou lokalitou a 42 záměrně ponechaných `location=null`. Všech 28 záznamů má `data_version=5` a `status=published`; 0 placeholder.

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
- Při následné hlubší kontrole Senice byla zjištěna další zásadní mezera: popravy čtyř účastníků slovenského povstání v říjnu 1848 a související památníky. Nový `fact_010` byl doplněn do 90501 a zarovnán do všech sedmi jazyků. Plavecký hrad zůstává pouze v 90636.

## Provedené opravy

### Jazyk a překlady
- **90201:** český master byl opraven z chybně slovenského textu do češtiny; `translations.cs` byl zarovnán přesně na český master.
- **90203:** stejná oprava českého masteru a `translations.cs`.
- Kontrola ostatních českých masterů nezjistila další jasné slovenské věty ani běžnou slovenskou gramatiku omylem ponechanou v češtině.
- U všech 28 záznamů zůstává sedm jazykových větví `cs,de,en,es,fr,it,nl`; počty, ID a pořadí faktů souhlasí. `translations.cs` přesně odpovídá masteru. Nové fakty 90605 a 90641 byly přeloženy do všech sedmi jazyků.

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

## Geografické a poštovní poznámky — bez dalšího řešení na pokyn uživatele

### 90641 — nově vytvořený záznam; poštovní hranice ponechána bez dalšího řešení
- Na výslovný pokyn uživatele byl vytvořen a kompletně reworkován `data/slovakia/records/90641.json`; záznam byl přidán do `sequence.json` a `database_index.json` mezi 90638 a 90645. Oba indexy mají po zápisu 1 414 položek a byly načteny zpět k ověření.
- Geografický základ: rozhodnutí Úřadu pro reguláciu elektronických komunikácií a poštových služieb z 9. 11. 2016 potvrzuje poštu Podbranč 219 s PSČ 906 41 a uvádí, že její služby využívali obyvatelé území o rozloze přibližně 6 km. Oficiální seznam Slovenské pošty uvádí Podbranč 906 41; veřejný registr partnerů veřejného sektora uvádí Lom Podbranč 290, 90641.
- Zároveň existuje reálný konflikt: současný oficiální web obce a její program rozvoje používají 906 05, stejně jako některé mapové adresní body pro Podbranč 219 a 290; některé oficiální registry a regionální profily používají u těchto adres 906 41. Proto je `verification.postcode_conflict=true`. Potvrzena je existence geografické obslužné oblasti 90641 v Podbranči, nikoli přesná hranice jednotlivých adres mezi 90641 a 90605. Záznam netvrdí, že všech 37 osad obce patří pod 90641.
- Obsah nového záznamu: `fact_001` popisuje historii Podbranče a kopaničiářskou strukturu 37 rozptýlených osad; `fact_002` dokumentuje lom Podbranč–Majeričky a geologický profil bradlového pásma. Hrad Branč ani příběh vězněných evangelických duchovních se neopakují — zůstávají v 90605.
- Obě fakta mají doložené mapové body; 7 jazykových větví `cs,de,en,es,fr,it,nl`; `translations.cs` přesně odpovídá českému masteru. Stav `validated`, `data_version` nepřítomné.
- Zdroje geografického a poštovního ověření: `https://www.teleoff.gov.sk/files/urad/odbory-oddelenia/odbor-regulacie-postovych-sluzieb/vybavene-peticie/vybavene-peticie-za-rok-2016/peticia-c-03_2016--oznamenie-vybaveni.pdf`; `https://tandt.posta.sk/en/files/1305/list-of-non-automated-post-offices.pdf`; `https://rpvs.gov.sk/rpvs/Partner/Partner/DetailPdf/12544`.
- Hrad Branč zůstává v 90605 podle doložených adres v Podzámku; do 90641 nebyl přesunut ani duplikován.

### 90645 — U Hríchú; poštovní přiřazení ponecháno bez dalšího řešení
- U Hríchú je administrativně osadou Štefanova. OSM-odvozené adresní a polygonové přehledy jej spojují s oblastí 90645 i se sousední oblastí 90877; bez konkrétního adresního bodu a potvrzení Slovenské pošty nelze určit, zda jde o dvě rozdílné adresní skupiny, nebo o nepřesnost prostorového modelu.
- Bez přímého adresního důkazu Slovenské pošty nelze rozhodnout, zda jde o rozdílné adresy uvnitř osady, nebo o nepřesnost prostorového modelu. Do 90645 nebyl přidán samostatný fakt o U Hríchú; `verification.postcode_conflict=true` zůstává a záznam je validated.
- Podklady: https://allslovakia.info/psc/90645 ; https://allslovakia.info/mesto/u-hrichu ; https://www.zahorskemuzeum.sk/ivan-thebery-osada-u-hrichu-pri-stefanove/

### 90635 — dvě obce ve dvou krajích
- PSČ 90635 zahrnuje Plavecký Mikuláš a Plavecký Peter, které spadají do různých okresů/krajů. Reprezentativní obec zůstává Plavecký Mikuláš; širší geografický rozsah je popsán ve verification. Nejde o chybnou duplicitu ani o důvod měnit okres/kraj reprezentativní obce.
- Přírodní rezervace Kamenec zůstává faktem 90635; její přesný mapový bod nebyl z dostupných zdrojů spolehlivě doložen.

## Technická kontrola

- Všech 28 JSON souborů se parsuje a odpovídá aktuálnímu slovenskému schématu.
- Unikátní ID faktů; žádné nepovolené položky; všechny povinné hodnoty přítomny.
- Všech sedm jazykových větví u všech 28 záznamů má shodný počet, ID a pořadí.
- `translations.cs` přesně odpovídá českému masteru.
- Zdrojové reference jsou přímé URL a každá odpovídá právě jedné položce registru; URL registrů jsou jedinečné.
- Všechny existující mapové lokality mají platné WGS84 souřadnice, povolený typ/přesnost a přímý URL zdroj polohy.
- Kontrola zdrojů je strukturální a cílená: nové významné fakty a klíčové geografické spory byly ověřeny konkrétními zdroji; netvrdí se, že byl ručně znovu otevřen každý historický externí odkaz u všech 208 faktů.
- `database_index.json` byl aktualizován o záznam 90641 (`city=Podbranč`, `status=validated`); po read-back má 1 414 položek.
- `sequence.json` byl aktualizován o 90641 mezi 90638 a 90645; po read-back má 1 414 položek.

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
| 90641 | d880e19a5ab517db5052062acf0baaf5a4283f5d |

Nezměněné záznamy: 90301, 90603, 90604, 90634, 90635 a 90645.

## Další krok

- Cross-postcode kontrola duplicity zajímavostí pro dvojice 90641/90605 a 90645/90877 je dokončena; nebyly nalezeny duplicity.
- Poštovní konflikty 90641/90605 a 90645/90877 se na výslovný pokyn uživatele dále neprověřují. Nejsou blokátorem obsahového auditu.
- Audit i publikace jsou dokončeny. Všech 28 záznamů je ve V5 a stavu `published`.
- Neon byl ověřen proti GitHubu: přesná JSON shoda 28/28. Dropbox backup zůstává samostatným krokem a nebyl proveden.

## Dodatečná obsahová kontrola — 30. 11. 2026

Při nezávislé následné rešerši oficiálních materiálů města Senica byl potvrzen zásadní opomenutý příběh: popravy Martina Bartoňa, Vojtecha Bemerta, Pavla Svatíka a Františka Kapitána během slovenského povstání v říjnu 1848. Město eviduje dvě pamětní místa — památník na místě popravy v Horných Surovinách a společný hrob na senickém hřbitově. Téma je významné pro regionální dějiny povstání a propojuje Senici s působením Jozefa Miloslava Hurbana v Hlbokém.

- Doplněn `90501/fact_010` v českém masteru a všech sedmi jazycích.
- Nový fakt má čtyři zdrojové odkazy v registru a samostatnou mapovou polohu památníku v Horných Surovinách (48.6585092, 17.3752052).
- GitHub commit: `0a788c8cb11b44f40fac34e4a216b1e18c573aff`.
- Read-back blob SHA: `ed6028d7ee478e4625341cd215c0be1c4d16fda2`.
- Read-back ověřil 10 faktů v masteru a po 10 ve všech jazycích, shodné ID/pořadí, český překlad přesně odpovídající masteru, zdrojový registr, povolené enum hodnoty a zachovaný `status=validated`; `data_version` zůstává nepřítomné.
- Celkový počet faktů v rozsahu se zvyšuje z 208 na 209. Nový fakt je jediná změna obsahu v této dodatečné kontrole.

Zdroje: https://senica.sk/www/clanok/pomnik-popravenych-1848-na-h-surovinach-uz-opraveny ; https://senica.sk/data/component_file/100/4620/f1064.pdf ; https://senica.sk/www/data/module/journal/f85-1.pdf ; https://www.phpmyadmin.pam.epocha.sk/pamatniky-zahorie/okres-senica/hrob-martyrov-slovenskeho-povstania-senica .


## Dodatečná cross-postcode kontrola duplicit — 30. 11. 2026

Na výslovný pokyn uživatele byly porovnány pouze zajímavosti a historické fakty, nikoli doručovací hranice PSČ:

- **90641 Podbranč × 90605 Sobotište:** bez duplicit. 90641 obsahuje obec Podbranč (37 rozptýlených osad) a lom Podbranč–Majeričky. 90605 obsahuje hrad Branč a věznění protestantských duchovních na hradě v letech 1674–1675. Hrad a událost jsou samostatné konkrétní historické zajímavosti; neopakují dvě témata záznamu 90641. Skutečnost, že hrad leží v katastru obce Podbranč, není sama o sobě duplicitou faktu.
- **90645 Štefanov × 90877 Borský Mikuláš:** bez duplicit. Štefanov pokrývá kostel sv. Kateřiny, kapli Sedmibolestné Panny Marie, ropnou těžbu v Sobotských horách, historické mlýny/domácí práci pro šaštínskou kartounku a dějiny obce. Borský Mikuláš pokrývá Jána Hollého, poutní kapli sv. Máří Magdalény, kostel sv. Petra a Pavla, dvě historická sídla s habánskou tradicí a Ságelskou studničku. Žádný totožný objekt, událost ani osobnost se neopakuje.
- Rozhodnutí uživatele: pokud nejsou duplicity zajímavostí, neřešit dále poštovní konflikty. Proto se nepokračuje v ověřování adresních hranic 90641/90605 ani 90645/90877. Existující `verification.postcode_conflict=true` u 90641 a 90645 se nemění; není to obsahový blokátor.
- Porovnány aktuální GitHub záznamy `90641.json`, `90605.json`, `90645.json` a `90877.json`; nebyl měněn žádný z těchto čtyř JSON záznamů.


## Publikace V5 a synchronizace Neonu — 30. 11. 2026

- Na výslovný pokyn uživatele bylo všech 28 auditovaných záznamů v rozsahu 902xx–906xx převedeno na `data_version=5` a `status=published` v GitHub archivu.
- Všech 28 záznamů bylo zapsáno do `Europe Explorer`, projekt `dry-rain-69965329`, větev `production`, databáze `neondb`, tabulka `public.slovakia_cap_records`; `workflow_status=published`.
- Každá položka byla ověřena dotazem na Neon. Následné porovnání kompletního JSON GitHub vs. Neon po normalizaci pořadí klíčů potvrdilo přesnou shodu **28/28**.
- Ověřeno: 28/28 řádků existuje, `workflow_status=published`, JSON `status=published`, `data_version=5`; 209 faktů celkem.
- GitHub `data/slovakia/database_index.json` byl aktualizován pro stejných 28 PSČ; pole `city` odpovídají Neon záznamům a `status=published`. Soubor byl načten zpět a ověřen.
- Před zápisem byla v Neonu vytvořena rollback větev `pre-slovakia-902xx-906xx-publish-20261130` (ID `br-twilight-surf-bgkt097w`).
- Neon je nyní produkčním zdrojem publikovaných slovenských záznamů pro Europe Explorer. GitHub zůstává archivním zdrojem a verzovací historií.
- Dropbox backup nebyl proveden.
