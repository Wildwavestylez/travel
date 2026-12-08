# Audit PSČ 410xx–411xx — Litoměřicko a přilehlé oblasti

**Kanonické ID:** CZ-LITOMERICKO-410XX-411XX  
**Rozsah:** průběžně podle přesného pořadí `data/czechia/sequence.json`; zpracovávají se pouze existující záznamy v tomto pořadí.  
**Datum zahájení:** 2026-12-01  
**Auditní pravidla:** `data/czechia/prompt_audit.md` V2.1  
**Provozní limity:** `data/czechia/QUERY_LIMITS.md`  
**Zdroj pravdy:** Supabase `ipnkjcpewtdaikiyzktv`, `public.postal_codes`, pouze `country_code='CZ'`  
**Stav:** práce pokračuje; 2 PSČ uzavřena PASS (41002, 41101).  
**Publikace/záloha:** neprovedeny; čekají na výslovný pokyn uživatele.

## 1. Průběžný inventář

| PSČ | Supabase ID | Fakta | Stav |
|---|---:|---:|---|
| 41002 | 9524 | 11 | PASS |
| 41101 | 9525 | 5 | PASS |

## 2. Závazné podklady a provoz

- Používají se `prompt_audit.md`, `prompt_rework.md`, `schema.json`, `CONTENT_STANDARD.md`, `QUERY_LIMITS.md` a `sequence.json`.
- Supabase je zdroj pravdy pro auditní zápisy. Jeden přesně filtrovaný postcode na databázovou operaci; malé dotazy, malé zápisy, cílený read-back po každé změně.
- Neprovádí se AJV, změny schématu, publikace, V5, zálohy, read-only lock ani import do Neon.
- Existující neprázdné faktové polohy se plošně nepřeměřují; opravují se pouze konkrétně prokázané vady a chybějící údaje.
- Všech sedm jazyků: cs, de, en, es, fr, it, nl.

## 3. Uzavřené záznamy

### 41002 — Lovosice / poštovní obvod Lovosice 2 — PASS

**Supabase ID 9524.** Zkontrolováno všech 11 faktů a všech sedm jazykových verzí napříč obcemi a místními částmi poštovního obvodu: Lovosice a labský přístav, Lovoš, Borečský vrch, hrad Oparno, zámek Libochovice, přívoz Malé Žernoseky, Křesín a Levousy, Chotiměř a Dobkovičky, Slatina, Želechovice a Kletečná. Překlady zachovávají hlavní sdělení českých master textů; nebyla zjištěna nutnost věcné opravy.

**Opravy správních a zdrojových údajů:**
- Top-level sloupce chybně uváděly Chotiměř/Boreč, zatímco kanonický JSON a doložené sídlo obslužné pošty uváděly Lovosice. Opraveno `city='Lovosice'`, `municipality='Lovosice'`, `district=null`; top-level souřadnice sjednoceny s `content.representative_point` (50.515039, 14.05103). Potvrzeno read-backem.
- Ve fact_006 chyběla jedna použitá URL v root `content.sources`. Doplněna položka Kurzy.cz pro PSČ 41002 v části Chotiměř; read-back potvrdil vazbu ve faktu i v root zdrojích.

**Závěrečný read-back:**
- 11 faktů; všech 7 jazyků má 11/11 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb fact.sources / location.source do root content.sources.
- Kanonické poštovní údaje: Lovosice, okres Litoměřice, Ústecký kraj; district null. Status `validated`, `data_version=1`, ID 9524 zachováno.

### 41101 — Žalhostice — PASS

**Supabase ID 9525.** Zkontrolováno všech 5 faktů a všech sedm jazykových verzí: historické Píšťany, Píšťanské jezero, zaniklá kaple sv. Mikuláše a vinohrady pod Radobýlem, školní dějiny Žalhostic a přírodní památka Radobýl s příběhem K. H. Máchy. Překlady zachovávají hlavní sdělení českých master textů; nebyla zjištěna nutnost věcné opravy.

