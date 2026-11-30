# Audit PSČ 68601–68801 — Uherskohradišťsko a Uherskobrodsko

**Stav:** PASS — audit dokončen; 45/45 PSČ publikováno V5; Dropbox záloha čeká na dostupné vyvolání cílené Edge Function  
**Pravidla:** `prompt_audit.md` V2.1 + `QUERY_LIMITS.md`  
**Rozsah:** přesně 45 PSČ podle `sequence.json`  
**RÚIAN reference:** manifest feed updated 2026-11-01; CSV committed inventory  
**Produkční zdroj:** Supabase `public.postal_codes`, pouze `country_code='CZ'`

## Inventář a základní výsledky

- 45/45 PSČ v `sequence.json`.
- 45/45 PSČ v `sequence.json.groups` — každý kód právě jednou, žádný chybějící ani duplicitní.
- 45/45 PSČ v kanonickém RÚIAN CSV.
- 45/45 cílových českých řádků nalezeno v Supabase.
- Původní inventář 387 faktů; po doloženém doplnění v 68601 je nyní **388 faktů**.
- 45/45 řádků má po závěrečném uzavření status `validated`; 68755 bylo převedeno z `placeholder` na `validated` po výslovném pokynu uživatele a ověření úplnosti záznamu. `data_version=1` zůstává beze změny.
- **Správní údaje — průběžná kontrola:** všech 45 řádků bylo porovnáno v polích content.city, district, county, state a v souvisejících top-level sloupcích. Okres a kraj jsou konzistentní: Uherské Hradiště / Zlínský kraj. Oficiální detaily České pošty potvrdily mimo jiné 68601 Uherské Hradiště, 68704 Traplice, 68706 Velehrad, 68756 Prakšice, 68764 Horní Němčí, 68766 Květná (část Strání), 68771 Bojkovice a 68774 Starý Hrozenkov. Opraveny čtyři top-level city sloupce, které neodpovídaly sídlu obslužné pošty: 68601 Kostelany nad Moravou → Uherské Hradiště; 68704 Jankovice → Traplice; 68706 Modrá → Velehrad; 68774 Lopeník → Starý Hrozenkov. Každý zápis ověřen read-backem; pole municipality zůstalo beze změny, protože popisuje obce v poštovním obvodu.
- **Správní údaj 68732:** v JSON content.district bylo chybně uvedeno „Uherské Hradiště“, ačkoli pošta 68732 sídlí v Nezdenicích č. p. 206 a tato hodnota není místní částí sídla pošty. Pole opraveno na null; read-back potvrzen. U 68605 zůstává doložená část Mařatice a u 68766 Květná, protože pošta sídlí v této části obce Strání.
- **Sémantika překladů — 68755:** ručně zkontrolováno všech 36 cizojazyčných položek (6 faktů × 6 jazyků). U fact_003 opraven význam „tajná schránka“: EN secret hiding place, ES escondite secreto, IT rifugio segreto, NL geheime schuilplaats; současně opraveno NL Sint-Annakerk na správné Sint-Annakapel. U fact_005 opraveno pět překladových titulků DE/EN/ES/FR/IT: česká „přírodní památka“ je Naturdenkmal / natural monument / monumento natural / monument naturel, nikoli přírodní rezervace. Všechny opravy ověřeny read-backem.
- **Sémantický vzorek nedávných úprav:** 68724/fact_005, 68737/fact_011 a 68601/fact_011 byly porovnány v šesti cizojazyčných verzích; nebyla zjištěna významová chyba vyžadující opravu.
- **Sémantická revize dalších rozšířených faktů:** u 68724/fact_001–003 a fact_006, fact_007, fact_009 bylo zkontrolováno dalších 36 cizojazyčných překladů (6 faktů × 6 jazyků); bez významové chyby vyžadující opravu. Spolu s 68755 (36) a vzorkem 68724/fact_005, 68737/fact_011 a 68601/fact_011 (18) je nyní ručně prověřeno 90 cizojazyčných položek.
- **Rozšířená sémantická revize překladů:** znovu přeloženo a synchronizováno 378 cizojazyčných položek v osmi celých řádcích: 68722 (48), 68723 (48), 68725 (42), 68731 (36), 68732 (36), 68752 (60), 68753 (60) a 68767 (48). U 68724 byly doplněny dva zkrácené španělské texty (fact_004, fact_008); u 68733 byly rozšířeny francouzské a italské texty fact_001, fact_004, fact_005 a fact_012 (8 položek).
- **68753/fact_003:** český titulek změněn z formulace s pevným rokem 1866 na „Kaple sv. Rocha – připomínka morové epidemie“, protože obecní přehled uvádí 1886, zatímco farní zdroj 1866. Datum zůstává ve vlastním textu výslovně označeno jako sporné; aktualizován i český překladový titulek.
- **Délkový screening překladů:** po uvedených opravách byl znovu proveden poměrový screening délek všech cizojazyčných textů vůči českým masterům napříč 45 PSČ. Při prahu průměrného poměru pod 0,72 nebo minimálního poměru pod 0,42 nezůstal žádný podezřelý řádek. Jde pouze o screening zkrácení, nikoli o důkaz úplné jazykové správnosti všech překladů.
- **68731/fact_005 — druhová přesnost:** v šesti jazycích byly doplněny latinské názvy obojživelníků, aby se nezaměňovala kuňka ohnivá (Bombina bombina) a kuňka žlutobřichá (Bombina variegata); zachován je také skokan ostronosý (Rana arvalis) a vzácný motýl Eriogaster catax. Read-back potvrzen.
- **Duplicitní názvy:** přesná kontrola všech 388 faktů v rozsahu našla 0 opakovaných normalizovaných českých titulků. Téměř totožné příběhy a sdílené zdroje zůstávají součástí širší redakční kontroly.
- Všech 7 jazyků (cs/de/en/es/fr/it/nl) je přítomno u všech 45 řádků; počty překladových faktů odpovídají počtům master faktů a původní automatická kontrola nenašla prázdné title/text.
- Kontrola `translations.cs` proti českému masteru původně našla 4 nesoulady názvů: 68712/fact_001, 68712/fact_002, 68733/fact_006, 68733/fact_007. Všechny 4 byly opraveny pouze v příslušném poli `translations.cs.facts[].title`; read-back potvrdil 0 zbývajících nesouladů v obou řádcích.
- 0 neplatných `map_category` podle povoleného enumu ve všech 45 řádcích v původním strukturálním běhu.
- **68601:** doplněn nový `fact_011` o Slováckých slavnostech vína a otevřených památek; 11 master faktů a 11 faktů ve všech sedmi jazykových polích potvrzeno read-backem. Poloha je orientačně umístěna na Masarykovo náměstí, které oficiální městské zdroje dokládají jako hlavní dějiště části programu.
- **68724/fact_001–003, 005–007, 009:** všech sedm dříve krátkých master textů bylo rozšířeno z ověřených podkladů a všech šest cizojazyčných překladů u každého záznamu synchronizováno. Read-back všech 9 faktů potvrdil délky 388–790 znaků; žádný master text v 68724 již není pod hranicí 350 znaků. U fact_003 byly vypuštěny rozporné počty domů židovské čtvrti (různé prameny uváděly 35/26 versus 36/27) a nahrazeny lépe doloženým vývojem synagogy a polohou čtvrti.
- **68724/fact_005:** opraven významný rozpor v rozměrech mostu. Původní text uváděl 206 m délky a šířku 15,5 m; Památkový katalog NPÚ a odborný článek Stavebnictví uvádějí délku samotné nosné konstrukce 52,8 m a šířku mezi zábradlími 10,2 m. Český master text byl rozšířen na 701 znaků a synchronizováno všech šest cizojazyčných překladů.
- **68724/fact_007:** doplněny výsledky odborně publikovaného záchranného výzkumu z roku 2023: 48 sídlištních objektů, dvě kostrová pohřebiště, zemnice s keramikou pražského typu a inventář ženského hrobu. Původní příliš zúžené datování „9.–10. století“ bylo nahrazeno přesnějším popisem raně středověkého a středohradištního osídlení.
- **68724/fact_009:** doplněny parametry zvonu Ondřej, jeho původ, převoz do zvonice roku 1881, sgrafitová výzdoba Jana Köhlera a restaurátorská obnova z roku 2010.
- **68737/fact_011:** český master text rozšířen z 342 na 585 znaků doplněním doloženého kontextu pruského vpádu roku 1866; všech šest cizojazyčných překladů aktualizováno. Read-back: 14 faktů ve všech sedmi jazykových polích.
- **Krátké texty:** všech 8 původně identifikovaných master textů pod 350 znaky je nyní vyřešeno; následné read-backy potvrdily, že dotčené řádky splňují hranici.
- **Lokace — průběžný stav:** původně 48 faktů s chybějící/null `location`; po doložených doplněních zbývá **0**. Všech 48 původně chybějících/null lokací má nyní doplněný bod:
  - 68710/fact_001–003: veřejný orientační bod Obecní úřad Zlechov (souřadnice adresy z Czech POINT; `accuracy=approximate`, protože nejde o přesné archeologické naleziště).
  - 68711/fact_006: Kostel Neposkvrněného početí Panny Marie v Topolné jako orientační bod záchranného nálezu, který odborný zdroj popisuje jako nález poblíž kostela (`accuracy=approximate`).
  - 68713/fact_005: Obecní úřad Březolupy jako veřejný orientační bod pro historický cholerový hřbitov v trati Buchlov, jehož přesná poloha je podle obce nedoložená (`accuracy=approximate`).
  - 68713/fact_007: lokalita Lapač jako reprezentativní bod archeologického prostoru mezi Březolupy a Šarovy (`accuracy=area_representative`).
  - 68722/fact_003: Přírodní koupaliště Albatros jako veřejný orientační bod soustavy štěrkových jezer (`accuracy=area_representative`).
  - 68722/fact_005: zvonice Chylice u č. p. 11; souřadnice jsou adresním bodem domu, proto `accuracy=approximate`.
  - 68722/fact_006 a fact_008: Obecní úřad Ostrožská Nová Ves jako veřejný orientační bod pro historickou komunitu novokřtěnců a místní tradici kraslic (`accuracy=approximate`).
  - 68723/fact_007 a fact_008: centrum Ostrožské Lhoty jako veřejný orientační bod pro archeologický nález na konci ulice Lánka a historickou událost cholery (`accuracy=approximate`); přesné body událostí nebyly v podkladech doloženy.
  - 68725/fact_002 a fact_007: náměstí J. A. Komenského jako veřejný orientační bod pro Hluckou jízdu králů a historii města (`accuracy=approximate`).
  - 68725/fact_005: památkové domky č. p. 283 a 284 jako orientační bod tradice kroje a výšivky (`accuracy=approximate`).
  - 68725/fact_006: reprezentativní bod katastru Hluku pro soubor tří přírodních lokalit (`type=postal_area`, `accuracy=area_representative`).
  - 68731/fact_001 a fact_002: Hasoňova chalupa č. p. 102 jako přesný adresní bod muzejního a řemeslného zázemí (`accuracy=exact`).
  - 68731/fact_005: reprezentativní bod mezi přírodními památkami Ovčírka a Údolí Bánovského potoka (`type=postal_area`, `accuracy=area_representative`).
  - 68731/fact_006: kostel Narození Panny Marie jako veřejný orientační bod historické obce Šumice (`accuracy=approximate`).
  - 68738/fact_001: Nedakonice jako historická obec – veřejný orientační bod pro polohu Nového Tábora, jehož přesné umístění na zaniklém ostrově není jisté (`accuracy=historical_approximate`).
  - 68756/fact_001: Obecní úřad Pašovice jako veřejný orientační bod pro obecní historii a archeologické nálezy v trati Záhumní (accuracy=approximate).
  - 68756/fact_013: centrum historické obce Pašovice jako orientační bod pro rodiště Františky Pecháčkové; přesný rodný dům nebyl doložen (accuracy=historical_approximate).
  - 68761/fact_010: Hýblův kříž – archeologická poloha; souřadnice WGS-84 přímo publikoval Archeologický ústav AV ČR (accuracy=exact).
  - 68762/fact_002: Průhon/Kráčinky – reprezentativní bod polykulturní archeologické lokality. Bod je odvozen z odborným článkem doložené polohy přibližně 1,1 km jihozápadně od centra Dolního Němčí, proto accuracy=area_representative.
  - 68763/fact_002: vrchol Lipinka jako reprezentativní bod hradištní lokality Hradišťko; souřadnice kopce jsou doloženy odborným zdrojem, nikoli přesný obvod opevnění (accuracy=area_representative).
  - 68763/fact_005 a fact_007: kostel sv. Kateřiny jako veřejný orientační bod pro Boršický kancionál a rodiště Anežky Gorlové; přesná historická adresa není doložena (accuracy=approximate / historical_approximate).
  - 68763/fact_010: reprezentativní bod katastru Boršic u Blatnice pro šest úředně evidovaných viničních tratí (type=postal_area, accuracy=area_representative).
  - 68764/fact_002: Hřádek za domem Horní Němčí č. p. 88; adresní bod domu slouží jako blízký orientační bod pahorku (accuracy=approximate).
  - 68764/fact_004: informační panel u přírodní rezervace Drahy jako reprezentativní bod souboru pěti chráněných území (accuracy=area_representative).
  - 68764/fact_006: kostel sv. Petra a Pavla jako veřejný orientační bod pro osvobozovací boje v Horním Němčí a sousedním Slavkově (accuracy=approximate).
  - 68764/fact_010: centrum Slavkova jako historický orientační bod pro soubor místních rodáků; přesné rodné adresy nejsou doloženy (accuracy=historical_approximate).
  - 68766/fact_003: přírodní rezervace Nová hora – reprezentativní bod rozlehlého chráněného území (accuracy=area_representative).
  - 68766/fact_004: Kulturní dům Květná, Náměstí Em. Zahna 682, jako přesný adresní bod Martinských hodů (accuracy=exact).
  - 68766/fact_007: centrum Květné jako veřejný orientační bod události nouzového přistání Oty Hanzlíčka; přesné místo přistání není doloženo (accuracy=historical_approximate).
  - 68771/fact_005: Památník Jana Amose Komenského v bývalé sýpce v Komni č. p. 39; adresní bod objektu (accuracy=exact).
  - 68771/fact_008: Morový/cholerový hřbitov a krucifix na severovýchodním okraji Záhorovic; reprezentativní bod odvozený z obecného středu a polohy na severovýchodním okraji, nikoli zaměřený střed areálu (accuracy=area_representative).
  - 68724/fact_008: klasicistní kaplička v Hradišťské ulici v Kvačicích; použit blízký adresní bod č. p. 182 na stejné ulici, protože přesný bod kapličky nebyl samostatně geokódován (accuracy=approximate).
  - 68603/fact_008: kostel sv. Michaela archanděla jako veřejný orientační bod pro michalské hody a folklorní tradici Starého Města (accuracy=approximate).
  - 68801/fact_005: areál České zbrojovky v Uherském Brodě jako reprezentativní bod průmyslového areálu (accuracy=area_representative).
  - 68711/fact_007: Mokřad pod Padělky – reprezentativní orientační bod západního okraje Topolné. Použitá souřadnice je převzata z odborné práce pro blízký hydrogeologický pozorovací vrt HGS-20; nejde o zaměření hranice ani středu mokřadu, proto accuracy=area_representative a bod vyžaduje případné budoucí zpřesnění podle mapového podkladu.
  - Všechny cílené zápisy včetně těchto nových oprav byly ověřeny read-backem. U již existujících neprázdných souřadnic nebyla provedena žádná změna.
