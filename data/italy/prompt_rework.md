# TRAVEL — ITALY CAP REWORK PROMPT

## 1. Purpose and binding documents

This prompt defines the mandatory workflow for researching, reworking, geographically verifying, translating and validating existing Italian CAP records in TRAVEL / EuropeExplorer.

This is a full research and editorial rework, not a mechanical conversion of an old record. Treat existing content as working material, not as unquestionable truth.

Use these documents together:

1. `data/italy/COUNTRY_PROFILE.md` — Italian postal, geographic and administrative interpretation.
2. `data/italy/schema.json` — exact JSON structure, required fields, data types and controlled values.
3. `data/italy/CONTENT_STANDARD.md` — binding research, geographic, editorial, source and translation requirements.

The schema defines what may be stored. The Country Profile defines the geographic concepts. The Content Standard defines what quality and evidence are required. This prompt defines how to perform the work.

**Do not silently modify, reinterpret or override these documents.** If they conflict, stop the affected operation, identify the exact conflict and request a controlled documentation/schema decision. Never invent a new field, enum value, language, status or data structure to work around a conflict.

Preserve the shared TRAVEL / EuropeExplorer architecture where the underlying concept is common. Apply Italian postal, geographic, administrative and source rules where they differ from Czechia or Germany.

## Shared TRAVEL editorial standard — mandatory

Apply `data/REWORK_QUALITY_STANDARD.md` to every record in addition to this country's schema, Country Profile and Content Standard. It standardizes story depth, research synthesis, evidence, translation quality, autonomous one-record completion and strict respect for the user's batch boundary. It does not replace or override any country-specific postal, geographic, storage, schema or lifecycle rule. In a conflict, follow the applicable national documents and schema.

## 2. Italian CAP record geography — one CAP, one record, all associated Comuni

This is the mandatory project-wide rule for Italian records.

- **One CAP always remains one production record.** Never split a shared CAP into one record per Comune and never create multiple records with the same CAP.
- The CAP is our project content/indexing unit. It may cover one Comune, several Comuni or an urban postal zone. Its content is the complete defensible geographic area associated with that CAP.
- For the stored `city` field, use the official names of **all Comuni associated with the CAP**, using current ISTAT names. If there is more than one, list the names in one string separated by commas. Do not reduce this stored list to one or two supposed representative Comuni; user-facing display is governed separately by §2.3.
- Use the project's established CAP inventory/sequence as the indexing reference for the record. Identify the Comuni and localities relevant to the assigned content area using current ISTAT identities and reliable municipal, address and geographic evidence. Do not investigate whether Poste Italiane has changed the CAP assignment or whether a new postal update has been published. A branch address is not a definition of the content area.
- Do not require identification of one exclusive serving post office. **Research into who serves the CAP, branch operators, branch opening/closure status, opening hours, postal services, delivery routes or delivery arrangements is out of scope.** Do not add such details as facts or retain branch inventories in the record. Verify only the CAP assignment and its geographic relationship.
- If a CAP is associated with more than one intermediate territorial unit or Regione, represent all applicable official names in the corresponding string field, separated by commas. Never silently choose one. If the scope cannot be established reliably, document the precise uncertainty and do not guess.
- `district` is not a list of settlements or Comuni. Use it only for a genuinely relevant, documented sub-municipal locality when the record itself requires one; otherwise use null.
- `representative_place` and `representative_point` describe one useful map anchor for the CAP's overall area. They do not designate a representative Comune, postal office or boundary centroid.
- The municipality list is administrative orientation only. It does not partition the content and does not determine where facts belong.

### 2.1 Full CAP research area — content is independent of Comune

Research the entire defensible geographic area associated with the CAP, across all its Comuni, settlements and localities.

- Search for attractions, heritage, nature, history, people, traditions, technical sites and stories throughout the CAP area.
- Do not organise, quota, split or filter facts by Comune. Do not require a fact to be associated with one of the names in `city` as a separate editorial classification.
- A fact may be located in any settlement or locality within the CAP area. Its map coordinates must identify the real physical location of the subject, regardless of municipal affiliation.
- Use the Comune and locality names as research search terms and geographic context, not as containers to which facts must be assigned.
- Keep one fact in the one most defensible primary CAP record. Avoid duplicate facts across different CAP records, but do not create separate Comune records inside one CAP.
- Do not expand the CAP area to an entire Comune or neighbouring tourist region without evidence. Equally, do not narrow it to one municipal seat or post-office address.

### 2.2 Settlement identity and map representation

Distinguish Comune from frazione, località, borgata, quartiere, rione and other local designations. These terms are not interchangeable and their legal meaning can vary by region and municipality.

- Use official Comune identities for the `city` list and administrative classification.
- Preserve locally supported names and types of frazioni and località when describing or locating a fact.
- A frazione does not become a Comune merely because it has a distinct name, a church, a square or a strong local identity.
- Do not invent a CAP for a settlement or assume that a named frazione has its own CAP.
- Do not omit a settlement from research merely because it has no separate CAP.
- Do not use `district` as a substitute list of Comuni or as a container for all CAP settlements.
- A fact about a specific locality must be pinned at the actual subject or a meaningful point in that locality, not at a distant municipal seat.

### 2.3 User-facing display of shared-CAP municipalities

This rule applies specifically to the Italian user interface. It does not change the complete geographic and administrative data stored in the CAP record.

