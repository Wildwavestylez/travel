# Audit harmonizace dokumentace PSČ — návštěvnické atrakce

**Datum kontroly:** 2026-12-27  
**Rozsah:** česká dokumentace PSČ v repozitáři `Wildwavestylez/travel`, věcný soulad s rozšířenou strategií návštěvnických a placených atrakcí.  
**Výsledek:** PASS — bez potvrzeného obsahového rozporu; bez změny schématu nebo produkčních dat.

## Kontrolované dokumenty

- `data/czechia/CONTENT_STANDARD.md`
- `data/czechia/prompt_create.md`
- `data/czechia/prompt_rework.md`
- `data/czechia/prompt_audit.md`
- `data/czechia/schema.json`
- `data/REWORK_QUALITY_STANDARD.md`

## Nálezy a vyhodnocení

### 1. „Není reklamní katalog“ versus placené atrakce — PASS

Zákazy reklamy, marketingových sloganů, prodejních výzev, firemních SEO textů a neověřených tvrzení nejsou zákazem fakticky popisovat placenou atrakci. Český Content Standard v oddílech 28.9–28.10 výslovně rozlišuje:
- placený nebo komerčně provozovaný návštěvnický objekt jako legitimní možný obsah;
- reklamní či propagační text jako nepřípustný obsah;
- affiliate nabídku jako oddělenou, volitelnou a transparentní monetizační vrstvu.

Starší vylučovací pravidla pro běžné firmy a provozovny se týkají automatického zařazování pouhé komerční existence. Výslovné výjimky pro doložené návštěvnické, historické, kulturní, technické, sportovní či rekreační hodnoty a stručné užitečné POI jsou uvedeny v navazujícím pravidle 28.9. Není nutné tato obecná vyloučení odstraňovat.

### 2. Rozsah rešerše a úrovně obsahu — PASS

`prompt_create.md` a `prompt_rework.md` ukládají aktivní prověření placených a organizovaných atrakcí a rozlišují plnohodnotný fakt, krátký fakt a stručný POI podle skutečné hodnoty. Neobsahují kvóty ani pokyn vytvářet obsah pro každé komerční zařízení. To odpovídá Content Standardu a společnému `REWORK_QUALITY_STANDARD.md`.

### 3. Auditní prompt — PASS

`prompt_audit.md` zahrnuje cílený gap-check placených a organizovaných atrakcí a výslovně zachovává omezení auditu: nejde o kompletní novou rešerši ani plošný rework. Auditní omezení se nepřenášejí do tvorby či reworku. Není v rozporu s plným obsahem standardu.

### 4. Fotografie a licence — PASS

Content Standard a create/rework prompty vyžadují ověření konkrétního souboru, licence, autora/původu a atribuce; neověřený obrázek se nepoužije. Fotografie není povinná u každého POI. Schéma má v kořenovém objektu `photo` pole `source`, `url`, `author` a `license`; nebyla zjištěna potřeba přidávat nové pole.

### 5. Otevírací doba a sezónnost — PASS s technickou poznámkou

Dokumentace ukládá provozní údaje ověřovat z důvěryhodných, přednostně oficiálních zdrojů, nikdy je neodhadovat a nezaměňovat sezónní provoz za celoroční. Současné schéma nemá samostatná strukturovaná pole pro otevírací dobu, sezónnost ani datum jejich ověření. Dokumentace správně zakazuje ad hoc rozšiřování schématu a připouští evidenci pouze podle stávající struktury. Tyto údaje tedy nelze automaticky považovat za trvale uložená strukturovaná metadata; případné systémové zobrazení vyžaduje samostatnou technickou revizi.

### 6. Travelpayouts / affiliate — PASS s technickou poznámkou

Affiliate je popsán jako volitelná, kontextová monetizační vrstva, která nesmí řídit výběr, pořadí ani redakční formulaci obsahu. Dokumentace zakazuje vymýšlet nabídky, ID či deep linky a vytvářet druhou integraci. Schema nemá samostatná affiliate pole; prompty proto správně odkazují na existující integraci a případnou datovou změnu ponechávají samostatné technické revizi. Není důvod schema měnit v rámci tohoto obsahového auditu.

## Závěr

České dokumenty jsou po předchozích doplněních vzájemně harmonizované. Zjištěné rozdíly jsou buď výslovně vyřešené hierarchií pravidel, nebo jde o technické limity současného schématu, nikoli o redakční rozpor. Zachovávají se původní dokumenty i stávající vyloučení běžných, nevýznamných provozoven; nová strategie rozšiřuje rešerši a umožňuje zařazovat hodnotné placené atrakce, nikoli reklamní katalog.

**Audit neprovedl změny `schema.json`, produkčních JSON/Supabase dat, sekvence ani aplikačního kódu.**
