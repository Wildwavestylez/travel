# Auditní tahák — 69501 až 69701 (Jižní Morava)

- **Rozsah:** přesně 51 PSČ podle `data/czechia/sequence.json` (main).
- **Sequence SHA:** `bdb5b335597fdc22ff1cc1e5362e6c6c19733f2c`.
- **Stav při založení:** při zahájení auditu nebyly databázové záznamy změněny; následné cílené opravy a jejich read-back jsou zaznamenány níže.
- **Pravidla:** `prompt_audit.md` v2.1, `QUERY_LIMITS.md`, `schema.json`, `CONTENT_STANDARD.md`, `prompt_rework.md`.
- **Provoz:** jeden cílový PSČ na databázovou operaci; jeden bounded read, lokální kontrola, nejmenší bezpečná oprava, read-back a validace. Žádné hromadné SQL ani změny sequence.
- **Publikace:** neprovádět automaticky; V5/published až na výslovný pokyn po dokončení auditu.
- **Záloha / read-only:** pouze na samostatný výslovný pokyn.

## Inventář a stav

| PSČ | Audit | Stav | Nálezy / opravy | Výsledek |
|---|---|---|---|---|
| 69501 | ☑ | B–H PASS | Poštovní a správní údaje, 8 faktů, 7 jazyků, délky, zdroje, kategorie, map_category a relevantní polohy zkontrolovány; opraven RÚIAN počet v delivery_office_note. Společné A/C čekají na celý blok | A/C OTEVŘENO |
| 69601 | ☑ | B–H PASS | 8 faktů; 7 jazyků; opraven map_category fact_005; doplněno 5 chybějících poloh; 2 překladové tituly opraveny. Společné A/C čekají na celý blok | A/C OTEVŘENO |
| 69602 | ☑ | B–H PASS | 8 faktů; 7 jazyků; opraveny 4 překladové vady a CS/master nesoulad; doplněny polohy Moravské Sahary a Slavína; důl Vlasta zůstává bez obhajitelného pinu | A/C OTEVŘENO |
| 69603 | ☑ | B–H PASS | 5 faktů; 7 jazyků; opraveny překladové nepřesnosti fr/it; všechny master texty nad 350 zn.; 5 doložených poloh | A/C OTEVŘENO |
| 69604 | ☑ | B–H PASS | 6 faktů; 7 jazyků; všechny master texty nad 350 zn.; opraven upřesňující popis adresy památníku; 6 poloh | A/C OTEVŘENO |
| 69605 | ☑ | B–H PASS | 6 faktů; 7 jazyků; opraveny překladové nepřesnosti es/nl; RÚIAN metadata obnovena na feed 2026-12-01 | A/C OTEVŘENO |
| 69606 | ☑ | B–H PASS | 6 faktů; 7 jazyků; opraveny překladové chyby es/nl; RÚIAN metadata obnovena na feed 2026-12-01 (760 adresních míst) | A/C OTEVŘENO |
| 69611 | ☑ | B–H PASS | 14 faktů; 7 jazyků; opraveny překladové nuance en/es/fr/it/nl; RÚIAN metadata obnovena na feed 2026-12-01 (1 419 adresních míst) | A/C OTEVŘENO |
| 69612 | ◐ | dílčí kontroly | 4 krátké master texty opraveny; překladová kontrola zaznamenána; kompletní audit B–H a společné A/C není doložen jako uzavřený | OTEVŘENO |
| 69613 | ◐ | dílčí kontroly | 7 krátkých master textů opraveno; překladová kontrola zaznamenána; kompletní audit B–H a společné A/C není doložen jako uzavřený | OTEVŘENO |
| 69614 | ☑ | B–H PASS | 11 faktů; 7 jazyků; 11/11 CS textů synchronizováno; doplněno 5 poloh; RÚIAN 752 adresních míst ve 3 obcích | A/C OTEVŘENO |
| 69615 | ☑ | B–H PASS | 7 faktů; 7 jazyků; 7/7 CS textů synchronizováno; opraven nepovolený map_category castle; RÚIAN 1 025 adresních míst | A/C OTEVŘENO |
| 69616 | ☑ | B–H PASS | 7 faktů; 7 jazyků; 7/7 CS textů synchronizováno; RÚIAN metadata opravena z 475 na 477 adresních míst | A/C OTEVŘENO |
| 69617 | ☑ | B–H PASS | 7 faktů; 7 jazyků; 7/7 CS textů synchronizováno; opraven map_category natural_spring; RÚIAN 1 094 adresních míst | A/C OTEVŘENO |
| 69618 | ☑ | B–H PASS | 7 faktů; 7 jazyků; 7/7 CS textů synchronizováno; doplněno 5 reprezentativních poloh; RÚIAN 1 296 adresních míst | A/C OTEVŘENO |
| 69619 | ⬜ | čeká | — | — |
| 69621 | ⬜ | čeká | — | — |
| 69631 | ⬜ | čeká | — | — |
| 69632 | ⬜ | čeká | — | — |
| 69633 | ⬜ | čeká | — | — |
| 69634 | ⬜ | čeká | — | — |
| 69635 | ⬜ | čeká | — | — |
| 69636 | ⬜ | čeká | — | — |
| 69637 | ⬜ | čeká | — | — |
| 69638 | ⬜ | čeká | — | — |
| 69639 | ⬜ | čeká | — | — |
| 69641 | ⬜ | čeká | — | — |
| 69642 | ⬜ | čeká | — | — |
| 69647 | ⬜ | čeká | — | — |
| 69648 | ⬜ | čeká | — | — |
| 69649 | ⬜ | čeká | — | — |
| 69650 | ⬜ | čeká | — | — |
| 69651 | ⬜ | čeká | — | — |
| 69655 | ⬜ | čeká | — | — |
| 69661 | ◐ | dílčí PASS | Jan Skácel doplněn; úplný audit a stav placeholder otevřen | — |
| 69662 | ◐ | dílčí PASS | Festival, skanzen a Čertoryje doplněny; úplný audit a stav placeholder otevřen | — |
| 69663 | ⬜ | čeká | — | — |
| 69664 | ⬜ | čeká | — | — |
| 69665 | ⬜ | čeká | — | — |
| 69666 | ⬜ | čeká | — | — |
| 69667 | ⬜ | čeká | — | — |
| 69671 | ⬜ | čeká | — | — |
| 69672 | ⬜ | čeká | — | — |
| 69673 | ⬜ | čeká | — | — |
| 69674 | ⬜ | čeká | — | — |
| 69676 | ⬜ | čeká | — | — |
| 69681 | ⬜ | čeká | — | — |
| 69683 | ⬜ | čeká | — | — |
| 69684 | ⬜ | čeká | — | — |
| 69685 | ⬜ | čeká | — | — |
| 69701 | ⬜ | čeká | — | — |

