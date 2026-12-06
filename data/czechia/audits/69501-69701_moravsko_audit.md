# Auditní tahák — 69501 až 69701 (Jižní Morava)

- **Rozsah:** přesně 51 PSČ podle `data/czechia/sequence.json` (main).
- **Sequence SHA:** `bdb5b335597fdc22ff1cc1e5362e6c6c19733f2c`.
- **Stav při založení:** audit zahájen; databázové záznamy zatím nebyly změněny.
- **Pravidla:** `prompt_audit.md` v2.1, `QUERY_LIMITS.md`, `schema.json`, `CONTENT_STANDARD.md`, `prompt_rework.md`.
- **Provoz:** jeden cílový PSČ na databázovou operaci; jeden bounded read, lokální kontrola, nejmenší bezpečná oprava, read-back a validace. Žádné hromadné SQL ani změny sequence.
- **Publikace:** neprovádět automaticky; V5/published až na výslovný pokyn po dokončení auditu.
- **Záloha / read-only:** pouze na samostatný výslovný pokyn.

## Inventář a stav

| PSČ | Audit | Stav | Nálezy / opravy | Výsledek |
|---|---|---|---|---|
| 69501 | ⬜ | čeká | — | — |
| 69601 | ⬜ | čeká | — | — |
| 69602 | ⬜ | čeká | — | — |
| 69603 | ⬜ | čeká | — | — |
| 69604 | ⬜ | čeká | — | — |
| 69605 | ⬜ | čeká | — | — |
| 69606 | ⬜ | čeká | — | — |
| 69611 | ⬜ | čeká | — | — |
| 69612 | ⬜ | čeká | — | — |
| 69613 | ⬜ | čeká | — | — |
| 69614 | ⬜ | čeká | — | — |
| 69615 | ⬜ | čeká | — | — |
| 69616 | ⬜ | čeká | — | — |
| 69617 | ⬜ | čeká | — | — |
| 69618 | ⬜ | čeká | — | — |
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
| 69661 | ⬜ | čeká | — | — |
| 69662 | ⬜ | čeká | — | — |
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

## Celoplošná turistická úplnost — předběžné kandidáty k ověření
Tyto položky vycházejí z úvodního průzkumu a předchozího částečného porovnání. Nejsou zatím potvrzenými nálezy; nejprve ověřit v aktuálních záznamech a důvěryhodných zdrojích.

- **69662 Strážnice:** Mezinárodní folklorní festival Strážnice (od roku 1946) a Muzeum vesnice jihovýchodní Moravy / skanzen — ověřit, zda jsou v záznamu dostatečně zastoupeny.
- **69661 Vnorovy:** básník Jan Skácel — ověřit přesnou vazbu na Vnorovy a případné chybění.
- **Čertoryje:** NPR a její geografický rozsah — ověřit relevantní PSČ/katastrální přiřazení a vybrat jediné primární PSČ bez duplicit.
- **69619 Mikulčice / Velká Morava, 69641 Skoronice / jízda králů, 69647 Žeravice / Jednota bratrská a Komenský, 69665 Petrov / Plže:** dříve uváděno jako pokryté; znovu potvrdit pouze cíleným čtením konkrétních záznamů, ne předpokládat.

## Dosavadní podklady a otevřené kroky
- V `data/czechia/audits/` nebyl nalezen existující tahák pro tento rozsah; tento soubor je jediný kanonický tahák pro 69501–69701.
- V `data/czechia/rework_notes/` existují podklady pro 69611–69619 a 69621; využít jako kontext, nikoli jako náhradu kontroly aktuální DB.
- Další krok: dokončit průzkum celoplošné turistické úplnosti a poté auditovat všech 51 PSČ postupně, vždy podle limitů jedno PSČ / operace.
- **Aktuální checkpoint:** inventář potvrzen; žádné PSČ zatím není označeno jako auditně dokončené.