- Keep the complete list of all associated Comuni in the stored `city` field, exactly as required above. Never delete, omit or replace municipalities in the canonical GitHub JSON to shorten the display.
- In compact user-facing CAP lists and summary cards, display **one or at most two representative Comuni**. Choose them consistently and deliberately, using their recognisability, significance within the CAP area and geographic representativeness. Do not choose arbitrarily and do not imply that a displayed Comune is the serving post office.
- If the CAP covers more municipalities than are displayed, append a localized equivalent of **“and X more municipalities”**, where X is the exact number of remaining Comuni (total associated Comuni minus displayed Comuni). For example, a CAP with 21 Comuni may display two names followed by “and 19 more municipalities”.
- If a CAP has only one Comune, display that Comune normally. If it has two, both may be displayed without a remainder phrase. For larger groups, display one or two names and calculate the remainder accurately.
- The full municipality list must remain available in the expanded/detail view. The compact card is a summary, not a replacement for the underlying data.
- This is a presentation-layer rule only. It does not change CAP identity, geographic scope, research coverage, fact assignment, administrative fields, `representative_place`, `representative_point`, fact priorities or the complete stored `city` value. Do not add presentation-only fields to the JSON or schema.

## 3. Italian postal and administrative verification

### 3.1 CAP identity and current assignment

The Italian CAP is a five-digit string. Always preserve leading zeroes.

CAP is a five-digit project identifier and must always be stored as a string, preserving leading zeroes. The project's approved CAP inventory/sequence defines which record is being produced; do not independently refresh it from Poste Italiane notices or commercial postal datasets during ordinary content rework. Postal updates, effective dates, branch operations, delivery routes and serving-office research are out of scope and must never block content production.

Do not infer geographic facts from the digits of a CAP. Use the project's assigned content area and verify the actual physical places, addresses, Comuni and administrative relationships with ISTAT, official municipal sources, address records and reliable geographic evidence. Where the project scope does not provide enough geographic context to assign a fact responsibly, flag only that fact's location/assignment for review; do not start a postal-update investigation.

### 3.2 Comune coverage for a CAP

The purpose of this check is to describe the administrative and geographic context needed for useful content and map placement. Use the Comuni and localities established by the project's CAP scope, current ISTAT identities and reliable municipal/address/geographic evidence. Record the relevant Comune names in `city` and applicable intermediate units and Regioni in `county` and `state`. Do not attempt to prove a complete postal service territory, identify a serving post office, or reconcile postal update notices. If the supplied project scope is imperfectly documented, preserve the best defensible content geography and flag a concrete uncertainty only when it affects a fact's real location.

### 3.3 Administrative hierarchy

Use ISTAT as the principal reference for current official Comune names and codes, current territorial classifications, and relationships among Comuni, intermediate units and Regioni. Use current releases and record their reference date where relevant.

The conceptual navigation hierarchy is:

`Italia → Regione → intermediate territorial unit → Comune → CAP`

The intermediate unit may be a Provincia, Città metropolitana, Provincia autonoma, Libero consorzio comunale or another currently relevant territorial/statistical unit. Preserve the official current type and name. Do not flatten special arrangements into an inaccurate generic province.

Pay particular attention to:

- the autonomous Provinces of Bolzano/Bozen and Trento;
- Valle d'Aosta/Vallée d'Aoste and its special territorial arrangement;
- Sicily's Liberi consorzi comunali and Città metropolitane;
- current Sardinian territorial reorganisation;
- Friuli-Venezia Giulia, where former provinces may remain in older/statistical material without being current provincial administrative authorities;
- official bilingual or multilingual names.

Use the current ISTAT classification rather than old static lists, outdated maps or assumptions based on familiar historical province names.

### 3.4 Sub-municipal geography

For the names and locations of frazioni, località, borgate, quartieri, rioni and other local places, use the best available official Comune, regional, cadastral, address, mapping or specialist sources.

ISTAT is the reference for official Comuni and statistical/administrative classification; do not assume it provides a complete national register of every frazione or local place.

Where no single national register establishes a sub-municipal locality, verify it using competent local evidence. Prefer official Comune documentation, municipal plans, official locality lists, regional geographic portals, address records and authoritative local institutions. Use additional reliable mapping or specialist sources to establish the physical location.

Record the locally supported designation. Do not convert a local name into an official administrative unit without evidence.

## 4. Geographic assignment of facts — full area, one primary CAP

CAP is a postal identifier and a project content/indexing layer. It is not automatically an administrative boundary, Comune boundary, tourist region or exact polygon.

- Every fact must have exactly one primary CAP record.
- Verify the actual physical location of the subject and its defensible geographic relationship to the CAP.
- Research across the full CAP area and all associated Comuni.
- Do not assign a fact merely because its source mentions a Comune, Region, tourist area or CAP in a postal/correspondence address.
- Do not assign an external place to the current CAP merely because it is nearby or useful as context.
- A large or linear feature may extend across several CAPs. Choose one defensible primary CAP using its principal location, main section, representative point, main entrance, verified address or strongest local association.
- Do not duplicate the same attraction, physical site or continuous story in multiple CAP records. Separate facts are appropriate only where they concern genuinely distinct objects or independently significant stories.
- Once a geographic assignment is well supported and closed, treat it as stable. Reopen it only when concrete new evidence shows the original assignment was wrong or materially misleading.
- Do not reconstruct obscure historical CAP boundaries as a routine requirement. Use current postal assignment, address/locality evidence, official descriptions and defensible geographic points.
- Do not create CAP polygons or a historical boundary-change register as part of ordinary rework.