## Korekce auditního stavu — 2026-12-06

Předchozí průběžné označení 69501, 69603 a 69604 jako „celý lokální audit PASS“ bylo předčasné a je tímto výslovně staženo. Provedené opravy a dílčí kontroly zůstávají platné, ale nebyly doloženy všechny relevantní oblasti A–H podle promptu v2.1. Stejně tak rework 69601–69602 ani opravy textů 69612–69613 samy o sobě neznamenají dokončený audit.

**Stav celého bloku: AUDIT OPEN — žádný finální PASS pro rozsah 69501–69701 zatím nebyl udělen.**

- Sekvence obsahuje přesně 51 PSČ od 69501 do 69701 v pořadí uvedeném v tabulce; SHA bdb5b335597fdc22ff1cc1e5362e6c6c19733f2c beze změny.
- Kanonický RÚIAN CSV obsahuje všech 51 kódů. Feed 2026-12-01, stažený 2026-12-03. Vybrané počty a územní vazby jsou referenční podklady, nikoli samy o sobě dokončené ověření poštovního města a správního členění.
- Kontrola A (zásadní turistická úplnost za celé území) a kontrola C (zjevné duplicity/přiřazení napříč blokem) nejsou uzavřeny.
- Kontroly B, D, E, E2, F, G a H nejsou doloženy jako kompletně uzavřené pro všech 51 PSČ. Existující souřadnice se znovu neměří; kontrola G se týká pouze location=null.
- Dosavadní jednotlivé opravy se zachovávají; žádné publikování, změna statusu/data_version ani záloha neproběhly.
## Potvrzené nálezy z úvodního průzkumu

### HIGH — prázdné placeholdery
- **69601 Rohatec — vyřešeno:** původně prázdný záznam `id=10684` byl kompletně vytvořen podle `prompt_rework.md`, uložen jako `status=validated`, `data_version=1`.
- **69602 Ratíškovice — vyřešeno:** původně prázdný záznam `id=10685` byl kompletně vytvořen podle `prompt_rework.md`, uložen jako `status=validated`, `data_version=1`.

### HIGH — zásadní chybějící témata v existujících záznamech
- **69661 Vnorovy:** Jan Skácel (nar. 7. 2. 1922 ve Vnorovech, ve staré škole) chybí mezi osmi fakty. Primární zdroj: https://www.vnorovy.cz/obec/slavni-rodaci/skacel-jan-23cs.html
- **69662 Strážnice:** chybí Mezinárodní folklorní festival Strážnice (první ročník 5.–7. 7. 1946, každoročně od té doby) a Muzeum vesnice jihovýchodní Moravy / skanzen (vybudován 1973–1981, přes 60 objektů na 16 ha). Primární zdroje: https://slovnik.ceskyhudebnislovnik.cz/index.php?id=5488&option=com_mdictionary&task=record.record_detail ; https://www.nulk.cz/skanzen/
- **69662 / Čertoryje:** NPR o rozloze 334,1165 ha, vyhlášená 24. 7. 1987, zasahuje do katastrů Hrubá Vrbka, Kněždub a Tvarožná Lhota. Předběžné jediné primární přiřazení: **69662 (Tvarožná Lhota/Lučina)**, protože návštěvnická trasa je popisována od rekreačního střediska Lučina přes centrální část rezervace do Hrubé Vrbky. Při dalším ověření zachovat jediný záznam a geograficky ukotvit fakt. Zdroje: https://portal.nature.cz/cs/web/cz/w/uzemi-904 ; https://www.chranena-uzemi.cz/certoryje.php

### Potvrzené pokrytí — nepřidávat duplicitně
- **69619:** Valy / mocenské centrum Velké Moravy a Fanoš Mikulecký již jsou ve faktech.
- **69641:** Skoronská jízda králů již je ve faktech.
- **69647:** Jan Amos Komenský a bratrská synoda v Žeravicích již jsou ve faktech.
- **69665:** Plže v Petrově již jsou ve faktech.
- **69673:** Kuželovský větrný mlýn již je ve faktech.
- **69674:** Horňácké slavnosti již jsou ve faktech.
- **69701:** Slovácký rok a Věteřovské hradiště již jsou ve faktech.

