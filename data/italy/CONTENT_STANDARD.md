# TRAVEL — ITALY CONTENT STANDARD V1

## 1. Účel a závaznost standardu

Tento dokument stanovuje závazná obsahová, geografická, rešeršní, redakční, zdrojová a překladová pravidla pro všechny italské záznamy projektu TRAVEL. Produkční jednotkou je italské CAP (Codice di Avviamento Postale).

Jediným závazným produkčním základem jsou společně:

1. `data/italy/schema.json` — struktura záznamu, povinná pole, datové typy a řízené hodnoty.
2. `data/italy/CONTENT_STANDARD.md` — významová, geografická, rešeršní, redakční a překladová pravidla.

Každý nový nebo přepracovaný záznam MUSÍ splňovat oba dokumenty. Nepřidávej pole, kategorie, jazyky, zdroje ani obsahové vzory ad hoc. Pokud se standard a schéma dostanou do rozporu, záznam není dokončen; rozpor musí být vyřešen řízenou revizí dokumentace.
### Technická shoda s českým kanonickým JSON

Technická struktura italského záznamu musí být **1:1 shodná s aktuálním `data/czechia/schema.json`**. České schéma je společný technický vzor TRAVEL; italská odlišnost se smí projevit pouze v geografickém významu hodnot a ve výběru italských autorit, nikoli ve vlastních polích, typech, nullable chování, překladové struktuře nebo řízených enum hodnotách.

Závazně platí:
- stejné názvy polí, stejné povinné/nepovinné vlastnosti a stejné datové typy;
- stejné chování `null`, stejné struktury `verification`, `photo`, `sources`, `translations` a geografických objektů;
- stejné řízené hodnoty `category`, `priority`, `map_category`, `facts[].location.type` a `facts[].location.accuracy`;
- stejná struktura zdroje: top-level `sources[]` obsahuje pouze `title`, `url`, `type`;
- `facts[].sources` obsahuje přesné URL zdrojů, které musí odpovídat hodnotám `sources[].url`; nevytvářej samostatné source ID ani další vlastnosti zdrojů;
- `access_point` je nullable a smí být `null`, pokud neexistuje spolehlivě ověřený praktický navigační bod;
- `verification` používá přesně klíče definované českým schématem, včetně `plz_source`; italský význam tohoto pole je ověření CAP pomocí příslušné italské autority;
- záznam obsahuje root pole `status` a `data_version`; v produkci je kanonický stav uložený v GitHub JSON. Po reworku je `status: validated` / `data_version: 1`; po finálním auditu a výslovné publikaci `status: published` / `data_version: 5`. Při synchronizaci publikovaného záznamu do Neonu musí databázové `workflow_status` přesně odpovídat JSON `status`.

Při každé změně italského schématu porovnej jeho kompletní strukturální tvar s českým schématem. Jakákoli odchylka v klíčích, povinnosti, typech, nullability, vnořené struktuře nebo řízených hodnotách je nepřípustná, pokud nebyla současně schválena jako společná změna kanonického TRAVEL formátu.

Tento standard vychází z osvědčené metodiky českého TRAVEL Content Standardu V2 a přebírá také vyspělé rešeršní, geografické a redakční principy německého standardu. Česká a německá pravidla pro konkrétní instituce, poštovní evidenci, administrativní členění a databázový provoz se však nepřenášejí mechanicky. Italská specifika se řídí italskými autoritami, CAP systémem a skutečnou územní strukturou Itálie.

## 2. Základní filozofie TRAVEL — top content

TRAVEL není automaticky generovaný katalog měst ani encyklopedický výpis základních údajů. Je to kurátorovaná mapa skutečně zajímavých míst, turistických cílů, historických událostí, kulturního dědictví, přírodních lokalit a příběhů.

**Chceme turistické atrakce i příběhy, které za nimi a kolem nich stojí.** Nejde o volbu mezi turistickým obsahem a historií. Obojí je plnohodnotné a vzájemně se doplňuje.

U katedrály nestačí uvést rok zahájení stavby, rozměry a jméno panovníka. Pokud jsou dostupné důvěryhodné prameny, zjisti, proč vznikla právě tam, kdo ji prosadil a financoval, jakou roli hrála v dějinách města, co se v ní odehrálo, kteří umělci ji utvářeli a jak její výzdoba odráží místní dějiny. Stejně tak u hradu, archeologického areálu, muzea, přírodní lokality, slavnosti nebo technické památky hledej souvislosti, které vysvětlují jejich skutečný význam.

Rozhodující jsou:
- faktická správnost a dohledatelnost;
- skutečná geografická vazba na CAP;
- historická, kulturní, přírodní, umělecká, technická nebo návštěvnická hodnota;
- hloubka a originalita rešerše;
- schopnost spojit více pramenů do srozumitelného příběhu;
- informační hodnota pro návštěvníka i místního obyvatele;
- přirozený, čtivý a přesný jazyk.

Jedno CAP může mít několik mimořádných faktů, jiné mnoho a další jen několik. Neexistuje povinná kvóta. Nikdy nevymýšlej, nerozšiřuj ani nezkracuj obsah kvůli počtu nebo délce.

Základní otázka není „Kolik faktů dokážeme do CAP vložit?“, ale:

> Co by měl návštěvník, místní člověk, badatel nebo pracovník cestovního ruchu o tomto konkrétním místě opravdu vědět — a jaký příběh mu dokážeme doloženě vyprávět?

Cílem je co nejvyšší hustota důvěryhodných, významných, poutavých a někdy překvapivých informací bez výplně.

## 3. Co musí italská rešerše aktivně hledat

Před psaním faktů musí autor nejprve poznat charakter konkrétního CAP a poté systematicky prověřit relevantní tematické oblasti. Následující seznam je rešeršní kontrolní rámec, nikoli povinná šablona ani pořadí faktů.

### 3.1 Historická období a civilizační vrstvy Itálie

Podle regionu a lokality aktivně prověř:

