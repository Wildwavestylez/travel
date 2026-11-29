# Finální audit Ústecka — 400xx–403xx

**Kanonické ID:** CZ-USTECKO-400XX-403XX  
**Rozsah:** přesně 24 PSČ podle aktuální `data/czechia/sequence.json`  
**Datum zahájení:** 2026-11-29  
**Auditní pravidla:** `data/czechia/prompt_audit.md` V2.1  
**Provozní limity:** `data/czechia/QUERY_LIMITS.md`  
**Zdroj pravdy:** Supabase `ipnkjcpewtdaikiyzktv`, `public.postal_codes`, pouze `country_code='CZ'`  
**Stav:** IN_PROGRESS — tematický průzkum a úvodní strukturální screening dokončeny; plný audit, geografické kontroly, překlady a opravy otevřené.  
**Publikace/záloha:** neprovedeny; čekají na výslovný pokyn uživatele.

## 1. Přesný inventář

`40001, 40002, 40003, 40004, 40007, 40010, 40011, 40301, 40302, 40313, 40317, 40321, 40322, 40323, 40327, 40331, 40332, 40334, 40335, 40336, 40337, 40338, 40339, 40340`

24/24 cílových řádků nalezeno v české tabulce. Počáteční screening: 110 faktů celkem; všechny záznamy mají `data_version=1`, `status=validated`; všech 24 má jazykové klíče cs/de/en/es/fr/it/nl. Všech 24 má vyplněné `content.county` a `content.state`. Všech 24 má vyplněné `content.city`; `district=null` je u záznamů, kde nebyla zjištěna relevantní část obce.

## 2. Závazné podklady a reference

- Načten `prompt_audit.md` V2.1.
- Načten `QUERY_LIMITS.md` (repozitář používá velká písmena; uživatelsky uvedená varianta `Query_Limits.md` neexistuje).
- Načteny `schema.json`, `CONTENT_STANDARD.md`, `prompt_rework.md`, `reference/README.md`.
- Načten `sequence.json`, RÚIAN CSV a manifest.
- RÚIAN feed v manifestu: 2026-11-01; stažení CSV 2026-11-13.
- RÚIAN inventář potvrzuje pro 400xx–403xx přesně uvedená PSČ a geografické agregace. Zvláštní pozornost: 40002 pokrývá adresní body ve více obcích; 40317 zahrnuje Chabařovice/Přestanov; 40338 Telnici/Varvažov; 40339 Chlumec/Stradov/Žandov; 40336 Tisou.

## 3. Úvodní strukturální screening

Pro všech 24 PSČ byl proveden jeden cílený výběr na záznam a následná lokální kontrola souhrnných polí.

- 24/24 záznamů nalezeno.
- 110 faktů.
- 24/24 má 7 jazykových klíčů.
- 24/24 má vyplněné county a state v JSON content.
- 24/24 bez zjištěného rozdílu mezi facts a translations.cs.
- 24/24 bez českého master textu kratšího než 350 znaků.
- 24/24 bez chybějícího map_category nebo prázdného seznamu zdrojů v kontrolovaném faktovém screeningu.
- 18 faktů má location chybějící nebo null; nutno projít podle pravidla G promptu a pokusit se doplnit pouze tam, kde lze polohu obhájit. Přesný seznam: 40327/fact_003; 40332/fact_005–006; 40334/fact_001–004; 40335/fact_003–005; 40336/fact_002, fact_005; 40337/fact_002, fact_005; 40338/fact_002; 40339/fact_001–002; 40340/fact_001.
- Zatím nebyl proveden úplný sémantický audit překladů de/en/es/fr/it/nl ani úplná kontrola mapových bodů.

## 4. Turistická úplnost — tematický průzkum