### 4.1 Institutional addresses and misleading CAPs

A CAP printed on a museum, church, company, archive, municipality or attraction website may be a correspondence, billing, head-office, PO-box or institutional address.

For a fact's geographic assignment:

1. identify the actual physical location of the subject;
2. identify the actual visitor/physical address where applicable;
3. distinguish it from correspondence, billing, registered-office and PO-box addresses;
4. verify the physical address or location using the competent Italian geographic/address evidence;
5. establish the CAP relationship using the appropriate postal source;
6. compare it with the project's authorised CAP processing scope, if one has been formally created.

Never move facts or alter a CAP solely because an institution's website displays a different postal code.

## 5. Fact location and map coordinates

The fact's physical location is independent of the CAP's `representative_point` and legacy `access_point`.

The Italian schema's `facts[].location` object contains:

- `name` — name of the actual object, place or meaningful fallback point;
- `address` — verified physical address, or null where no reliable street address exists;
- `lat` and `lon` — WGS84 coordinates;
- `type` — one permitted value from the Italian schema;
- `accuracy` — one permitted value from the Italian schema;
- `source` — direct URL supporting the chosen geographic point.

Do not invent coordinates. Do not copy `representative_point` or `access_point` automatically. Do not duplicate location metadata in translated fact objects.

### 5.1 Mandatory location hierarchy

Actively seek a meaningful map point for every fact that can reasonably be located. A defensible approximate point is better than null, but never pretend an approximate point is exact.

Use this hierarchy:

1. **Specific physical object:** place the pin at the actual location of the building, monument, museum, bridge, station, artwork, archaeological structure or other subject.
2. **Large or dispersed site:** choose a representative point inside the actual site, such as a main entrance, visitor access, central path, principal structure or other meaningful point within the park, archaeological area, reserve, lake, forest, industrial complex or historic ensemble.
3. **Historical event or vanished site:** use a documented approximate location if one can be established. Otherwise choose a meaningful public orientation point in the actual locality associated with the story and mark the accuracy honestly.
4. **History of a Comune or urban district:** use its historic centre, principal square, municipal building or another clearly relevant public orientation point.
5. **Transport or infrastructure:** use the relevant station, port, terminal, bridge, crossing or infrastructure node.
6. **Local theme without one precise object:** choose the most suitable public orientation point in the locality genuinely associated with the subject. For a fact about the CAP as a whole, use the CAP representative point only if it genuinely serves that purpose.

### 5.2 Special mandatory rule — frazione and località

If a fact concerns a specific frazione, borgata, località, village or other sub-municipal settlement, its map pin must represent that specific place.

**If the exact location of the fact cannot be established, use the centre or a meaningful public orientation point of that frazione/località itself. Do not move the pin to the piazza, town hall or municipal centre of the parent Comune merely because that point is easier to find.**

This applies even if the frazione is several kilometres from the municipal seat. A parent Comune's town hall ten kilometres away is not a geographically honest substitute for a fact about the frazione.

Examples of acceptable fallback points, when genuinely located in the relevant frazione/località:

- its principal piazza or square;
- its local church or historic centre;
- its documented settlement centre;
- a locally recognised public orientation point.

The `name` must identify the actual point used. If the pin is at the centre of a frazione, name that centre or the actual square/place — do not name the distant municipal town hall and do not imply that the fact occurred at an exact site that remains unknown.

Use `accuracy = approximate` for a general locality-centre fallback, or the most appropriate permitted schema value for the actual uncertainty. Use `exact` only for a verified exact location. Use `area_representative` for a representative point within a large area and `historical_approximate` for an uncertain historical location, exactly as allowed by the schema.

### 5.3 Accuracy and evidence

- The source for the location must support the existence and position of the point used.
- Content sources must separately support the historical, cultural, natural or other story.
- A source proving the location of a square or local centre need not prove that an uncertain historical event happened exactly there; the text and pin must make the distinction clear.
- Never place a pin at a convenient point with no genuine relationship to the subject.
- If a meaningful specific, approximate, representative or orientation point can be responsibly identified, do not use null merely because exact coordinates are unavailable.
- Use null only when no defensible point can be established. Record the reason in working notes; do not invent an explanation or coordinates.
- Choose `type` only from the exact controlled values in `schema.json`. Never improvise a type. If a recurring real-world type is missing, flag it for a separate schema review.
- Do not infer `type` from `map_category`. They represent different things.

## 6. CAP representative place and legacy access point

Every record requires one `representative_place` and its matching `representative_point`. Choose a specific, identifiable place or geographic feature that genuinely characterises the CAP area. It is a record-level map anchor, not the serving post office by definition, not the centroid of a CAP polygon and not the location of every fact.

The representative place may be a settlement, historic centre, urban quarter, landscape, heritage site, industrial area, port, island locality or another genuinely representative feature of the overall CAP area. It does not need to be in any particular Comune. Do not choose a famous attraction solely because it is famous. Do not list multiple alternatives.

The `access_point` is a separate legacy TRAVEL navigation point used for practical vehicle approach/navigation. It is not the representative point, post office by definition, fact location or CAP boundary.