**Opravy správních a obsahových údajů:**
- Top-level sloupce chybně uváděly Píšťany, zatímco `content.city` a oficiální detail České pošty potvrzují sídlo pošty 41101 v Žalhosticích, č.p. 88. Opraveno `city='Žalhostice'`, `municipality='Žalhostice'`, `district=null`; top-level souřadnice sjednoceny s `content.representative_point` (50.5243147, 14.0967436). Potvrzeno read-backem.
- fact_002 měl český master text dlouhý 342 znaků. Doplněna věta o proměně bývalé těžební lokality v rekreační krajinu; český překlad synchronizován s masterem a cíleně ověřen. Výsledná délka master textu 443 znaků.

**Závěrečný read-back:**
- 5 faktů; všech 7 jazyků má 5/5 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb fact.sources / location.source do root content.sources.
- Kanonické poštovní údaje: Žalhostice, okres Litoměřice, Ústecký kraj; district null. Status `validated`, `data_version=1`, ID 9525 zachováno.

**Další PSČ dle sequence.json: 41103.**


### 41103 — Libochovany — PASS

**Supabase ID 9526.** Zkontrolováno všech 5 faktů a všech sedm jazykových verzí: zámek Libochovany, kostel Narození Panny Marie, pravěké hradiště Hrádek a Tříkřížový vrch, přírodní rezervace Kalvárie a kaple Navštívení Panny Marie na Hrádku. Překlady zachovávají hlavní sdělení českých master textů; nebyla zjištěna nutnost věcné opravy.

**Oprava správních údajů:** top-level `district` chybně opakovalo název celé obce Libochovany, zatímco kanonický JSON správně uvádí `district=null`. Top-level district opraveno na null; souřadnice top-level sjednoceny s `content.representative_point` (50.5673094607195, 14.044508420875157). `city` a `municipality` Libochovany ponechány. Read-back potvrzen.

**Závěrečný read-back:**
- 5 faktů; všech 7 jazyků má 5/5 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb fact.sources / location.source do root content.sources.
- Kanonické poštovní údaje: Libochovany, okres Litoměřice, Ústecký kraj; district null. Status `validated`, `data_version=1`, ID 9526 zachováno.

**41103 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence.json: **41108**.


### 41108 — Štětí / široký poštovní obvod — PASS

**Supabase ID 9527.** Zkontrolováno všech 11 faktů a všech sedm jazykových verzí napříč obcemi a místními částmi poštovního obvodu: papírenský závod Mondi ve Štětí, Labe Arena Račice a železniční stanice Hněvice, Brocno, židovský hřbitov a kaple v Radouni, Počeplice, Malešov a Velešice, Předonín, místní části Snědovic, Robeč, Stračí a Čakovice, Újezdský Špičák a Veselí. Překlady zachovávají hlavní sdělení českých master textů; nebyla zjištěna nutnost věcné opravy.

**Opravy správních a obsahových údajů:**
- Top-level sloupce chybně uváděly Bechlín/Brocno, zatímco kanonický JSON a oficiální detail České pošty potvrzují sídlo pobočky 41108 ve Štětí, Obchodní 538. Opraveno `city='Štětí'`, `municipality='Štětí'`, `district=null`; top-level souřadnice sjednoceny s `content.representative_point` (50.453777, 14.375914). Read-back potvrzen.
- fact_006 měl český master text dlouhý 348 znaků. Doplněna věta vysvětlující význam dvou sakrálních památek pro širší poštovní obvod; český překlad synchronizován a cíleně ověřen. Výsledná délka master textu 441 znaků.

**Závěrečný read-back:**
- 11 faktů; všech 7 jazyků má 11/11 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb fact.sources / location.source do root content.sources.
- Kanonické poštovní údaje: Štětí, okres Litoměřice, Ústecký kraj; district null. Status `validated`, `data_version=1`, ID 9527 zachováno.

**41108 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence.json: **41111**.


### 41111 — Sulejovice — PASS

**Supabase ID 9528.** Zkontrolována všechna 4 fakta a všech sedm jazykových verzí: nové Muzeum cihel, gotický kostel Nejsvětější Trojice a poustevník Friedrich Niedel, pohřebiště kultury se šňůrovou keramikou a dějiny rodu Kaplířů, tvrze a průmyslové proměny obce. Překlady zachovávají hlavní sdělení českých master textů; v nizozemském překladu fact_003 byla opravena chyba v názvu kultury: nesprávné „Klokbekercultuur“ (zvonovitá kultura) nahrazeno správným „Snoerkeramiekcultuur“ (kultura se šňůrovou keramikou). Opravený titul byl ověřen read-backem.