### Další ověřené kandidáty pro doplnění prázdných záznamů
- **69601 Rohatec:** historický přechod, sakrální památky, průmyslová Kolonie, Soboňky, přístaviště, osvobození 1945 a přírodní krajina jsou nyní zahrnuty v osmi hotových faktech.
- **69602 Ratíškovice:** hornictví, Moravská Sahara, železniční dědictví, sakrální památky, Náklo, CARBON a vinařská kultura jsou nyní zahrnuty v osmi hotových faktech.

## Celoplošná turistická úplnost — předběžné kandidáty k ověření
Tyto položky vycházejí z úvodního průzkumu a předchozího částečného porovnání. Nejsou zatím potvrzenými nálezy; nejprve ověřit v aktuálních záznamech a důvěryhodných zdrojích.

- **69662 Strážnice:** Mezinárodní folklorní festival Strážnice (od roku 1946) a Muzeum vesnice jihovýchodní Moravy / skanzen — ověřit, zda jsou v záznamu dostatečně zastoupeny.
- **69661 Vnorovy:** Jan Skácel byl doplněn jako nový fakt 009; obecní zdroj potvrzuje narození ve staré škole.
- **Čertoryje:** NPR byla doplněna jednou pod 69662 s primárním přístupem z Lučiny; nezdvojovat v 69664 ani 69673.
- **69619 Mikulčice / Velká Morava, 69641 Skoronice / jízda králů, 69647 Žeravice / Jednota bratrská a Komenský, 69665 Petrov / Plže:** dříve uváděno jako pokryté; znovu potvrdit pouze cíleným čtením konkrétních záznamů, ne předpokládat.

## První databázový průchod — strukturální checkpoint

- Přes všech 51 PSČ proběhlo jedno cílené čtení na PSČ; žádný globální inventář ani hromadný SQL dotaz.
- RÚIAN reference CSV (feed aktualizován 2026-12-01, staženo 2026-12-03) obsahuje všech 51 PSČ. Každý řádek má evidované adresní body; seznam obcí a částí obcí byl porovnán s databázovými poli.
- Poštovní město `city`, okres `Hodonín` a kraj `Jihomoravský kraj` odpovídají u prohlédnutých záznamů referenčnímu členění. Víceobecní PSČ obsahují více obcí/částí; obsah se posuzuje podle těchto územních vazeb, ne jen názvu pošty.
- Stav záznamů po reworku: **35 placeholder**, **15 validated**, **1 published**; všech 51 má `data_version=1`. Všech 51 záznamů má nyní obsah; prázdné placeholdery 69601 a 69602 byly doplněny a převedeny do `validated`. Žádný záznam nebyl publikován.
- U všech 49 záznamů s obsahem je strukturálně přítomno sedm jazyků `cs,de,en,es,fr,it,nl`; počty faktů a jejich ID se mezi masterem a překlady shodují. **To potvrzuje strukturu, nikoli sémantickou správnost překladů.**
- Dosavadní přehled kategorií a `map_category` odpovídá enumům v aktuálním `schema.json`; detailní validace se uzavře s lokální kontrolou.

### HIGH — české master texty pod limitem 350 znaků
- **69612 Hovorany:** fact_002 (287), fact_003 (310), fact_006 (344), fact_007 (338).
- **69613 Šardice:** fact_003 (346), fact_004 (297), fact_008 (346), fact_009 (328), fact_010 (294), fact_011 (345), fact_012 (344).
- Podle auditního pravidla doplnit české master texty na minimálně 350 znaků ověřitelnými informacemi; návazné překlady upravit pouze podle změněného významu. Zatím bez zápisu.

### Otevřená kontrola poloh
V řadě existujících faktů je `location=null`. Existující neprázdné souřadnice se nesmí přeměřovat; doplnit lze pouze prázdnou polohu, pokud ji lze přesně a doložitelně určit. Položky se vyhodnotí lokálně při dokončování jednotlivých PSČ.

## Lokální auditní checkpointy

- **69613 Šardice — délkové opravy provedeny a read-back PASS:** sedm českých master textů bylo doplněno na 364–417 znaků. Upravena odpovídající pole ve všech sedmi jazykových verzích; k faktu o smírčím kameni doplněn obecní územně-plánovací zdroj potvrzující, že dnešní kámen je kopií. Read-back potvrdil všechny délky, zdroje, zachovaný `status=validated` a `data_version=1`. Zbývá kontrola ostatních faktů a překladů PSČ.
- **69612 Hovorany — obsahové opravy provedeny a read-back PASS:** čtyři české master texty pod 350 znaků byly doplněny na 404–430 znaků. Upravena odpovídající textová pole ve všech sedmi jazykových verzích; do zdrojů kostelního faktu přidán obecní strategický dokument dokládající zvon z roku 1735. Read-back potvrdil délky, zdroje, zachovaný `status=validated` a `data_version=1`. Zbývá sémantická kontrola ostatních faktů a jejich překladů, takže PSČ zatím není uzavřeno.