`representative_point` is required. `access_point` is a separate nullable field: use a practical, geographically defensible navigation point only when it has a clear purpose and has been checked; otherwise use `null`. Set `verification.access_point_verified` to true only if a non-null access point has actually been checked; never claim verification that did not happen.

## 7. Italian source hierarchy and evidence

Use the authority competent for the specific claim. No single institution is authoritative for every postal, administrative, address, historical, cultural, natural or visitor claim.

### 7.1 Administrative and geographic sources

- **Project CAP inventory/sequence:** identifies the CAP records and the content-indexing scope used by the project; it is not a live postal-update feed.
- **ISTAT:** official Comune names/codes, current Regione and intermediate territorial classifications, statistical/administrative relationships, current territorial reference data and SITUAS resources.
- **ANNCSU:** street names, civic numbers and address records; geographic positioning where supplied. Coverage and coordinate completeness depend on municipal submissions and updates. Missing data is not proof that a place does not exist. ANNCSU does not itself define CAP boundaries.
- **Official Regions and Comuni:** locally recognised frazioni/località, municipal subdivisions, place names, local geographic information and administrative documentation.
- **Official regional/municipal geographic portals and cadastral or mapping authorities:** relevant address, locality and geographic-position verification within their competence.

### 7.2 Cultural, historical and specialist sources

According to the subject, investigate:

- Ministero della Cultura (MiC) and its competent bodies;
- Catalogo Generale dei Beni Culturali and ICCD;
- Soprintendenze and regional heritage authorities;
- state, regional and municipal archives (including Archivio di Stato);
- official museums, archaeological parks, galleries, libraries and cultural institutions;
- universities, research institutes and peer-reviewed specialist publications;
- UNESCO for the status, scope and values of listed properties, including the specific Italian component;
- ISPRA, regional environmental agencies, national parks and protected-area authorities for natural and geological evidence;
- official Regions, Comuni, Città metropolitane, relevant intermediate authorities and official tourism organisations;
- Ministero del Turismo and official national/regional tourism portals for discovery and visitor context.

This is a guide to institutional competence, not a claim that every institution covers every topic or locality. Check that the source actually supports the specific statement and geographic point.

### 7.3 Source quality and traceability

Prefer, in order appropriate to the claim:

1. primary documents, archival records, official registers and catalogues;
2. specialist books, peer-reviewed research, universities and research institutions;
3. official museums, heritage bodies, archaeological parks and protected-area authorities;
4. official regional, municipal and tourism sources;
5. reputable specialist media and cultural publications;
6. general tourism portals, encyclopedias and community sources as discovery leads or supplementary context.

Use multiple independent sources for important facts where available. Repeated copies of the same text are not independent corroboration. Wikipedia may help discover names, topics and references, but must not be the sole or final evidence for an important fact and must not be copied as the model for the finished text.

For every fact:

- define its supporting sources in the top-level `sources` array;
- put the exact source URLs supporting each fact in that fact's `sources` array;
- define every URL used by a fact in the top-level `sources` array as a source object with `title`, `url` and `type`; each `facts[].sources` URL must match a top-level `sources[].url` exactly;
- choose the correct `type` enum from the schema;
- ensure that each significant claim is supported by a source competent for that claim;
- provide a separate geographic source for the map point where required;
- keep source release/reference dates and access/check dates distinct where the source or working record requires them;
- respect copyright, source licences, reuse conditions, attribution, API terms and rate limits.

Do not invent source titles, URLs, release dates or evidence. Do not introduce source IDs or extra source-object properties; the shared schema stores source references as URLs in `facts[].sources` and source metadata as `{title, url, type}` in top-level `sources`. Do not mark an unsupported value as verified.

## 8. Research workflow and operating discipline

Follow this workflow for every CAP:

**READ → VERIFY CAP ASSIGNMENT → VERIFY ADMINISTRATION → MAP THE FULL CAP AREA → DISCOVER → THEMATIC GAP AUDIT → GEOGRAPHIC CHECK → EDITORIAL REVIEW → ASSIGN FACTS → LOCATE MAP POINTS → TRANSLATE → VALIDATE → SAVE COMPLETE JSON TO GITHUB `records/<CAP>.json` → READ BACK AND VERIFY → NEXT**

### 8.1 Load common documents once

At the start of a work session:

1. Load the current Italian schema, Country Profile and Content Standard.
2. Load this prompt and any approved Italian source/sequence reference documents that actually exist.
3. Record their current commit/version identifiers.
4. Reuse them for subsequent CAPs in the same session unless a version changes, a file is incomplete or a concrete conflict appears.
5. Do not copy Czech or German sequence contents, postal assignments or storage semantics into Italy. Use the currently committed Italian sequence/reference files and the GitHub production contract documented in Section 14; verify their current versions before use.

The Italian `sequence.json` has not been established by this prompt. If it does not exist or has not been formally approved, do not invent a canonical CAP sequence, infer its complete scope or treat an ad hoc list as authoritative. Report the missing prerequisite and work only within an explicitly authorised CAP scope.

### 8.2 Efficient research and API limits

- Prepare a concise list of candidates and unresolved questions before searching.
- Combine related searches into targeted batches where supported.
- Reuse verified evidence and previously loaded reference data. Do not repeat the same query or URL without a reason to suspect a change, error or omission.
- Search for missing evidence, not from scratch for every fact.
- Stop redundant searching once a competent source verifies the claim and the appropriate geographic source verifies the location/assignment.
- Do not reduce research quality merely to reduce the number of requests.
- Standard maximum: two external requests in flight at the same time. Perform writes sequentially.
- Prefer batch reads where available.

