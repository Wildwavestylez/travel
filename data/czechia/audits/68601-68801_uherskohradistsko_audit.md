# Audit PSČ 68601–68801 — Uherskohradišťsko a Uherskobrodsko

**Stav:** REVIEW REQUIRED — audit rozpracován, nepublikovat  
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
- 44 řádků má status `validated`; 68755 má status `placeholder`.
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
- **Lokace — průběžný stav:** původně 48 faktů s chybějící/null `location`; po doložených doplněních zbývá **12**. Dosud vyřešeno 36 cílových lokací:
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
  - Všechny cílené zápisy včetně těchto nových oprav byly ověřeny read-backem. U již existujících neprázdných souřadnic nebyla provedena žádná změna.
- **68711/fact_007 — Mokřad pod Padělky:** null zatím ponechán pouze dočasně, nikoli uzavřen jako neřešitelný. Oficiální obecní prameny lokalizují mokřad na západním okraji Topolné pod hrází v trati Padělky, u Studénky; další krok je určit obhajitelný reprezentativní bod v samotném mokřadu podle mapového podkladu.
- **68724/fact_008:** poloha zůstává null. Rešerše potvrdila, že klasicistní kaplička z roku 1834 stojí při výjezdu z Kvačic na pravé straně Hradišťské ulice, ale zatím nebyl bezpečně určen konkrétní mapový bod; je nutné pokračovat v dohledání, null není považován za finální.
- **68801:** Muzeum Jana Amose Komenského je již obsaženo v `fact_002`; nový duplicitní fakt se nepřidává.
- Zatím nebyla provedena publikace, změna `data_version` ani `status`, záloha, read-only lock ani Neon import.

## Tematická úplnost — úvodní průzkum

Hlavní regionální pilíře jsou v datech zastoupeny: Velká Morava (Staré Město, Sady, Modrá), Velehrad a cyrilometodějská tradice, Buchlov/Buchlovice, Kunovice a letectví, Jízda králů (Kunovice, Hluk, Vlčnov), Komenský a Uherský Brod, Nový Světlov, Kopanice a Bílé Karpaty.

**Slovácké slavnosti vína a otevřených památek:** obsahová mezera potvrzena a doplněna do 68601. Městská encyklopedie dokládá první ročník v roce 2003 a spojení programu s Masarykovým náměstím; město slavnosti označuje za nejvýznamnější kulturní událost města i regionu.

**Verbuňk:** na výslovné rozhodnutí uživatele se do tohoto bloku nezařazuje; případné samostatné zpracování patří na Hodonínsko/Kyjovsko. Nezakládat duplicitní fakt v Uherskohradišťsku.

## Otevřené auditní oblasti

1. Pokračovat v řešení 12 chybějících/null poloh podle hierarchie v `prompt_audit.md`: nejprve objekt, pak konkrétní lokalita nebo oblastní reprezentant, poté veřejný orientační bod; null až po vyčerpání těchto možností. U každého cíle uvádět pravdivou úroveň přesnosti a zdroj polohy. Nepřepisovat již neprázdné lokace.
2. Dokončit sémantickou kontrolu cizojazyčných překladů; dosavadní automatická kontrola potvrzuje pouze přítomnost, počty, neprázdnost a českou synchronizaci. U nově upravených záznamů je třeba ještě nezávisle zkontrolovat jazykovou kvalitu a význam.
3. Prověřit administrativní údaje (sídlo obslužné pošty, okres, kraj) proti autoritám stanoveným Content Standardem.
4. Dokončit kontrolu zjevných duplicit faktů/názvů/URL napříč blokem a kontrolu přiřazení faktů k PSČ.
5. Dokončit kontrolu životního cyklu, včetně samostatného vyhodnocení placeholder řádku 68755.
6. Teprve po dokončení všech kontrol uzavřít výsledek bloku. Neprovádět publikaci ani zálohu bez výslovného pokynu.

## Checkpoint

Dokončeno v tomto běhu: znovu ověřena hierarchie pro null polohy. K původním 12 opravám v PSČ 68710, 68711, 68713, 68722 a 68723 přibyly opravy v 68725, 68731, 68738, 68756, 68761, 68762, 68763, 68764 a 68766. Všechny nové zápisy mají úspěšný read-back. Celkem je nyní vyřešeno 36 z původních 48 lokací, zbývá 12. Otevřené položky 68711/fact_007 (Mokřad pod Padělky) a 68724/fact_008 (kaplička v Kvačicích) zůstávají v aktivním dohledávání, nikoli jako definitivní null. Další krok: pokračovat PSČ 68771, 68774, 68801 a zbývajícími položkami podle Query Limits.