- **Pravěk a nejstarší osídlení:** paleolitické a neolitické lokality, jeskynní nálezy, megalitické a další pravěké památky, rané zemědělské osídlení, významné archeologické nálezy.
- **Předřímská Itálie:** Etruskové, Veneti, Ligurové, Samnité, Umbrové, Picenové, Messapové, Nuragická civilizace Sardinie a další místní kultury. Hledej jejich města, nekropole, svatyně, opevnění, umění, pohřební zvyklosti a každodenní život.
- **Řecká kolonizace a Magna Graecia:** řecká města a kolonie na jihu Itálie a na Sicílii, chrámy, divadla, svatyně, urbanismus, filozofie, obchod a řecko-italské kulturní kontakty.
- **Starověký Řím:** republika a císařství, římská města, fóra, silnice, akvadukty, mosty, amfiteátry, divadla, lázně, vily, přístavy, vojenská infrastruktura, císaři, vojevůdci, obchod, každodenní život, římské právo a archeologie.
- **Pozdní antika a rané křesťanství:** raně křesťanské baziliky, katakomby, mozaiky, biskupská sídla, poutní místa, proměna římských měst a pozdně antické památky.
- **Byzantské, langobardské a další raně středověké vlivy:** Ravenna a její mozaiky, langobardské dědictví, kláštery, opevněná sídla, kulturní kontakty a proměny moci.
- **Středověk:** městské komuny, feudální rody, hrady a pevnosti, republiky a městské státy, námořní republiky, obchodní sítě, poutní trasy, univerzity, kláštery, katedrály, křížové výpravy, konflikty guelfů a ghibellinů tam, kde jsou pro místní příběh relevantní.
- **Renesance a humanismus:** umělecké školy, dílny, mecenášství, dvory, městské státy, architektura, malířství, sochařství, věda, humanismus, knihtisk a konkrétní vazby umělců a myslitelů na dané místo.
- **Raný novověk a baroko:** papežské dějiny, šlechtické rody, dvorské kultury, protireformace, barokní umění a architektura, vědecké objevy, obchod a zámořské vazby.
- **18. a 19. století:** osvícenství, napoleonské období, regionální státy, Risorgimento a sjednocení Itálie, revoluce, války za nezávislost, významné osobnosti a lokální dopady politických změn.
- **20. století a současné dějiny:** první světová válka, odboj a druhá světová válka, fašismus a jeho místní důsledky, osvobození, poválečná obnova, průmyslový rozvoj, migrace a významné společenské proměny. Citlivá témata zpracovávej přesně, věcně a s kvalitními zdroji.

Historická období se nepoužívají jako povinné kolonky pro každé CAP. Prověřuj ta, která mají doložitelnou vazbu na lokalitu. Pokud se v jednom místě překrývá několik historických vrstev, hledej jejich vzájemné souvislosti, ne pouze izolované letopočty.

### 3.2 Turistické cíle, památky a návštěvnická místa

Aktivně hledej všechny skutečně významné a návštěvnicky zajímavé cíle:
- katedrály, baziliky, kostely, kaple, kláštery, svatyně, poutní místa a další sakrální architekturu;
- hrady, pevnosti, městská opevnění, věže, paláce, vily, historické rezidence a zahrady;
- historická centra, náměstí, ulice, mosty, městské brány a urbanistické soubory;
- archeologické parky, antická města, vykopávky, nekropole, muzea a specializované sbírky;
- galerie, divadla, operní domy, koncertní sály, knihovny a významné kulturní instituce;
- památníky, bojiště, historická místa, paměťové instituce a místa významných událostí;
- vyhlídky, panoramatické trasy, historické parky, botanické zahrady, zoologické zahrady a akvária;
- jeskyně, podzemí, termální a historické lázeňské areály, ostrovy, pláže a další návštěvnické cíle;
- technické a průmyslové památky, historické železnice, přístavy, lanovky, doly, lomy, vodní díla a infrastrukturu;
- významné stadiony, sportovní areály a místa s mimořádnou sportovní historií.

Neomezuj se na nejznámější turistické výsledky. Hledej také menší muzea, místní památky, méně známé kaple, archeologické lokality a objekty, které jsou důležité pro identitu místa.

### 3.3 Umění, osobnosti, věda a intelektuální dějiny

Prověř:
- malíře, sochaře, architekty, hudebníky, skladatele, spisovatele, básníky, filmaře a další umělce;
- vědce, lékaře, astronomy, matematiky, inženýry, vynálezce, filozofy a učence;
- panovníky, papeže, šlechtické rody, politiky, vojevůdce, diplomaty a náboženské osobnosti;
- mecenáše, sběratele, objednavatele uměleckých děl, zakladatele institucí a významné řemeslníky;
- domy, dílny, ateliéry, hroby pouze v mimořádně odůvodněných případech, místa působení, tvorby, studií, narození, úmrtí nebo významných událostí v životě osobnosti.

Jména jako Michelangelo, Leonardo da Vinci, Raffael, Dante, Galileo nebo další slavné osobnosti nejsou samostatným důvodem k zařazení. Každé faktum musí vysvětlit konkrétní a doloženou vazbu dané osobnosti k místu a její význam. Stejnou pozornost věnuj méně známým místním osobnostem, pokud jejich příběh přináší významnou hodnotu.

### 3.4 Příroda, krajina a geologie

Aktivně prověř:
- národní a regionální parky, přírodní rezervace a chráněná území;
- Alpy, Dolomity, Apeniny, sopky, krátery, lávová pole a vulkanické krajiny;
- jezera, řeky, vodopády, mokřady, laguny, delty a pobřežní ekosystémy;
- jeskyně, krasové oblasti, kaňony, soutěsky, skalní útvary, fosilní naleziště a geologické unikáty;
- ostrovy, souostroví, pobřežní útesy, pláže a mořské rezervace;
- pralesovité a staré lesy, výjimečné stromy, botanické lokality a významná stanoviště;
- jedinečnou faunu, flóru, endemické druhy a mimořádné přírodní jevy.

Nevytvářej pouze seznam chráněných území. Vysvětli, čím je daná krajina nebo přírodní fenomén výjimečný, jak vznikl, co chrání nebo proč má význam. Ekologické a geologické informace musí být doloženy odbornými či institucionálními zdroji.

### 3.5 Tradice, řemesla, gastronomie a místní identita

Prověř:
- historické a současné místní tradice s doloženou kontinuitou;
- náboženské slavnosti, procesí, poutě, historické průvody a tradiční soutěže;
- řemesla, dílny, výrobní postupy, textil, keramiku, sklářství, kovovýrobu, lodní stavitelství a další lokální dovednosti;
- regionální potraviny, vína, sýry, olivový olej, těstoviny, cukrářství a gastronomické dědictví, pokud mají historickou, kulturní, geografickou nebo návštěvnickou hodnotu;
- trhy, historické obchodní cesty, zemědělské a vinařské krajiny, tradiční produkční oblasti;
- místní jazykové, kulturní a náboženské zvláštnosti, menšinové komunity a jejich dědictví;
- příběhy, které vysvětlují, proč má konkrétní obec nebo oblast vlastní identitu.

Samotná existence restaurace, obchodu, výrobce nebo produktu není dostatečným důvodem k vytvoření faktu. Musí jít o skutečné kulturní dědictví, významnou tradici, historický příběh, veřejně přístupný návštěvnický cíl nebo jinou doloženou hodnotu.

### 3.6 Průmysl, doprava, obchod, vojenství a technika

Prověř historické doly, lomy, hutě, továrny, elektrárny, loděnice, přístavy, železnice, viadukty, mosty, tunely, silnice, letiště, vojenské pevnosti, opevnění, bojiště, arzenály, vědecké instituce a technické inovace.