**Opravy správních a zdrojových údajů:**
- Top-level `district` opakovalo název celé obce Sulejovice, zatímco kanonický JSON správně uvádí `district=null`. Top-level district opraveno na null; souřadnice sjednoceny s `content.representative_point` (50.4985339, 14.0379681). Read-back potvrzen.
- Ve fact_003 chyběla jedna použitá odborná URL v root `content.sources`. Doplněna správná adresa odborné práce Miroslava Buchvaldka; ověřeno, že ve zdrojích není chybná varianta URL.

**Závěrečný read-back:**
- 4 fakta; všech 7 jazyků má 4/4 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb fact.sources / location.source do root content.sources.
- Kanonické poštovní údaje: Sulejovice, okres Litoměřice, Ústecký kraj; district null. Status `validated`, `data_version=1`, ID 9528 zachováno.

**41111 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence.json: **41112**.


### 41112 — Čížkovice — PASS

**Supabase ID 9529.** Zkontrolována všechna 4 fakta a všech sedm jazykových verzí: barokní zámek Čížkovice, kostel sv. Jakuba Většího a rodina Broggiů, starolaténské pohřebiště a cementárna Holcim. Překlady zachovávají hlavní sdělení českých master textů; nebyla zjištěna nutnost věcné opravy.

**Oprava správních údajů:** top-level `district` opakovalo název celé obce Čížkovice, zatímco kanonický JSON správně uvádí `district=null`. Top-level district opraveno na null; souřadnice sjednoceny s `content.representative_point` (50.483459444444, 14.028481388889). Read-back potvrzen.

**Závěrečný read-back:**
- 4 fakta; všech 7 jazyků má 4/4 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb fact.sources / location.source do root content.sources.
- Kanonické poštovní údaje: Čížkovice, okres Litoměřice, Ústecký kraj; district null. Status `validated`, `data_version=1`, ID 9529 zachováno.

**41112 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence.json: **41113**.


### 41113 — Třebenice — PASS

**Supabase ID 9530.** Zkontrolováno všech 5 faktů a všech sedm jazykových verzí: Muzeum českého granátu v bývalém evangelickém kostele, farní kostel Narození Panny Marie, hřbitovní kaple Nejsvětější Trojice se zvonicí, Třebenický kancionál a historický vývoj městečka včetně rodu Kaplířů a ovocnářství. Překlady zachovávají hlavní sdělení českých master textů; nebyla zjištěna nutnost věcné opravy.

**Oprava správních a obsahových údajů:**
- Top-level `district` opakovalo název celé obce Třebenice, zatímco kanonický JSON správně uvádí `district=null`. Top-level district opraveno na null; souřadnice sjednoceny s `content.representative_point` (50.47866, 13.98896). Read-back potvrzen.
- fact_003 měl český master text dlouhý 348 znaků. Doplněna věta shrnující dochovaný historický celek kaple, kříže a zvonice; český překlad synchronizován a cíleně ověřen. Výsledná délka master textu 418 znaků.

**Závěrečný read-back:**
- 5 faktů; všech 7 jazyků má 5/5 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb fact.sources / location.source do root content.sources.
- Kanonické poštovní údaje: Třebenice, okres Litoměřice, Ústecký kraj; district null. Status `validated`, `data_version=1`, ID 9530 zachováno.

**41113 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence.json: **41114**.


### 41114 — Vlastislav — PASS

**Supabase ID 9531.** Zkontrolována všechna 3 fakta a všech sedm jazykových verzí: hrad a zámek Skalka, raně středověké hradiště Na Šancích a osobnost Christopha Schönborna. Překlady zachovávají hlavní sdělení českých master textů; nebyla zjištěna nutnost věcné opravy.

**Oprava správních údajů:** top-level `district` opakovalo název celé obce Vlastislav, zatímco kanonický JSON správně uvádí `district=null`. Top-level district opraveno na null; souřadnice sjednoceny s `content.representative_point` (50.49811, 13.96072). Read-back potvrzen.