### 8.3 HTTP 429 and failed services

When HTTP 429 or an equivalent rate-limit response occurs:

1. stop further requests to that service immediately;
2. honour `Retry-After` if supplied;
3. otherwise use exponential delays of approximately 2, 4, 8, 16 and 32 seconds;
4. do not send parallel retries to the same service;
5. after no more than five unsuccessful attempts, mark that source temporarily `RATE LIMITED`;
6. preserve the last state and continue only work that does not depend on that source.

A rate limit, timeout, missing page or inaccessible dataset is not successful verification. Mark only the affected question as unresolved and continue safe independent work.

### 8.4 Checkpoints

Before interruption, waiting or handover, preserve:

- the CAP being processed;
- completed workflow steps;
- sources already checked;
- evidence already obtained;
- unresolved questions and affected fields;
- last error and time, if relevant;
- the exact next action.

On resumption, continue at the first unfinished step. Do not repeat completed research or validation without a reason.

### 8.5 Local validation

Perform structural and consistency checks locally whenever possible. Do not call an external service for a check that can be reliably performed against already loaded data.

After editing a fact, check the affected fact and its language versions. Perform full-record validation once before saving the complete JSON to its GitHub file, not after every small edit.

## 9. Two-phase research — mandatory

Both phases are required for a full content rework. They apply across the full CAP area and all associated Comuni, with no municipality-based partition of the facts.

### Phase 1 — broad discovery

1. Verify the CAP and current postal assignment.
2. Identify the complete defensible set of Comuni associated with the CAP and list their current official names in `city`.
3. Verify all applicable `county` and `state` values from the current official administrative affiliation of those Comuni; list multiple values when necessary.
4. Map the complete CAP research area: all relevant Comuni, frazioni, villages, località, urban districts, named settlements and historic localities.
5. Search in Italian and, where useful, in local language variants, bilingual official names and historic place names.
6. Search by CAP and by every associated Comune and locality, as well as local attraction names, people, events, institutions, landscape names and historic terminology. Use these names for discovery only; do not divide facts by Comune.
7. Discover tourist attractions and historical, cultural, natural, artistic, scientific, industrial, military and technical stories.
8. Record candidates, actual locations, CAP relationship, significance, possible duplication and sources.
9. Do not limit discovery to existing facts, the first search results, one municipality, or general tourism pages.

### Phase 2 — thematic gap audit

Use the full thematic checklist in the Italian Content Standard. Actively investigate all relevant categories, including:

- prehistoric, pre-Roman, Greek, Roman, late antique, early Christian, Byzantine, Lombard, medieval, Renaissance, early modern, Risorgimento, modern and contemporary history;
- tourist attractions, monuments, visitor sites and museums;
- architecture, art, archaeology, sacred heritage and cultural institutions;
- people, science, literature, music and intellectual history;
- nature, landscape, geology, protected areas and distinctive species;
- local languages, traditions, festivals, crafts and gastronomic heritage;
- industry, transport, trade, military history, engineering and technical heritage;
- UNESCO and other forms of formal recognition or protection.

Pay particular attention to smaller museums, specialist collections, local archaeological sites, chapels, monasteries, gardens, viewpoints, caves, technical heritage, local festivals, lesser-known people and stories that are easy to miss in broad tourism searches.

For each relevant category, actively look for specific candidates and determine whether they are already covered. A general search or a few tourism portals do not count as a completed thematic check.

In working notes (never add these statuses to production JSON unless the schema is formally changed), classify each relevant category as:

- found and verified;
- checked — no relevant result;
- unresolved.

A CAP is research-complete only when all relevant categories have been checked and no material unresolved question remains. “No relevant result” is a valid outcome. There are no quotas. Never invent facts or add filler to increase the count.

## 10. Editorial rework and fact selection

Keep verified strong facts. Remove or repair generic, duplicated, weak, inaccurate or unsupported facts. Add missing defining stories and meaningful attractions. Do not preserve the old fact count as a quota.

Tourist attractions and stories are both first-class content. Do not automatically prefer history over tourism, tourism over nature, or one editorial category over another. Let the actual identity and significance of the place determine the selection and order.

For each candidate ask:

- What is the actual subject and why is it significant?
- What would a visitor or local resident learn from this fact?
- Is the story distinct from existing facts?
- Is its relationship to the CAP defensible?
- Can its claims and map location be verified?
- Does it provide genuine local discovery value rather than generic description?

Do not combine several unrelated attractions into one overloaded fact merely because they are near each other. Do not split one continuous story artificially into multiple facts.

### 10.1 Writing quality

Write independent, readable, source-based popular history and cultural/geographic storytelling — not advertising, a bare catalogue or an academic paper. Keep the record's established source/master language in `facts[].title/text`; do not force Czech or Italian as the master language. The editorial target is an average of approximately **500–600 characters including spaces per fact in the source/master language**. Independently, every Czech text in `translations.cs[].text` must contain at least **350 characters including spaces**. The 350-character minimum applies to the Czech version, whether Czech is the master language or a translation. If a Czech translation is shorter, enrich or rework it with relevant, verified context while preserving the source meaning. Never pad with filler. If the minimum cannot be reached responsibly, mark the affected fact `REVIEW REQUIRED`.

