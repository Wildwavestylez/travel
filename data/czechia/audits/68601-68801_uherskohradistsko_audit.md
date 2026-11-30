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
- **68724/fact_005:** opraven významný rozpor v rozměrech mostu. Původní text uváděl 206 m délky a šířku 15,5 m; Památkový katalog NPÚ a odborný článek Stavebnictví uvádějí délku samotné nosné konstrukce 52,8 m a šířku mezi zábradlími 10,2 m. Český master text byl rozšířen na 701 znaků a synchronizováno všech šest cizojazyčných překladů. Read-back: 9 faktů ve všech sedmi jazykových polích, všech šest překladů neprázdných.
- **68737/fact_011:** český master text rozšířen z 342 na 585 znaků doplněním doloženého kontextu pruského vpádu roku 1866; všech šest cizojazyčných překladů aktualizováno. Read-back: 14 faktů ve všech sedmi jazykových polích.
- Po těchto opravách zbývá **6 krátkých českých master textů** pod 350 znaky: 68724/fact_001 (313), fact_002 (293), fact_003 (303), fact_006 (340), fact_007 (349), fact_009 (338). Zatím bez zásahu; vyžadují ověření a odpovědné doplnění, následně synchronizaci šesti cizojazyčných překladů.
- Stále 48 faktů má pole `location` chybějící nebo null. Stávající neprázdné souřadnice nebyly plošně kontrolovány ani měněny. Je nutné prověřit kandidáty podle hierarchie zdrojů; nedoložitelné body ponechat bez polohy a zdůvodnit.
- **68801:** Muzeum Jana Amose Komenského je již obsaženo v `fact_002`; nový duplicitní fakt se nepřidává.
- Zatím nebyla provedena publikace, změna `data_version` ani `status`, záloha, read-only lock ani Neon import.

## Tematická úplnost — úvodní průzkum

Hlavní regionální pilíře jsou v datech zastoupeny: Velká Morava (Staré Město, Sady, Modrá), Velehrad a cyrilometodějská tradice, Buchlov/Buchlovice, Kunovice a letectví, Jízda králů (Kunovice, Hluk, Vlčnov), Komenský a Uherský Brod, Nový Světlov, Kopanice a Bílé Karpaty.

**Slovácké slavnosti vína a otevřených památek:** obsahová mezera potvrzena a doplněna do 68601. Městská encyklopedie dokládá první ročník v roce 2003 a spojení programu s Masarykovým náměstím; město slavnosti označuje za nejvýznamnější kulturní událost města i regionu.

**Verbuňk:** na výslovné rozhodnutí uživatele se do tohoto bloku nezařazuje; případné samostatné zpracování patří na Hodonínsko/Kyjovsko. Nezakládat duplicitní fakt v Uherskohradišťsku.

## Otevřené auditní oblasti

1. Prověřit a doplnit (jen pokud je obhajitelná) polohu u 48 faktů s chybějícím/null `location`; nikdy neodhadovat přesný bod. U každého nullu postupovat podle hierarchie v `prompt_rework.md`; nepřepisovat již neprázdné polohy.
2. Odpovědně doplnit 6 krátkých českých master textů v 68724 nad 350 znaků a aktualizovat odpovídající de/en/es/fr/it/nl překlady. Opravené faktum 68724/fact_005 je uzavřeno.
3. Dokončit sémantickou kontrolu cizojazyčných překladů; dosavadní automatická kontrola potvrzuje pouze přítomnost, počty, neprázdnost a českou synchronizaci.
4. Prověřit administrativní údaje (sídlo obslužné pošty, okres, kraj) proti autoritám stanoveným Content Standardem.
5. Dokončit kontrolu zjevných duplicit faktů/názvů/URL napříč blokem a kontrolu přiřazení faktů k PSČ.
6. Dokončit kontrolu životního cyklu, včetně samostatného vyhodnocení placeholder řádku 68755.
7. Teprve po dokončení všech kontrol uzavřít výsledek bloku. Neprovádět publikaci ani zálohu bez výslovného pokynu.

## Checkpoint

Dokončeno v tomto běhu: potvrzení a doplnění Slováckých slavností v 68601; ověření, že Komenského muzeum je již pokryté v 68801; oprava rozměrů mostu 68724/fact_005 v masteru a šesti překladech; rozšíření 68737/fact_011 v masteru a šesti překladech. Všechny tři databázové zápisy byly ověřeny cíleným read-backem.

Další krok: pokračovat šesti zbývajícími krátkými texty v 68724 a jejich překlady; potom řešit konkrétní null/missing polohy po jednom PSČ podle Query Limits.