- **68711/fact_007 — Mokřad pod Padělky:** bod doplněn jako reprezentativní orientační bod západního okraje Topolné. Souřadnice pochází z blízkého hydrogeologického pozorovacího vrtu HGS-20, nikoli z přesného zaměření mokřadu; přesnost je proto výslovně nastavena na area_representative a bod je vhodné později zpřesnit z katastrálního/GIS podkladu.
- **68724/fact_008:** bod doplněn na blízkém adresním místě Hradišťská 182 v Kvačicích. Kaplička stojí při výjezdu z Kvačic na pravé straně stejné ulice; adresní bod slouží jako blízký orientační bod, nikoli jako přesné zaměření kapličky (accuracy=approximate).
- **68801:** Muzeum Jana Amose Komenského je již obsaženo v `fact_002`; nový duplicitní fakt se nepřidává. Poloha `fact_005` o České zbrojovce byla doplněna na reprezentativní bod průmyslového areálu.
- Zatím nebyla provedena publikace, změna `data_version` ani `status`, záloha, read-only lock ani Neon import.

## Tematická úplnost — úvodní průzkum

Hlavní regionální pilíře jsou v datech zastoupeny: Velká Morava (Staré Město, Sady, Modrá), Velehrad a cyrilometodějská tradice, Buchlov/Buchlovice, Kunovice a letectví, Jízda králů (Kunovice, Hluk, Vlčnov), Komenský a Uherský Brod, Nový Světlov, Kopanice a Bílé Karpaty.

**Slovácké slavnosti vína a otevřených památek:** obsahová mezera potvrzena a doplněna do 68601. Městská encyklopedie dokládá první ročník v roce 2003 a spojení programu s Masarykovým náměstím; město slavnosti označuje za nejvýznamnější kulturní událost města i regionu.

**Verbuňk:** na výslovné rozhodnutí uživatele se do tohoto bloku nezařazuje; případné samostatné zpracování patří na Hodonínsko/Kyjovsko. Nezakládat duplicitní fakt v Uherskohradišťsku.

## Uzavření auditních oblastí

1. **Geografické polohy:** všech 48 původně chybějících/null poloh bylo doplněno a ověřeno read-backem. Cílené posouzení přiměřenosti bodů 68762/fact_002 a 68771/fact_008 potvrdilo správné reprezentativní umístění. U 68711/fact_007 uživatel potvrdil, že dříve hlášený problém byl vyřešen; podle jeho pokynu se případ znovu neotvíral.
2. **Překlady:** dokončena sémantická kontrola 2 328/2 328 cizojazyčných položek (de/en/es/fr/it/nl); 379 cílených překladových oprav bylo ověřeno read-backem. Všech sedm jazykových větví je přítomno u všech 45 PSČ.
3. **Poštovní a správní údaje:** porovnáno 45/45 záznamů; opraveny čtyři top-level city hodnoty a content.district u 68732. Okres a kraj jsou konzistentní.
4. **Duplicity a sdílené zdroje:** 0 přesných duplicit českých titulků/textů. Skutečný překryv PR Kolébky / EVL Nedakonický les byl opraven rozdělením dvou odlišných chráněných entit; ostatní sdílené URL byly vyhodnoceny jako legitimní společné zdroje. Dvě opakované URL uvnitř jednotlivých faktů (68603/fact_008 a 68604/fact_008) jsou pouze drobná technická redundance, nikoli duplicitní turistické příběhy.
5. **Lifecycle 68755:** záznam má 6/6 faktů se zdroji a polohou, sedm jazykových větví po 6/6 položkách a nejkratší český master text 451 znaků. Před změnou byl ověřen cíleným read-backem. Na výslovný pokyn uživatele byl pouze status změněn z placeholder na validated; následný read-back potvrdil id=10614, country_code=CZ, status=validated, data_version=1 a 6 faktů. Obsah ani verze nebyly měněny.
6. **Technická konzistence:** inventář 45/45 PSČ je potvrzen v sequence, groups, RÚIAN CSV a Supabase; sedm jazykových větví a počty překladových faktů odpovídají master faktům. Samostatný AJV běh nebyl prováděn v souladu s auditním promptem.

**Výsledek auditu: PASS.** Všechny relevantní auditní oblasti jsou uzavřeny. Následně na výslovný pokyn uživatele proběhla publikace přesného rozsahu: 45/45 řádků má `data_version=5` a `status=published`; cílený read-back potvrdil 45 řádků, 45 published V5 a 0 výjimek. Záloha na Dropbox zůstává nedokončena: v Supabase není dostupná existující dedikovaná Edge Function pro tento přesný rozsah, která by vytvářela JSON, restore SQL a manifest s požadovaným SHA-256 read-back ověřením. Obecná `travel-backup-validated` (v2) vytváří pouze datové JSON části a manifest bez restore SQL a zapisuje do `/TRAVEL_BACKUP/DATABASE`; nebyla proto použita jako náhrada auditní zálohy. Bez read-only locku a Neon importu.
## Checkpoint

Dokončeno v tomto běhu: administrativní porovnání 45/45 záznamů; opraveny top-level city u 68601, 68704, 68706 a 68774 podle oficiálních sídel pošt a content.district u 68732 na null. Všechny změny mají read-back. U 68755 ručně zkontrolováno 36/36 cizojazyčných překladů a opraveno 9 významových/terminologických polí (4 texty fact_003 v EN/ES/IT/NL, 5 titulků fact_005 v DE/EN/ES/FR/IT); další oprava NL Sint-Annakapel read-back potvrzena. U 68724/fact_001–003 a fact_006, fact_007, fact_009 bylo navíc zkontrolováno 36 překladů bez další opravy; spolu s 68755 a vzorkem 68724/fact_005, 68737/fact_011 a 68601/fact_011 je ručně prověřeno 90 cizojazyčných položek. Přesná kontrola českých titulků i úplných textů napříč 388 fakty našla 0 duplicit. Lifecycle 68755 zůstává REVIEW REQUIRED: obsah je kompletní na úrovni 6 faktů a sedmi jazyků, ale status je placeholder a nebyl automaticky změněn. Další krok: pokračovat systematickou sémantickou kontrolou ostatních překladů, ověřením zbývajících pošt a širší kontrolou geografického přiřazení/duplicit.


## Pokračování sémantické revize — 68763

- U 68763/fact_004 byla zjištěna významová chyba ve čtyřech cizojazyčných verzích: česká „boží muka“ byla přeložena jako kamenný kříž. Opraveny title i texty v ES (pequeño santuario de piedra), FR (oratoire en pierre), IT (edicola votiva in pietra) a NL (stenen wegkapelletje). DE (Bildstöckl) a EN (wayside shrine) byly správné.
- Všech 8 změněných polí (4 titulky + 4 texty) bylo po zápisu ověřeno read-backem; český master ani ostatní jazyky nebyly měněny.
- U 68763/fact_008 a fact_009 bylo ručně porovnáno všech 14 cizojazyčných položek (2 fakta × 7 jazyků) s českým masterem; nebyla nalezena další významová chyba vyžadující opravu.
- Tento běh tedy přidal 22 ručně prověřených jazykových položek v 68763 (8 opravených + 14 bez nutnosti opravy). Dosavadní kumulativní součet ručně kontrolovaných nebo nově přeložených cizojazyčných položek se zvyšuje z 478 na **500**. Délkový screening nadále nepovažovat za náhradu plné sémantické kontroly.

- Další sémantická kontrola 68763/fact_001, fact_003, fact_005, fact_006, fact_007 a fact_010: porovnáno 42 cizojazyčných položek (6 faktů × 7 jazyků). Nalezena a opravena jedna terminologická chyba v německém titulku 68763/fact_007: „slowakischer Volkslieder“ mylně označovalo písně slovenské; správně jde o lidové písně regionu Slovácko („Volkslieder aus Slovácko“). Oprava potvrzena read-backem; zbývající kontrolované překlady bez další významové vady vyžadující opravu.
- Celkový kumulativní součet ručně prověřených nebo nově přeložených cizojazyčných položek v tomto bloku nyní činí **542** (předchozích 500 + 42 položek v tomto průchodu). Z toho je 9 nově opravených překladových polí v 68763: osm polí fact_004 a německý titulek fact_007.

- Sémantická kontrola 68764/fact_001–003: porovnáno 18 cizojazyčných položek (3 fakta × 6 jazyků). U fact_002 byla zjištěna společná nepřesnost v DE/EN/ES/FR/IT/NL: překlady zaměňovaly průměr pahorku za šířku a tvrdily, že příkop odděluje pahorek přímo od domu; český master uvádí průměr 17 m a pouze to, že pahorek odděluje příkop. Všech šest cizojazyčných textů bylo zpřesněno, doplněno bylo také přesné vyjádření nálezů zaznamenaných místními kronikáři a legenda o vojácích kuruckého velitele. Read-back všech šesti verzí potvrzen.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku se zvyšuje z 542 na **560**. Opravy v tomto průchodu: 6 textů 68764/fact_002; předchozí průchod 68763 zahrnoval 9 opravených překladových polí.

- Další sémantická kontrola 68764/fact_004–009: porovnáno 36 cizojazyčných položek (6 faktů × 6 jazyků). U fact_008 všech šest překladů vynechávalo přesný obvod kmene památné hrušně (365 cm), který je uveden v českém masteru. Doplněn do DE/EN/ES/FR/IT/NL; všech šest změn potvrzeno read-backem. Ostatní kontrolované položky v tomto rozsahu nevyžadovaly další opravu.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **596** (560 + 36). V 68764 byly opraveny texty fact_002 v šesti jazycích a fact_008 v šesti jazycích.

- Dokončena kontrola zbývajících 2 faktů v 68764 (fact_010–011): všech 12 cizojazyčných položek (2 × 6 jazyků) porovnáno s českým masterem; bez významové vady vyžadující opravu.
- Dále zkontrolováno 68763/fact_002 ve všech šesti cizích jazycích. Překlady zachovávají nejistotu v identifikaci a překryv názvů/lokalit Hradišťko, Strář–Hradišťko a Žufanova víčka; nedochází k jejich nepodloženému sloučení. Bez opravy.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **614** (596 + 12 + 6). V rámci tohoto průchodu nebyla v těchto 18 položkách nalezena další chyba.


- **Sémantická revize 68766 (Květná):** porovnáno všech 60 cizojazyčných položek (10 faktů × 6 jazyků). U fact_003 všechny překlady zkrátily přesnou polohu rezervace na jihozápadním svahu Nové hory a vynechaly část botanických údajů (hrachor panonský pravý, ostřice ptačí nožka); u fact_010 všechny překlady vynechaly č. p. 158, protilehlý Dolní Tinkův mlýn č. p. 159 a vodní náhon s dřevěným akvaduktem přes Klanečnici. Jde o zjištěné obsahové ztráty; překlady zatím nebyly změněny.
- **Sémantická revize 68771 (Bojkovice):** porovnáno všech 48 cizojazyčných položek (8 faktů × 6 jazyků). U fact_005 překlady zkracují expozici Památníku J. A. Komenského a vynechávají její zaměření na dějiny obce a odkaz učence; u fact_006 překlady neuvádějí, že kostel roku 1585 nechali postavit bratři Tetaurové, tehdejší majitelé světlovského panství. Ostatní kontrolované údaje, včetně sporného rodiště Komenského, devíti padlých letců B-17 a 67 obětí cholery, zachovávají význam a míru jistoty. Zjištěné ztráty zatím nebyly opraveny.
- Tento průchod přidal 108 ručně prověřených cizojazyčných položek (68766: 60; 68771: 48). Kumulativní počet v tomto bloku nyní činí **722** (614 + 108). Dále pokračovat kontrolou a cílenými opravami zjištěných ztrát; bez změny statusu, data_version, publikace, zálohy nebo importu.