Zajímej se o příběh vzniku, význam pro místní ekonomiku, pracovní a sociální dějiny, technologické inovace a současné dědictví. Zaniklý provoz může být hodnotným faktem, pokud jeho historický význam a lokalita zůstávají doložitelné.

### 3.7 UNESCO a další formy ochrany či uznání

Prověř zápisy UNESCO (kulturní, přírodní i smíšené dědictví, historická centra, kulturní krajiny, sériové a přeshraniční statky), národní a regionální památkové ochrany, významné archeologické a přírodní registry, Evropské dědictví a další relevantní formální uznání.

Samotný status nebo zápis nestačí jako celý příběh. Vysvětli, co je chráněno, proč, jaká je konkrétní hodnota místa a jak se tato hodnota projevuje v lokalitě CAP. U sériových či rozsáhlých statků ověř konkrétní komponentu a geografickou vazbu.

## 4. Výběr faktů, hloubka a pořadí

Neexistuje univerzální hierarchie témat. Skutečná identita konkrétní lokality určuje, které příběhy a atrakce jsou nejdůležitější.

Před finalizací si odpověz:
- Čím je místo skutečně známé a co ho historicky formovalo?
- Proč sem návštěvníci přijíždějí?
- Jaké památky a cíle by neměli minout?
- Jaké události, osobnosti, konflikty, tradice nebo přírodní procesy vysvětlují jeho identitu?
- Co by mohlo překvapit místního obyvatele?
- Které příběhy mají samostatnou hodnotu a zaslouží si vlastní faktum?

Zařaď všechna fakta, která jsou významná, odlišná, doložená, geograficky přiřaditelná a užitečná. Neslučuj několik samostatných silných příběhů do jediného přetíženého textu. Zároveň nerozděluj jeden příběh uměle do několika faktů jen kvůli jejich počtu.

Pořadí stanov podle skutečné relevance a významu pro konkrétní CAP, nikoli podle pořadí rešerše, snadnosti nalezení zdrojů nebo automatické preference historie, umění, turismu či přírody. Hlavní turistická atrakce může být první; stejně tak zásadní historický příběh, mimořádná přírodní lokalita nebo technický objev. Silné sekundární příběhy následují podle významu. Skrytá zajímavost nesmí předběhnout podstatnější téma pouze proto, že je překvapivá.

Příklady jsou pouze ilustrativní:
- U katedrály nestačí stavební datum a rozměry. Hledej její vznik, mecenáše, umělce, politickou a náboženskou roli, události a proměny.
- U antického naleziště nestačí uvést, že zde stálo římské město. Vysvětli jeho význam, každodenní život, konkrétní objevy, zánik a archeologické poznání.
- U renesančního díla nestačí uvést autora. Zjisti objednavatele, okolnosti vzniku, umělecký význam, historický kontext a doloženou vazbu na lokalitu.
- U přírodní atrakce nestačí popsat výhled. Vysvětli geologický vznik, ekologickou hodnotu, ochranu a návštěvnický význam.
- U slavnosti nestačí uvést datum konání. Vysvětli její původ, podobu, proměny, význam pro komunitu a rozdíl mezi doloženou historií a legendou.

## 5. Příběh místo encyklopedického výpisu

Každé faktum musí mít jasné téma a vlastní informační přínos. Text má být samostatným, čtivým a věcně podloženým vyprávěním, nikoli kompilací základních parametrů.

Kde to povaha tématu dovoluje, vystav příběh z následujících prvků:
1. **Místo a jeho význam:** co návštěvník vidí a proč je to důležité.
2. **Původ a motivace:** proč místo vzniklo, kdo za ním stál a jaké okolnosti tomu předcházely.
3. **Lidé a události:** konkrétní osobnosti, skupiny, konflikty, rozhodnutí a události.
4. **Vývoj a souvislosti:** jak se místo nebo jeho role měnily v čase.
5. **Důkazy a zvláštní detaily:** konkrétní dílo, nález, dokument, architektonický prvek, méně známá událost nebo překvapivá souvislost.
6. **Význam dnes:** co z příběhu zůstalo a proč má místo hodnotu pro dnešního návštěvníka.

Není nutné použít všech šest prvků u každého faktu. Nevnucuj dramatickou zápletku tam, kde je podstata například v jedinečné krajině, uměleckém díle nebo architektonickém řešení.

### 5.1 Syntéza více zdrojů

U významných historických, kulturních, uměleckých, technických a přírodních faktů používej více důvěryhodných zdrojů, pokud jsou dostupné. Každý zdroj může potvrdit jinou část příběhu: datum, osobnost, motivaci, průběh události, uměleckou atribuci, archeologický nález nebo geografickou polohu.

Výsledkem musí být vlastní syntéza: nový, samostatně formulovaný text, který propojuje ověřené informace a vysvětluje jejich souvislosti. Mechanické skládání odstavců z různých webů není přijatelné.

Počet zdrojů sám o sobě nezaručuje kvalitu. Důležitá je jejich kompetence, nezávislost, relevance a to, zda skutečně podporují konkrétní tvrzení. Pokud se důvěryhodné zdroje rozcházejí, rozpor prověř a podle významu jej v textu transparentně vysvětli. Nevybírej automaticky verzi, která zní zajímavěji.

### 5.2 Wikipedia a sekundární přehledové zdroje

Wikipedia může sloužit jako orientační rozcestník pro objevení tématu, jmen, dat a odkazů na další literaturu. Nesmí být jediným ani výsledným zdrojem důležitého faktu a nesmí být vzorem výsledného textu.

Po objevení tématu pokračuj k primárním a odborným zdrojům: institucionálním katalogům, archivům, muzeím, archeologickým a památkovým autoritám, univerzitám, odborným publikacím a kvalitním historickým studiím. Nepřebírej formulace ani strukturu encyklopedického hesla.

### 5.3 Local Discovery Value — hodnota lokálního objevu

U každého faktu se ptej, zda přináší skutečnou hodnotu i člověku, který místo zná nebo v něm žije. Hledej méně známé, ale doložené souvislosti, lokální příběhy, konkrétní osudy, historické detaily, původ tradic, neobvyklé nálezy a vazby, které běžný turistický popis vynechává.

Místní vzpomínky, kroniky, ústní svědectví a komunitní znalost jsou cenným zdrojem badatelských stop. Samy o sobě však nejsou automatickým důkazem. Je-li to možné, ověř je archivními dokumenty, odbornou literaturou, institucionálními zdroji nebo více nezávislými svědectvími. Rozlišuj vzpomínku, tradici, hypotézu a doloženou historickou skutečnost.

Měřítko kvality:
> Může čtenář, který dané místo dobře zná, říci: „Tady žiji nebo to místo znám, ale tohle jsem nevěděl“ — aniž by text cokoli přeháněl nebo si vymýšlel?

Toto měřítko podporuje hloubku rešerše; není to povinný požadavek na senzační nebo neznámý detail u každého faktu.