### Již pokryto v existujících záznamech
- 40001: středověké Ústí, Spolchemie, kostely, Městské lázně, Severočeské divadlo, Větruše, podzemní kryt, Vaňovský vodopád a Vrkoč.
- 40002: Zubrnický skanzen, Zubrnická železnice, Stadice/Přemysl Oráč, Dubický kostel sv. Barbory.
- 40003: hrad Střekov, Masarykovo zdymadlo, parní vodárna, Benešův most, Schichtovy závody.
- 40004: zámek Trmice a průmyslová historie.
- 40007: zámek Krásné Březno, kostel sv. Floriána, Lumpepark/ZOO a průmyslová historie.
- 40317: Chabařovice, jezero Milada, Přestanov a historické památky.
- 40323: zámek Velké Březno, pivovar Březňák/Victor Cibich a muzejní železnice.
- 40336: Tiské stěny a knoflíkářská historie Tisé.
- 40339: bitva u Chlumce 1126, bitva Na Běhání 1426, bitva u Chlumce 1813.

### Potenciální obsahové mezery k ověření a případnému doplnění
1. **40007 — Krásné Březno / 31. 7. 1945:** samostatný fakt o výbuchu muničního skladu (nejméně 27 obětí) a následném masakru německých civilistů v Ústí. Současný 40007 obsah téma neobsahuje; 40003/fact_004 je zmiňuje jen okrajově v souvislosti s Benešovým mostem. Ověřené zdroje: město Ústí, Regionální učebnice Muzea města Ústí.
2. **40338 — Varvažov / 16.–17. 9. 1813:** samostatná bitva, kdy rakouská vojska generála Hieronyma Colloredo-Mansfelda odrazila útok Francouzů vedených Napoleonem I. Současný záznam popisuje Varvažov a pomníky, nikoli samostatně tuto bitvu. Ověřený zdroj: oficiální městská stránka „Po stopách bitvy u Chlumce“.
3. **40003 — Střekov / osobnosti:** současný text o hradu jmenuje Richarda Wagnera, ale oficiální městský zdroj mezi osobnostmi spojenými se Střekovem uvádí také Karla Hynka Máchu. Prověřit vhodné doplnění do existujícího faktu bez nového duplicitního faktu. Goethovu návštěvu Ústí v roce 1812 nepřisuzovat automaticky přímo hradu bez samostatného důkazu.

### Zdroje pro tematický průzkum
- https://www.usti.cz/cz/volny-cas/turistum/usti-nad-labem-se-predstavuje/
- https://www.usti.cz/cz/uredni-portal/o-meste/historie-mesta/
- https://www.usti.cz/cz/volny-cas/turistum/tipy-vylet/pesi-vylety/po-stopach-bitvy-chlumce.html
- https://www.usti.cz/cz/uredni-portal/seznamy-zprav/aktualni-informace/pamatku-obeti-vybuchu-municniho-skladu-uctila-pieta.html
- https://ucebnice.muzeumusti.cz/rok-1945-v-usti-nad-labem/
- https://www.usti.cz/cz/volny-cas/turistum/turisticke-zajimavosti-cile/kulturne-historicke-zajimavosti/hrady-zamky/hrad-strekov.html

## 5. Otevřené kroky

1. Dokončit tematické rozhodnutí a připravit případné nové/opravené fakty v přesných primárních PSČ.
2. Zkontrolovat oficiální sídla obsluhujících pošt a správní údaje pro 24 PSČ.
3. Dokončit geografické posouzení 18 null/missing poloh podle pravidel promptu; nepřepisovat již existující neprázdné polohy.
4. Provést kontrolu duplicit a přiřazení faktů napříč celým blokem.
5. Zkontrolovat sémantiku všech cizojazyčných překladů de/en/es/fr/it/nl a opravit pouze prokazatelné vady.
6. Ověřit map_category a technickou konzistenci; zkontrolovat mapové body pouze přes ID cílových PSČ.
7. Provést zbývající věcné kontroly a cílené read-backy pouze po skutečných opravách.
8. Dokončit report. Nepublikovat, nezálohovat a nezamykat bez výslovného pokynu uživatele.

**Přesný další krok:** dokončit ověření kandidátních mezer 40007/fakt o událostech 31. 7. 1945, 40338/bitva u Varvažova a 40003/osobnostní doplnění; poté postupovat po jednotlivých PSČ podle QUERY_LIMITS.