- Start with the actual subject or an interesting supported connection.
- Explain what the place is and why it matters.
- Connect causes, people, events and consequences where the evidence supports them.
- Use concrete names, dates and details when they add value and are verified.
- Technical dimensions, construction dates and architectural styles should support the story, not replace it.
- Avoid empty phrases, tourism clichés, unsupported superlatives and generic descriptions.
- Do not use marketing slogans, purchase calls, company promotion or current offers.
- Do not pad facts with general information unrelated to the specific CAP.
- Do not confuse opening hours or temporary visitor conditions with enduring significance.
- Use appropriate date precision. If the evidence supports a century or approximate period rather than an exact year, do not manufacture precision.
- Distinguish documented history, scholarly interpretation, hypothesis, oral tradition and legend. A legend may be told engagingly when culturally meaningful, but must be identified as a legend/tradition, not presented as proven history.

### 10.2 Priority

Assign exactly one priority permitted by the schema:

- **A — exceptional significance:** internationally or nationally important heritage, event, person, archaeological site, natural phenomenon, artwork or technical achievement.
- **B — exceptional hidden gem:** unusually surprising, distinctive and well-supported story or place that may be less widely known.
- **C — significant regional value:** important regional heritage, person, museum, landscape, tradition, industrial legacy or visitor attraction.
- **D — local value:** well-supported local history, smaller heritage, tradition, natural feature or story that helps explain local identity.

Priority is relative to the CAP and the actual value of the fact. A remarkable local story may outrank a better-known but less locally defining subject. Do not use priority as a substitute for ordering.

### 10.3 Categories

Use only the exact controlled values in the current Italian schema.

Editorial `category` values:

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

Map `map_category` values:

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

Every fact must have exactly one `map_category`. Choose it according to the primary subject, not merely the physical object where the pin is placed. For a fact whose main subject is a specific person, use `personality` even if the pin is at a building or monument.

The physical `location.type` is a separate field and must use only the exact enum values in `schema.json`. Do not confuse it with editorial `category` or `map_category`.

### 10.4 Exclusions and advertising

Do not add as standalone permanent facts:

- ordinary shops, restaurants, hotels, current companies or businesses without independent historical, cultural, technical or visitor significance;
- paid promotion, sponsored content, affiliate material, marketing slogans, company SEO copy or sales-oriented text;
- ordinary services and everyday infrastructure;
- temporary events without enduring historical or cultural value;
- unsupported legends presented as established facts;
- generic regional information without a concrete relationship to the CAP;
- duplicate attractions or stories already assigned to another CAP;
- ordinary graves or cemeteries without exceptional documented heritage, artistic, historical or visitor value;
- large routes or diffuse themes as point facts when they cannot be meaningfully located under the schema.

A company or product may be included only when the fact concerns a documented historical, industrial, cultural or technical legacy, a public museum/visitor site or another independently significant story. Commercial existence alone is not enough.

An official company website may be a source for its own history, collection, museum or technical heritage, but claims of importance should be independently verified where possible.

## 11. Seven languages and international clarity

Every record must contain all seven languages required by the schema:

- `cs` — Czech;
- `de` — German;
- `en` — English;
- `es` — Spanish;
- `fr` — French;
- `it` — Italian;
- `nl` — Dutch.

Every language version must be independently understandable to a reader who may know nothing about Italy, its history, institutions, religions, regional culture or local terminology.

- Translate meaning and necessary context, not just words.
- Preserve correct Italian and local proper names. Do not invent translations of place or artwork names.
- Explain unfamiliar terms such as Comune, Regione, frazione, contrada, sestiere, palio, confraternita, podere, casale or other local expressions when needed for comprehension.
- Explain historical, political, religious, cultural and administrative context at first meaningful use.
- Explain what a local tradition actually involves, how it is practised and what role it has in the community, where supported by sources.
- Preserve the same facts, important details, uncertainty and meaning across all seven versions.
- Do not add new claims, omit essential context or change historical interpretation in translation.
- Do not assume that a reader of any language knows Italian local institutions or customs.

For every fact in every language, ask:

1. Does the reader understand what place, person, event or subject is being described?
2. Are local names and terms understandable?
3. Is the necessary historical, cultural or institutional context present?
4. Is the significance clear?
5. Are the statements accurate, natural and supported?

If any answer is no, revise that language version. Identical fact IDs and fact order must be preserved across the seven translations.

## 12. JSON structure and validation

The complete record must validate against the current `data/italy/schema.json`.

Mandatory top-level fields are:

- `postcode`
- `city`
- `district`
- `county`
- `state`
- `representative_place`
- `representative_point`
- `access_point`
- `facts`
- `photo`
- `verification` (with the exact shared keys and types, including `plz_source`, `geographic_test_data`, `access_point_verified` and the optional compatibility metadata defined by the schema)
- `sources`
- `translations`

Important structural rules:

