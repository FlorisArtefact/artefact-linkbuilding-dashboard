"""Dutch texts for the budget advice (budget_advice.py, budget_ui.py) and the links-needed block (link_gap.py,
link_gap_ui.py). Key = the exact English text passed to t(), cols(), keys() or tr_values()."""

NL = {
    # ── budget_advice.py: sentences built by the model ────────────────────────
    "The money works best in {markets}: revenue on the linked pages is well above the link budget there.":
        "Het budget levert het meest op in {markets}: de omzet op de pagina's met links ligt daar ruim boven het linkbudget.",
    "In {markets} the linked pages do not yet earn back their links: spend less there and move it to {to}, "
    "and check the pages themselves before adding links.":
        "In {markets} verdienen de pagina's met links hun links nog niet terug: besteed daar minder en verschuif dat "
        "budget naar {to}. Controleer eerst de pagina's zelf voordat er links bij komen.",
    "In {markets} the linked pages do not yet earn back their links: spend less there, "
    "and check the pages themselves before adding links.":
        "In {markets} verdienen de pagina's met links hun links nog niet terug: besteed daar minder en controleer eerst "
        "de pagina's zelf voordat er links bij komen.",
    "Not enough spend or revenue data to judge {markets} yet.":
        "Nog te weinig uitgaven- of omzetdata om {markets} te beoordelen.",
    "The homepage is found through the brand name anyway; the next links do more on category pages.":
        "De homepage wordt toch al gevonden op de merknaam. De volgende links doen meer op categoriepagina's.",
    "The homepage already has {n} links and is found through the brand name anyway; "
    "the next links do more on category pages.":
        "De homepage heeft al {n} links en wordt toch al gevonden op de merknaam. De volgende links doen meer op "
        "categoriepagina's.",
    "First link is less than {months} months old; links need about that long to show.":
        "De eerste link is nog geen {months} maanden oud. Zo lang duurt het ongeveer voordat je het effect van links ziet.",
    "Grows faster than before and already ranks around position {pos}.":
        "Groeit sneller dan voorheen en staat al rond positie {pos}.",
    "Grows faster than before the links and ranks around position {pos}, so more can be won.":
        "Groeit sneller dan vóór de links en staat rond positie {pos}, dus hier valt nog meer te winnen.",
    "Grows faster than before the links.": "Groeit sneller dan vóór de links.",
    "{n} links, but no faster growth than before. Check content, technique and internal links first.":
        "{n} links, maar geen snellere groei dan voorheen. Controleer eerst content, techniek en interne links.",
    "No clear effect yet with {n} link(s).": "Nog geen duidelijk effect met {n} link(s).",
    "Ranks around position {pos} with {n} links; one more, then evaluate.":
        "Staat rond positie {pos} met {n} links. Nog één link, daarna evalueren.",
    "Ranks around position {pos}: close to the top, where an extra link counts most.":
        "Staat rond positie {pos}: dicht bij de top, waar een extra link het meeste verschil maakt.",
    "Already ranks around position {pos}.": "Staat al rond positie {pos}.",
    "Ranks around position {pos}: far from page 1, links alone will not lift it.":
        "Staat rond positie {pos}: ver van pagina 1, met links alleen komt de pagina daar niet.",
    "No Google data for this page in the last 90 days.": "Geen Google-data voor deze pagina in de laatste 90 dagen.",
    "No links yet; ranks around position {pos} with {imp} impressions.":
        "Nog geen links. Staat rond positie {pos} met {imp} vertoningen.",
    "{imp} impressions × ({ctr_target} at position {target} − {ctr_now} at {pos}) = {extra} extra clicks":
        "{imp} vertoningen × ({ctr_target} op positie {target} − {ctr_now} op {pos}) = {extra} extra klikken",
    " × {cur}{v} per visit = {rev} per 90 days": " × {cur} {v} per bezoek = {rev} per 90 dagen",
    " per 90 days ≈ {n} per year": " per 90 dagen ≈ {n} per jaar",

    # ACTIONS (constants stay English, translated where shown)
    "Put next links here": "Volgende links hier plaatsen",
    "Working, keep as is": "Werkt, zo laten",
    "Wait, too early to judge": "Wachten, te vroeg om te beoordelen",
    "Pause links, check page first": "Links pauzeren, eerst pagina controleren",
    "One more link, then evaluate": "Nog één link, daarna evalueren",
    "Watch": "Volgen",

    # Signal per market
    "Raise": "Verhogen",
    "Keep": "Gelijk houden",
    "Lower": "Verlagen",
    "Not enough data": "Te weinig data",

    # RULES (the formatted English constants)
    "Market: raise the budget by 25% when revenue on linked pages is at least 2x the budget in the "
    "realistic case and above 1x in the cautious case; lower it by 25% below 1x; otherwise keep it.":
        "Markt: verhoog het budget met 25% als de omzet op pagina's met links in het realistische scenario minstens 2x "
        "het budget is en in het voorzichtige scenario boven 1x ligt. Verlaag het met 25% onder 1x. Houd het anders gelijk.",
    "Page: pages whose first link is younger than 3 months are not judged yet. A page that grows faster than before and is not in "
    "the top 3 gets the next links. A page with 3+ links and no progress is paused until content "
    "and technique are checked.":
        "Pagina: pagina's waarvan de eerste link jonger is dan 3 maanden beoordelen we nog niet. Een pagina die sneller "
        "groeit dan voorheen en niet in de top 3 staat, krijgt de volgende links. Een pagina met 3 of meer links zonder "
        "vooruitgang pauzeren we tot content en techniek zijn gecontroleerd.",
    "Next targets: pages without links that rank between position 4 and 20 and get many "
    "impressions. One position up there is worth the most extra clicks.":
        "Volgende pagina's: pagina's zonder links die tussen positie 4 en 20 staan en veel vertoningen krijgen. "
        "Eén positie hoger levert daar de meeste extra klikken op.",

    # Values in table columns
    "yes": "ja",
    "own data": "eigen data",
    "benchmark": "benchmark",
    "Accelerating": "Versnelt",
    "Slowing": "Vertraagt",
    "Stable": "Stabiel",

    # ── budget_ui.py ──────────────────────────────────────────────────────────
    "Best place for the next link": "Beste plek voor de volgende link",
    "{share} of the next budget (proposal)": "{share} van het volgende budget (voorstel)",
    "Top 3 pages together": "Top 3 pagina's samen",
    "In the plan": "In het plan",
    "{n} pages": "{n} pagina's",
    "{linked} with links already, {new} new": "{linked} met al links, {new} nieuw",
    "Pause links": "Links pauzeren",
    "{n} page(s)": "{n} pagina('s)",
    "Too early to judge": "Te vroeg om te beoordelen",
    "first link under {months} months old": "eerste link jonger dan {months} maanden",
    "No advice yet": "Nog geen advies",
    "Needs Search Console data and placed links": "Hiervoor zijn Search Console-data en geplaatste links nodig",
    "Budget advice · {client} · {period}": "Budgetadvies · {client} · {period}",
    "Where the next link budget works best": "Waar het volgende linkbudget het meest oplevert",
    "search demand and current position in Google (Search Console)":
        "zoekvraag en huidige positie in Google (Search Console)",
    "value per visit (GA4 organic revenue per page)": "waarde per bezoek (organische omzet per pagina uit GA4)",
    "how pages responded to earlier links": "hoe pagina's op eerdere links reageerden",
    "your priority pages": "jullie prioriteitspagina's",
    "Based on {items} and {last}. Shares and amounts are a proposal to discuss.":
        "Gebaseerd op {items} en {last}. De verdeling en de bedragen zijn een voorstel om te bespreken.",
    "1 · Where to build on next": "1 · Waar de volgende links heen gaan",
    "Pages ranked by what a better position is worth: how often they are "
    "seen in Google, how far they are from the top 3{value}"
    ", and whether earlier links already moved them. Pages already in the top 3 or far from page 1 are left out.":
        "Pagina's gerangschikt op wat een betere positie waard is: hoe vaak ze in Google worden gezien, hoe ver ze van "
        "de top 3 af staan{value} en of eerdere links ze al in beweging brachten. Pagina's die al in de top 3 staan of "
        "ver van pagina 1, laten we weg.",
    ", what a visit earns": ", wat een bezoek oplevert",
    "Page": "Pagina",
    "Share of next budget (proposal)": "Aandeel van het volgende budget (voorstel)",
    "Links so far": "Links tot nu toe",
    "Avg. position": "Gem. positie",
    "Seen in Google (90d)": "Gezien in Google (90 dagen)",
    "Extra clicks at top 3 (90d, rough)": "Extra klikken bij top 3 (90 dagen, grove schatting)",
    "Impressions × the difference in typical click rate between the current position and position 3.":
        "Vertoningen × het verschil in gebruikelijke klikkans tussen de huidige positie en positie 3.",
    "Value per visit": "Waarde per bezoek",
    "GA4 organic revenue ÷ organic sessions of this page; site average when the page has too few visits.":
        "Organische omzet ÷ organische sessies van deze pagina (GA4). Heeft de pagina te weinig bezoeken, dan het "
        "gemiddelde van de site.",
    "Extra revenue at top 3 (90d, rough)": "Extra omzet bij top 3 (90 dagen, grove schatting)",
    "Realistic target position": "Realistische doelpositie",
    "Extra revenue per year (rough)": "Extra omzet per jaar (grove schatting)",
    "Upside per year ÷ price of one link": "Opbrengst per jaar ÷ prijs van één link",
    "What reaching the target is worth per year, divided by the average price of one link so far.":
        "Wat het halen van de doelpositie per jaar waard is, gedeeld door de gemiddelde prijs van één link tot nu toe.",
    "The sum": "De som",
    "Extra visitors per year (rough)": "Extra bezoekers per jaar (grove schatting)",
    "Price of one link per extra visitor (year 1)": "Prijs van één link per extra bezoeker (jaar 1)",
    "Average price of one link ÷ extra visitors per year at the target position. "
    "Compare with the cost per click in Google Ads.":
        "Gemiddelde prijs van één link ÷ extra bezoekers per jaar op de doelpositie. Vergelijk dit met de kosten per "
        "klik in Google Ads.",
    "Your priority": "Jullie prioriteit",
    "Why here": "Waarom hier",
    "All columns: page URL, the sum per page and why": "Alle kolommen: pagina-URL, de som per pagina en de reden",
    "Your own priorities (for example a brand or product range you want to grow) can be added; "
    "those pages then weigh 1.5× in the ranking.":
        "Jullie eigen prioriteiten (bijvoorbeeld een merk of assortiment dat je wilt laten groeien) kunnen we toevoegen. "
        "Die pagina's tellen dan 1,5× mee in de rangschikking.",
    "2 · Pages with links: more, wait or pause?": "2 · Pagina's met links: meer, wachten of pauzeren?",
    "Spent (all time)": "Besteed (totaal)",
    "First link": "Eerste link",
    "Latest link": "Laatste link",
    "Google clicks (90d)": "Klikken uit Google (90 dagen)",
    "Avg. Google position": "Gem. positie in Google",
    "Revenue development": "Omzetontwikkeling",
    "Year-over-year growth now vs. before the first link.":
        "Groei t.o.v. vorig jaar, nu vergeleken met vóór de eerste link.",
    "3 · Proposed domains with the most reach per euro": "3 · Voorgestelde domeinen met het meeste bereik per euro",
    "Price": "Prijs",
    "Monthly organic visitors (est.)": "Organische bezoekers per maand (schatting)",
    "Visitors per €": "Bezoekers per €",
    "Per market: is there room for more budget? (secondary)": "Per markt: is er ruimte voor meer budget? (bijzaak)",
    "Spent (selected period)": "Besteed (gekozen periode)",
    "Room for more budget?": "Ruimte voor meer budget?",
    "📐 How this advice is made": "📐 Hoe dit advies tot stand komt",
    "- Ranking of pages: extra clicks a realistic step up would roughly bring (impressions × click-rate "
    "gain measured on your own site){value}, × 1.2 for pages that already "
    "respond to links{focus}. The share of the next budget follows that score.":
        "- Rangschikking van pagina's: de extra klikken die een realistische stap omhoog ongeveer oplevert (vertoningen "
        "× winst in klikkans, gemeten op jullie eigen site){value}, × 1,2 voor pagina's die al op links reageren{focus}. "
        "Het aandeel van het volgende budget volgt die score.",
    " × value per visit (GA4)": " × waarde per bezoek (GA4)",
    ", × 1.5 for your priority pages": ", × 1,5 voor jullie prioriteitspagina's",
    "- Links also lift the whole domain and work with a delay, so a page-level signal is a direction, not proof.":
        "- Links versterken ook het hele domein en werken met vertraging. Een signaal op paginaniveau is dus een "
        "richting, geen bewijs.",
    "How the advice is calculated": "Hoe het advies is berekend",
    "The standard way to size an SEO opportunity: <b>how often a page is seen in Google "
    "× how many more of those people click when it ranks higher{value}"
    "</b>. Every number comes from your own {data}"
    ", not from estimates.":
        "De gebruikelijke manier om een SEO-kans door te rekenen: <b>hoe vaak een pagina in Google wordt gezien × "
        "hoeveel meer van die mensen klikken als de pagina hoger staat{value}</b>. Elk getal komt uit jullie eigen "
        "{data}, niet uit schattingen.",
    " × what a visit is worth": " × wat een bezoek waard is",
    "Search Console and GA4 data": "data uit Search Console en GA4",
    "Search Console data": "Search Console-data",
    "1 · Demand": "1 · Vraag",
    "How often the page was shown in Google in the last 90 days (Search Console impressions).":
        "Hoe vaak de pagina de laatste 90 dagen in Google is getoond (vertoningen in Search Console).",
    "2 · Realistic step up": "2 · Realistische stap omhoog",
    "Page 1 → top 3. Page 2 → position 7. Not a jump to #1.":
        "Pagina 1 → top 3. Pagina 2 → positie 7. Geen sprong naar nummer 1.",
    "3 · Click chance": "3 · Klikkans",
    "Share of people that click at each position, <b>measured on your own site</b>. "
    "Published benchmarks only fill gaps.":
        "Het deel van de mensen dat per positie klikt, <b>gemeten op jullie eigen site</b>. Gepubliceerde benchmarks "
        "vullen alleen de gaten.",
    "4 · Value of a visit": "4 · Waarde van een bezoek",
    "GA4 organic revenue ÷ organic sessions of that page (site average when the page "
    "has few visits).":
        "Organische omzet ÷ organische sessies van die pagina uit GA4 (het gemiddelde van de site als de pagina weinig "
        "bezoeken heeft).",
    "No revenue data shared (no GA4), so the value is shown as <b>what one link costs per "
    "extra visitor</b>. Compare it with what a click costs in Google Ads.":
        "Er is geen omzetdata gedeeld (geen GA4). Daarom tonen we de waarde als <b>wat één link kost per extra "
        "bezoeker</b>. Vergelijk dat met wat een klik kost in Google Ads.",
    "On this site the measured click chance at position 3 is "
    "{own}, below the published {bench}. Using your own numbers keeps the upside "
    "conservative.":
        "Op deze site is de gemeten klikkans op positie 3 {own}, lager dan de gepubliceerde {bench}. Door met jullie "
        "eigen cijfers te rekenen blijft de opbrengst voorzichtig ingeschat.",
    " ≈ <b>{amount} per year</b>": " ≈ <b>{amount} per jaar</b>",
    ". One link costs on average {price}, so reaching the target is worth about "
    "<b>{x}× the price of one link</b> per year":
        ". Eén link kost gemiddeld {price}. Het halen van de doelpositie is per jaar dus ongeveer <b>{x}× de prijs van "
        "één link</b> waard",
    ". One link costs on average {price}: about <b>{cur}{cpv} per extra visitor</b> in the first "
    "year alone. Compare that with what a click on the same terms costs in Google Ads, which stops when the ad budget stops":
        ". Eén link kost gemiddeld {price}: ongeveer <b>{cur} {cpv} per extra bezoeker</b>, alleen al in het eerste "
        "jaar. Vergelijk dat met wat een klik op dezelfde zoektermen kost in Google Ads, waar het verkeer stopt zodra "
        "het advertentiebudget stopt",
    "Worked example: the top page": "Rekenvoorbeeld: de bovenste pagina",
    "Share of the next budget per page = that page's upside ÷ the upside of all pages "
    "in the list. Pages that already moved after earlier links count 1.2×. This ranks where money works best; "
    "how many links a page needs to reach the target still depends on competition, content and technique.":
        "Aandeel van het volgende budget per pagina = de opbrengst van die pagina ÷ de opbrengst van alle pagina's in "
        "de lijst. Pagina's die na eerdere links al in beweging kwamen, tellen 1,2× mee. Zo zie je waar budget het "
        "meest oplevert. Hoeveel links een pagina nodig heeft om de doelpositie te halen, hangt nog af van "
        "concurrentie, content en techniek.",
    "Click chance per position used here, and sources": "Gebruikte klikkans per positie, en bronnen",
    "Homepages are left out of the measurement because brand searches inflate their click rate. "
    "Bands with fewer than 2,000 impressions use the benchmark.":
        "Homepages tellen niet mee in de meting, omdat zoekopdrachten op de merknaam hun klikkans opdrijven. "
        "Positiegroepen met minder dan 2.000 vertoningen gebruiken de benchmark.",
    "Search Engine Land: realistic SEO forecasting, step by step":
        "Search Engine Land: realistisch SEO-forecasten, stap voor stap (Engels)",
    "Pixis: forecasting extra clicks from SEO (impressions × CTR at target, own CTR curve)":
        "Pixis: extra klikken uit SEO voorspellen (vertoningen × CTR op de doelpositie, eigen CTR-curve) (Engels)",
    "Search Engine Journal: top-result CTR fell after AI Overviews (why we measure your own CTR)":
        "Search Engine Journal: CTR van het bovenste resultaat daalde na AI Overviews (daarom meten we jullie eigen CTR) "
        "(Engels)",
    "Ahrefs: AI Overviews reduce clicks": "Ahrefs: AI Overviews zorgen voor minder klikken (Engels)",

    # Internal column names of the budget tables (shown through cols()/keys())
    "Market": "Markt",
    "Name": "Naam",
    "Share of next budget": "Aandeel van het volgende budget",
    "Position": "Positie",
    "Target position": "Doelpositie",
    "Impressions (90d)": "Vertoningen (90 dagen)",
    "Clicks (90d)": "Klikken (90 dagen)",
    "Extra clicks (90d, rough)": "Extra klikken (90 dagen, grove schatting)",
    "Extra revenue (90d, rough)": "Extra omzet (90 dagen, grove schatting)",
    "Upside per € of one link": "Opbrengst per € van één link",
    "Extra visits per year (rough)": "Extra bezoeken per jaar (grove schatting)",
    "Link price per extra visit": "Linkprijs per extra bezoek",
    "How calculated": "Berekening",
    "Client focus": "Prioriteit klant",
    "CTR now": "CTR nu",
    "CTR at target": "CTR op doelpositie",
    "Links": "Links",
    "Spent": "Besteed",
    "Development": "Ontwikkeling",
    "Action": "Actie",
    "Why": "Waarom",
    "Domain": "Domein",
    "DR": "DR",
    "UR": "UR",
    "URL": "URL",
    "Topic": "Onderwerp",
    "Planned links": "Geplande links",
    "Monthly organic visitors (Ahrefs est.)": "Organische bezoekers per maand (schatting Ahrefs)",
    "Revenue vs. budget": "Omzet t.o.v. budget",
    "Signal": "Signaal",
    "Click chance": "Klikkans",
    "Source": "Bron",
    "Impressions measured (90d)": "Gemeten vertoningen (90 dagen)",
    "Published benchmark": "Gepubliceerde benchmark",

    # ── link_gap.py ───────────────────────────────────────────────────────────
    "the top 3": "de top 3",
    "page 1": "pagina 1",
    "in the top 3": "in de top 3",
    "in page 1": "op pagina 1",
    "No competitor data for this keyword.": "Geen concurrentiedata voor dit zoekwoord.",
    "The number of referring domains of our own page is not known yet.":
        "Het aantal verwijzende domeinen van onze eigen pagina is nog niet bekend.",
    "The page already ranks {where} for this keyword (our page: {rd} referring domains, "
    "the others {where}: {med} typical). New links here are for holding the position.":
        "De pagina staat voor dit zoekwoord al {where} (onze pagina: {rd} verwijzende domeinen, de andere pagina's "
        "{where}: doorgaans {med}). Nieuwe links zijn hier bedoeld om de positie vast te houden.",
    "The page already has as many referring domains ({rd}) as the typical page {where} "
    "({med}), but the competing domains are stronger overall (Domain Rating {med_dr} against "
    "{dr}). Links that build the authority of the whole site help here; extra links to this page "
    "alone are unlikely to be what is missing. Also check content and internal links.":
        "De pagina heeft al evenveel verwijzende domeinen ({rd}) als de doorsnee pagina {where} ({med}), maar de "
        "concurrerende domeinen zijn als geheel sterker (Domain Rating {med_dr} tegenover {dr}). Links die de autoriteit "
        "van de hele site opbouwen helpen hier. Extra links naar alleen deze pagina zijn waarschijnlijk niet wat "
        "ontbreekt. Controleer ook content en interne links.",
    "The page already has as many referring domains ({rd}) as the typical page {where} "
    "({med}). More links are unlikely to be what is missing: look at content, internal links "
    "and technique first.":
        "De pagina heeft al evenveel verwijzende domeinen ({rd}) als de doorsnee pagina {where} ({med}). Meer links "
        "zijn waarschijnlijk niet wat ontbreekt: kijk eerst naar content, interne links en techniek.",
    "Pages {where} have {med} referring domains (typical) and at least {low}; "
    "our page has {rd}.":
        "Pagina's {where} hebben doorgaans {med} verwijzende domeinen en minimaal {low}. Onze pagina heeft er {rd}.",
    "The competing domains are also stronger overall (DR {med_dr} against {dr}), so "
    "count on the upper end of the range.":
        "De concurrerende domeinen zijn als geheel ook sterker (DR {med_dr} tegenover {dr}), dus reken op de bovenkant "
        "van de bandbreedte.",
    # status and target values (stay English in the model, translated in the table)
    "Already in the top 3": "Staat al in de top 3",
    "Already on page 1": "Staat al op pagina 1",
    "Domain strength is the gap": "Het verschil zit in domeinsterkte",
    "Links are not the gap": "Het verschil zit niet in links",
    "Link gap": "Achterstand in links",
    "Top 3": "Top 3",
    "Page 1": "Pagina 1",

    # ── link_gap_ui.py ────────────────────────────────────────────────────────
    "How many links to reach the target position?": "Hoeveel links zijn nodig voor de doelpositie?",
    "Per page we take the keyword it is seen for most in Google and compare the page with "
    "the pages that rank in the target group today: <b>how many websites link to them (referring domains) and "
    "how many link to us</b>. The gap is the number of extra links to expect, assuming content, internal links "
    "and technique are in order. Target: on page 1 the top 3, otherwise page 1.":
        "Per pagina nemen we het zoekwoord waarop de pagina het vaakst in Google wordt gezien. Daarna vergelijken we de "
        "pagina met de pagina's die nu op de doelposities staan: <b>hoeveel websites linken naar hen (verwijzende "
        "domeinen) en hoeveel naar ons</b>. Het verschil is het aantal extra links waar je op moet rekenen, als content, "
        "interne links en techniek op orde zijn. Doel: de top 3 als de pagina al op pagina 1 staat, anders pagina 1.",
    "Competitor data is stored, but the number of referring domains of our own pages is not known yet.":
        "Er is concurrentiedata opgeslagen, maar het aantal verwijzende domeinen van onze eigen pagina's is nog niet "
        "bekend.",
    "Pages compared": "Vergeleken pagina's",
    "Pages with a link gap": "Pagina's met een achterstand in links",
    "Pages where the pages in the target group have more referring domains.":
        "Pagina's waarbij de pagina's op de doelposities meer verwijzende domeinen hebben.",
    "Pages without a link gap": "Pagina's zonder achterstand in links",
    "These pages are already in the target group, or already have as many referring domains as the pages "
    "in it. For the second kind: look at content, internal links and technique first.":
        "Deze pagina's staan al op de doelposities, of hebben al evenveel verwijzende domeinen als de pagina's die daar "
        "staan. Kijk bij die tweede groep eerst naar content, interne links en techniek.",
    "Click to open the page. The market shows which domain it is on.":
        "Klik om de pagina te openen. De markt laat zien op welk domein de pagina staat.",
    "Position now": "Positie nu",
    "Average Google position for the main keyword, last 90 days (Search Console).":
        "Gemiddelde positie in Google op het belangrijkste zoekwoord, laatste 90 dagen (Search Console).",
    "Links placed by us": "Door ons geplaatste links",
    "Websites linking to our page": "Websites die naar onze pagina linken",
    "Referring domains to this exact page (Ahrefs), all links, not only ours.":
        "Verwijzende domeinen naar precies deze pagina (Ahrefs). Alle links, niet alleen die van ons.",
    "Typical for target group": "Gebruikelijk op de doelposities",
    "Median number of referring domains of the competing pages in the target group.":
        "Mediaan van het aantal verwijzende domeinen van de concurrerende pagina's op de doelposities.",
    "Extra links needed (estimate)": "Extra links nodig (schatting)",
    "Lower number: to match the weakest page in the target group. Higher number: to match the typical page.":
        "Laagste getal: om de zwakste pagina op de doelposities te evenaren. Hoogste getal: om de doorsnee pagina te "
        "evenaren.",
    "At the average link price": "Tegen de gemiddelde linkprijs",
    "Higher number of the range × the average price of one link so far.":
        "Het hoogste getal van de bandbreedte × de gemiddelde prijs van één link tot nu toe.",
    "Read as": "Betekenis",
    "Competition per keyword: who ranks in the target group?": "Concurrentie per zoekwoord: wie staat er op de doelposities?",
    "Keyword and page": "Zoekwoord en pagina",
    "**{keyword}** ({country}), target: {target}. {note}": "**{keyword}** ({country}), doel: {target}. {note}",
    " (our page)": " (onze pagina)",
    " (our page, outside the top 10)": " (onze pagina, buiten de top 10)",
    "Google rank": "Positie in Google",
    "Rank among the normal (organic) results.": "Positie tussen de gewone (organische) resultaten.",
    "Websites linking to the page": "Websites die naar de pagina linken",
    "An estimate, not a promise. It counts websites linking to the page; the quality and relevance of a link, the "
    "content, internal links and site speed also decide the position. One placed link usually adds one referring "
    "domain. Competitor numbers are Ahrefs estimates for one keyword and move over time"
    " (data of {date}).":
        "Een schatting, geen belofte. We tellen de websites die naar de pagina linken. De kwaliteit en relevantie van "
        "een link, de content, interne links en laadsnelheid bepalen de positie ook. Eén geplaatste link levert meestal "
        "één verwijzend domein op. De cijfers van concurrenten zijn schattingen van Ahrefs voor één zoekwoord en "
        "veranderen in de loop van de tijd (data van {date}).",
    "An estimate, not a promise. It counts websites linking to the page; the quality and relevance of a link, the "
    "content, internal links and site speed also decide the position. One placed link usually adds one referring "
    "domain. Competitor numbers are Ahrefs estimates for one keyword and move over time.":
        "Een schatting, geen belofte. We tellen de websites die naar de pagina linken. De kwaliteit en relevantie van "
        "een link, de content, interne links en laadsnelheid bepalen de positie ook. Eén geplaatste link levert meestal "
        "één verwijzend domein op. De cijfers van concurrenten zijn schattingen van Ahrefs voor één zoekwoord en "
        "veranderen in de loop van de tijd.",

    # Internal column names of the links-needed tables
    "Main keyword": "Belangrijkste zoekwoord",
    "Target": "Doel",
    "Extra links needed (est.)": "Extra links nodig (sch.)",
    "Our referring domains": "Onze verwijzende domeinen",
    "Typical in target group": "Gebruikelijk op doelposities",
    "Est. budget": "Geschat budget",
    "Rank": "Rang",
    "Referring domains": "Verwijzende domeinen",
}