- **Opravy po revizi 68766:** v šesti cizojazyčných verzích fact_003 doplněn jihozápadní svah Nové hory a přesnější botanický výčet (hrachor panonský pravý, ostřice ptačí nožka, orchideje); v šesti verzích fact_010 doplněno č. p. 158, protilehlý Dolní Tinkův mlýn č. p. 159 a náhon s dřevěným akvaduktem přes Klanečnici. Všech 12 aktualizovaných textů načteno zpět; české master texty beze změny.
- **Opravy po revizi 68771:** v šesti cizojazyčných verzích fact_005 doplněno, že expozice Památníku J. A. Komenského zahrnuje dějiny obce a odkaz učence; v šesti verzích fact_006 doplněno, že kostel roku 1585 nechali postavit bratři Tetauerové jako tehdejší majitelé světlovského panství. Read-back všech 12 aktualizovaných textů potvrdil neprázdné položky a jejich délky; české master texty beze změny.


- **Sémantická revize 68774 (Starý Hrozenkov, Žítková, Kopanice):** porovnáno všech 42 cizojazyčných položek (7 faktů × 6 jazyků). Překlady zachovávají datum a charakter bitvy roku 1663, osmanské a tatarské oddíly, výzkum žítkovských bohyní včetně obou posledních doložených představitelek, původ rozptýleného osídlení Kopanic, počty a čísla roubených domů ve Vyškovci, správní chronologii Vápenic i přeshraniční kořeny slavností od roku 1922 a jejich pravidelnou podobu od 1956. U fact_007 některé jazyky zobecňují konkrétní prstnatce na vzácné orchideje; význam a ochrana biotopů zůstávají zachovány, ale druhové názvy jsou vhodným kandidátem na zpřesnění v dalším průchodu. Bez bezprostřední opravy.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v tomto bloku nyní činí **764** (722 + 42). Bez změny dat v Supabase v tomto průchodu.



## Pokračování sémantické revize — 68756

- **68756 (Pašovice a Prakšice):** porovnáno všech 78 cizojazyčných položek (13 faktů × 6 jazyků) s českými master texty.
- U fact_001 bylo v překladech nepřesně převedeno historické „20 lánů“ jako obecné land units/Flächeneinheiten; opraveno na zachování české historické jednotky lán s vysvětlující glosou.
- U fact_003 bylo „měřic“ převáděno jako obecné vineyard land-units. Opraveno na zachování historické jednotky měřice s vysvětlující glosou; nebyl proveden nepodložený přepočet na moderní plochu. Zachovány počty 81 (před 1620), 114 (1749) a 99 (1767).
- U fact_008 byly doplněny údaje, které překlady vynechávaly: přímé boje v Pašovicích trvaly pět dní (26. 4.–1. 5. 1945) a boje zničily řadu domů a hospodářských budov. Zachován postup rumunských jednotek údolím Holomně, čtyři místní oběti a pohřbení tří sovětských vojáků s rumunským důstojníkem.
- U fact_009 doplněno přesné datum vyhlášení hrušně Planuše památným stromem: 1. března 2004; zachováno možné vysazení kolem roku 1750 jako nejistý údaj a účast mezi 12 finalisty Stromu roku 2008.
- Všech 24 opravených cizojazyčných textů (4 fakta × 6 jazyků) bylo načteno zpět; české master texty beze změny. Zbývajících 54 cizojazyčných položek v tomto řádku bylo zkontrolováno bez nutnosti další opravy.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **842** (764 + 78). Celkem je v průběžném soupisu 48 opravených překladových textů v dotčených řádcích 68766, 68771 a 68756; stav řádku 68774 bez oprav.
- Beze změny statusu, data_version, publikace, zálohy, read-only locku a Neon importu.



## Pokračování sémantické revize — 68761 (Vlčnov)

- **68761:** porovnáno všech 84 cizojazyčných položek (14 faktů × 6 jazyků) s českými master texty.
- U fact_001 doplněna v německém překladu chybějící závěrečná informace, že středověké dějiny Vlčnova dokládá konkrétní listina z poloviny 13. století.
- U fact_007 byly v šesti jazycích zpřesněny půdorysné části Slovácké jizby č. p. 739: sýpka je umístěna v polopatře / na půlúrovni nad hlavními místnostmi, nikoli obecně v podkroví.
- U fact_008 bylo v šesti jazycích doplněno, že druhová pestrost rezervace Kovářův žleb výrazně kontrastuje s okolní intenzivně obdělávanou zemědělskou krajinou.
- U fact_011 bylo v šesti jazycích opraveno označení „búda“: jde o nadzemní vinařský lisovní a skladovací objekt v souboru Vlčnovských búd, nikoli o běžný vinný sklep či podzemní vinnou jeskyni. Zachován výbuch granátu, zničení objektu, poškození sousedních staveb a úmrtí Dmitrije Kuriněnka.
- Všech 19 upravených cizojazyčných textů bylo po zápisu načteno zpět; české master texty beze změny. Ostatních 65 cizojazyčných položek v tomto řádku bylo zkontrolováno bez nutnosti další opravy.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **926** (842 + 84). Průběžný součet cíleně opravených překladových textů v řádcích 68766, 68771, 68756 a 68761 činí **67**.
- Beze změny statusu, data_version, publikace, zálohy, read-only locku a Neon importu.



## Pokračování sémantické revize — 68762 (Dolní Němčí)

- **68762:** porovnáno všech 60 cizojazyčných položek (10 faktů × 6 jazyků) s českými master texty. Zvláštní pozornost byla věnována rozdílným historickým datacím 1261/1358 a 1437/1505, archeologickému datování, nejisté lokalizaci bitvy na Luckém poli a aktuálnímu oznámení o plánovaném ukončení výroby obuvi v březnu 2027.
- U fact_003 čtyři překlady ES/FR/IT/NL vynechávaly závěrečné upozornění českého masteru, že místo připomíná středověký pohraniční střet, nikoli bezpečně lokalizované bojiště. Všechny čtyři texty byly doplněny; německá a anglická verze již tuto míru nejistoty zachovávaly.
- Všechny čtyři opravené texty byly načteny zpět a ověřeny. Ostatní kontrolované překlady zachovávají význam a důležitou míru nejistoty; bez dalších nutných zásahů.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **986** (926 + 60). Průběžný součet cíleně opravených překladových textů v řádcích 68766, 68771, 68756, 68761 a 68762 činí **71**.
- Beze změny statusu, data_version, publikace, zálohy, read-only locku a Neon importu.


## Pokračování sémantické revize — 68767 (Březová a Lopeník)

- **68767:** porovnáno všech 48 cizojazyčných položek (8 faktů × 6 jazyků) s českými master texty.
- Zkontrolovány Janáčkovy zápisky z Březové a studie Březovská píseň, tradiční výroba čaganů a její technologie i obchodní dosah, stavební chronologie kostela sv. Cyrila a Metoděje, záchrana Domečku č. p. 115, osmnáctidenní boje a evakuace v dubnu 1945, přesný druh hlístníku Loeselova (Liparis loeselii), rozptýlená sídelní struktura Moravských Kopanic a parametry rozhledny na Velkém Lopeníku.
- Všechny překlady zachovávají důležité letopočty, názvy, počty, druhové určení i historickou míru jistoty. U fact_005 je ve všech jazycích zachováno datum evakuace 16. dubna, osmnáctidenní trvání bojů a příjezd osvobozovacích jednotek 26. dubna. U fact_008 zůstává výška vrcholu 911 m odlišena od výšky rozhledny 21,9 m a zachováno je 101 schodů i válečná paměť vrcholu.
- **Bez nutnosti opravy.** V tomto průchodu nebyla měněna data v Supabase.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **1 034** (986 + 48). Stav zůstává REVIEW REQUIRED; bez změny statusu, data_version, publikace, zálohy, read-only locku a Neon importu.


## Pokračování sémantické revize — 68752 (Korytná)

- **68752:** porovnáno všech 60 cizojazyčných položek (10 faktů × 6 jazyků) s českými master texty.
- Zkontrolována geografická charakteristika CHKO Bílé Karpaty, chronologie kostela sv. Václava a kapličky Nejsvětější Trojice, přírodní památka Nové louky, historický pramen Smraďačka, hrušeň Pavlových, muzeum 1939–1945, historické vpády a požár roku 1895, osvobození Korytné, jmenný seznam obětí i živé folklorní tradice.
- **Oprava fact_005:** všech šest cizojazyčných verzí chybně převádělo „Tomáš Jordán z Kluže“ jako „Tomáš Jordán z Kladska“ (Kłodzko). Opraveno na Cluj ve všech šesti jazycích; všech šest aktualizovaných textů načteno zpět a ověřeno, že chybný název Kladsko nezůstal.
- Ostatní překlady zachovávají význam, data, počty i historickou míru jistoty; u fact_004 jsou některé názvy botanických druhů překládány obecněji, ale nebyla provedena nepodložená taxonomická náhrada.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **1 094** (1 034 + 60). Cíleně opraveno dalších 6 textů v 68752/fact_005.
- Beze změny statusu, data_version, publikace, zálohy, read-only locku a Neon importu.


## Pokračování sémantické revize — 68765 (Strání)

- **68765:** porovnáno všech 36 cizojazyčných položek (6 faktů × 6 jazyků DE/EN/ES/FR/IT/NL) s českými master texty.
- Revize se zaměřila na fašankový mečový tanec „pod šable“, Liechtensteinský zámeček, historickou celnici Třicátek, přírodní památky Záhumenice a Hrnčárky a kostel Povýšení sv. Kříže.
- Zjištěny opakované obsahové ztráty: u fact_001 chyběly návštěvy domácností a obřadní použití šavlí; u fact_002 stáje, vozovny a fragmenty starší ornamentální výzdoby; u fact_003 výslovný údaj o skladování odevzdaného zboží a kontext celní kontroly; u fact_004 horní povodí přítoku Klanečnice a přesné vymezení chráněných druhů; u fact_005 přesnější vzdálenost, nadmořská výška, pěnovcové prameniště a konkrétní požadavky vyhlašovacího předpisu; u fact_006 podrobnosti o sbírce mezi farníky a architektonickém významu stavby před první světovou válkou.
- Všech **36 překladových textů** bylo nově synchronizováno podle českých masterů včetně důležitých dat, místních názvů, počtů a míry jistoty. Českých master textů ani titulků se změny nedotkly.
- **Read-back PASS:** po zápisu načteno zpět všech 36 položek; žádná není prázdná, nejkratší má 659 znaků a nejdelší 830 znaků. Počet jazykových záznamů odpovídá 6 faktům × 6 jazykům.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **1 130** (1 094 + 36). Kumulativní počet cíleně opravených překladových textů nyní činí **113** (dosavadních 77 + 36).
- Beze změny statusu, data_version, publikace, zálohy, read-only locku a Neon importu. Stav bloku zůstává REVIEW REQUIRED.


## Pokračování sémantické revize — 68754 (Bánov)

- **68754:** porovnáno všech 54 cizojazyčných položek (9 faktů × 6 jazyků DE/EN/ES/FR/IT/NL) s českými master texty.
- Zkontrolovány kostel sv. Martina a socha sv. Jana Nepomuckého, archeologická lokalita Hrádek a zaniklý hrad, parašutista Josef Bublík, městečko a semenkářská tradice, epidemie cholery roku 1831, bánovská komora, nádrž Ordějov a zaniklý dvůr, evropsky významná lokalita Remízy u Bánova a současný folklorní život.
- U **fact_001** doplněny do všech jazyků vazba barokní přestavby na projekt spojovaný s Domenicem Martinellim, datace sochy sv. Jana Nepomuckého do druhé poloviny 18. století a rozlišení originálu uloženého v obřadní síni obecního úřadu od kopie na původním místě.
- U **fact_002** doplněn rok otevření andezitového lomu (1932) a skutečnost, že přírodní památka chrání výrazný projev třetihorní vulkanické činnosti.
- U **fact_003** doplněna přesná noc vysazení (27.–28. dubna 1942), lokalita Křivoklátsko, datum odhalení desky na rodném domě (20. června 2022) a druhá pamětní deska na místní škole nesoucí Bublíkovo jméno.
- U **fact_004** doplněno, že šlo o tři výroční a jeden týdenní trh, a zachován hospodářský kontext sezónního odchodu za prací i význam semenkářství pro překonávání ekonomických obtíží.
- U **fact_006** zpřesněno využití komor pro sušené plodiny i zásoby pro domácnost a hospodářství a příčiny zániku většiny staveb: rozšiřování silnice v letech 1936–1938 a proměna hospodaření.
- U **fact_007** doplněno geografické vymezení mezi Bánovem, Suchou Lozí a Bystřicí pod Lopeníkem a posloupnost zániku dvora Ordějov: zatopení při napouštění nádrže, havarijní poškození a demolice v roce 1986.
- U **fact_008** doplněna přesná rozloha překrývající se přírodní památky Remízy u Bánova (15,82 ha) a rok jejího vyhlášení (2013), odlišené od větší evropsky významné lokality Natura 2000 (67,4 ha; 2005).
- U **fact_009** doplněna tradice semenkářů a domácího pálení ovocných destilátů jako součást někdejšího obchodního a zemědělského charakteru obce.
- **fact_005 (cholera 1831):** všech šest překladů zkontrolováno; zachovávají rok, údaj „více než sto“ obětí, místo Před vrbkou, cestu směrem ke Kopcům i vysoký kříž. Bez nutnosti opravy.
- Celkem bylo nově synchronizováno **48 překladových textů** v osmi výše uvedených faktech; české master texty a titulky zůstaly beze změny. **Read-back PASS:** všech 48 změn načteno zpět; nejkratší text má 530 znaků, nejdelší 733 znaků; potvrzeno 8 faktů × 6 jazyků.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **1 184** (1 130 + 54). Kumulativní počet cíleně opravených překladových textů nyní činí **161** (113 + 48).
- Beze změny statusu, data_version, publikace, zálohy, read-only locku a Neon importu. Stav bloku zůstává REVIEW REQUIRED.