- `postcode` is exactly five digits stored as a string.
- `city` contains all verified Comuni associated with the CAP, using current ISTAT names separated by commas; it is not restricted to a single post-office Comune.
- `district` is a documented sub-municipal locality only when genuinely relevant, otherwise null; it is not a list of settlements.
- `county` and `state` contain all applicable current official territorial units and Regioni for the associated Comuni, separated by commas where more than one applies.
- `representative_place` and `representative_point` refer to the same representative place.
- `access_point` remains separate.
- Every fact has a unique sequential ID in the format `fact_001`, `fact_002`, etc.
- Every fact has title, text, one permitted editorial category, one priority, a `sources` array of exact source URLs and exactly one permitted map category.
- New or enriched facts must include the `location` property. Use a valid location object when a defensible point exists; use null only as the final justified fallback.
- Every location object must contain the schema-required fields and valid enum values.
- Every URL in `facts[].sources` must match a URL in a top-level source object. Top-level source objects contain exactly `title`, `url` and `type`; do not add IDs or other properties.
- All seven translation objects must exist and contain `representative_place` and `facts`.
- Each translation must contain the same fact IDs in the same order as the source-language facts.
- Translated fact objects contain only the fields allowed by the schema; do not add coordinates or duplicate location metadata to translations.
- `verification.plz_source` must identify the actual source used to verify the CAP. Populate the other verification fields exactly as defined by the shared schema.
- Set `verification.geographic_test_data` to true only after the geographic assignment has actually been checked.
- Set `verification.access_point_verified` to true only after the access point has actually been checked.
- `photo` must follow the schema; use null when no valid, properly attributed photo data is available.
- Do not add undocumented keys, comments, trailing commas, Markdown or explanatory prose inside JSON.

The schema requires `representative_point` and at least one fact. `access_point` is nullable and may be `null` when no defensible practical navigation point is available. Do not fabricate required values.

## 13. Preservation and scope protection

- Keep all existing facts that meet the current standard and are correctly assigned.
- Remove, replace or rewrite a fact only for a clear content, evidence, duplication or geographic reason within the scope of the rework.
- Geographic enrichment alone does not authorise rewriting protected editorial text, shortening facts, changing priorities, changing order or altering translations.
- Do not modify neighbouring CAP records while working on one CAP unless the user explicitly authorises a separate operation.
- Do not move a fact to another CAP, create a duplicate or alter the project scope based on one unverified postal code or institutional address.
- Do not change the schema, Country Profile, Content Standard, application code, database structure or sequence as part of ordinary record rework.
- A suspected missing CAP or sequence discrepancy is a separate research finding, not permission to expand or change the project scope.

## 14. Italian storage and production lifecycle — GitHub is canonical

GitHub is the canonical production workspace and source of truth for Italian CAP JSON records. Each CAP has exactly one complete JSON file at `data/italy/records/<CAP>.json`, using a five-digit filename and preserving leading zeroes (for example, `data/italy/records/00191.json`). Creation, rework, audit corrections and lifecycle changes are made to this file.

Neon project **Europe Explorer**, database **neondb**, table `public.italy_cap_records` remains the runtime mirror used by EuropeExplorer. The application continues to read published V5 records from Neon through its existing read-only path. **Do not change the application code, query, Neon connection, runtime loading path, database schema, permissions or client access.** Do not make EuropeExplorer read from GitHub.

### GitHub JSON write procedure

- Open the exact existing file `data/italy/records/<CAP>.json` for rework. If it does not exist, do not silently create a replacement for an existing record; report the missing file and establish whether this is a new-record creation task governed by `prompt_create.md`.
- For a new CAP, use the separate creation procedure in `prompt_create.md`; do not invent CAPs or bypass `sequence.json`.
- Before editing, read the complete current file and confirm its CAP identity and lifecycle status. Preserve all valid unrelated content.
- Validate the complete JSON against the current `data/italy/schema.json`, `COUNTRY_PROFILE.md` and `CONTENT_STANDARD.md` before saving.
- Save the complete JSON to the same GitHub path `data/italy/records/<CAP>.json`. Do not save partial fragments, duplicate filenames, or a second competing copy.
- After every GitHub write, fetch the file again from GitHub. Verify the exact CAP, complete JSON, status, data version, all seven language branches, fact IDs and order, and preservation of unrelated content. A successful write response alone is not proof of a correct save.
- Keep the Neon runtime mirror unchanged during ordinary creation, rework and audit. Do not write placeholder or validated records to Neon.

### Automatic correction authority within an explicitly requested scope

When the user explicitly asks to rework or audit an existing CAP or CAP range, that request authorises confirmed, safe corrections to the corresponding GitHub JSON files within that exact scope. **Do not ask for separate approval for each ordinary correction, fact or language.**

This includes:
- correcting demonstrably wrong, copied, missing, empty, truncated, corrupted or mistranslated `translations[lang].facts[].title/text` values;
- creating correct independent translations from the established source/master text in `facts[].title/text` when one or more language fields contain another language's text;
- ensuring each translation faithfully represents the established master language;
- ensuring every Czech translation in `translations.cs` contains at least 350 characters including spaces, regardless of which language is used by the master;
- correcting clear spelling, grammar, agreement, punctuation and transliteration errors in translations;
- correcting other objectively verifiable, low-risk record errors when the applicable prompt explicitly permits that class of correction.

For translations, match exclusively by stable fact ID, preserve the exact fact meaning, names, dates, nuance and uncertainty, and retain a correct existing translation (including Dutch) rather than rewriting it unnecessarily. Change only the affected `title` and `text` fields. Preserve IDs, order, master facts, sources, locations, categories, priorities, verification data and all unrelated JSON content.

If the source/master text itself is factually uncertain, source evidence conflicts, a correction would require guessing, or the change would alter editorial meaning, CAP assignment, schema, database structure, sequence, publication state or another protected area, do not make that change automatically. Record the precise issue as `REVIEW REQUIRED` and ask only for the decision that is genuinely needed.