## 6. Geografický rozsah a přiřazení faktů ke CAP

CAP je poštovní identifikátor a interní geografická obsahová vrstva projektu. Není totožný s Comune, čtvrtí, turistickou oblastí ani automaticky přesným polygonem. **Jeden CAP je vždy jeden produkční záznam**, i když je sdílen několika Comuni.

- Každé faktum musí mít jedno hlavní reálné místo nebo lokalizovatelný předmět a právě jedno primární CAP přiřazení.
- Ověř skutečnou polohu objektu nebo místa a jeho geografickou vazbu na CAP. Nepřiřazuj fakt pouze podle názvu obce, regionu, turistické oblasti nebo poštovní adresy uvedené bez ověření.
- Pokud CAP zahrnuje více Comuni, uveď jejich oficiální názvy společně v poli `city`, oddělené čárkami. **Nevytvářej pro jednotlivé obce samostatné záznamy a neděl obsah podle obcí.**
- `city` je pouze stručný seznam administrativních názvů spojených s CAP. Neurčuje reprezentativní obec, obslužnou poštu ani místo, ke kterému se musí přiřazovat fakta.
- `county` a `state` musí zahrnout všechny odpovídající aktuální územní jednotky a Regioni; více hodnot odděl čárkami. Nepředstírej jedinou příslušnost, pokud CAP zasahuje do více jednotek.
- Rešerše pokrývá celé obhajitelné území CAP napříč všemi příslušnými Comuni, frazioni a località. Hledání zajímavostí se nesmí rozdělit na obecní podčásti, kvóty ani samostatné obecní seznamy faktů.
- Každý fakt se umístí podle skutečné fyzické polohy svého předmětu. Jeho Comune je pro obsahové přiřazení irelevantní; rozhoduje skutečná poloha a vztah k CAP.
- U rozsáhlého nebo liniového objektu (park, archeologický areál, most, stezka, historické centrum, krajinný celek, přístav či infrastruktura) zvol jedno nejlépe obhajitelné primární CAP podle hlavní části, reprezentativního místa, vstupu, adresy nebo nejsilnější místní vazby. Není nutné, aby celý objekt ležel v jednom CAP.
- Každý objekt nebo souvislý příběh má standardně jeden primární záznam. Neduplikuj stejné faktum a mapový pin v sousedních CAP. Samostatná fakta jsou přípustná pro skutečně odlišné, nezávisle významné objekty nebo příběhy.
- Širší okolí lze zkoumat pro kontext a příběh. Externí místo, které patří do jiného CAP, však nevydávej za součást právě zpracovávaného CAP a nepřebírej jeho souřadnice.
- Jakmile je geografické přiřazení rozumně podloženo a uzavřeno, považuj je za stabilní. Změna je přípustná pouze při konkrétním novém důkazu, že původní přiřazení bylo fakticky chybné nebo obsahuje zásadní rozpor.
- Nevyžaduj CAP polygon ani polygonovou kontrolu jako předpoklad běžné tvorby. Používej schválený projektový obsahový rozsah, adresní a geografické důkazy, oficiální popisy lokalit a obhajitelné mapové body.

### 6.1 Italská administrativní a poštovní realita

Pro každý CAP platí: jeden CAP = jeden záznam. Pokud je CAP sdílen více obcemi, vypiš všechny příslušné oficiální názvy Comune společně v poli `city`, oddělené čárkami. Nevybírej jednu „hlavní“ či „reprezentativní“ obec a nerozděluj CAP na obecní záznamy. Seznam obcí slouží pouze k orientaci a vyhledávání; zajímavosti se hledají a zpracovávají společně za celé území CAP, bez přiřazování faktů jednotlivým obcím.

Pro správnou klasifikaci rozlišuj:
- **Regione** — regionální úroveň;
- **Provincia / Città metropolitana / Provincia autonoma / Libero consorzio comunale** a další aktuálně relevantní mezilehlé územní jednotky — jejich právní a statistická podoba není v celé Itálii jednotná;
- **Comune** — základní obecní samosprávná jednotka;
- **frazione, località, borgata, quartiere, rione, municipio/circoscrizione** — místní nebo podměstské označení, která nejsou vzájemně zaměnitelná a nemají vždy stejný právní status;
- **CAP** — poštovní oblast nebo městská poštovní zóna.

Používej aktuální oficiální klasifikaci a názvy. Nepřeváděj automaticky každou mezilehlou jednotku na „Provincia“. Pole `city` obsahuje všechny oficiální Comuni přiřaditelné k danému CAP, v jednom řetězci oddělené čárkami; nikdy nevybírej jednu obec jako reprezentativní nebo jako povinnou obec obslužné pošty. Pole `county` a `state` obsahují všechny příslušné aktuální mezilehlé územní jednotky a Regioni; pokud jich je více, uveď jejich oficiální názvy oddělené čárkami. `district` je pouze doložená místní/podměstská lokalita, nikoli seznam obcí nebo sídel.

Zohledni zvláštní regionální uspořádání, zejména autonomní provincie Bolzano/Bozen a Trento, zvláštní statut regionů, sicilské Liberi consorzi comunali a další změny v aktuální klasifikaci. Nezaváděj však zbytečnou historickou správní evidenci. Pro běžnou produkci potřebujeme správnou současnou klasifikaci a užitečné vyhledávání, nikoli úplnou historii správních změn.

### 6.2 CAP jako projektový identifikátor a geografické přiřazení obsahu

- CAP ukládej jako pětimístný řetězec, včetně počátečních nul. Používej schválený projektový inventář/sekvenci jako seznam záznamů, které zpracováváme.
- **Neprováděj průběžné ověřování ani aktualizace poštovních přiřazení podle Poste Italiane.** Nesleduj nové CAP publikace, účinnosti změn, CAP Professional, poštovní katalogy ani změny doručovacích oblastí. Tyto aktualizace nejsou cílem EuropeExploreru a nesmějí blokovat rework, audit ani validaci zajímavostí.
- Neodvozuj geografii z číslic CAP. Skutečnou polohu faktů, názvy sídel a administrativní zařazení ověřuj pomocí ISTAT, oficiálních obecních zdrojů, adresních evidencí, mapových a dalších kompetentních geografických zdrojů.
- U každé zajímavosti ověř fyzické místo, nikoli pouze korespondenční nebo fakturační adresu instituce. Rozlišuj skutečný objekt, sídlo instituce a veřejně přístupné místo.
- Pokud projektový rozsah neumožňuje bezpečně určit, zda konkrétní místo patří do obsahové oblasti záznamu, označ pouze tuto konkrétní geografickou nejistotu k posouzení. Nezahajuj kvůli ní sledování poštovních aktualizací a neblokuj ostatní doložený obsah.
- Poštovní pobočky, provozní status, otevírací doba, služby a doručovací režimy jsou zcela mimo obsahový standard.

## 7. Reprezentativní místo a mapové body