## Pokračování sémantické revize — 68751 (Nivnice)

- **68751:** porovnáno všech 60 cizojazyčných položek (10 faktů × 6 jazyků DE/EN/ES/FR/IT/NL) s českými master texty.
- Zkontrolovány Bartkův mlýn a nejistota přesného rodiště J. A. Komenského, příběh pomníku Komenského, kostel sv. Andělů strážných, expozice Nivnická izba, kaple Nejsvětější Trojice na Čupech, kaple Panny Marie Růžencové na Hůrce, Nivnická riviéra, dějiny obce, tradice babkovníků a válečné památníky.
- **fact_001:** překlady zachovávají nejistotu přesného rodiště Komenského, soukromé vlastnictví mlýna, pamětní desku z roku 1942 i časovou osu pamětní síně (otevřena 1992, od 2002 v budově školy). Bez opravy.
- **fact_002:** zachovány letopočty 1885, 1892 a 1956 i přesun sochy z Uherského Brodu do Nivnice. Bez opravy.
- **fact_003:** ve všech šesti jazycích doplněna přesná noc vysazení (27.–28. dubna 1942), lokalita Křivoklátsko, datum odhalení desky na rodném domě (20. června 2022) a druhá pamětní deska na místní škole nesoucí Bublíkovo jméno.
- **fact_004–008 a fact_010:** kontrolovány chronologie kostela, muzeální expozice, kaple, rozměry bazénů Nivnické riviéry, historická chronologie Nivnice a válečné památníky. Významné letopočty, počty, názvy a míra jistoty zůstávají zachovány; bez další nutné opravy.
- **fact_009:** v šesti jazycích doplněno, že babkovníci při obchůzce tančili s děvčaty; zachovány jsou dřevěné šavle, odměna ve slanině nebo penězích, obnovení obchůzky souborem Nivnička v roce 1993 a zapojení dětí a spolků od konce 90. let.
- V tomto průchodu bylo cíleně opraveno **12 překladových textů** (fact_003 a fact_009, vždy šest jazyků). **Read-back PASS:** všech 12 změn načteno zpět; nejkratší text má 586 znaků a nejdelší 705 znaků. Český master i české překladové pole zůstaly beze změny.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **1 244** (1 184 + 60). Kumulativní počet cíleně opravených překladových textů nyní činí **173** (161 + 12).
- Beze změny statusu, data_version, publikace, zálohy, read-only locku a Neon importu. Stav bloku zůstává REVIEW REQUIRED.


## Pokračování sémantické revize — 68741 (Medlovice a Újezdec u Osvětiman)

- **68741:** porovnáno všech 48 cizojazyčných položek (8 faktů × 6 jazyků DE/EN/ES/FR/IT/NL) s českými master texty.
- Zkontrolovány porcelanitový lom v Medlovicích, drobné památky Hostějova, vinařská historie Újezdce, kaple sv. Petra a Pavla a Petropavlovské hody, památník rumunského vojáka Nicolae Cristiho, kaple Panny Marie a kříže v Medlovicích, dějiny školy a spolků a svobodný dvorec Hostějova.
- **fact_001:** ve všech šesti jazycích doplněno, že výslunné svahy lomu hostí vedle vzácných rostlin a motýlů také další bezobratlé.
- **fact_003:** ve všech šesti jazycích zpřesněna poloha historických vinic na jižních svazích Chvístů a Medlovského kopce.
- **fact_004:** ve všech šesti jazycích doplněna tradice výstav vín; zachováno propojení Petropavlovských hodků s koncem června, Havlovských hodů a vinařského roku.
- **fact_002, fact_005–008:** překlady zachovávají místní památky, archeologický status katastru Hostějova, události osvobození 26. dubna 1945, jméno rumunského vojáka Nicolae Cristiho, 17 padlých z Újezdce v první světové válce, chronologii kaplí a křížů, školu v letech 1907–1977, spolky od let 1922/1926 a správní změny Hostějova. Bez dalších nutných oprav.
- Cíleně opraveno **18 překladových textů** (fact_001, fact_003 a fact_004, vždy šest jazyků). **Read-back PASS:** všech 18 položek načteno zpět; nejkratší má 428 znaků, nejdelší 546 znaků. Český master i české překladové pole zůstaly beze změny.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **1 292** (1 244 + 48). Kumulativní počet cíleně opravených překladových textů nyní činí **191** (173 + 18).
- Beze změny statusu, data_version, publikace, zálohy, read-only locku a Neon importu. Stav bloku zůstává REVIEW REQUIRED.


## Pokračování sémantické revize — 68742 (Osvětimany)

- **68742:** porovnáno všech 48 cizojazyčných položek (8 faktů × 6 jazyků DE/EN/ES/FR/IT/NL) s českými master texty.
- Zkontrolovány hradisko sv. Klimenta, kostel sv. Havla, středověká tvrz a buchlovské panství, soubor drobných sakrálních památek, vodní nádrž Osvětimany, Ski Park Osvětimany, Havelské hody s právem a kroj a pomník obětem světových válek.
- U hradiska sv. Klimenta překlady zachovávají zásadní míru nejistoty: místní tradice spojuje horu s Cyrilem a Metodějem a ostatky sv. Klimenta, avšak hrob Metoděje ani velkomoravský klášter nebyly archeologicky prokázány. Zachována je také chronologie augustiniánského proboštství (doklady od 1358, zničení husity 1421).
- U kostela sv. Havla jsou zachovány stavební období, 38m věž, kazatelna ze 17. století, varhany Karla Neussera z roku 1889 a výmalba kopule Josefem Kubíčkem roku 1906.
- Kontrola dalších faktů potvrdila správné zachování údajů o středověké tvrzi a připojení k buchlovskému panství, památkách a hraničních kamenech, rozloze nádrže 7,4 ha a absenci pravidelného hygienického monitoringu vody, parametrech Ski Parku (400m červená, 100m dětská trať, převýšení 98m), kroji a zaniklém zvyku „mlácení kačera“ i jménech obětí nacistické okupace Rudolfu Cvekovi a Antonínu Krmencovi.
- **Bez nutnosti opravy.** Všech 48 překladů zachovává podstatné informace, letopočty, počty, názvy a míru jistoty; v tomto průchodu nebyla měněna data v Supabase.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **1 340** (1 292 + 48). Kumulativní počet cíleně opravených překladových textů zůstává **191**.
- Beze změny statusu, data_version, publikace, zálohy, read-only locku a Neon importu. Stav bloku zůstává REVIEW REQUIRED.


## Pokračování sémantické revize — 68738 (Nedakonice)

- **68738:** porovnáno všech 54 cizojazyčných položek (9 faktů × 6 jazyků DE/EN/ES/FR/IT/NL) s českými master texty.
- Zkontrolovány husitský Nový Tábor, klášterní mlýny, kostel sv. Floriána, archeologické dějiny od neolitu, přírodní rezervace Kolébky a evropsky významná lokalita Nedakonický les, zdymadlo Baťova kanálu, osvobození Nedakonic, železnice a elektrifikace a památky ve veřejném prostoru.
- **fact_002:** ve všech šesti jazycích doplněno, že podle historického soupisu šlo o největší mlýny na Moravě; zachovány počty mlecích stolic (6 a 5), další provozy (krupárna, výroba kaše, olejna a pila) i konec provozu roku 1872.
- **fact_009:** ve všech šesti jazycích doplněny materiál podstavce sochy sv. Jana Nepomuckého (pískovec) a oděv světce (kanovnické roucho); zachováno datování sochy do roku 1740.
- Ostatní kontrolované překlady zachovávají důležité údaje včetně nejisté přesné polohy Nového Tábora, počtu a velikosti mlýnských provozů, data vysvěcení kostela sv. Floriána (21. října 1934), rozloh chráněných území (95,86 ha a přibližně 1 525 ha), rozměrů plavební komory (67,8 × 5,3 m), osvobození 28. dubna 1945, počtů obětí a data odhalení památníku 5. května 1946.
- Cíleně opraveno **12 překladových textů** (fact_002 a fact_009, vždy šest jazyků). **Read-back PASS:** všech 12 položek načteno zpět; nejkratší má 407 znaků, nejdelší 619 znaků. Český master i české překladové pole zůstaly beze změny.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **1 394** (1 340 + 54). Kumulativní počet cíleně opravených překladových textů nyní činí **203** (191 + 12).
- Beze změny statusu, data_version, publikace, zálohy, read-only locku a Neon importu. Stav bloku zůstává REVIEW REQUIRED.


## Pokračování sémantické revize — 68710 (Zlechov)

- **68710:** porovnáno všech 48 cizojazyčných položek (8 faktů × 6 jazyků DE/EN/ES/FR/IT/NL) s českými master texty.
- Zkontrolovány archeologické lokality Valy a Padělky, slovanská polozemnice Za Branou, nejstarší paleolitické a neolitické nálezy, hospodářské dějiny vinohradnictví a lesních práv, památky Memento mori a smírčí kříž, kostel sv. Anny, památná lípa a boje při osvobození Zlechova.
- Překlady zachovávají počty a datace (198 sídlištních objektů, výzkum 1964–1969, mince Hadriana, 57 měřic vinic, smlouva z 6. července 1555 a konec dávek 1707), stejně jako rozlišení Valů a Padělků a nejistotu u nejstarší písemné zmínky, která pochází z falza ze 13. století.
- U památek zůstává správně uvedeno datování Božích muk (1674), sochy sv. Jana Nepomuckého (1733), smírčího kříže (17. století; originál ve Slováckém muzeu, kopie na místě od 2018), kostela sv. Anny (slavnostní vysvěcení 16. října 1994; základní kámen požehnal Jan Pavel II. 22. dubna 1990) i lípy (přibližně 23 m, obvod 270 cm; pravděpodobná výsadba kolem 1907).
- Překlady zachovávají také osvobození 30. dubna 1945, 14 padlých rumunských vojáků, 11 místních obětí okupace a 7 židovských obyvatel zavražděných v koncentračních táborech.
- **Bez nutnosti opravy.** Všech 48 překladů zachovává podstatné informace, důležitá čísla, názvy i míru jistoty; v tomto průchodu nebyla měněna data v Supabase.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **1 442** (1 394 + 48). Kumulativní počet cíleně opravených překladových textů zůstává **203**.
- Beze změny statusu, data_version, publikace, zálohy, read-only locku a Neon importu. Stav bloku zůstává REVIEW REQUIRED.


## Pokračování sémantické revize — 68711 (Topolná)

- **68711:** porovnáno všech 48 cizojazyčných položek (8 faktů × 6 jazyků DE/EN/ES/FR/IT/NL) s českými master texty.
- Zkontrolovány dlouhovlnný vysílač Topolná, muzeum v přírodě se usedlostmi č. p. 90 a 93, středověké dějiny obce, kostel Neposkvrněného početí Panny Marie a zvony zabavené roku 1942, folklorní soubory Topolanka a Včelaran, eneolitická mísa kultury zvoncovitých pohárů, mokřad Pod Padělky a památník obětí okupace a vojákům Rudé armády.
- **fact_002:** v šesti jazycích doplněna architektonická charakteristika tradičního pomoravského domu z nepálených cihel s komorou v patře a hospodářským traktem. Zachována odlišná role usedlosti č. p. 93 (expozice bydlení a praní/rybářství) a kovárny v č. p. 90.
- **fact_003:** v šesti jazycích doplněn velký panský dvůr jako součást převážně zemědělského charakteru obce; zachována směna obcí potvrzená listinou Jana Lucemburského roku 1318, zástavy biskupů, prodej Zdeňkovi z Vartenberka roku 1582 a příslušnost k napajedelskému panství do roku 1848.
- **fact_001, fact_004–008:** překlady zachovávají parametry vysílače (270 kHz, 1,5 MW, 270m stožáry, konec vysílání 31. 12. 2021 a odstřel 28. 7. 2022), církevní stavbu a ztracené čtyři zvony, folklorní chronologii 1899/1960 a termín hodů, nejistotu pohřebního výkladu eneolitické mísy (2300–2000 př. n. l.), obnovu mokřadu a šest neznámých sovětských vojáků v pamětním zápisu. Bez dalších nutných oprav.
- Cíleně opraveno **12 překladových textů** (fact_002 a fact_003, vždy šest jazyků). **Read-back PASS:** všech 12 položek načteno zpět; nejkratší má 527 znaků, nejdelší 654 znaků. Český master i české překladové pole zůstaly beze změny.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **1 490** (1 442 + 48). Kumulativní počet cíleně opravených překladových textů nyní činí **215** (203 + 12).
- Beze změny statusu, data_version, publikace, zálohy, read-only locku a Neon importu. Stav bloku zůstává REVIEW REQUIRED.