- **69661 Vnorovy — zásadní osobnost doplněna a read-back PASS:** přidán Jan Skácel (1922–1989), rodák narozený ve staré škole ve Vnorovech; doplněn master text 467 znaků a překlad do všech sedmi jazyků. Potvrzeno 9 faktů a 9 překladových položek v každém jazyce. Poloha narození zůstává `null`, protože zdroj určuje historickou budovu, nikoli spolehlivý geobod. Stav zůstává `placeholder`, V1.
- **69662 Strážnice — tři zásadní turistické mezery doplněny a read-back PASS:** přidán Mezinárodní folklorní festival Strážnice (od 1946), Muzeum vesnice jihovýchodní Moravy / skanzen (1973–1981, 16 ha, více než 60 objektů) a NPR Čertoryje. Čertoryje je vedena pouze zde jako primární záznam, protože oficiální AOPK doporučuje přístup z Lučiny u Tvarožné Lhoty; území přitom zasahuje i do katastrů Kněždub a Hrubá Vrbka. Doplněny souřadnice reprezentativního bodu NPR a přesný bod skanzenu. Všechny tři fakty mají český text nad 350 znaků a překlady v sedmi jazycích. Read-back potvrdil 10 faktů a 10 překladových položek v každém jazyce. Stav zůstává `placeholder`, V1.

- **69612 Hovorany — délkové a překladové kontroly provedeny; úplnost auditu B–H NEPOTVRZENA:** po doplnění textů byly zkontrolovány všechna fakta a jejich překlady v `cs,de,en,es,fr,it,nl`; obsahové významy souhlasí, jazykové sady mají shodná ID. Prázdné polohy zůstávají jen u plošných či historicky neukotvených témat, kde by souřadnice byly spekulativní.
- **69613 Šardice — délkové a překladové kontroly provedeny; úplnost auditu B–H NEPOTVRZENA:** zkontrolována všechna fakta a překlady v sedmi jazycích. Zásadní překladové rozpory nenalezeny; master texty pod 350 znaků doplněny a ověřeny read-backem.