**Závěrečný read-back:**
- 3 fakta; všech 7 jazyků má 3/3 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb location.source do root content.sources; 13 root zdrojových záznamů zachováno.
- Kanonické poštovní údaje: Vlastislav, okres Litoměřice, Ústecký kraj; district null. Status `validated`, `data_version=1`, ID 9531 zachováno.

**41114 PASS — obsah, překlady, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence.json: **41115**.


### 41115 — Třebívlice a široký poštovní obvod — PASS

**Supabase ID 9532.** Zkontrolováno všech 15 faktů a všech sedm jazykových verzí napříč obcemi a místními částmi obvodu: hrad Oltářík, hradiště u Děkovky, kostel a zámek Třebívlice, Ulrika von Levetzow a Goethe, synagoga, granátová těžba a broušení, zámek Dlažkovice, zaniklé obce a další lokality včetně Lkáně, Luckého mlýna, Šepetel a Švestkové dráhy.

**Provedené opravy:**
- Top-level sloupce chybně uváděly Chodovlice/Blešno; kanonický JSON a ověření obslužné pošty určují Třebívlice. Opraveno `city='Třebívlice'`, `municipality='Třebívlice'`, `district=null`; top-level souřadnice sjednoceny s `content.representative_point` (50.4575082, 13.8993174). Read-back potvrzen.
- Zjištěno 7 rozdílů mezi českým masterem a `translations.cs` (u fact_001 a dalších). České překladové položky byly znovu synchronizovány s autoritativními master texty pro všech 15 faktů. Read-back potvrdil 0 rozdílů.
- fact_006 — České granáty: původně chyběla poloha. Doložena bývalá brusírna granátů v Podsedicích čp. 77, založená kolem roku 1770; doplněna přesná poloha 50.472588055556, 13.951599444444, typ `historic_workshop`, přesná adresa a zdroj NPÚ včetně root source. Zápis ověřen.
- fact_009 — zaniklý kostel sv. Martina v Solanech: chyběl odkaz použitého zdroje v root `content.sources`. Doplněn zdroj Zaniklé kostely; read-back ověřen.

**Závěrečný read-back:**
- 15 faktů; všech 7 jazyků má 15/15 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb location.source do root content.sources.
- Kanonické poštovní údaje: Třebívlice, okres Litoměřice, Ústecký kraj; district null. Status `validated`, `data_version=1`, ID 9532 zachováno.

**41115 PASS — obsah, překlady, polohy, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence.json: **41116**.


### 41116 — Klapý — PASS

**Supabase ID 9533.** Zkontrolováno všech 5 faktů a všech sedm jazykových verzí: hrad Házmburk a jeho historie, kostel Narození sv. Jana Křtitele, historické sesuvy Házmburku, geologie a přírodní památka Vrch Hazmburk a starší dějiny obce Klapý. Překlady zachovávají hlavní sdělení českých master textů; nebyla zjištěna nutnost věcné opravy.

**Opravy správních a geografických údajů:**
- Top-level `district` opakovalo název celé obce Klapý, zatímco kanonický JSON správně uvádí `district=null`. Top-level district opraveno na null; souřadnice sjednoceny s `content.representative_point` (50.4314362202, 14.0064725442). Read-back potvrzen.
- fact_003 — historické sesuvy Házmburku: původně chyběla poloha. Doplněna reprezentativní poloha oblasti Klapý zasažené sesuvy (typ `postal_area`, `area_representative`), založená na oficiální historické dokumentaci obce. Do root `content.sources` doplněny oficiální stránky obce o katastrofě roku 1900 a historie hradu Házmburk. Read-back ověřen.

**Závěrečný read-back:**
- 5 faktů; všech 7 jazyků má 5/5 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb location.source do root content.sources.
- Kanonické poštovní údaje: Klapý, okres Litoměřice, Ústecký kraj; district null. Status `validated`, `data_version=1`, ID 9533 zachováno.

**41116 PASS — obsah, překlady, polohy, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence.json: **41117**.


### 41117 — Libochovice — PASS

**Supabase ID 9534.** Zkontrolováno všech 9 faktů a všech sedm jazykových verzí: raně barokní zámek, Jan Evangelista Purkyně, zámecká zahrada, historie města a udělení městských práv, kostel Všech svatých, židovský hřbitov a zaniklá synagoga, barokní sochařská galerie pod zámkem, sklárna a archeologická lokalita Myslivna v katastru Poplze. Překlady zachovávají hlavní sdělení českých master textů; nebyla zjištěna nutnost věcné opravy.