## Pokračování sémantické revize — 68713 (Březolupy)

- **68713:** porovnáno všech 42 cizojazyčných položek (7 faktů × 6 jazyků DE/EN/ES/FR/IT/NL) s českými master texty.
- Zkontrolovány březolupský zámek a Podzámčí, kostel Nanebevzetí Panny Marie, barokní socha sv. Jana Nepomuckého, plochodrážní ovál, epidemie cholery roku 1866 a zaniklý hřbitov, rybník Hluboček a lom Chrástka a archeologické polohy v trati Lapač.
- Překlady zachovávají chronologii zámku (tvrz doložená 1600, zpustošení vsi 1621, raně barokní přestavba od 1650, archeologický výzkum 2018 se 148 artefakty, Baťa od 1929 a konfiskace 1949), stejně jako fáze výstavby kostela (1774/1785/1788/1802), vznik samostatné farnosti 1857 a přístavbu věže 1873.
- U sochy sv. Jana Nepomuckého je zachováno datum 1727, donátorka Marie Františka Forgáčová, opatrně formulované autorství Antona Rigy i přemístění roku 1867. Plochá dráha zachovává údaje 10 000 m³ zeminy, 10 000 pracovních hodin, první závod 16. července 1961 a návštěvnost 2 500 / 10 000 / 11 000 diváků.
- Překlady cholery zachovávají všech 83 obětí, období 3. srpna až 25. září 1866, jedenáct úmrtí dne 14. srpna, údaj o 59 z 180 domů a nejistou polohu zaniklého hřbitova. U archeologického Lapače zůstává zachována nejistota slovanského datování do 9. století i pozdně laténský horizont přibližně 120–50 př. n. l.; přesné sondy nejsou nepodloženě geolokalizovány.
- **Bez nutnosti opravy.** Všech 42 překladů zachovává podstatné informace, důležitá čísla, názvy i míru jistoty; v tomto průchodu nebyla měněna data v Supabase.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **1 532** (1 490 + 42). Kumulativní počet cíleně opravených překladových textů zůstává **215**.
- Beze změny statusu, data_version, publikace, zálohy, read-only locku a Neon importu. Stav bloku zůstává REVIEW REQUIRED.


## Pokračování sémantické revize — 68712 (Bílovice, Mistřice, Kněžpole, Částkov, Javorovec)

- **68712:** porovnáno všech 48 cizojazyčných položek (8 faktů × 6 jazyků DE/EN/ES/FR/IT/NL) s českými master texty.
- Zkontrolovány zámek Bílovice a rod Logothettiů, kostel Narození sv. Jana Křtitele, pravěké a velkomoravské nálezy v Kněžpoli, tvrz Val/Hrádek v Mistřicích, javorovská kaple a příběh Františka Josefa Bulína, Částkovské komory a sušárna ovoce, přírodní park Prakšická vrchovina a poslední samostatná komora ve Zlámanci.
- **fact_001:** do všech šesti jazyků doplněn park jako součást zámeckého areálu; zachována pozdně barokní podoba, empírová úprava v první čtvrtině 19. století a kulturní role Logothettiů.
- **fact_002:** do všech šesti jazyků doplněno, že písemný doklad z roku 1366 souvisí s majetkovou dohodou náležející k faře; zachována stavební chronologie, obrazy Ignáce Viktorina Raaba a nástěnná malba datovaná 1738.
- **fact_007:** do všech šesti jazyků doplněn pravý břeh Olšavy a význam území pro teplomilné druhy živočichů, které český master uvádí vedle mozaiky stanovišť.
- Ostatní překlady zachovávají důležité údaje: velkomoravský hrob v Kněžpoli a jeho výbavu, vpády Bočkajovců 1604–1605 a Švédů 1643, příběh Bulína a kaple, komoru a sušárnu v Částkově, i konstrukci poslední samostatné komory ve Zlámanci. Bez dalších nutných oprav.
- Cíleně opraveno **18 překladových textů** (fact_001, fact_002 a fact_007, vždy šest jazyků). **Read-back PASS:** všech 18 položek načteno zpět; nejkratší má 516 znaků a nejdelší 598 znaků. Český master i české překladové pole zůstaly beze změny.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **1 580** (1 532 + 48). Kumulativní počet cíleně opravených překladových textů nyní činí **233** (215 + 18).
- Beze změny statusu, data_version, publikace, zálohy, read-only locku a Neon importu. Stav bloku zůstává REVIEW REQUIRED.


## Pokračování sémantické revize — 68703 (Babice a okolí)

- **68703:** porovnáno všech 48 cizojazyčných položek (8 faktů × 6 jazyků DE/EN/ES/FR/IT/NL) s českými master texty.
- Zkontrolovány Baťův kanál v Babicích (přístaviště, akvadukt Kudlovského potoka a plavební komora Uhliska), muzeum na Mýtince, kostel sv. Anny v Huštěnovicích, Kateřinské hody s právem, kudlovické vinohrady a sklepy, kaple sv. Jana Křtitele se sousoším Křtu Krista, morová kaplička v Kudlovicích a dům Strmenských.
- Překlady zachovávají technické detaily kanálu, vybavení přístaviště a propojení mostu s plavební komorou; u kostela sv. Anny zůstávají správné roky 1873–1877, výška věže 39,82 m a zavěšení tří zvonů 8. dubna 1877.
- U Kateřinských hodů je zachována chronologie 1921/1923, přivezení hodového práva z Kostelan a datum svátku 25. listopadu; u vinařství první doklad 1466 a výměra 31 ha v Paňhájích roku 1657.
- U kaple sv. Jana Křtitele zůstává opatrně formulované autorství Ondřeje Zahnera, odkaz Jana Tomaštíka i místní tradice o nalezeném pokladu. U morové kapličky je zachována nejistota přesného roku výstavby (po 1663) a zápis mezi památky 17. května 1999. U domu Strmenských je zachován dar obci roku 1986 a prohlášení kulturní památkou 10. září 1998.
- **Bez nutnosti opravy.** Všech 48 překladů zachovává podstatné informace, důležitá čísla, názvy a míru jistoty; v tomto průchodu nebyla měněna data v Supabase.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **1 628** (1 580 + 48). Kumulativní počet cíleně opravených překladových textů zůstává **233**.
- Beze změny statusu, data_version, publikace, zálohy, read-only locku a Neon importu. Stav bloku zůstává REVIEW REQUIRED.


## Pokračování sémantické revize — 68704 (Jankovice, Košíky, Sušice, Huštěnovice, Traplice)

- **68704:** porovnáno všech 36 cizojazyčných položek (6 faktů × 6 jazyků DE/EN/ES/FR/IT/NL) s českými master texty.
- Zkontrolovány kostel Nanebevzetí Panny Marie v Jankovicích a jeho netopýří kolonie, kaple v Košíkách a Na Sýpčinách, pravěké a středověké osídlení Sušic, kostel sv. Anny v Huštěnovicích, Kateřinské hody s právem, kudlovické kaple a vinohrady a bývalý obecní dům v Traplicích, kde dnes sídlí pošta 68704.
- Překlady zachovávají spor Jankovic a Košíků o umístění kostela a poměr financování (2/3 náboženský fond, 1/3 obecní práce), druhy netopýrů v půdním prostoru a věži, dar 50 zlatých na kapli v Košíkách, datum vysvěcení 15. září 1889, paleolitický nález z Kocovů přibližně 80 000 let starý a archeologicky doloženou tvrz zakladatele Suche.
- Zachována je také chronologie Kateřinských hodů (počátky 1921, první stárci 1923), vinařská data (1466 a 31 ha v Paňhájích roku 1657), datace kaple sv. Jana Křtitele (1747), opatrně formulované autorství Ondřeje Zahnera a obnova roku 1999, stejně jako náklady kaple v Traplicích (8,269 mil. Kč), svěcení 5. září 2009 a 781. výročí obce.
- U pošty je zachováno přesné sídlo Traplice č. p. 240, bývalý obecní dům z roku 1927 a současné funkce knihovny a dalších služeb. **Bez nutnosti opravy.** Všech 36 překladů zachovává podstatné informace, důležitá čísla, názvy a míru jistoty; v tomto průchodu nebyla měněna data v Supabase.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **1 664** (1 628 + 36). Kumulativní počet cíleně opravených překladových textů zůstává **233**.
- Beze změny statusu, data_version, publikace, zálohy, read-only locku a Neon importu. Stav bloku zůstává REVIEW REQUIRED.


## Pokračování sémantické revize — 68705 (Jalubí)

- **68705:** porovnáno všech 30 cizojazyčných položek (5 faktů × 6 jazyků DE/EN/ES/FR/IT/NL) s českými master texty.
- Zkontrolovány replika větrného mlýna holandského typu, barokní kostel sv. Jana Křtitele, dvojice mýtných kamenů, historické hrnčířství a rozhledna Špačkárna ve Velehradských vinohradech.
- Překlady zachovávají nejistotu datace původního mlýna (pravděpodobně kolem 1840), jeho rozebrání 1938, vznik repliky 2007–2008 podle jediné fotografie, původ kamenů ze stodoly v Zahnašovicích, kolaudaci v lednu 2009 i náklady pod milion korun.
- U kostela zůstává chronologie gotického předchůdce (doklad 1405, zánik za husitských válek), dokončení barokní stavby 1763, spolupráce Ignáce Raaba a Ondřeje Schweigela a obnova hlavního oltáře 2014. U mýtných kamenů jsou zachovány iniciály C. W., osmiramenné kolo, doklad 1689 a dvojí funkce: vymezení klášterního majetku i výběr mílového mýta.
- Hrnčířství zachovává založení cechu 1721, odbytiště Břeclav a Šaštín a jména posledních hrnčířů Josefa Vojtka a Františka Achillese (zemřeli 1937). U rozhledny jsou zachovány rok 2026, výška přibližně 6 m, vinařství Hruška, výhledové body i historický význam hotařských budek a plašení špačků.
- **Bez nutnosti opravy.** Všech 30 překladů zachovává podstatné informace, důležitá čísla, názvy a míru jistoty; v tomto průchodu nebyla měněna data v Supabase.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **1 694** (1 664 + 30). Kumulativní počet cíleně opravených překladových textů zůstává **233**.
- Beze změny statusu, data_version, publikace, zálohy, read-only locku a Neon importu. Stav bloku zůstává REVIEW REQUIRED.


## Pokračování sémantické revize — 68706 (Velehrad)

- **68706:** porovnáno všech 18 cizojazyčných položek (3 fakta × 6 jazyků DE/EN/ES/FR/IT/NL) s českými master texty.
- Zkontrolovány dějiny cisterciáckého kláštera a baziliky, národní cyrilometodějská pouť a Dny lidí dobré vůle, kostel Zjevení Páně (Cyrilka) a barokní památky v předpolí klášterního areálu.
- Překlady zachovávají založení kláštera roku 1205, vysvěcení východní části chrámu 1228, husitské vypálení 1421, požár 1681, titul basilica minor z roku 1928, rozšíření zasvěcení roku 1931 a Zlatou růži od Jana Pavla II. z roku 1985.
- U pouti zůstává správně uvedeno konání kolem 5. července, desetitisíce účastníků, návštěva Jana Pavla II. v dubnu 1990 a zásadní rozlišení současného Velehradu od velkomoravského Veligradu.
- U Cyriliky zůstává zachována pravděpodobná datace na konec 13. století a původní funkce pro návštěvníky v době přísné klauzury; dále kaple sv. Jana Nepomuckého z 1715, most přes Salašku 1764–1766 se sochami Ondřeje Schweigela a rozšíření Rozálky roku 1715 po překonané morové epidemii.
- **Bez nutnosti opravy.** Všech 18 překladů zachovává podstatné informace, důležitá data, názvy a míru jistoty; v tomto průchodu nebyla měněna data v Supabase.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **1 712** (1 694 + 18). Kumulativní počet cíleně opravených překladových textů zůstává **233**.
- Beze změny statusu, data_version, publikace, zálohy, read-only locku a Neon importu. Stav bloku zůstává REVIEW REQUIRED.


## Pokračování sémantické revize — 68707 (Tupesy)