Každý CAP musí mít jedno konkrétní `representative_place` a odpovídající `representative_point`, které označují stejné místo. Reprezentativní bod je orientační kotva záznamu, nikoli automaticky centroid CAP nebo důkaz jeho hranic. Neuváděj více alternativ.

Reprezentativní místo musí být konkrétní, identifikovatelné, smysluplně spojené s CAP a geograficky ověřitelné. Pokud neexistuje slavná atrakce, vyber vhodný veřejný orientační bod, který oblast skutečně reprezentuje. Nevymýšlej památku ani nepoužívej slavné místo z jiné části města.

### 7.1 Poloha každého faktu

Každé smysluplně lokalizovatelné faktum musí mít použitelný mapový bod. Přesnost na centimetr není cílem; geograficky smysluplný a poctivě označený bod je lepší než prázdná poloha.

Použij tuto hierarchii:
1. **Konkrétní objekt:** skutečná poloha budovy, památky, muzea, mostu, nádraží nebo jiného objektu.
2. **Rozlehlá lokalita:** reprezentativní bod uvnitř skutečného území parku, archeologického areálu, rezervace, jezera, lesa, historického centra nebo komplexu.
3. **Historická událost či zaniklé místo:** doložená přibližná poloha, pokud existuje. Pokud ne, vhodný veřejný orientační bod historické obce nebo místa, s nímž je příběh spojen.
4. **Historie obce či čtvrti:** hlavní náměstí, radnice, historické centrum nebo jiný jasný veřejný orientační bod.
5. **Doprava a infrastruktura:** konkrétní nádraží, přístav, terminál, most nebo relevantní uzel.
6. **Téma bez jediného bodu:** nejvhodnější veřejný orientační bod v lokalitě, se kterou je příběh skutečně spojen. Pro fakt o CAP jako celku lze použít reprezentativní bod podle jeho skutečné funkce.

V `facts[].location`:
- `name` musí pojmenovat skutečný bod, na který pin umisťuješ, nikoli předstírat přesnou polohu události, pokud jde jen o orientační bod.
- `lat` a `lon` musí odpovídat tomuto bodu a být podpořeny zdrojem.
- `type` vybírej pouze z řízeného slovníku aktuálního schématu.
- `accuracy` nastav poctivě: `exact`, `approximate`, `area_representative` nebo `historical_approximate`.
- `source` musí podporovat polohu použitého bodu. Obsahové zdroje samostatně dokládají příběh.
- Nekopíruj automaticky `representative_point` nebo `access_point`.
- Pokud lze určit konkrétní, přibližný, reprezentativní nebo orientační bod, `location` nesmí být null jen kvůli chybějící přesné souřadnici. Null ponech pouze tehdy, když nelze odpovědně určit žádný smysluplný bod; důvod musí být zřejmý z pracovního auditu.

Nikdy neposouvej pin na pohodlné místo, které nemá skutečnou vazbu k tématu. Přibližný pin nesmí v textu vytvářet falešný dojem přesnosti.

## 8. Zdroje a ověřování

Zdroje vybírej podle toho, jaký typ tvrzení ověřují. Žádná jediná instituce není autoritou pro všechny historické, geografické, umělecké a přírodní údaje.

### 8.1 Preferované italské autority a instituce

Podle tématu prověř zejména:
- **Projektový CAP inventář/sekvence** — identifikace záznamů a jejich pracovní obsahový rozsah; nejde o živý zdroj poštovních aktualizací.
- **ISTAT** — oficiální názvy a kódy Comune, Regione a aktuální statistické/administrativní členění.
- **Ministero della Cultura (MiC)** a jeho příslušné orgány — kulturní dědictví, státní muzea, památková ochrana, archeologie a kulturní instituce.
- **ICCD — Istituto Centrale per il Catalogo e la Documentazione** — katalogizace kulturního dědictví a související dokumentace.
- **Soprintendenze** a regionální/územní orgány památkové péče — konkrétní památky, archeologické lokality, restaurátorské a ochranné informace v jejich kompetenci.
- **Archivio di Stato**, obecní a regionální archivy — historické dokumenty, osobnosti, události, místní dějiny a primární prameny.
- **Oficiální muzea, archeologické parky, galerie, knihovny, univerzity a výzkumné instituce** — sbírky, umělecké atribuce, archeologické nálezy, odborné poznatky a životopisy.
- **UNESCO** — status, vymezení a hodnoty statků světového dědictví; ověř konkrétní italskou komponentu.
- **ISPRA**, příslušné regionální agentury ochrany životního prostředí, správy národních parků a chráněných území — geologie, příroda, ochrana a ekologické údaje.
- **Regioni, Città metropolitane, Province, Comuni a jejich oficiální turistické organizace** — místní dějiny, návštěvnické informace, kulturní akce a regionální tradice v rozsahu jejich kompetence.
- **Ministero del Turismo** a oficiální národní/regionální turistické portály — orientace v návštěvnických cílech; významná historická tvrzení ověřuj nezávisle.

Seznam je orientační podle kompetencí, nikoli tvrzení, že každá instituce pokrývá všechna témata nebo všechny regiony. Vždy ověř, zda konkrétní zdroj skutečně podporuje konkrétní tvrzení.

### 8.2 Hierarchie a kombinace zdrojů

Preferuj:
1. primární dokumenty, archivní prameny, oficiální registry a katalogy;
2. odborné publikace, recenzované studie, univerzity a výzkumné instituce;
3. oficiální muzea, památkové instituce, archeologické parky, správy chráněných území a veřejné instituce;
4. oficiální regionální, obecní a turistické zdroje;
5. kvalitní odborná média, historické a kulturní publikace;
6. obecné turistické portály, encyklopedie a komunitní zdroje jako vodítko nebo doplněk.

U důležitých faktů používej více zdrojů, pokud jsou dostupné. U každého tvrzení musí být jasné, který zdroj je podporuje. Více kopií stejného textu na různých webech není nezávislé potvrzení.

Technické propojení zdrojů musí odpovídat společnému českému JSON: každé `facts[].sources` obsahuje URL a každá taková URL musí být dohledatelná v `sources[].url` téhož záznamu. Top-level zdroj má přesně `title`, `url` a `type`; nevytvářej source ID ani další pole.

### 8.3 Přesnost, nejistota a sporné interpretace

- Rozlišuj doloženou skutečnost, odbornou interpretaci, hypotézu, tradici a legendu.
- Legendy, místní pověsti a náboženské tradice lze zahrnout, pokud mají samy o sobě kulturní hodnotu; jasně označ jejich povahu a nikdy je nepodávej jako prokázanou historii.
- U historických sporů a nejistých atribucí uveď, co je doloženo a co zůstává předmětem odborné diskuse.
- Nepřisuzuj motivy osobám bez pramenné opory.
- Nepřeháněj návštěvnickou významnost, UNESCO status, prvenství, rekordy ani výjimečnost.
- Pokud podstatné tvrzení nelze ověřit, vynech ho nebo formuluj míru nejistoty přesně.