**Oprava správních údajů:** top-level `district` opakovalo název celé obce Libochovice, zatímco kanonický JSON správně uvádí `district=null`. Top-level district opraveno na null; souřadnice již odpovídaly `content.representative_point` (50.40635, 14.04246), ponechány beze změny.

**Závěrečný read-back:**
- 9 faktů; všech 7 jazyků má 9/9 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb location.source do root content.sources.
- Kanonické poštovní údaje: Libochovice, okres Litoměřice, Ústecký kraj; district null. Status `validated`, `data_version=1`, ID 9534 zachováno.

**41117 PASS — obsah, překlady, polohy, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence.json: **41118**.


### 41118 — Budyně nad Ohří — PASS

**Supabase ID 9535.** Zkontrolováno všech 7 faktů a všech sedm jazykových verzí: Vodní hrad a Jandovo muzeum, středověké městské jádro, kostel sv. Václava, obnovená synagoga, městská věž a zbytky opevnění, archeologické vrstvy Budyně a pomník T. G. Masaryka a obětem válek. Překlady zachovávají hlavní sdělení českých master textů; nebyla zjištěna nutnost věcné opravy.

**Oprava správních údajů:** top-level `district` opakovalo název celé obce Budyně nad Ohří, zatímco kanonický JSON správně uvádí `district=null`. Top-level district opraveno na null; souřadnice sjednoceny s `content.representative_point` (50.4046836, 14.1242936). Read-back potvrzen.

**Závěrečný read-back:**
- 7 faktů; všech 7 jazyků má 7/7 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb location.source do root content.sources.
- Kanonické poštovní údaje: Budyně nad Ohří, okres Litoměřice, Ústecký kraj; district null. Status `validated`, `data_version=1`, ID 9535 zachováno.

**41118 PASS — obsah, překlady, polohy, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence.json: **41119**.


### 41119 — Mšené-lázně — PASS

**Supabase ID 9536.** Zkontrolováno všech 11 faktů a všech sedm jazykových verzí: lázeňská tradice Mšeného, kostel sv. Martina, barokní zámek a Kinský rod, lázeňské prameny a park, historie Martiněvsi, zaniklá kaple v Solanech, Vrbice, Podbradec, Pohořice a historická formanská cesta, Radešín a jeho kaple se zvonem z roku 1722. Překlady zachovávají hlavní sdělení českých master textů; nebyla zjištěna nutnost věcné opravy.

**Oprava správních údajů:** top-level sloupce chybně uváděly Martiněves, zatímco kanonický JSON a ověření obslužné pošty potvrzují sídlo pošty 41119 v Mšeném-lázních. Opraveno `city='Mšené-lázně'`, `municipality='Mšené-lázně'`, `district=null`; top-level souřadnice sjednoceny s `content.representative_point` (50.362070555556, 14.127209722222). Read-back potvrzen.

**Závěrečný read-back:**
- 11 faktů; všech 7 jazyků má 11/11 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb location.source do root content.sources.
- Kanonické poštovní údaje: Mšené-lázně, okres Litoměřice, Ústecký kraj; district null. Status `validated`, `data_version=1`, ID 9536 zachováno.

**41119 PASS — obsah, překlady, polohy, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence.json: **41120**.


### 41120 — Ředhošť — PASS

**Supabase ID 9537.** Zkontrolováno všech 6 faktů a všech sedm jazykových verzí: tradiční nedělní trhy, kostel sv. Jiljí s románskými a gotickými prvky, raně středověké šlechtické sídlo a zaniklá tvrz, usedlost čp. 42–43 s hostinskou minulostí, barokní socha sv. Prokopa a výklenkové kapličky v krajině kolem Ředhoště.