- **68707:** porovnáno všech 42 cizojazyčných položek (7 faktů × 6 jazyků DE/EN/ES/FR/IT/NL) s českými master texty.
- Zkontrolovány Muzeum tupeské keramiky a tupeská růže, slovanská polozemnice Za Branou, kaple Navštívení Panny Marie a hrnčířský kříž, barokní Boží muka a socha sv. Jana Nepomuckého, pobyty Svatopluka Čecha a Aloise Kalvody, památník návštěvy Jana Pavla II. a živé slovácké obyčeje včetně obnovy mužského lajblu.
- **fact_001:** opraven španělský překlad „Habaner Majolika“ — dosavadní „mayólica de los habanos“ mylně odkazovalo na kubánské doutníky. Nově „mayólica habánica, vinculada a la tradición de los anabaptistas“ přesněji zachovává odkaz na habánskou majoliku.
- **fact_004:** opraven nizozemský překlad „boží muka“: dosavadní „wegkruis“ označovalo kříž u cesty, správně je „wegkapelletje“ (drobná sakrální kaplička / wayside shrine). Ostatní jazykové ekvivalenty (Bildstock, wayside shrine, humilladero, oratoire, edicola votiva) význam zachovávají.
- Ostatní překlady zachovávají chronologii muzea (1982/1991), hrnčířství (14 hrnčířů roku 1909, působení Jaroslava Úředníčka 1914–1920), první písemnou zmínku 1220 a klášterní majetek 1250, kapli 1851–1857, památky 1677 a 1735, kulturní návštěvy 1881/1915 a desku z 1913, přistání Jana Pavla II. 22. dubna 1990 i památník z 30. května 2021.
- Cíleně opraveny **2 překladové texty** (ES/fact_001 a NL/fact_004). **Read-back PASS:** oba texty načteny zpět a ověřeny konkrétními kontrolními výrazy; české master texty a ostatní překlady beze změny.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **1 754** (1 712 + 42). Kumulativní počet cíleně opravených překladových textů nyní činí **235** (233 + 2).
- Beze změny statusu, data_version, publikace, zálohy, read-only locku a Neon importu. Stav bloku zůstává REVIEW REQUIRED.


## Pokračování sémantické revize — 68708 (Buchlovice, Buchlov, Břestek, Chabaně)

- **68708:** porovnáno všech 48 cizojazyčných položek (8 faktů × 6 jazyků DE/EN/ES/FR/IT/NL) s českými master texty.
- Zkontrolovány zámek Buchlovice a schůzka ministrů Aehrenthala a Izvolského v roce 1908, hrad Buchlov, kaple sv. Barbory na Modle a rodové hrobky, sirné lázně Smraďavka/Leopoldov, Břestecká skála, sekvojovec na Chabaních, dějiny Břestku a přírodní rezervace Holý kopec s pravěkým hradištěm.
- **fact_005:** opraven španělský překlad vegetace Břestecké skály. Původní „robledales-hayedos“ znamenalo dubovo-bukové lesy, zatímco český master uvádí karpatské dubohabřiny. Nově „robledales-carpeñales“ zachovává habr; ostatní jazyky měly správné dubohabřiny.
- **fact_008:** opraven francouzský výraz „oppidum“ pro pravěké hradiště Holého kopce, protože mohl nepodloženě naznačovat konkrétní typ keltského opevněného sídla. Nově „site fortifié préhistorique“ zachovává neutrální význam českého „hradiště“.
- Ostatní překlady zachovávají dataci a rodové vazby zámku, diplomatické jednání 15.–16. září 1908, královský status a nikdy nedobytý hrad Buchlov, čtyři hrobky pod kaplí sv. Barbory, sirný pramen popsaný roku 1580 Tomášem Jordánem z Klausenburgu, rozměry Břestecké skály a plochu přírodní památky, parametry sekvojovce (32 m, obvod 612 cm) i nejistotu tvrzení o jeho evropském prvenství podle objemu kmene.
- Cíleně opraveny **2 překladové texty** (ES/fact_005 a FR/fact_008). **Read-back PASS:** oba texty načteny zpět a ověřeny konkrétními kontrolními výrazy; české master texty a ostatní překlady beze změny.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **1 802** (1 754 + 48). Kumulativní počet cíleně opravených překladových textů nyní činí **237** (235 + 2).
- Beze změny statusu, data_version, publikace, zálohy, read-only locku a Neon importu. Stav bloku zůstává REVIEW REQUIRED.


## Pokračování sémantické revize — 68709 (Boršice, Stříbrnice, Tučapy)

- **68709:** porovnáno všech 60 cizojazyčných položek (10 faktů × 6 jazyků DE/EN/ES/FR/IT/NL) s českými master texty.
- Zkontrolovány paleolitické sídliště lovců mamutů na Chrástce, boršické vinařství a historické sklepy, kostel sv. Václava a cisterciácká obnova, lovecké právo ve Stříbrnicích, kaple sv. Prokopa a zvon Jana Křtitele Malečka, kostel sv. Prokopa, Stříbrnické paseky, pravěké a středověké Tučapy, přírodní památka Koukolky a kostel sv. Cyrila a Metoděje.
- **fact_005:** opravena významová chyba ve španělštině. Původní „campana de madera“ znamenalo dřevěný zvon; český master uvádí dřevěnou zvonici na místě dnešní kaple. Nově „campanario de madera“ správně označuje zvonici. Samostatně zůstává uvedena dochovaná zvonová hlavice odlita roku 1692 Janem Křtitelem Malečkem.
- Ostatní překlady zachovávají dataci gravettienského osídlení 26–24 tisíc let před současností, nález mamutího klu roku 1902, vinařskou tradici od 14. století a 91 ha vinic roku 1669, obnovu kostela cisterciáky po roce 1453, dvanáct stříbrnických lovčích a zánik loveckého práva roku 1749, zvon z roku 1692 a kapli 1749–1750, kostelní věž 33,3 m, 27 padlých z první světové války, historii pasek a jejich začlenění do Přírodního parku Chřiby, dataci Tučap 1131, seznam paleolitických poloh, rozlohu Koukolků 1,3615 ha a vysvěcení kostela v Tučapech roku 1934.
- Cíleně opraven **1 překladový text** (ES/fact_005). **Read-back PASS:** text načten zpět; ověřeno „campanario de madera“ a nepřítomnost chybného „campana de madera“. Český master i ostatní překlady zůstaly beze změny.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **1 862** (1 802 + 60). Kumulativní počet cíleně opravených překladových textů nyní činí **238** (237 + 1).
- Beze změny statusu, data_version, publikace, zálohy, read-only locku a Neon importu. Stav bloku zůstává REVIEW REQUIRED.


## Pokračování sémantické revize — 68603 (Staré Město)

- **68603:** porovnáno všech 48 cizojazyčných položek (8 faktů × 6 jazyků DE/EN/ES/FR/IT/NL) s českými master texty.
- Zkontrolovány velkomoravské sídliště a Veligrad, Památník Velké Moravy a Cyrilometodějské centrum, lokalita Na Špitálkách, kostel sv. Michaela a hřbitovní kaple sv. Jana Křtitele, současný kostel sv. Ducha, KOVOZOO, přístaviště na Baťově kanálu a michalské hody Dolňácka.
- **fact_006 (KOVOZOO):** ve španělštině, francouzštině, italštině a nizozemštině doplněno, že součástí areálu je také muzeum veteránů / historických vozidel a kovářská expozice. Původní překlady tyto dvě samostatné součásti areálu zobecňovaly nebo vynechávaly. Německá a anglická verze již obsahovaly Oldtimermuseum / vintage vehicle museum a Schmiedeausstellung / blacksmithing exhibition.
- Ostatní překlady zachovávají nejistotu přesného ztotožnění Veligradu s dnešním sídlem, téměř 200 hrobů v nekropoli Na Valách, 158 hrobů na Špitálkách (56 v předsíni a okolí), chronologii kostela sv. Michaela, symboliku kostela sv. Ducha a věž 42 m, založení cukrovaru Mayů 1867, konec výroby 1998, otevření KOVOZOO 21. dubna 2012 a více než 500 kovových skulptur, technické parametry přístaviště i termín michalských hodů.
- Cíleně opraveny **4 překladové texty** (ES/FR/IT/NL, fact_006). Zápis do jediného řádku 68603 a následné načtení zpět potvrdily všechny čtyři aktualizované texty; český master ani ostatní jazyky nebyly změněny.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **1 910** (1 862 + 48). Kumulativní počet cíleně opravených překladových textů nyní činí **242** (238 + 4).
- Beze změny statusu, data_version, publikace, zálohy, read-only locku a Neon importu. Stav bloku zůstává REVIEW REQUIRED.


## Pokračování sémantické revize — 68604 (Kunovice, Podolí, Popovice)

- **68604:** porovnáno všech 54 cizojazyčných položek (9 faktů × 6 jazyků DE/EN/ES/FR/IT/NL) s českými master texty.
- Zkontrolovány Panský dvůr a dějiny Kunovic, kostel sv. Petra a Pavla, Jízda králů, Slovácké letecké muzeum, Aircraft Industries a letiště Kunovice, historie Podolí a dvě kaple, Popovice a zvon z roku 1508, Potomákovo muzeum a pohyblivý betlém a Amfík Bukovina.
- **fact_001:** doplněna úprava areálu v 19. století a přesné datum prohlášení kulturní památkou (15. září 1994) ve všech šesti jazycích.
- **fact_002:** doplněno jméno faráře Bartoloměje, kaplana královny Konstancie, uvedeného v přímém dokladu farnosti roku 1235; zpřesněna vazba na faráře Jana Nepomuka Merttena při přestavbě 1759–1761.
- **fact_003:** zpřesněn rozsah zápisu UNESCO: na seznam nehmotného kulturního dědictví byla roku 2011 zapsána tradice Jízdy králů na jihovýchodní Moravě, nikoli výhradně kunovická lokální slavnost. Místní varianta v Kunovicích zůstává správně samostatně popsaná.
- **fact_009:** doplněno, že Amfík Bukovina vedle koncertů a sportovních aktivit nabízí také ubytování a letní venkovní posezení.
- Ostatní překlady zachovávají počty a data Panského dvora, zvonů Marie a Josef z roku 1991, obnovení Jízdy králů v roce 1996, prototyp XL-410 Matylda s prvním letem 16. dubna 1969 a evidenci muzejní sbírky od 2018, výrobu více než 1 200 letounů L-410 a provoz neveřejného mezinárodního letiště, rozdílné písemné datace Podolí 1220/1228 a Popovic 1220/1247, přenesení zvonu z roku 1508 v roce 1948 a desetiminutovou scénu pohyblivého betléma. Zachována i výslovná poznámka, že betlém byl o Vánocích 2025 dočasně mimo provoz.
- Cíleně opraveno **24 překladových textů** (fact_001, fact_002, fact_003 a fact_009, vždy šest jazyků). **Read-back PASS:** všech 24 změn načteno zpět; nejkratší text má 528 znaků, nejdelší 687 znaků. Český master i české překladové pole zůstaly beze změny.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **1 964** (1 910 + 54). Kumulativní počet cíleně opravených překladových textů nyní činí **266** (242 + 24).
- Beze změny statusu, data_version, publikace, zálohy, read-only locku a Neon importu. Stav bloku zůstává REVIEW REQUIRED.


## Pokračování sémantické revize — 68605 (Mařatice)

- **68605:** porovnáno všech 36 cizojazyčných položek (6 faktů × 6 jazyků DE/EN/ES/FR/IT/NL) s českými master texty.
- Zkontrolovány historické vinohrady a měšťanské sklepy ve Vinohradské ulici, Park Rochus a lokalita Natura 2000, skanzen Rochus, kaple sv. Rocha a morová paměť, kostel Nanebevzetí Panny Marie s varhanami Antonína Salingera a památná mařatická oskeruše.
- **fact_002:** nalezena zásadní taxonomická chyba v pěti jazycích: „bourovec trnkový“ byl zaměněn za motýla Thecla betulae (ostružáček trnkový / brown hairstreak). Správným druhem je bourovec trnkový **Eriogaster catax**, můra. Všech šest jazykových verzí nyní výslovně uvádí Eriogaster catax; použity odpovídající běžné názvy a vědecký název pro jednoznačnost. Zápis ve všech šesti jazycích byl ověřen read-backem.
- Ostatní překlady zachovávají nejstarší doklady vinohradů (nejpozději 16. století), vznik sklepů od druhé poloviny 17. století, původní lis v domě U Lisu, rozlohu Parku Rochus téměř 60 ha, počty více než 100 druhů ptáků a 50 druhů motýlů, starou stodolu přenesenou z Břestku, dvě usedlosti a vinný sklep ve skanzenu, chronologii kaple sv. Rocha a sochy sv. Rozálie, stavbu kostela 1613–1614, 315 píšťal varhan a jejich obnovu 2022 i záchranu potomstva oskeruše vysazeného v listopadu 2019.
- Cíleně opraveno **6 překladových textů** (fact_002, všech šest jazyků). **Read-back PASS:** všech šest položek obsahuje Eriogaster catax; český master i ostatní fakta zůstaly beze změny.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **2 000** (1 964 + 36). Kumulativní počet cíleně opravených překladových textů nyní činí **272** (266 + 6).
- Beze změny statusu, data_version, publikace, zálohy, read-only locku a Neon importu. Stav bloku zůstává REVIEW REQUIRED.


## Pokračování sémantické revize — 68606 (Štěpnice)