- **69604 Svatobořice-Mistřín — dílčí kontrola, audit NEUZAVŘEN:** ověřeno všech 6 faktů a překladů v sedmi jazycích; všech šest českých master textů má 497–598 znaků. Pokryty jsou obě historické obce, internační tábor a památník, kostel a původní lokalita Kostelíky, barokní památky i živé folklorní a vinařské tradice. Oficiální obecní zdroje, Ústav dějin umění AV ČR a regionální turistický zdroj potvrzují hlavní příběh tábora, památník i další dominanty. Opraven pouze nepřesný německý titul kostela (odstraněno nepodložené označení poutního kostela) a gramatický překlep v španělském překladu fact_004. Read-back potvrdil 6 faktů v masteru i každém ze 7 jazyků, status=validated, data_version=1. Aktuální RÚIAN feed (2026-12-01; staženo 2026-12-03) uvádí 1 254 adresních míst v obci Svatobořice-Mistřín, v částech Svatobořice a Mistřín; metadata byla aktualizována a ověřena read-backem.
- **69601 Rohatec — lokální kontroly B–H dokončeny:** zkontrolováno všech 8 master faktů a překladů ve všech sedmi jazycích; ID a pořadí odpovídají, české texty mají 541–640 znaků, zdroje a kategorie jsou přítomné a povolené. Ověřeno `city=Rohatec`, `county=Hodonín`, `state=Jihomoravský kraj`; RÚIAN eviduje 1 296 adresních míst v obci Rohatec. Opraveno chybné `map_category=architecture` u fact_005 na `technical_heritage`. Dvě překladové titulkové nepřesnosti (fr/it fact_002: „reconstruit/ricostruito“ → „nouvelle construction/nuova costruzione“) opraveny. Podle pravidel G doplněny pouze původně prázdné polohy: historická oblast Přívozu (historical_approximate), kaple sv. Bartoloměje (exact), bývalá Maryša (approximate), orientační bod u Moravy poblíž Gebhardu (approximate) a reprezentativní bod Tečelce (area_representative). Všechny změny read-back ověřeny; `status=validated`, `data_version=1` zachovány. Žádné existující souřadnice nebyly měněny. Společné kontroly A/C zůstávají otevřené.
- **69602 Ratíškovice — lokální kontroly B–H dokončeny:** zkontrolováno všech 8 faktů a překladů ve všech sedmi jazycích; všechna ID a pořadí souhlasí, české master texty mají 520–639 znaků a zdroje i map_category jsou přítomné a povolené. Ověřeno `city=Ratíškovice`, `county=Hodonín`, `state=Jihomoravský kraj`; RÚIAN eviduje 1 460 adresních míst v obci Ratíškovice. Opraveny překladové vady: španělský a italský titul fact_003 chybně používal „arenas movedizas/sabbie mobili“ (tekuté písky) místo vátých písků; ve fr/es/it/nl fact_007 byla odstraněna duplicitní věta o vyslání z Londýna. Odhalen a opraven rozpor mezi českým masterem a českým překladem fact_007: česká verze nyní shodně uvádí výsadek v lesním prostoru mezi Ratíškovicemi a Vacenovicemi, zatímco památník v Rúdníčku je popsán jako připomínka události, nikoli jako přesný bod seskoku. Opraven `map_category` fact_008 z `architecture` na `local_culture`. Podle pravidel G doplněna reprezentativní poloha Moravské Sahary (oblast Doubravy, area_representative) a Slavína (vinařská ulička, area_representative). Důl Vlasta / Hlaviny zůstává `location=null`: obecní zdroj potvrzuje historickou oblast, ale nepodařilo se doložit odpovědný mapový bod; nepoužil jsem smyšlenou polohu. Read-back potvrdil změny, 8 faktů v masteru i každém jazyce, `status=validated`, `data_version=1`. Společné kontroly A/C zůstávají otevřené.
- **69603 Dubňany — lokální kontroly B–H dokončeny:** ověřeno všech 5 faktů a překladů v sedmi jazycích; všechna ID a pořadí souhlasí, české master texty mají 449–574 znaků, zdroje, kategorie a map_category jsou přítomné a povolené. Ověřeno `city=Dubňany`, `county=Hodonín`, `state=Jihomoravský kraj`; RÚIAN eviduje 1 921 adresních míst v obci Dubňany. Překladová kontrola odhalila významovou nepřesnost ve francouzském fact_002: český „presbytář“ byl přeložen jako francouzské „presbytère“ (fara); opraveno na „chœur“. V italském fact_005 byl výraz „laghetto“ (malé jezírko) pro 90hektarový Jarohněvický rybník nahrazen neutrálním „lago“. Read-back potvrdil 5 faktů v masteru i všech sedmi jazycích, délky, překlady a zachovaný `status=validated`, `data_version=1`. Všech pět faktů má polohu; existující souřadnice nebyly znovu měřeny ani měněny. Společné kontroly A/C zůstávají otevřené.
- **69604 Svatobořice-Mistřín — lokální kontroly B–H dokončeny:** ověřeno všech 6 faktů a překladů v sedmi jazycích; všechna ID a pořadí souhlasí, české master texty mají 497–598 znaků, zdroje, kategorie a map_category jsou přítomné a povolené. Ověřeno `city=Svatobořice-Mistřín`, `county=Hodonín`, `state=Jihomoravský kraj`; RÚIAN eviduje 1 254 adresních míst v místních částech Svatobořice a Mistřín. Překlady fr/es/it/nl byly zkontrolovány; dřívější opravy de fact_003 title a es fact_004 text jsou zachovány. U památníku internačního tábora byl upřesněn popis adresy: Vrbátky je název ulice v části Svatobořice, nikoli samostatná obec. Read-back potvrdil 6 faktů v masteru i všech sedmi jazycích, délky, překlady a zachovaný `status=validated`, `data_version=1`. Všech šest faktů má doložené polohy; existující souřadnice nebyly znovu měřeny ani měněny. Společné kontroly A/C zůstávají otevřené.
- **69605 Milotice — lokální kontroly B–H dokončeny:** ověřeno všech 6 faktů a překladů v sedmi jazycích; všechna ID a pořadí souhlasí, české master texty mají 514–588 znaků, zdroje, kategorie a map_category jsou přítomné a povolené. Ověřeno `city=Milotice`, `county=Hodonín`, `state=Jihomoravský kraj`; aktuální RÚIAN feed 2026-12-01 (stažený 2026-12-03) eviduje 610 adresních míst výhradně v obci Milotice. Zastaralá metadata z listopadového feedu byla aktualizována a read-back potvrzen. Překlady: ve španělštině opraveny nepřesné výrazy pro oranžérii, vinné sklepy a stulíky; v nizozemštině opraveno „vierkante kasteel“ na „kasteel met vier vleugels“ a upřesněn bažantí areál. Všech šest faktů má polohu a jejich zdroje jsou přítomné; existující souřadnice nebyly znovu měřeny ani měněny. `status=validated`, `data_version=1` zachovány. Společné kontroly A/C zůstávají otevřené.
- **69606 Vacenovice — lokální kontroly B–H dokončeny:** ověřeno všech 6 faktů a překladů v sedmi jazycích; všechna ID a pořadí souhlasí, české master texty mají 560–633 znaků, zdroje, kategorie a map_category jsou přítomné a povolené. Ověřeno `city=Vacenovice`, `county=Hodonín`, `state=Jihomoravský kraj`; aktuální RÚIAN feed 2026-12-01 (stažený 2026-12-03) eviduje 760 adresních míst výhradně v obci Vacenovice. Zastaralá metadata s 759 adresními místy byla aktualizována a read-back potvrzen. Překlady: ve španělštině zpřesněna fajánsová keramika jako „cerámica de loza fina“; v nizozemštině opraveny názvy obojživelníků a formulace dvoupodlažních sklepů. Všech šest faktů má doložené polohy; existující souřadnice nebyly znovu měřeny ani měněny. `status=validated`, `data_version=1` zachovány. Společné kontroly A/C zůstávají otevřené.
- **69611 Mutěnice — lokální kontroly B–H dokončeny:** ověřeno všech 14 faktů a překladů v sedmi jazycích; všechna ID a pořadí souhlasí, české master texty mají 465–607 znaků, zdroje, kategorie, map_category a polohy jsou přítomné a povolené. Ověřeno `city=Mutěnice`, `county=Hodonín`, `state=Jihomoravský kraj`; aktuální RÚIAN feed 2026-12-01 (stažený 2026-12-03) eviduje 1 419 adresních míst výhradně v obci Mutěnice. Zastaralá metadata byla aktualizována; autority normalizovány na ČSÚ a ČÚZK RÚIAN. V překladech byl opraven významový posun u Kapanska: české „ohrazená ves“ nesmí být překládáno jako opevněná/fortifikovaná ves; de/es/fr/it byly zpřesněny na umfriedet/cercada/enclos/recintato. U fact_001 bylo „vzorný vinný sklep“ přeloženo jednoznačně jako showcase/exemplary cellar, nikoli model miniatury. Read-back potvrdil 14 faktů v masteru i každém jazyce; všech 14 českých překladů textově souhlasí s masterem. `status=placeholder`, `data_version=1` zachovány. Žádné existující souřadnice nebyly měněny. Společné kontroly A/C zůstávají otevřené.
- **69612 Hovorany — lokální kontroly B–H dokončeny:** ověřeno všech 13 faktů a překladů v sedmi jazycích; všechna ID a pořadí souhlasí, české master texty mají 361–510 znaků, zdroje, kategorie a map_category jsou přítomné a povolené. Ověřeno `city=Hovorany`, `county=Hodonín`, `state=Jihomoravský kraj`; aktuální RÚIAN feed 2026-12-01 eviduje 771 adresních míst výhradně v obci Hovorany. Zastaralá metadata byla aktualizována a autority sjednoceny na ČSÚ / ČÚZK RÚIAN. Všech 13 položek českého překladu bylo synchronizováno přesně s masterem (předchozí stav měl pouze 4/13 shodných textů). V překladech de/en/es/fr/it/nl byly doplněny důležité opomenuté údaje: integrace chorvatských potomků; přesné datum svěcení 6. 8. 1725; první bohoslužby pod lípou; místní působení sochaře Kovaniče; proutěný koš z Mokroňovic; absence milodarů v hrobu; vzácné stepní druhy; doly OM I/II, roční těžba a dnešní hornická připomínka; postavení Ivana Tetera a jména i data válečných pamětních desek. Podle G doplněny reprezentativní polohy historického jádra Hovoran, sklepní lokality Na Benátkách a Jezovítek. Fact_008 (důlní vozík u bývalého OM II) a fact_011 (kaplička sv. Rocha) zůstávají `location=null`: dostupné zdroje určují pouze širší oblast / dolní konec obce, nikoli spolehlivý geobod; nebyly vymyšleny souřadnice. Read-back potvrdil 13/13 faktů v každém jazyce, 13/13 shodu CS textů s masterem, status=validated, data_version=1. Společné kontroly A/C zůstávají otevřené.
- **69613 Šardice — lokální kontroly B–H dokončeny:** ověřeno všech 14 faktů a překladů v sedmi jazycích; všechna ID a pořadí souhlasí, české master texty mají 355–426 znaků, zdroje, kategorie a map_category jsou přítomné a povolené. Ověřeno `city=Šardice`, `county=Hodonín`, `state=Jihomoravský kraj`; aktuální RÚIAN feed 2026-12-01 eviduje 805 adresních míst výhradně v obci Šardice. Zastaralá metadata byla aktualizována a autority sjednoceny na ČSÚ / ČÚZK RÚIAN. V překladech de/en/es/fr/it/nl doplněny významové detaily: smírčí kámen je dnes kopií originálu; při záchraně po důlní katastrofě pomáhalo více než 200 osob; doplněna léta pobytu rodiny Měchurových (1857–1958); u geologické lokality Padělák doplněno, že je nyní zarostlá a v terénu obtížně viditelná. Opraven `map_category` fact_007 z `local_culture` na `technical_heritage`. Podle G doplněny reprezentativní polohy historického jádra, Loyderova sklepa, obecních tradic, folklorní kultury a vodní nádrže Zápověď; fact_007 je ukotven u areálu bývalého dolu Dukla. Fact_014 (Terasový vinohrad / Padělák) zůstává `location=null`, protože dostupný územní plán určuje pouze severní část obce, nikoli obhajitelný bod geologického odkryvu; souřadnice nebyly domýšleny. Read-back potvrdil 14 faktů v masteru i každém jazyce a 14/14 shodu CS textů s masterem; `status=validated`, `data_version=1` zachovány. Společné kontroly A/C zůstávají otevřené.
- **69614 Čejč / Karlín / Terezín — lokální kontroly B–H dokončeny:** ověřeno všech 11 faktů a překladů v sedmi jazycích; všechna ID a pořadí souhlasí, české master texty mají 519–578 znaků, zdroje, kategorie a map_category jsou přítomné a povolené. Ověřeno poštovní město `Čejč`, okres `Hodonín`, kraj `Jihomoravský kraj`; aktuální RÚIAN feed 2026-12-01 eviduje 752 adresních míst v obcích Čejč, Karlín a Terezín. Zastaralá metadata byla aktualizována a autority sjednoceny na ČSÚ / ČÚZK RÚIAN. V překladech všech šesti cizích jazyků doplněna historická informace, že Terezín nesl v letech 1889–1910 oficiální název Terezov; české překlady 11/11 textově souhlasí s masterem. Podle G doplněny reprezentativní body historického jádra Čejče, pramene Heliga, přírodní památky Zápověď u Karlína, centra Karlína a sklepní lokality Písečňák (reprezentativní bod u Pod Sklepy 99). Ostatní existující souřadnice nebyly měněny. Read-back potvrdil 11 faktů ve všech sedmi jazycích, `status=validated`, `data_version=1`. Společné kontroly A/C zůstávají otevřené.
- **69615 Čejkovice — lokální kontroly B–H dokončeny:** ověřeno všech 7 faktů a překladů v sedmi jazycích; všechna ID a pořadí souhlasí, české master texty mají 466–677 znaků, zdroje, kategorie a polohy jsou přítomné a povolené. Ověřeno `city=Čejkovice`, `county=Hodonín`, `state=Jihomoravský kraj`; aktuální RÚIAN feed 2026-12-01 eviduje 1 025 adresních míst v obci Čejkovice. Zastaralá metadata byla aktualizována a read-back potvrzen. Zjištěn nepovolený `map_category=castle` u faktu o templářské tvrzi; opraveno na povolenou a významově vhodnou hodnotu `historical_monument`. Všech 7 českých překladů souhlasí s masterem a všechna fakta mají doloženou polohu. Záznam již byl `published`; status a `data_version=1` zůstaly beze změny. `access_point_verified=false` zůstává, protože GPS pobočky Templářská 159 nebyla spolehlivě ověřena. Společné kontroly A/C zůstávají otevřené.
- **69616 Starý Poddvorov / Nový Poddvorov — lokální kontroly B–H dokončeny:** ověřeno všech 7 faktů a překladů v sedmi jazycích; všechna ID a pořadí souhlasí, české master texty mají 524–643 znaků, zdroje, kategorie, map_category a polohy jsou přítomné a povolené. Ověřeno poštovní město `Starý Poddvorov`, okres `Hodonín`, kraj `Jihomoravský kraj`; aktuální RÚIAN feed 2026-12-01 eviduje 477 adresních míst v obcích Nový Poddvorov a Starý Poddvorov. Původní metadata uváděla 475; počet a zdrojové vydání byly aktualizovány a read-back potvrzen. Všech 7 českých překladů souhlasí s masterem. Přístupový bod pobočky Starý Poddvorov 230 zůstává neověřený jako samostatný geobod; poštovní město není zaměňováno za geografické pokrytí PSČ. `status=validated`, `data_version=1` zachovány. Společné kontroly A/C zůstávají otevřené.
- **69617 Dolní Bojanovice — lokální kontroly B–H dokončeny:** ověřeno všech 7 faktů a překladů v sedmi jazycích; všechna ID a pořadí souhlasí, české master texty mají 563–656 znaků, zdroje, kategorie, map_category a polohy jsou přítomné a povolené. Ověřeno `city=Dolní Bojanovice`, `county=Hodonín`, `state=Jihomoravský kraj`; aktuální RÚIAN feed 2026-12-01 eviduje 1 094 adresních míst v obci Dolní Bojanovice. Zastaralá metadata byla aktualizována a read-back potvrzen. Zjištěn nepovolený `map_category=natural_spring` u faktu Kohútek; opraveno na povolenou hodnotu `nature`. Český překlad fact_004 obsahoval nepodložené detaily o více než dvaceti křížích a výstavě v Kinského zahradě; synchronizován přesně s masterem. Read-back potvrdil 7/7 textovou shodu českých překladů s masterem a 7 faktů ve všech jazycích. `status=validated`, `data_version=1` zachovány. Společné kontroly A/C zůstávají otevřené.
- **69618 Lužice — lokální kontroly B–H dokončeny:** ověřeno všech 7 faktů a překladů v sedmi jazycích; všechna ID a pořadí souhlasí, české master texty mají 531–703 znaků, zdroje, kategorie, map_category a polohy jsou přítomné a povolené. Ověřeno `city=Lužice`, `county=Hodonín`, `state=Jihomoravský kraj`; aktuální RÚIAN feed 2026-12-01 eviduje 1 296 adresních míst v obci Lužice. Zastaralá metadata byla aktualizována a read-back potvrzen. Podle G doplněn reprezentativní bod centra obce pro široká témata historie, sklářství/železnice, tornáda a folkloru; doplněn orientační bod důlní oblasti U Staré šachty. Fact_001 (langobardské pohřebiště U Starého) zůstává `location=null`, protože dostupný obecní zdroj potvrzuje lokalitu, ale nepodařilo se ověřit geobod archeologického areálu; souřadnice nebyly domýšleny. Všech 7 českých překladů souhlasí s masterem. `status=validated`, `data_version=1` zachovány. Společné kontroly A/C zůstávají otevřené.
- **69501 Hodonín — lokální kontroly B–H dokončeny:** všech 8 faktů a překladů `cs,de,en,es,fr,it,nl` porovnáno; IDs a pořadí souhlasí, všech 8 českých master textů má 541–640 znaků, zdroje a map_category jsou přítomné a platné. Poštovní město Hodonín, okres Hodonín a kraj Jihomoravský kraj odpovídají oficiální pobočce a RÚIAN inventáři. Zjištěn nesoulad v delivery_office_note (6 215 vs aktuálních 6 217 adresních míst); opraven a read-back potvrzen. fact_005 překlady měly chybné druhové názvy, opraveny na kavyl písečný (Stipa borysthenica) a lýkovec vonný (Daphne cneorum); fact_008 tornádo z 24. 6. 2021 bylo doplněno v sedmi jazycích. Jediné null location je u plošné události tornáda, kde není vhodný jediný bod. Nebyl nalezen zjevný poškozený nebo nepravdivý text. **Lokální B–H PASS; společné kontroly A/C zůstávají otevřené do dokončení celého bloku.** ověřeno 7 původních faktů, jejich překlady v cs/de/en/es/fr/it/nl a české délky (všechny nad 350 znaků). V oficiálních podkladech ČHMÚ a Zoo Hodonín potvrzeno významné chybějící téma: tornádo z 24. 6. 2021, klasifikované jako F4, které zasáhlo severní části města a Bažantnici včetně areálu zoo. Přidán nový fact_008 v češtině a šesti překladech; poloha zůstává null, protože jde o plošnou/koridorovou událost bez jednoho obhajitelného bodu. Ve fact_005 opraveny druhové názvy v překladech (kavyl písečný = Stipa borysthenica, lýkovec vonný = Daphne cneorum) bez změny českého masteru. Read-back potvrdil 8 faktů a 8 překladových položek v každém ze sedmi jazyků, status=validated, data_version=1. Aktuální RÚIAN feed (2026-12-01; staženo 2026-12-03) uvádí 6 217 adresních míst v obci Hodonín; zastaralá metadata byla opravena a ověřena read-backem. Zdroje: https://www.chmi.cz/files/portal/docs/tiskove_zpravy/2021/Zprava_k_tornadu_1.pdf ; https://www.zoo-hodonin.cz/o-zoo/novinky/2023/06/23/tornado-pred-dvema-lety-uzavrelo-zoo-hodonin/ ; https://www.rvc.gov.cz/aktuality/plavba-z-otrokovic-az-do-hodonina-je-volna-plavebni-komora-rohatec-sudomerice-i-nove-rozsirene-pristaviste-v-hodonine-jsou-v-pro.
- **69603 Dubňany — dílčí kontrola, audit NEUZAVŘEN:** zkontrolováno všech 5 faktů, jejich překlady v sedmi jazycích, kategorie a mapové kategorie. Všech pět českých master textů má 449–574 znaků; významové rozpory ani zásadní duplicity nenalezeny. Historie sklářství a lignitu, Jarohněvice, kostel, starý dub a Kosteliska pokrývají hlavní identitu lokality. Aktuální RÚIAN feed (2026-12-01; staženo 2026-12-03) uvádí 1 921 adresních míst v obci Dubňany; zastaralá metadata byla opravena a ověřena read-backem. Stav status=validated, data_version=1 zachován.