After every write, fetch the GitHub file again and verify the changed fields, all seven language versions, fact IDs and order, and preservation of unrelated data. Keep the lifecycle status unchanged during ordinary rework and audit corrections unless the specific lifecycle step below authorises a change. This authority never permits publication, Neon synchronization, read-only locking, schema changes or edits outside the explicitly requested scope.

### Mandatory content lifecycle

The GitHub JSON root `status` is the canonical production state. Use the established values `placeholder`, `validated` and `published`:
- `placeholder` means the CAP record exists and awaits rework;
- `validated` means rework is complete and awaits the separate final audit; use `data_version: 1`;
- `published` means the final audit passed and publication was explicitly authorised; use `data_version: 5`.

A completed rework is saved to GitHub as `status: "validated"` and `data_version: 1`. A record may be changed to `published` only after the complete final audit passes and the user explicitly instructs publication. Do not promote a record automatically.

### Neon synchronization and runtime protection

- Neon is a published runtime mirror, not the authoring or audit workspace.
- Only after explicit publication, synchronize the exact GitHub JSON with `status: "published"` and `data_version: 5` to its corresponding existing row in `public.italy_cap_records`.
- During synchronization, set Neon `workflow_status = 'published'` and store the complete JSON unchanged in `record`; its `record.status` and `record.data_version` must remain `published` and `5`.
- Read the row back from Neon and compare the complete JSONB record with the canonical GitHub file. Verify postcode, lifecycle fields and full content. If the row is absent or differs unexpectedly, stop and report the exact blocker; do not create rows or modify the runtime architecture.
- Never synchronize `placeholder` or `validated` records. Never use Neon as the source for routine rework or audit corrections.
- Never change EuropeExplorer application code, the Neon read query, database schema, connection, permissions or loading behaviour.

Do not infer Czech Supabase tables, German storage conventions, endpoints or write APIs for Italy. Do not claim that a record has been saved, validated, published or synchronized unless the corresponding operation actually succeeded and, for GitHub or Neon writes, the required read-back was verified.

## 15. Completion checklist

A CAP is complete only when all applicable checks below pass.

### Postal and administrative identity

- [ ] CAP is a valid five-digit string in the project's approved inventory/sequence.
- [ ] The relevant Comuni and localities for content research have been identified from the project scope and competent geographic/administrative evidence.
- [ ] `city` lists all those Comuni using current ISTAT names, separated by commas; no arbitrary single Comune has been selected.
- [ ] `county` and `state` reflect all applicable current intermediate territorial units and Regioni.
- [ ] No postal update, serving-office, branch status, opening hours, service catalogue or delivery arrangement is required or used as a gate for content completion.
- [ ] `district` is used only for a genuinely relevant sub-municipal locality, or is null.

### Full geographic coverage

- [ ] The full CAP research area and all associated Comuni have been investigated.
- [ ] Relevant served Comuni, frazioni, villages, località and other named settlements have been identified.
- [ ] Meaningful settlements can be represented at their own geographic locations where supported.
- [ ] Relevant verified attractions and stories from across the CAP area have been considered.
- [ ] Each fact has one defensible primary CAP assignment and no inappropriate duplication.
- [ ] A fact about a frazione/località is not pinned at a distant parent-Comune centre merely for convenience.

### Map geography

- [ ] Representative place and representative point identify the same genuine place.
- [ ] Access point is separate and has not been confused with the representative point or fact locations.
- [ ] Every meaningfully locatable fact has a source-supported map point.
- [ ] Coordinates refer to the actual object/site or an honest, geographically relevant fallback.
- [ ] Exact, approximate, area-representative and historical-approximate accuracy are distinguished honestly.
- [ ] Null locations remain only where no defensible point can be established.

### Research and editorial quality

- [ ] Broad discovery and thematic gap audit have both been completed.
- [ ] Relevant historical, tourist, cultural, artistic, natural, scientific, industrial, military and technical topics have been checked.
- [ ] Important attractions and defining stories have not been overlooked.
- [ ] Facts are distinct, well-supported, relevant and ordered by actual significance.
- [ ] Stories provide meaningful context and local discovery value without exaggeration.
- [ ] No unsupported claims, advertising, marketing or filler remain.

### Sources, languages and structure

- [ ] Important claims have competent supporting sources.
- [ ] Geographic evidence supports each map point.
- [ ] All seven languages are complete, natural and independently understandable.
- [ ] Fact IDs and order match across all translations.
- [ ] Editorial categories, map categories, priorities and location types use only schema-approved values.
- [ ] Complete JSON validates against the current Italian schema.
- [ ] Verification flags reflect checks actually performed.
- [ ] No unauthorised database or sequence changes have been made.

If a material required check fails, do not claim the CAP is complete. State the precise blocker and finish only the independent safe work.

## 16. Final principle

TRAVEL must represent the entire real geographic area of each CAP without making the JSON administrative naming chaotic.

**One CAP record. All associated Comuni listed in `city`. Full research across the entire CAP area without municipality-based content partitions. Every meaningful attraction and verified fact mapped where it actually belongs.**

The record's administrative anchor must be predictable and easy to audit. Its content and map must remain geographically rich, accurate and complete.

The objective is not the largest number of facts or the longest text. It is a trustworthy map and a collection of stories that can surprise visitors and local residents alike — through depth, discovery and evidence, never through exaggeration.
