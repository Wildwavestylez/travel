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
- 387 faktů v cílovém bloku.
- 44 řádků má status `validated`; 68755 má status `placeholder`.
- Všech 7 jazyků (cs/de/en/es/fr/it/nl) je přítomno u všech 45 řádků; počty překladových faktů odpovídají počtům master faktů a automatická kontrola nenašla prázdné title/text.
- Kontrola `translations.cs` proti českému masteru původně našla 4 nesoulady názvů: 68712/fact_001, 68712/fact_002, 68733/fact_006, 68733/fact_007. Všechny 4 byly opraveny pouze v příslušném poli `translations.cs.facts[].title`; read-back potvrdil 0 zbývajících nesouladů v obou řádcích.
- 0 neplatných `map_category` podle povoleného enumu ve všech 45 řádcích.
- 8 českých master textů je kratších než auditní hranice 350 znaků: 68724/fact_001 (313), fact_002 (293), fact_003 (303), fact_005 (347), fact_006 (340), fact_007 (349), fact_009 (338); 68737/fact_011 (342). Zatím bez zásahu — vyžaduje ověření a odpovědné doplnění, následně synchronizaci šesti cizojazyčných překladů.
- 48 faktů má pole `location` chybějící nebo null. Stávající neprázdné souřadnice nebyly kontrolovány ani měněny. Je nutné prověřit kandidáty podle hierarchie zdrojů; nedoložitelné body ponechat bez polohy a zdůvodnit.
- Zatím nebyla provedena publikace, změna `data_version` ani `status`, záloha, read-only lock ani Neon import.

## Tematická úplnost — úvodní průzkum

Hlavní regionální pilíře jsou v datech zastoupeny: Velká Morava (Staré Město, Sady, Modrá), Velehrad a cyrilometodějská tradice, Buchlov/Buchlovice, Kunovice a letectví, Jízda králů (Kunovice, Hluk, Vlčnov), Komenský a Uherský Brod, Nový Světlov, Kopanice a Bílé Karpaty.

**Potvrzená obsahová mezera k doplnění/posouzení:** Slovácké slavnosti vína a otevřených památek v Uherském Hradišti. Oficiální městský zdroj je označuje za nejvýznamnější kulturní událost města i regionu; konají se od roku 2003, zapojují desítky obcí a mikroregiony. Kandidátní primární PSČ: 68601. Před zápisem připravit plný fakt, samostatnou doloženou polohu a všech 7 jazyků.

**Verbuňk:** na výslovné rozhodnutí uživatele se do tohoto bloku nezařazuje; případné samostatné zpracování patří na Hodonínsko/Kyjovsko. Nezakládat duplicitní fakt v Uherskohradišťsku.

## Otevřené auditní oblasti

1. Dokončit obsahovou rešerši kandidáta Slovácké slavnosti vína a připravit případné doplnění do 68601.
2. Ověřit a doplnit (jen pokud je obhajitelná) polohu u 48 faktů s chybějícím/null `location`; nikdy neodhadovat přesný bod.
3. Doplnit 8 krátkých českých master textů nad 350 znaků z ověřených zdrojů a aktualizovat odpovídající de/en/es/fr/it/nl překlady.
4. Dokončit sémantickou kontrolu cizojazyčných překladů; dosavadní automatická kontrola potvrzuje pouze přítomnost, počty, neprázdnost a českou synchronizaci.
5. Prověřit administrativní údaje (sídlo obslužné pošty, okres, kraj) proti autoritám stanoveným Content Standardem.
6. Dokončit kontrolu zjevných duplicit faktů/názvů/URL napříč blokem a kontrolu přiřazení faktů k PSČ.
7. Dokončit kontrolu životního cyklu, včetně samostatného vyhodnocení placeholder řádku 68755.
8. Teprve po dokončení všech kontrol uzavřít výsledek bloku. Neprovádět publikaci ani zálohu bez výslovného pokynu.

## Checkpoint

Dokončeno: inventář 45 PSČ, sequence/groups/RÚIAN/Supabase shoda 45/45, základní metadata/fakta všech řádků, strukturální kontrola sedmi jazyků a map_category, oprava 4 českých názvů překladů s read-backem, úvodní tematická rešerše.

Další krok: cíleně prověřit Slovácké slavnosti vína a otevřených památek pro 68601; poté pokračovat krátkými master texty a null/missing polohami podle Query Limits (jeden cílový řádek na DB operaci).