## Plnohodnotný rework prázdných záznamů — dokončeno

- **69601 Rohatec:** vytvořeno 8 faktů: středověký „pas rohatecký“ a přechod přes Moravu; kostel sv. Bartoloměje; gotický presbytář kaple; průmyslová Kolonie (cukrovar, železnice a čokoládovna Maryša); Soboňky včetně Baťova lignitového dolu; dvě přístaviště; osvobození 12. 4. 1945 u Gebhardu; Morava, Tečelec a lužní krajina.
- **69602 Ratíškovice:** vytvořeno 8 faktů: důl Tomáš a Baťovka; důl Vlasta; Moravská Sahara; Ratíškovická železnice a Muzeum ve vagónu; kostel sv. Cyrila a Metoděje; vrch Náklo; výsadek CARBON; vinařské lokality Nácestek a Slavín.
- Oba záznamy mají kompletní překlady `cs,de,en,es,fr,it,nl`; počty faktů a ID jsou ve všech jazycích shodné. Všechny české master texty přesahují 350 znaků.
- Pro Rohatec jsou vyplněny 3 samostatné polohy, pro Ratíškovice 5; neověřené polohy zůstávají `null`, nikoli domyšlené souřadnice.
- Read-back potvrdil `status=validated`, `data_version=1`, správná města, okres a kraj, sedm jazyků, zdroje, kategorie, mapové kategorie a platné typy lokalizací. Sekvenční soubor `sequence.json` nebyl změněn.
- **Publikace neproběhla.** Oba záznamy jsou validované, nikoli publikované.