## 9. Redakční kvalita a styl faktů

Každé faktum musí být samostatně srozumitelné a mít jasný hlavní předmět. Text piš jako kvalitní popularizační vyprávění založené na pramenech — ne jako reklamní text, katalog parametrů ani akademickou studii.

- Začni konkrétním tématem nebo zajímavou souvislostí, nikoli prázdnou frází.
- Vysvětli, co místo je a proč je významné.
- Propoj příčiny, události, osobnosti a následky, pokud jsou doloženy.
- Používej konkrétní jména, data a názvy, pokud přinášejí hodnotu a jsou ověřené.
- Rozměry, data výstavby, architektonický styl a technické parametry uváděj tehdy, když pomáhají pochopit význam; nesmějí nahradit příběh.
- Vyhýbej se klišé typu „skrytý klenot“, „magické místo“, „musíte navštívit“ a nepodloženým superlativům.
- Nepiš reklamní slogany, výzvy k nákupu, propagační texty firem ani aktuální nabídky.
- Neopakuj obecné informace, které nepřinášejí hodnotu konkrétnímu CAP.
- Nezahlcuj text dlouhým seznamem jmen a dat bez vysvětlení jejich vztahu k místu.
- Nevkládej do jednoho faktu několik nesouvisejících atrakcí jen proto, že leží blízko sebe.
- Nezaměňuj přístupnost nebo otevírací dobu za trvalou historickou hodnotu. Proměnlivé provozní údaje patří do aktuálních návštěvnických zdrojů, nikoli do trvalého historického faktu.

Faktum má být dostatečně bohaté, aby vysvětlilo své téma, ale ne uměle dlouhé. **Každý český text ve `translations.cs[].text` musí mít nejméně 350 znaků včetně mezer.** Toto závazné minimum se vztahuje na českou jazykovou verzi bez ohledu na to, zda je čeština zdrojovým/master jazykem, nebo překladem. Samostatně platí redakční cíl **průměrně přibližně 500–600 znaků na faktum** (včetně mezer) v zavedeném zdrojovém/master jazyce záznamu. Rozsah 500–600 je cílový průměr, nikoli tvrdý limit každého faktu; 350 znaků je tvrdé minimum každého českého textu. Pokud český překlad nedosahuje 350 znaků, doplň jej relevantným a ověřeným kontextem při zachování významu zdroje. Pokud nelze minimum odpovědně splnit, označ konkrétní fakt k revizi místo přidávání vaty. Nikdy text neprodlužuj obecnými popisy krajiny, turistickými frázemi ani opakováním. Rozhodující je informační hustota, konkrétní příběh a doložené souvislosti.

## 10. Priority A–D

Používej priority podle skutečného významu faktu v kontextu konkrétního CAP. Kategorie nemají automatickou prioritu.

- **Priority A — mimořádný význam:** mezinárodně nebo celostátně zásadní památka, událost, osobnost, archeologická lokalita, přírodní fenomén, umělecké dílo nebo technický počin.
- **Priority B — mimořádná skrytá zajímavost:** méně známý, ale výjimečně překvapivý, jedinečný a dobře doložený příběh nebo objekt. Malá velikost či nízká známost sama o sobě nestačí.
- **Priority C — významná regionální hodnota:** důležitá památka, historická osobnost, muzeum, přírodní lokalita, tradice, průmyslové dědictví nebo návštěvnický cíl s regionálním významem.
- **Priority D — místní hodnota:** kvalitně doložená lokální historie, menší památka, tradice, přírodní zajímavost nebo příběh, který pomáhá pochopit identitu místa.

Priorita je relativní vůči ostatním faktům v daném CAP. Výjimečný lokální příběh může mít vyšší prioritu než obecně známá, ale pro dané místo méně podstatná informace. Priority nepoužívej jako náhradu za pořadí; obojí musí odpovídat skutečnému významu.

## 11. Obsahové kategorie a mapová klasifikace

Používej pouze hodnoty povolené v `data/italy/schema.json`.

### 11.1 Editorial category

Pole `category` vyjadřuje širší redakční téma. Dostupné hodnoty:
- `nature_and_landscape`
- `heritage_and_monuments`
- `architecture_and_urbanism`
- `history`
- `culture_and_industry`
- `people`
- `geography_and_context`
- `tourism_and_surroundings`
- `hidden_gem`
- `local_story`
- `other_verified_significance`

Vyber jednu hlavní kategorii podle ústředního tématu faktu. Nevybírej ji podle toho, co se v textu pouze okrajově zmiňuje.

### 11.2 Map category

Každé faktum musí mít právě jednu hodnotu `map_category`, která určuje primární typ mapového symbolu. Používej přesně řízené hodnoty schématu:
- `castle`
- `religious_site`
- `historical_monument`
- `architecture`
- `historic_city`
- `museum`
- `archaeological_site`
- `nature`
- `viewpoint_landscape`
- `park_garden`
- `technical_heritage`
- `cultural_site`
- `visitor_attraction`
- `local_culture`
- `science_site`
- `personality`
- `sports_venue`

Vyber jednu kategorii podle hlavního předmětu faktu, nikoli podle libovolného vedlejšího prvku. U faktu o konkrétní osobnosti použij `personality`, pokud je osoba hlavním tématem, i když se pin nachází u budovy nebo památníku. Neměň slovník bez současné řízené revize schématu a aplikace.

### 11.3 Location type

Hodnotu `facts[].location.type` vybírej výhradně z řízeného seznamu v aktuálním schématu. Nevytvářej volné vlastní hodnoty. Pokud opakovaně potřebný typ chybí, zaznamenej návrh na samostatnou revizi schématu a aplikace; nepoužívej neplatnou hodnotu.

## 12. Co nezařazovat

Nezařazuj jako samostatná trvalá fakta:
- běžné obchody, restaurace, hotely, současné firmy a provozovny bez samostatné historické, kulturní, technické nebo návštěvnické hodnoty;
- reklamu, firemní propagaci, sponzorované texty, SEO výplň, affiliate obsah a marketingové slogany;
- běžné služby, každodenní infrastrukturu a obyčejná zařízení;
- dočasné akce a jednorázový program bez trvalé historické nebo kulturní hodnoty;
- nepodložené legendy vydávané za fakta;
- obecné informace o regionu bez konkrétní vazby na CAP;
- duplicity stejné atrakce nebo příběhu v sousedních CAP;
- běžné hroby a hřbitovy, pokud nemají mimořádnou doloženou památkovou, uměleckou, historickou nebo návštěvnickou hodnotu;
- trasy a rozsáhlá témata jako bodové faktum, pokud je nelze podle schématu smysluplně lokalizovat;
- informace o tom, která pošta nebo provozovatel CAP obsluhuje, zda je pobočka otevřená či zavřená, její otevírací doba, nabídka služeb nebo způsob doručování.