**Provedené opravy:**
- Top-level `district` chybně chybělo; kanonický JSON i RÚIAN potvrzují, že poštovní obvod 41120 náleží k části obce Ředhošť. Doplněno `district='Ředhošť'`; top-level souřadnice sjednoceny s `content.representative_point` (50.3528672, 14.0706147). `city` a `municipality` Mšené-lázně ponechány. Read-back potvrzen.
- fact_003 — historická tvrz: český překlad nepřesně tvrdil, že další Bořita hrad roku 1318 skutečně držel; master správně uvádí, že to August Sedláček pouze připouští. Český překlad opraven na přesné znění masteru a ověřen read-backem.

**Závěrečný read-back:**
- 6 faktů; všech 7 jazyků má 6/6 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb location.source do root content.sources.
- Kanonické poštovní údaje: Mšené-lázně, část Ředhošť, okres Litoměřice, Ústecký kraj. Status `validated`, `data_version=1`, ID 9537 zachováno.

**41120 PASS — obsah, překlady, polohy, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence.json: **41121**.


### 41121 — Vrbičany — PASS

**Supabase ID 9538.** Zkontrolováno všech 7 faktů a všech sedm jazykových verzí: historie a podstávkové domy Vrbičan, barokní kostel sv. Floriána, lidová architektura a hospodářská minulost, starší dějiny vsi, místní rodáci a kulturní tradice, krajinné souvislosti a drobné sakrální památky. Překlady zachovávají hlavní sdělení českých master textů; nebyla zjištěna nutnost věcné opravy.

**Oprava správních údajů:** top-level souřadnice se lišily od kanonického `content.representative_point`; sjednoceny na 50.4642497, 14.0912778. `city` a `municipality` Vrbičany, `district=null` byly správné a zůstaly beze změny.

**Závěrečný read-back:**
- 7 faktů; všech 7 jazyků má 7/7 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb location.source do root content.sources.
- Kanonické poštovní údaje: Vrbičany, okres Litoměřice, Ústecký kraj; district null. Status `validated`, `data_version=1`, ID 9538 zachováno.

**41121 PASS — obsah, překlady, polohy, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence.json: **41131**.


### 41131 — Velemín — PASS

**Supabase ID 9539.** Zkontrolováno všech 5 faktů a všech sedm jazykových verzí: kostel sv. Martina s hrobkou Zdeňka Kašpara Kaplíře, tvrz v Bílém Újezdě, zaniklá tvrz Velemín a Chlumecká cesta, Mannsteinův kámen připomínající událost sedmileté války a Šimrova lípa. Překlady zachovávají hlavní sdělení českých master textů; nebyla zjištěna nutnost věcné opravy.

**Oprava správních údajů:** top-level souřadnice se lišily od kanonického `content.representative_point`; sjednoceny na 50.537585, 13.9783606. `city` a `municipality` Velemín, `district=null` byly správné a zůstaly beze změny.

**Závěrečný read-back:**
- 5 faktů; všech 7 jazyků má 5/5 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb location.source do root content.sources.
- Kanonické poštovní údaje: Velemín, okres Litoměřice, Ústecký kraj; district null. Status `validated`, `data_version=1`, ID 9539 zachováno.

**41131 PASS — obsah, překlady, polohy, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence.json: **41132**.


### 41132 — Milešov — PASS (lifecycle status preserved)

**Supabase ID 9540.** Zkontrolováno všech 5 faktů a všech sedm jazykových verzí: zámek Milešov, role Kašpara Zdeňka Kaplíře při obraně Vídně, kostel sv. Antonína Paduánského s rodovou kryptou, zahradní kasino v zámeckém parku a barokní Kalvárie s relikvií svatého Kříže. Překlady zachovávají hlavní sdělení českých master textů; nebyla zjištěna nutnost věcné opravy.

**Provedené opravy:**
- Top-level souřadnice již odpovídaly kanonickému `content.representative_point`; ponechány beze změny. Správní údaje `city/municipality=Velemín`, `district=Milešov` a `district_type=municipal_part` jsou správné.
- fact_002: český překlad zachovával starší, příliš kategorické tvrzení o roli Kaplíře při obraně Vídně. Byl synchronizován s opatrnějším a přesnějším českým masterem: Kaplíř předsedal tajnému kolegiu pěti deputovaných odpovědnému za civilní správu, zatímco vojenské velení měl Ernst Rüdiger Starhemberg. Read-back potvrdil 0 CS/master mismatch.