### Sdílené přírodní celky — otevřené jediné primární přiřazení
- **Přírodní památka Váté písky:** liniový pás přibližně 8 km × 60 m zasahuje do katastru Rohatce, ale pokračuje podél železnice směrem k Bzenci-Přívozu. Zatím není vytvořen samostatný duplicitní fakt v 69601; při celoplošném auditu je nutné vybrat jediné primární PSČ podle hlavního návštěvnického přístupu.
- **Přírodní park Strážnické Pomoraví:** přibližně 31 km², téměř polovina plochy zasahuje do katastru Rohatce a park pokračuje směrem ke Strážnici. V Rohatci je popsán pouze místní říční a lužní kontext; samotný park musí mít jediné primární PSČ.
- **Moravská Sahara:** samostatný historicko-krajinářský fakt je umístěn v 69602 Ratíškovice; v 69601 není duplikován.

## Dosavadní podklady a otevřené kroky
- V `data/czechia/audits/` nebyl nalezen existující tahák pro tento rozsah; tento soubor je jediný kanonický tahák pro 69501–69701.
- V `data/czechia/rework_notes/` existují podklady pro 69611–69619 a 69621; využít jako kontext, nikoli jako náhradu kontroly aktuální DB.
- Další krok: pokračovat sekvenčně PSČ 69605 Milotice a 69606 Vacenovice; následně dokončit rozpracované 69661 a 69662 a pokračovat podle taháku.
- **Aktuální checkpoint:** audit celého bloku je otevřen. Žádné z výše uvedených lokálních/dílčích prací není vydáváno za finální PASS celého auditu. Další cílové PSČ podle sequence: 69605; nejprve dokončit všechny relevantní kontroly B–H a pokračovat bez čekání na potvrzení. Společné kontroly A/C uzavřít pro celý blok. sequence.json beze změny; publikace neproběhla.