Podnik nebo výrobek lze zahrnout pouze tehdy, když je předmětem doloženého historického, průmyslového, kulturního nebo technického dědictví, veřejně přístupného muzea/návštěvnického místa nebo jiného samostatně významného příběhu. Samotná komerční existence nestačí.

Poštovní údaje slouží pouze k ověření samotného CAP a jeho geografického přiřazení. Nejsou obsahem Europe Exploreru; podrobnosti o pobočkách, obsluze, provozu a doručování se nevyhledávají ani neukládají.

Krátká kontextová zmínka o externím místě je přípustná, pokud pomáhá vysvětlit faktum; nesmí však vytvářet dojem, že externí místo patří do tohoto CAP.

## 13. Povinný dvoufázový rešeršní proces

Obě fáze jsou povinné před dokončením tvorby nebo plného reworku CAP.

### Fáze 1 — široké objevování

1. Ověř CAP a jeho aktuální geografické přiřazení.
2. Zjisti Comune, Regione a příslušnou mezilehlou územní jednotku podle aktuálních oficiálních zdrojů.
3. Zmapuj hlavní lokality, historické názvy, části obcí, archeologické a přírodní oblasti, památky a místní instituce.
4. Hledej v italštině a podle potřeby také v místních jazykových variantách a historických názvech. Používej CAP, Comune, frazioni/località, názvy památek, osobností, událostí a krajinných celků.
5. Proveď širokou rešerši turistických cílů i historických, kulturních, přírodních, uměleckých a technických příběhů.
6. Eviduj kandidáty, jejich skutečnou polohu, význam, možné duplicity a zdroje.
7. Neomezuj se na starý záznam, první výsledky vyhledávání ani na Wikipedii.

### Fáze 2 — audit tematických mezer

Proveď cílenou kontrolu relevantních oblastí oddílu 3:
- historická období a civilizační vrstvy;
- turistické cíle, památky a návštěvnická místa;
- umění, osobnosti a věda;
- příroda, krajina a geologie;
- tradice, řemesla a gastronomie;
- průmysl, doprava, obchod, vojenství a technika;
- UNESCO a další formy ochrany.

U každé skupiny aktivně hledej konkrétní kandidáty a ověř, zda již nejsou pokryty existujícím faktem. Zvláštní pozornost věnuj menším muzeím, specializovaným sbírkám, archeologickým lokalitám, kaplím a klášterům, zahradám, vyhlídkám, jeskyním, technickým památkám, místním slavnostem, historickým událostem a méně známým osobnostem.

Obecné vyhledávání nebo několik turistických portálů samo o sobě neznamená, že tematická oblast byla prověřena. Porovnej kandidáty se stávajícím záznamem a identifikuj opomenutí, duplicity, slabá fakta a geograficky nesprávná přiřazení.

### 13.1 Evidence pokrytí a dokončení

V pracovních poznámkách, nikoli v produkčním JSON, eviduj pro každou relevantní tematickou skupinu jeden stav:
- **nalezeno a ověřeno**;
- **prověřeno — bez relevantního výsledku**;
- **nevyřešeno**.

CAP je rešeršně dokončeno pouze tehdy, když byly prověřeny všechny relevantní skupiny a nezůstává podstatná nevyřešená otázka. „Bez relevantního výsledku“ je platný výsledek. Nevymýšlej fakta ani neplň kvóty. Tyto pracovní stavy nepřidávej do JSON bez schválené změny schématu.

## 14. Sedm jazyků a mezinárodní srozumitelnost

Každý záznam musí obsahovat sedm jazyků definovaných schématem: `cs`, `de`, `en`, `es`, `fr`, `it`, `nl`.

### 14.1 Stabilní ID a totožné pořadí faktů ve všech jazycích

Jazyk základního pole `facts[].title/text` je zavedený zdrojový/master jazyk konkrétního záznamu; nepředpokládej automaticky češtinu ani italštinu. Všech sedm jazykových verzí musí obsahovat **přesně stejnou množinu ID faktů a zachovávat jejich totožné pořadí**. `translations.cs` je česká jazyková verze a musí významově úplně odpovídat masteru; její každý text navíc podléhá minimu 350 znaků. Toto pravidlo platí pro základní pole `facts` i pro `translations[lang].facts` ve všech jazycích `cs`, `de`, `en`, `es`, `fr`, `it` a `nl`.

- Každé faktum musí mít stabilní a jedinečné ID v rámci záznamu.
- Každý jazyk musí obsahovat právě jedno odpovídající faktum pro každé ID v základním seznamu; žádné ID nesmí chybět ani přebývat.
- Pořadí ID musí být ve všech sedmi jazykových seznamech totožné. Pořadí vyjadřuje redakční prioritu stanovenou podle oddílu 4, nikoli pořadí překládání.
- ID je jazykově neutrální identifikátor: nikdy se nepřekládá, nepřepisuje ani nemění pouze kvůli překladu nebo jazykové redakci.
- Překlady se párují výhradně podle `facts[].id`. Nepáruj fakta podle pořadí, názvu, textu ani podobnosti obsahu.
- Při přidání, odstranění nebo skutečném rozdělení/sloučení faktu promítni odpovídající změnu konzistentně do všech sedmi jazyků. Zachovej stabilní ID u faktů, jejichž identita se nezměnila.
- Duplicitní ID, chybějící ID, nadbytečné ID nebo odlišné pořadí v kterémkoli jazyce znamená, že záznam není dokončen. Náhradní zobrazení původního textu aplikací nenahrazuje povinnost dodat úplný a správně spárovaný překlad.

Před dokončením každého CAP porovnej seznam ID a jejich pořadí mezi základním `facts` a všemi sedmi jazykovými verzemi. Kontrola musí potvrdit shodu celé posloupnosti, nikoli pouze stejný počet faktů.

Každá jazyková verze musí být samostatně srozumitelná čtenáři, který nemusí znát Itálii, její historii, instituce, náboženství, regionální kulturu ani místní pojmy. Správný překlad nestačí; text musí předat i potřebný kontext.

- Při prvním smysluplném výskytu vysvětli neznámé historické, kulturní, institucionální, politické, náboženské a správní pojmy.
- Zachovávej správné vlastní názvy. Nepřekládej názvy míst a děl svévolně; případný zavedený cizojazyčný název používej pouze tehdy, je-li skutečně ustálený.
- Vysvětli pojmy jako Comune, Regione, frazione, contrada, sestiere, palio, confraternita, podere, casale nebo další místní výrazy, pokud jsou pro pochopení faktu důležité. Výběr pojmů musí odpovídat konkrétnímu regionu a tématu.
- U historických událostí doplň stručný kontext toho, co se stalo, kdy a proč je to důležité.
- U náboženských tradic vysvětli jejich kulturní a historický význam bez předpokladu, že zahraniční čtenář zná místní praxi.
- Každá verze musí zachovat stejný faktický význam, důležité detaily, míru nejistoty a pořadí priorit. Doslovný překlad, kterému cílový čtenář nerozumí, není vyhovující.
- Překlad nesmí přidávat nové tvrzení, vynechávat podstatnou souvislost ani měnit historickou interpretaci.