**Závěrečný read-back:**
- 5 faktů; všech 7 jazyků má 5/5 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb location.source do root content.sources.
- Kanonické poštovní údaje: Velemín, část Milešov, okres Litoměřice, Ústecký kraj. ID 9540 a `data_version=1` zachovány. Původní `status='placeholder'` ponechán beze změny; auditní PASS neznamená změnu lifecycle statusu.

**41132 PASS — obsah, překlady, polohy a správní údaje uzavřeny; lifecycle status zachován.** Další PSČ dle sequence.json: **41133**.


### 41133 — Prackovice nad Labem — PASS

**Supabase ID 9541.** Zkontrolováno všech 6 faktů a všech sedm jazykových verzí: kostel sv. Matouše, historické a průmyslové dějiny obce, kostelní věž s hodinami, rodák Josef Zítek, přívoz přes Labe a vrch Debus s archeologickými nálezy a pozůstatky kamenolomu. Překlady zachovávají hlavní sdělení českých master textů; nebyla zjištěna nutnost věcné opravy.

**Správní údaje:** top-level city/municipality Prackovice nad Labem, district null a souřadnice odpovídají kanonickému JSON; bez změn.

**Závěrečný read-back:**
- 6 faktů; všech 7 jazyků má 6/6 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb location.source do root content.sources.
- Kanonické poštovní údaje: Prackovice nad Labem, okres Litoměřice, Ústecký kraj; district null. Status `validated`, `data_version=1`, ID 9541 zachováno.

**41133 PASS — obsah, překlady, polohy, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence.json: **41141**.


### 41141 — Žitenice — PASS

**Supabase ID 9542.** Zkontrolováno všech 7 faktů a všech sedm jazykových verzí: žitenický zámek a jeho převzetí obcí v roce 2025, kostel sv. Petra a Pavla, kartograf a meteorolog František Jakub Jindřich Kreibich, industriální škola Ferdinanda Kindermanna, historické Pohořany s kaplí sv. Floriána, loretánská/Lurdská kaple na Viničném vrchu a ustavení Revolučního okresního národního výboru v dubnu 1945. Překlady zachovávají hlavní sdělení českých master textů; nebyla zjištěna nutnost věcné opravy.

**Správní údaje:** top-level city/municipality Žitenice, district null a souřadnice odpovídají kanonickému JSON; bez změn. Ověření pošty 41141 v Pohořanské 118 a geografické přiřazení zůstávají doloženy v záznamu.

**Závěrečný read-back:**
- 7 faktů; všech 7 jazyků má 7/7 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb location.source do root content.sources.
- Kanonické poštovní údaje: Žitenice, okres Litoměřice, Ústecký kraj; district null. Status `validated`, `data_version=1`, ID 9542 zachováno.

**41141 PASS — obsah, překlady, polohy, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence.json: **41142**.


### 41142 — Ploskovice — PASS

**Supabase ID 9543.** Zkontrolováno všech 7 faktů a všech sedm jazykových verzí: barokní zámek Anny Marie Františky Toskánské, císař Ferdinand V. Dobrotivý, vodní grotty, nejstarší souvislá česká věta se zmínkou Ploskovic, selská vzpoura Dalibora z Kozojed, nacistická škola NAPOLA a zámecký park s evropsky chráněným páchníkem hnědým. Překlady zachovávají hlavní sdělení českých master textů; nebyla zjištěna nutnost věcné opravy.

**Správní údaje:** top-level city/municipality Ploskovice, district null a souřadnice odpovídají kanonickému JSON; bez změn. Ověření Balíkovny 41142 na adrese Ploskovice čp. 44 zůstává doloženo v záznamu.

**Závěrečný read-back:**
- 7 faktů; všech 7 jazyků má 7/7 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb location.source do root content.sources.
- Kanonické poštovní údaje: Ploskovice, okres Litoměřice, Ústecký kraj; district null. Status `validated`, `data_version=1`, ID 9543 zachováno.

**41142 PASS — obsah, překlady, polohy, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence.json: **41145**.


### 41145 — Úštěk — PASS