- **68606:** porovnáno všech 18 cizojazyčných položek (3 fakta × 6 jazyků DE/EN/ES/FR/IT/NL) s českými master texty.
- Zkontrolovány původní měšťanské ovocné štěpnice založené roku 1729 a následná výstavba sídlišť Mojmír a Mojmír II, životní příběh malíře a operního zpěváka Bedřicha Jana Loydolta a veřejná socha Chlapec s kohoutem od Jana Habarty a Arnošta Kubečky.
- Překlady zachovávají rozdělení pozemků mezi měšťanské domy, proměnu sadů a luk v obytnou čtvrť, chronologii Mojmíru II (1973–1978), zatčení Loydolta gestapem v listopadu 1939 kvůli karikaturám nacistického Německa a jeho přibližně dvacetiletý pobyt v zahradním domku ve Štěpnicích.
- U sochy zůstává správně uvedena životní velikost, kamenný podstavec, kohout držený oběma rukama, rok 1982, spolupráce architekta Arnošta Kubečky a titul národní umělec udělený Janu Habartovi roku 1985.
- **Bez nutnosti opravy.** Všech 18 překladů zachovává podstatné informace, důležitá data, názvy a míru jistoty; v tomto průchodu nebyla měněna data v Supabase.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **2 018** (2 000 + 18). Kumulativní počet cíleně opravených překladových textů zůstává **272**.
- Beze změny statusu, data_version, publikace, zálohy, read-only locku a Neon importu. Stav bloku zůstává REVIEW REQUIRED.


## Pokračování sémantické revize — 68609 (Míkovice)

- **68609:** porovnáno všech 30 cizojazyčných položek (5 faktů × 6 jazyků DE/EN/ES/FR/IT/NL) s českými master texty.
- Zkontrolovány první písemná zmínka o Míkovicích z roku 1258 a darování vesnic městu Přemyslem Otakarem II., Pipalův mlýn na Olšavě a jeho přechod od vodního kola přes Francisovu a Kaplanovu turbínu k dieselovému agregátu, kaple sv. Anny jako tajný sklad partyzánské skupiny Carbon, kaple sv. Anežky České postavená svépomocí obyvatel a památník partyzánů a obětí válečných událostí.
- Překlady zachovávají přesné datum listiny 23. května 1258, výčet tří vesnic, doklad mlýna 1592, zničení splavu povodní 1920, požár 1930 a demolici hospodářských budov 1956, původní barokní kapli z 18. století a současnou stavbu 1955, základní kámen kaple sv. Anežky 1940 a vysvěcení 21. září 1941, zvony z roku 2004 od Josefa Tkadlece a válečné události 31. ledna a 15. dubna 1945.
- U partyzánského památníku zůstávají správně rozlišeny osudy sedmi členů skupiny, Karla Slavíka a tří neznámých osob popravených v lese Boří; zachováno je také datum odhalení pomníku 23. září 1945 a oprava v roce 2012.
- **Bez nutnosti opravy.** Všech 30 překladů zachovává podstatné informace, důležitá data, názvy a míru jistoty; v tomto průchodu nebyla měněna data v Supabase.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **2 048** (2 018 + 30). Kumulativní počet cíleně opravených překladových textů zůstává **272**.
- Beze změny statusu, data_version, publikace, zálohy, read-only locku a Neon importu. Stav bloku zůstává REVIEW REQUIRED.


## Pokračování sémantické revize — 68734 (Újezdec a Těšov)

- **68734:** porovnáno všech 78 cizojazyčných položek (13 faktů × 6 jazyků DE/EN/ES/FR/IT/NL) s českými master texty.
- Zkontrolovány farní kostel sv. Jana Křtitele, kaple sv. Anny v Těšově, Újezdecká stezka, chráněné památky a archeologická území, železnice Vlárská dráha a nádraží Újezdec, krojové hody a folklor, Sokol Újezdec–Těšov, přírodní památka Újezdecký les, přírodovědná stezka u nádrže, pomník obětem obou světových válek a Sedlářův mlýn.
- **fact_001:** doplněna původní kostelní poloha na hřbitově, pozdější demolice a datace křížové cesty do roku 1917.
- **fact_002:** doplněno autorství návrhu kaple sv. Anny místním zedníkem Janem Haluzou a skutečnost, že Těšov byl v době poválečné výstavby kaple samostatnou obcí.
- **fact_005:** doplněna možnost projít trasu za každého počasí a odbočka k železniční stanici Újezdec u Luhačovic.
- **fact_007:** doplněna typová podoba původní staniční budovy Rakouské společnosti státní dráhy a její rozšíření v letech 1904 a 1912 před náhradou novou výpravnou v letech 1972–1974.
- **fact_008:** zpřesněna role hodové chasy jako samostatné skupiny mladých účastníků a organizátorů hodů; místní výraz „hodová chasa“ zůstává uveden a vysvětlen ve všech šesti jazycích.
- **fact_003, fact_004, fact_006, fact_009–013:** kontrolovány datace, rozměry, jména, technické parametry a historická nejistota. Překlady zachovávají dataci kaple v Těšově 1947, archeologická území, památky a sochu Jana Nepomuckého z 1911, železniční spojení 1888 a odbočku 1905, popravu Jana Hanáka 17. srpna 1943, tradice hody, 77,9 ha přírodní památky a správný druh bourovce trnkového Eriogaster catax, 80 dřevořezeb a kapacitu nádrže 9 600 m³, jména obětí a parametry mlýna včetně Francisovy turbíny 18 koní. Bez dalších nutných oprav.
- Cíleně opraveno **30 překladových textů** (fact_001, fact_002, fact_005, fact_007 a fact_008, vždy šest jazyků). **Read-back PASS:** všech 30 změn načteno zpět; nejkratší text má 446 znaků a nejdelší 652 znaků. Český master i české překladové pole zůstaly beze změny.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **2 126** (2 048 + 78). Kumulativní počet cíleně opravených překladových textů nyní činí **302** (272 + 30).
- Beze změny statusu, data_version, publikace, zálohy, read-only locku a Neon importu. Stav bloku zůstává REVIEW REQUIRED.


## Pokračování sémantické revize — 68737 (Polešovice, Vážany, Ořechov, Tučapy)

- **68737:** dokončena sémantická kontrola všech 14 faktů × 6 jazyků. V tomto průchodu nově porovnáno 78 položek (13 faktů × 6 jazyků); fact_011 byl již dříve zkontrolován ve všech šesti cizích jazycích jako součást předchozího vzorku.
- Zkontrolovány zámek Ořechov, kostel sv. Petra a Pavla v Polešovicích, šlechtitelská stanice a vinařské tradice, bronzový poklad a Záblacany, krojové hody, kaple ve Vážanech, rozhledna Doubí, dějiny Ořechova, rolnická parní mlékárna, vinařská pečeť Vážan, již dříve prověřený památník obětí obou světových válek, přírodní rezervace Kolébky a hudební osobnosti Polešovic.
- **fact_002:** doplněna mimořádně hodnotná barokní výzdoba interiéru kostela sv. Petra a Pavla vedle účasti Baldasara Fontany na hlavním oltáři.
- **fact_003:** doplněny všechny tři vinařské události: Zarážání hory v srpnu, košt vína a Žehnání vína 27. prosince; u žehnání výslovně doplněna mše za místní vinaře a vinohradníky.
- **fact_004:** rozšířen výčet přibližně 800 bronzových fragmentů o náramky a jehlice a doplněna souvislost první písemné zmínky roku 1220 s příslušností obce k nově založenému cisterciáckému klášteru na Velehradě.
- **fact_005:** zpřesněno, že srpnové Zarážání hory je obřadem uzavírání vinohradu; doplněna mše při Žehnání vína.
- **fact_006:** doplněna společná pamětní funkce obou kaplí ve Vážanech – připomínka náboženského života a válečných ztrát – a výrazná obnova interiéru kaple sv. Josefa v letech 2000–2002.
- **fact_007:** doplněno slavnostní otevření původní dřevěné rozhledny v září 2006 a výhled na Dolnomoravský úval; zachován její uzávěr v roce 2023 a náhrada kovovou konstrukcí roku 2024.
- **fact_008:** doplněno, že z právovárečné krčmy založené roku 1398 se později vyvinul pivovar, a opatrná informace, že požáry v letech 1706 a 1708 patrně poškodily také zámek.
- **fact_001, fact_009, fact_010, fact_012–014:** kontrolovány datace, osobnosti, technické parametry a historická míra jistoty. Překlady zachovávají soukromé vlastnictví zámku, archeologické datace, parní mlékárnu (15 zaměstnanců a 5 970 hl mléka roku 1928), vinařskou pečeť s hroznem a dvěma noži, rozlohu rezervace Kolébky 95,86 ha a tři rodiště hudebních osobností. Bez dalších nutných oprav.
- Cíleně opraveno **42 překladových textů** (fact_002–008, vždy šest jazyků). **Read-back PASS:** všech 42 změn načteno zpět; nejkratší text má 452 znaků a nejdelší 730 znaků. Český master i české překladové pole zůstaly beze změny.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **2 204** (2 126 + 78). Kumulativní počet cíleně opravených překladových textů nyní činí **344** (302 + 42).
- Beze změny statusu, data_version, publikace, zálohy, read-only locku a Neon importu. Stav bloku zůstává REVIEW REQUIRED.


## Pokračování sémantické revize — 68801 (Uherský Brod, Havřice, Maršov)

- **68801:** porovnáno všech 42 cizojazyčných položek (7 faktů × 6 jazyků DE/EN/ES/FR/IT/NL) s českými master texty.
- Zkontrolovány vznik brodu a povýšení na královské město roku 1272, Komenského dětství a nejistota jeho rodiště, městské hradby a Nivnická brána, židovská obec a hřbitov v Neradicích, vznik České zbrojovky, vinohrady a cihelna v Havřicích a sesuv Maršova roku 1967.
- Překlady zachovávají nejstarší písemnou zmínku 1140 a přesné datum povýšení 29. října 1272, Komenského narození 28. března 1592 a úmrtí obou rodičů v roce 1604, rozměry opevnění (1,7 m široké, 10 m vysoké, obvod 2 109 m) a zboření tří bran roku 1874.
- U židovského hřbitova zůstávají zachovány příchod komunity nejpozději v 15. století, nový hřbitov z roku 1870, plocha přes 7 400 m², 1 085 náhrobků a obřadní síň z roku 1906 s připomínkou obětí holocaustu. U České zbrojovky je správně uvedena výstavba roku 1936 jako pobočky, zahájení výroby počátkem 1937, letecké kulomety i přesměrování výroby za okupace.
- Havřice zachovávají nejstarší průmyslový podnik v okolí, vinařské sklepy a stavby ve svazích; u Maršova zůstává přesně uvedeno 33 domů a přibližně 117 obyvatel před sesuvem, zánik asi třetiny domů a vznik lokality Nový Maršov v Uherském Brodě.
- **Bez nutnosti opravy.** Všech 42 překladů zachovává podstatné informace, důležitá data, počty, názvy i míru jistoty; v tomto průchodu nebyla měněna data v Supabase.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **2 246** (2 204 + 42). Kumulativní počet cíleně opravených překladových textů zůstává **344**.
- Beze změny statusu, data_version, publikace, zálohy, read-only locku a Neon importu. Stav bloku zůstává REVIEW REQUIRED.


## Pokračování sémantické revize — 68601 (Uherské Hradiště)

- **68601:** nyní sémanticky prověřeno všech 11 faktů × 6 jazyků. V tomto průchodu nově porovnáno 60 položek (fact_001–010); fact_011 o Slováckých slavnostech vína byl již dříve zkontrolován samostatně ve všech šesti cizích jazycích.
- Zkontrolovány založení města a opevnění, jezuitská kolej a kostel sv. Františka Xaverského, židovská obec a synagoga, Slovácké muzeum a Smetanovy sady, kaple sv. Rozálie, pivovar Jarošov, most přes Moravu, kostel sv. Floriána, přírodní památka Rochus, tůň a mokřadní vegetace, sklářství Staré Hutě a již dříve prověřené Slovácké slavnosti vína.
- **fact_001:** doplněna dvě středověká tržiště propojená Prostřední ulicí a rozměry městského opevnění (šířka 1,7 m, výška 10 m, obvod 2 109 m) včetně čtyř bran.
- **fact_002:** v německém překladu doplněno, že základy jezuitského kostela spočívají vedle dřevěného roštu také na pilotech.
- **fact_003:** do všech šesti jazyků doplněn současný název knihovny Bedřicha Beneše Buchlovana v budově bývalé synagogy.
- **fact_007:** zpřesněna konstrukce mostu jako ocelová příhradová konstrukce se systémem zavěšených oblouků; doplněno, že nahradil přívoz a spojil obě části katastrálního území.
- **fact_008:** doplněny přesné dny svěcení kostela sv. Floriána (16. listopadu 1902) a slavnostní konsekrace po rozšíření na kostel (11. září 1949).
- **fact_004–006 a fact_009–010:** kontrolovány datace, rozměry, názvy, počty a míra jistoty. Překlady zachovávají dataci muzea a Smetanových sadů, chronologii kaple sv. Rozálie, pivovaru Jarošov, ekologické parametry Rochusu a tůně i historii sklářství ve Starých Hutích. Bez dalších nutných oprav.
- Cíleně opraveno **25 překladových textů** (fact_001, fact_003, fact_007 a fact_008, vždy šest jazyků, plus DE/fact_002). **Read-back PASS:** všech 25 položek načteno zpět; nejkratší text má 400 znaků a nejdelší 723 znaků. Český master i české překladové pole zůstaly beze změny.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **2 306** (2 246 + 60). Kumulativní počet cíleně opravených překladových textů nyní činí **369** (344 + 25).
- Beze změny statusu, data_version, publikace, zálohy, read-only locku a Neon importu. Stav bloku zůstává REVIEW REQUIRED.