U každého faktu a každého jazyka proveď čtenářský test:
1. Pozná čtenář, o jaké místo, osobu, událost nebo téma jde?
2. Rozumí místním názvům a pojmům?
3. Má potřebný historický, kulturní nebo institucionální kontext?
4. Chápe, proč je fakt významný?
5. Jsou tvrzení přesná, přirozená a doložená?

Pokud je některá odpověď záporná, verze není dokončena.

## 15. Ochrana před reklamou a komerčním obsahem

TRAVEL není reklamní katalog. Nezařazuj placené propagace, marketingové slogany, firemní SEO texty, affiliate odkazy ani obsah, jehož hlavním účelem je prodej služby či produktu.

Oficiální web firmy může být použit jako zdroj pro ověření vlastní historie, muzea, sbírky, návštěvnického provozu nebo technického dědictví, ale firemní tvrzení o vlastní významnosti musí být podle možností nezávisle ověřeno. Současná značka, restaurace, hotel, obchod nebo vinařství se nestává automaticky turistickým faktem. Rozhoduje doložená historická, kulturní, technická, krajinná nebo návštěvnická hodnota.

## 16. Ochrana existujícího obsahu a změny

Při reworku nebo geografickém doplnění zachovávej obsah, který již splňuje standard. Geografické obohacení samo o sobě neopravňuje ke změně textu, zkracování, rozšiřování, změně priority, pořadí nebo překladu existujících faktů. Taková změna vyžaduje samostatný obsahový důvod a odpovídající rozsah zadání.

Neprováděj hromadné přesuny faktů, změny CAP, přepis názvů ani úpravy sequence na základě jediného podezřelého údaje. Nález mimo projektovou sequence je podnět k samostatnému ověření, nikoli automatické oprávnění rozšířit či změnit rozsah projektu.

Při práci na jednom CAP neupravuj sousední záznamy, databázovou strukturu ani aplikační kód, pokud to zadání výslovně nepožaduje.

## 17. Kontrola před dokončením CAP

Před označením CAP za dokončené ověř:

### Geografie
- CAP je přesně pětimístný řetězec a je ověřen aktuálním důvěryhodným poštovním zdrojem.
- Comune, mezilehlá územní jednotka a Regione odpovídají aktuální klasifikaci.
- Každé faktum má právě jedno primární CAP přiřazení a není duplicitně v sousedních záznamech.
- Representative place a representative point označují stejné konkrétní místo.
- Každý smysluplně lokalizovatelný fakt má použitelný a zdrojově podložený mapový bod.

### Rešerše a obsah
- Proběhla široká rešerše i cílený audit tematických mezer.
- Byly prověřeny relevantní historické vrstvy, turistické cíle, příroda, tradice, umění, osobnosti, věda a technika.
- Nechybí žádná zjevně významná místní atrakce ani definující příběh.
- Fakta jsou samostatná, nezdvojená, relevantní a seřazená podle skutečného významu.
- Texty nejsou pouhými encyklopedickými výpisy; přinášejí kontext a vlastní syntézu důvěryhodných zdrojů.
- Méně známé příběhy jsou ověřené a nejistoty jsou poctivě označené.
- Neobsahují reklamu, marketing ani nepodložená tvrzení.

### Zdroje a jazyk
- Každé významné tvrzení je dohledatelné v odpovídajících zdrojích.
- Zdroje jsou kompetentní a nejsou jen vzájemně kopírované.
- Všech sedm jazykových verzí existuje, je úplných a významově shodných.
- Každá jazyková verze vysvětluje potřebné italské reálie samostatně.
- Všechny hodnoty kategorií, priorit, location type a struktura odpovídají aktuálnímu schématu.

Pokud některá zásadní kontrola neprojde, CAP není dokončeno. Nezakrývej nedostatky odhadem ani formálním označením hotovo.

## 18. Závěrečný redakční princip

TRAVEL má návštěvníkovi ukázat nejen **co** na mapě vidí, ale také **proč** je to důležité, **jaký příběh** se k místu váže a **co by jinak mohl přehlédnout**.

Turistická atrakce má svou návštěvnickou hodnotu. Historická památka má své dějiny. Přírodní lokalita má svůj vznik a ekologický význam. Tradice má svůj původ a roli v komunitě. Osobnost má konkrétní vazbu na místo. Tyto vrstvy se mohou prolínat a společně tvořit silný, samostatně ověřený příběh.

**Naším cílem není vyrobit nejdelší text ani největší počet faktů. Naším cílem je vytvořit obsah, který obstojí před návštěvníkem, místním obyvatelem i člověkem, který se historií a kulturou skutečně zabývá — a který dokáže překvapit hloubkou, nikoli přeháněním.**


## 13. Prezentační zobrazení CAP sdílených více obcemi

Úplnost geografických dat a stručnost uživatelského rozhraní jsou dvě oddělené věci. Toto pravidlo platí pro italskou prezentaci CAP v aplikaci; nemění obsahové ani geografické požadavky na produkční záznam.

- V JSON a databázi musí pole `city` vždy zachovat úplný seznam všech oficiálních Comuni přiřazených k danému CAP. Tento seznam se kvůli vzhledu nikdy nezkracuje.
- V kompaktním seznamu CAP nebo souhrnné kartě zobraz jednu, maximálně dvě reprezentativní obce. Výběr musí být rozumný, konzistentní a opřený o rozpoznatelnost, význam v rámci daného CAP a geografickou reprezentativnost.
- Za zobrazenými názvy uveď lokalizovaný ekvivalent formulace **„a dalších X obcí“**. Číslo X musí být přesný počet všech zbývajících obcí, tedy celkový počet obcí v CAP minus počet zobrazených názvů.
- U CAP s jedinou obcí zobraz její název běžným způsobem. U dvou obcí lze zobrazit obě bez dodatku o dalších obcích.
- Detail CAP musí nadále zpřístupnit úplný seznam všech přiřazených obcí. Zkrácená karta je pouze orientační souhrn.
- Reprezentativní obec zobrazená v kartě není údajem o sídle obsluhující pošty, není administrativní kotvou CAP a nemění fyzické geografické pokrytí CAP.
- Prezentační výběr nemění rešeršní rozsah: stále se zkoumá celé území CAP a všechny jeho Comuni. Nemění ani přiřazování faktů, pole `county` a `state`, `representative_place`, `representative_point` ani žádné jiné uložené údaje.
- Nepřidávej kvůli tomuto zobrazení nová pole do JSON ani neměň schéma. Jde o pravidlo prezentační vrstvy aplikace, nikoli o nový datový model.