**Supabase ID 9544.** Zkontrolováno všech 11 faktů a všech sedm jazykových verzí: historické jádro Úštěka, synagoga, hrad Helfenburk, Kalvárie v Ostrém, zámek Konojedy, geologická lokalita Konojedské bochníky, levínská keramika, evangelický kostel v Chotiněvsi, lovečkovická lokálka, kaple sv. Václava v Prachové a Horní Řepčice. Překlady zachovávají hlavní sdělení českých master textů; nebyla zjištěna nutnost věcné opravy.

**Správní údaje:** top-level city/municipality Úštěk, district Úštěk-České Předměstí a souřadnice odpovídají kanonickému JSON; bez změn.

**Závěrečný read-back:**
- 11 faktů; všech 7 jazyků má 11/11 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb location.source do root content.sources.
- Kanonické poštovní údaje: Úštěk, okres Litoměřice, Ústecký kraj; district Úštěk-České Předměstí. Status `validated`, `data_version=1`, ID 9544 zachováno.

**41145 PASS — obsah, překlady, polohy, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence.json: **41146**.


### 41146 — Liběšice — PASS

**Supabase ID 9545.** Zkontrolováno všech 5 faktů a všech sedm jazykových verzí: jezuitská rezidence a pobyt Bohuslava Balbína, kostel Nanebevzetí Panny Marie, hřbitovní kaple sv. Františka Xaverského, starší tvrz a renesanční zámek a zámecký park s barokními plastikami a secesním skleníkem. Překlady zachovávají hlavní sdělení českých master textů; nebyla zjištěna nutnost věcné opravy.

**Správní údaje:** top-level city/municipality Liběšice, district null a souřadnice odpovídají kanonickému JSON; bez změn. Identifikace Balíkovny 41146 na adrese Liběšice čp. 125 a geografické pokrytí 206 adresních míst v jedné obci a části obce jsou doloženy v ověření.

**Závěrečný read-back:**
- 5 faktů; všech 7 jazyků má 5/5 odpovídajících faktů.
- 0 českých master textů pod 350 znaků; 0 prázdných master polí.
- 0 CS/master mismatch; 0 duplicitních fact ID; 0 null faktových poloh.
- 0 chybějících vazeb location.source do root content.sources.
- Kanonické poštovní údaje: Liběšice, okres Litoměřice, Ústecký kraj; district null. Status `validated`, `data_version=1`, ID 9545 zachováno.

**41146 PASS — obsah, překlady, polohy, správní údaje i technická konzistence uzavřeny.** Další PSČ dle sequence.json: **41147**.


### 41147 — Polepy / Vrutice — PASS

**Supabase ID 9546.** Zkontrolována všechna 4 fakta a všech sedm jazykových verzí: kaple Rozeslání svatých apoštolů v Polepech, kaple sv. Antonína Paduánského ve Vrutici, secesní vodárenská stanice a muzeum a venkovský dům čp. 24 z roku 1802. Obsah pokrývá hlavní doložené místní dominanty a technický příběh vodovodu pro Litoměřice. Další drobné chráněné objekty (např. socha sv. Floriána) nebyly přidávány jako samostatná fakta, protože audit nepožaduje katalog všech památek.

**Provedené opravy:**
- Španělský překlad fact_001 obsahoval gramaticky chybný název „la Envío“. Opraven titul i text na přirozené „la capilla del Envío de los Santos Apóstoles“; cílený read-back potvrzen.
- Do root `content.sources` doplněn chybějící zdroj Wikimedia Commons, který je použit jako `fact_002.location.source`. Read-back potvrdil registraci URL.
- Geografická kontrola RÚIAN: 41147 zahrnuje Polepy a Vrutici (330 adresních míst). Svařenice do 41147 nepatří; inventář je přiřazuje k 41301. Obsah nebyl svévolně rozšiřován mimo doložené PSČ.

**Mapové body:** 4/4 existujících faktů mají odpovídající samostatné body; všechny čtyři byly načteny pod `postal_id=9546`. Žádný fakt nemá prázdnou polohu.

**Závěrečný read-back:** 4 master fakta; všech 7 jazyků má 4/4 položek. Opravený španělský překlad i vazba zdroje ověřeny. ID 9546, `status='validated'` a `data_version=1` zachovány.

**41147 PASS — obsah, překlady, zdroje, geografické přiřazení a mapové body uzavřeny.** Další PSČ dle sequence.json: **41148**.