## Dokončení zbývajících jazyků — 68724/fact_004 a fact_008

- V návaznosti na dřívější opravy španělských verzí byly nyní s českými mastery porovnány zbývající německé, anglické, francouzské, italské a nizozemské texty u **68724/fact_004 a fact_008**: celkem **10 nových položek**.
- U **fact_004** (židovské hřbitovy a paměť židovské a romské komunity) byly do pěti jazyků doplněny údaje, které zkrácené verze vynechávaly: nejstarší doložený náhrobek z roku 1662, zrušení starého pohřebiště v roce 1955 a přesné připomenutí bývalé romské osady i deportací do Osvětimi a Březinky roku 1943.
- U **fact_008** (klasicistní kaplička v Kvačicích) bylo do pěti jazyků doplněno místní poutní spojení s Mariazell a příběh poutníka, který se po návratu rozhodl postavit kapli ve své obci; zachována je obnova 2025 a ocenění Lidová stavba roku 2026.
- Španělské verze obou faktů byly již dříve opraveny a zkontrolovány; nebyly znovu započítány. **Read-back PASS:** všech 10 nově upravených textů načteno zpět; délky 415–465 znaků. Český master zůstal beze změny.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **2 316** (2 306 + 10). Kumulativní počet cíleně opravených překladových textů nyní činí **379** (369 + 10).
- Beze změny statusu, data_version, publikace, zálohy, read-only locku a Neon importu. Stav bloku zůstává REVIEW REQUIRED.


## Závěrečné doplnění sémantické kontroly — 68733/fact_006 a fact_007

- V rámci závěrečného dopočtu byly porovnány všechny cizojazyčné texty u **68733/fact_006 (Veletinské lidové obyčeje)** a **68733/fact_007 (Rovná hora, Vrchové a Terasy)**: 2 fakta × 6 jazyků = **12 položek**.
- U fact_006 překlady správně zachovávají vynášení Mařeny na smrtnou neděli, vítání Nového léta, dívčí průvod královniček o svatodušní neděli, berana při hodech, masopust i tříkrálové koledování.
- U fact_007 překlady zachovávají rozlohu a nadmořskou výšku rezervace Rovná hora, rok vyhlášení 1998, ohrožené motýly a další vzácný hmyz i návaznost lokalit Vrchové–Chrástě a Terasy–Vinohradné u Drslavic.
- **Bez nutnosti opravy.** Všech 12 textů významově odpovídá českým masterům; v tomto průchodu nebyla měněna data v Supabase. Dřívější opravy českých překladových titulků fact_006 a fact_007 zůstávají zachovány.
- Kumulativní počet ručně prověřených nebo nově přeložených cizojazyčných položek v bloku nyní činí **2 328 / 2 328**. Kumulativní počet cíleně opravených překladových textů zůstává **379**.
- **Sémantická kontrola cizojazyčných překladů je dokončena pro celý blok 68601–68801.** To samo o sobě neuzavírá zbývající auditní oblasti: geografickou přiměřenost lokací, podobné příběhy a sdílené zdroje, lifecycle 68755 a závěrečné rozhodnutí o stavu bloku. Stav zůstává REVIEW REQUIRED.
- Beze změny statusu, data_version, publikace, zálohy, read-only locku a Neon importu.


## Závěrečné došetření — 2026-11-30

- **Rozsah potvrzen:** 45 přesných PSČ podle `sequence.json` (68601, 68603–68606, 68609, 68703–68713, 68722–68725, 68731–68734, 68737–68738, 68741–68742, 68751–68756, 68761–68767, 68771, 68774, 68801). Uživatelský interval 686 xx–688 xx je v tomto projektu realizován kanonickým rozsahem 68601–68801, nikoli všemi numericky možnými kódy.
- **68711/fact_007 — Mokřad pod Padělky:** cílený read-back potvrdil souřadnice 49.1223053, 17.5313994 a `accuracy=area_representative`. Dohledaný zdroj UTB identifikuje tyto souřadnice jako hydrogeologický vrt HGS-20, nikoli jako geodeticky zaměřený bod mokřadu. Stávající název bodu jej označuje jako orientační bod západního okraje Topolné, ale dostupný zdroj sám nepotvrzuje, že vrt leží uvnitř mokřadu. Souřadnice nebyly měněny (auditní zákaz plošné revize existujících neprázdných poloh); položka zůstává **REVIEW REQUIRED — zdroj polohy nepotvrzuje samotný mokřad**.
- **68762/fact_002 — Průhon/Kráčinky:** cílený read-back potvrdil `area_representative` bod 48.9613742, 17.5751993. Odborná studie Slováckého muzea lokalitu umisťuje přibližně 1,1 km jihozápadně od centra Dolního Němčí a dokumentuje archeologické výzkumy. Reprezentativní, nikoli přesná poloha je přiměřená; bez změny.
- **68771/fact_008 — Záhorovický morový hřbitov:** cílený read-back potvrdil `area_representative` bod a popis severovýchodního okraje Záhorovic. Katalog Archmap potvrzuje umístění na severovýchodním okraji, přibližně 65 hrobů a kamenný krucifix z roku 1831. Poloha je obsahově přiměřená; bez změny.
- **68774/fact_007:** read-back potvrdil český master text o chráněných lučních a mokřadních biotopech. Text uvádí pouze obecné označení „prstnatce“, nikoli chybný konkrétní druh; dřívější poznámka o druhovém detailu proto není potvrzenou vadou a nevyžaduje zásah.
- **68755 lifecycle:** cílený read-back potvrdil 6 master faktů a po 6 položkách ve všech sedmi jazykových větvích; záznam však zůstává `status=placeholder`, `data_version=1`. Stav nebyl změněn. Dokud nebude doloženo, že placeholder má být dokončeným geografickým záznamem, jde o nevyřešenou lifecycle položku a blok nelze označit PASS.
- **Překlady:** předchozí checkpoint uzavírá sémantickou kontrolu všech 2 328/2 328 cizojazyčných položek; 379 cílených oprav bylo read-backem ověřeno. Kontrola se neopakovala.
- **Technické limity tohoto závěrečného běhu:** pokus o automatizované porovnání zdrojových URL přes všech 45 jednotlivých databázových čtení překročil limit volání nástrojů a nebyl dokončen. Nebyl proto učiněn nový závěr o duplicitách sdílených URL. Již hotová kontrola 0 přesných duplicit českých titulků/textů zůstává platná. Neprováděl se AJV ani jiný samostatný validační běh.
- **Závěr:** `REVIEW REQUIRED`. Zbývají dvě skutečné otevřené položky: 68711/fact_007 (nedostatečně doložený zdroj polohy) a 68755 (placeholder/lifecycle). Sdílené zdrojové URL nebylo v tomto běhu možné nově plošně porovnat. Bez publikace, změny `data_version`/`status`, zálohy, read-only locku a Neon importu.


## Doplnění auditu C — sdílené zdrojové URL a duplicity mezi PSČ (2026-11-30)

### Výsledek porovnání

- **Skutečný obsahový překryv nalezen:** 68737/fact_013 a 68738/fact_005 původně popisovaly stejnou přírodní rezervaci Kolébky. Měly shodný reprezentativní bod 49.0124, 17.37523, stejnou rozlohu 95,86 ha a sdílely zdroje krajského webu, CENIA a AstroCesty. Nešlo jen o společný obecný zdroj, ale o duplicitní zpracování téhož chráněného území.
- **Primární přiřazení PR Kolébky ponecháno v 68737 (Polešovice):** územní plán Polešovic výslovně uvádí nejcennější část lesa Kolébky na katastru Polešovic a popisuje vyhlášení PR. Rezervace přitom zasahuje také do katastrů Nedakonic a Uherského Ostrohu; samotný přesah není důvodem k druhému faktu. Viz https://www.polesovice.cz/e_download.php?file=data%2Feditor%2F275csabove_3.pdf&original=Pol-tex3-F+A.pdf a https://priroda.zlinskykraj.cz/kolebky.
- **Oprava provedena v 68738/fact_005:** původní smíšený text o Kolébkách a EVL Nedakonický les byl přepracován výhradně na samostatnou evropsky významnou lokalitu Nedakonický les (CZ0724107; 1 524,7909 ha). Zachován je odkaz na PR Kolébky pouze jako na samostatně vyhlášené území, které se s EVL překrývá. Ověření AOPK/ISOP uvádí překryv PR Kolébky s EVL; nejde tedy o totožné chráněné území: https://portal.nature.cz/w/uzemi-3114.
- V 68738 byly aktualizovány český master text, titulek, zdrojový seznam a typ/název lokace; všech sedm jazyků (cs/de/en/es/fr/it/nl) bylo upraveno. Read-back potvrdil 9/9 faktů v každém jazykovém poli, master text 701 znaků, nový titulek a zdroje AOPK/DRUSOP. `data_version=2` a `status=validated` zůstaly beze změny. Souřadnice zůstaly beze změny; bod leží v překryvu PR Kolébky a EVL Nedakonický les.

### Ostatní přesné sdílené URL — bez obsahové duplicity

1. `ich.unesco.org/...00564` — 68604/fact_003 (kunovická Jízda králů) a 68725/fact_002 (hlucká Jízda králů). Společný zápis UNESCO dokládá jednu širší tradici, ale místní obřadní podoby a jejich popisy jsou rozdílné; ponecháno.
2. PDF Slováckého muzea `lidove-stavby-zname-nezname-uherskohradistsko-2.pdf` — 68712/fact_002 (kostel v Bílovicích) a 68733/fact_001/fact_005 (sakrální a lidová architektura Hradčovic). Jde o regionální odborný přehled pro různé objekty; ponecháno.
3. `muzeumbojkovska.cz/ic-bojkovska/obce-mikroregionu` — 68732/fact_004–006 a 68771/fact_002/fact_007. Obecný přehled mikroregionu slouží jako kontext pro odlišné obce, muzeum a válečnou událost; nejde o stejný příběh; ponecháno.

### Drobné technické duplicity zdrojů uvnitř jednotlivých faktů

- 68603/fact_008 obsahuje stejnou URL `old.mic.uh.cz/lokalita/42/` dvakrát.
- 68604/fact_008 obsahuje stejnou URL `popovice.cz/obec/kulturni-dedictvi-a-priroda/` dvakrát.
Jde o redundantní položky v poli sources, nikoli o duplicitní fakta mezi PSČ; obsah zůstal beze změny.

### Stav navazujících položek

- **68711:** předchozí upozornění na polohu Mokřadu pod Padělky je uživatelem označeno jako vyřešené; znovu neotevírat.
- **68755:** lifecycle placeholder je záměrně odložen na závěrečné společné uzavření; není předmětem aktuální kontroly sdílených URL.
- **Výsledek kontroly C:** potvrzený obsahový překryv Kolébky/Nedakonický les byl rozdělen na dvě odlišné chráněné entity a oprava byla ověřena. Ostatní zjištěná sdílená URL jsou legitimní společné regionální zdroje.


### Doplňující read-back ke Kolébkám — aktuální rozloha

Při rozlišení PR Kolébky a EVL Nedakonický les bylo zjištěno, že aktuální oficiální stránka ochrany přírody Zlínského kraje uvádí u PR Kolébky rozlohu **99,2643 ha**, zatímco starší územně-plánovací podklady a původní texty uváděly 95,86 ha. Hodnota v 68737/fact_013 a ve všech sedmi jazykových verzích byla proto aktualizována na 99,2643 ha podle aktuálního krajského údaje. Read-back potvrdil změnu ve všech 7 jazycích; `data_version=2` a `status=validated` zůstaly beze změny. Zdroj: https://priroda.zlinskykraj.cz/kolebky.

## Finální uzavření — PASS (2026-11-30)

- **45/45 PSČ** v rozsahu 68601–68801; **388 turistických faktů**.
- **45/45 řádků validated**. Závěrečný cílený read-back 68755 potvrdil status validated; původní placeholder byl odstraněn pouze v poli status. data_version=1 zůstala zachována.
- **2 328/2 328** cizojazyčných položek sémanticky zkontrolováno; **379** cílených překladových oprav.
- **48/48** původně chybějících poloh doplněno; **0** zbývajících null poloh.
- **0** přesných duplicit českých titulků/textů; sdílené URL a obsahový překryv byly vyhodnoceny a opraveny dle oddílu „Doplnění auditu C“.
- 68711/fact_007 je uzavřeno podle výslovného potvrzení uživatele, že dřívější problém byl vyřešen.
- **PASS — audit dokončen.** Bez publikace V5, zálohy, read-only locku a Neon importu. Tyto kroky nebyly součástí tohoto pokynu.
## Publikace V5 — 2026-11-30

- Na výslovný pokyn uživatele byly přesně vyjmenované řádky v `country_code=CZ` nastaveny na `data_version=5` a `status=published`.
- Cílený read-back potvrdil **45 řádků / 45 published V5 / 0 výjimek** a přesný seznam PSČ dle `sequence.json`.
- Záloha Dropbox zatím nebyla spuštěna. Ověřená obecná funkce `travel-backup-validated` v2 neprodukuje restore SQL a není kompatibilní s požadovaným auditním balíčkem JSON + SQL + manifest. V seznamu aktivních Edge Functions nebyla nalezena dedikovaná funkce pro tento přesný rozsah. Nebyl spuštěn nesprávný nebo širší export.
- Read-only lock a Neon import nebyly provedeny.