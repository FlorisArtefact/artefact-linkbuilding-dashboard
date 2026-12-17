"""Dutch texts for evidence_ui.py ('Effect on organic'), growth_ui.py and campaign_eval_ui.py ('Campaign evaluation')."""

NL = {
    # ── shared small pieces ──────────────────────────────────────────────────
    "n/a": "n.v.t.",
    "{n} pp": "{n} procentpunt",
    "{n}%": "{n}%",
    "none": "geen",
    "Home": "Homepage",
    "Other": "Overig",
    "All markets": "Alle markten",
    "Market": "Markt",
    "Domain": "Domein",
    "Category": "Categorie",
    "Landing page": "Landingspagina",
    "Landing Page": "Landingspagina",
    "Page": "Pagina",
    "Pages": "Pagina's",
    "Links": "Links",
    "# Links": "Aantal links",
    "Type": "Type",
    "Status": "Status",
    "First link": "Eerste link",
    "Clicks": "Klikken",
    "Revenue": "Omzet",
    "Share": "Aandeel",
    "Change": "Verandering",
    "Organic revenue": "Organische omzet",
    "Organic sessions": "Organische sessies",
    "organic revenue": "organische omzet",
    "organic traffic": "organisch verkeer",
    "Pages with links": "Pagina's met links",
    "Pages without links": "Pagina's zonder links",
    "Whole domain": "Hele domein",
    "Referring domains": "Verwijzende domeinen",
    "**DEMO DATA.**": "**DEMODATA.**",

    # ── evidence_ui: verdict box ─────────────────────────────────────────────
    "Verdict · {metric} · campaign since {since}": "Oordeel · {metric} · campagne sinds {since}",
    "Pages with links are growing faster than before the campaign":
        "Pagina's met links groeien sneller dan vóór de campagne",
    "Year-over-year, linked pages went from {before} (before {since}) to {now} "
    "(last 3 months): {pp}. The whole domain: {d_before} → {d_now}.":
        "T.o.v. vorig jaar gingen de pagina's met links van {before} (vóór {since}) naar {now} "
        "(laatste 3 maanden): {pp}. Het hele domein: {d_before} → {d_now}.",
    "No clear change yet on the linked pages": "Nog geen duidelijke verandering op de pagina's met links",
    "Linked pages: {before} → {now} year-over-year. The whole domain: "
    "{d_before} → {d_now}.":
        "Pagina's met links: {before} → {now} t.o.v. vorig jaar. Het hele domein: {d_before} → {d_now}.",
    "Linked pages are not outgrowing their own past yet": "Pagina's met links groeien nog niet sneller dan voorheen",
    "Linked pages: {before} → {now} year-over-year ({pp}). Check the "
    "other causes listed below before drawing conclusions.":
        "Pagina's met links: {before} → {now} t.o.v. vorig jaar ({pp}). Loop eerst de andere oorzaken hieronder na "
        "voordat je conclusies trekt.",
    "Too early to judge": "Te vroeg om te beoordelen",
    "The first links date from {since}; only {n} complete month(s) have passed. Links need "
    "about {min}+ months, commercial terms often 6–12.":
        "De eerste links zijn van {since}, pas {n} volledige maand(en) geleden. Links hebben "
        "ongeveer {min} maanden of meer nodig, commerciële zoektermen vaak 6 tot 12.",
    "Not enough history on the linked pages": "Te weinig historie op de pagina's met links",
    "These pages had little or no organic traffic a year ago, so a year-over-year comparison is not possible. "
    "See the page table: new pages are shown by their current level.":
        "Deze pagina's hadden een jaar geleden weinig of geen organisch verkeer. Een vergelijking met vorig jaar kan "
        "daardoor niet. Kijk in de paginatabel: nieuwe pagina's staan er met hun huidige niveau in.",
    "No data": "Geen data",
    "<b>Note:</b> the whole domain improved even more ({da}) than the linked pages ({ga}). That fits with links "
    "lifting the entire site (homepage and category links), but it can also be other causes such as promotions or "
    "seasonality-independent events, so read it as a direction.":
        "<b>Let op:</b> het hele domein verbeterde nog meer ({da}) dan de pagina's met links ({ga}). Dat past bij links "
        "die de hele site optillen (links naar de homepage en categorieën), maar het kan ook andere oorzaken hebben, "
        "zoals acties of gebeurtenissen die los staan van het seizoen. Lees het dus als een richting.",
    "The whole domain changed {da}, so the linked pages stand out from the rest of the site.":
        "Het hele domein veranderde {da}. De pagina's met links doen het dus duidelijk beter dan de rest van de site.",

    # ── evidence_ui: who is in the grey line ─────────────────────────────────
    "commercial page": "commerciële pagina",
    "commercial pages": "commerciële pagina's",
    "blog/content page": "blog- of contentpagina",
    "blog/content pages": "blog- en contentpagina's",
    "homepage": "homepage",
    "homepages": "homepages",
    "**Grey line, pages without links:** the whole site minus the linked pages. In the selected period that is **{n} pages** ({mix}). Median {median} per page.":
        "**Grijze lijn, pagina's zonder links:** de hele site zonder de pagina's met links. In de gekozen periode zijn "
        "dat **{n} pagina's** ({mix}). Mediaan {median} per pagina.",
    "**Pink line, pages with links:** {n} pages ({mix}). Median {median} per page.":
        "**Roze lijn, pagina's met links:** {n} pagina's ({mix}). Mediaan {median} per pagina.",
    "So the grey line is the rest of the site, not a matched control group: the pages differ in size, type "
    "and competition. It is used as a baseline for the same seasons, prices and site changes. Read the lines "
    "for direction: if pink grows faster than grey after the first link, the linked pages outgrow the rest of "
    "the site. Links to the homepage and categories also pass value to unlinked pages, so the gap understates "
    "the effect rather than overstates it.":
        "De grijze lijn is dus de rest van de site, geen vergelijkbare controlegroep: de pagina's verschillen in "
        "omvang, type en concurrentie. De lijn dient als referentie voor dezelfde seizoenen, prijzen en wijzigingen "
        "aan de site. Kijk naar de richting: groeit roze na de eerste link sneller dan grijs, dan groeien de pagina's "
        "met links harder dan de rest van de site. Links naar de homepage en categorieën geven ook waarde door aan "
        "pagina's zonder links. Het verschil onderschat het effect dus eerder dan dat het dit overschat.",

    # ── evidence_ui: site changes ────────────────────────────────────────────
    "date to be confirmed": "datum volgt nog",
    "<b>Site changes in this period</b> (dotted lines in the chart)":
        "<b>Wijzigingen aan de site in deze periode</b> (stippellijnen in de grafiek)",
    "Changes like these usually move organic traffic and revenue on their own, and they probably had a large effect "
    "here, mostly on collection pages, which are also the pages that received links. Read the lines around these "
    "moments with that in mind: a dip or jump there says little about the links themselves.":
        "Zulke wijzigingen verschuiven organisch verkeer en omzet meestal al uit zichzelf. Hier hadden ze waarschijnlijk "
        "een groot effect, vooral op collectiepagina's, en dat zijn ook de pagina's die links kregen. Houd daar rekening "
        "mee bij de lijnen rond deze momenten: een dip of sprong zegt daar weinig over de links zelf.",

    # ── evidence_ui: charts ──────────────────────────────────────────────────
    "first links": "eerste links",
    "data up to %-d %b %Y": "data t/m %-d %b %Y",
    "Domain Rating per market (open circle = first link in that market)":
        "Domain Rating per markt (open cirkel = eerste link in die markt)",
    "Domain authority: Domain Rating and referring domains": "Autoriteit van het domein: Domain Rating en verwijzende domeinen",
    "Ref. domains": "Verw. domeinen",
    "Year-over-year growth of {metric} (rolling 3 months) · {market}":
        "Groei van {metric} t.o.v. vorig jaar (voortschrijdend over 3 maanden) · {market}",
    "Share of {metric} that comes from the pages that received links (rolling 3 months)":
        "Aandeel van de {metric} dat van de pagina's met links komt (voortschrijdend over 3 maanden)",
    "Google organic clicks per month (Search Console)": "Organische klikken uit Google per maand (Search Console)",

    # ── evidence_ui: section ─────────────────────────────────────────────────
    "🏆 Is the organic development better since link building started?":
        "🏆 Gaat het organisch beter sinds de start van de linkbuilding?",
    "Every number compares a period with the <b>same months one year earlier</b>, so seasonality "
    "is out. We look at the pages that received links, at pages that did not, and at the whole domain.":
        "Elk cijfer vergelijkt een periode met <b>dezelfde maanden een jaar eerder</b>. Seizoenseffecten vallen zo weg. "
        "We kijken naar de pagina's die links kregen, naar pagina's zonder links en naar het hele domein.",
    "Measure": "Meetwaarde",
    "Sessions are steadier month to month; revenue is what the business cares about.":
        "Sessies schommelen minder van maand tot maand. Omzet is waar het uiteindelijk om gaat.",
    "💡 Monthly organic revenue per page is not connected yet, so the year-over-year comparison cannot be shown.":
        "💡 De maandelijkse organische omzet per pagina is nog niet gekoppeld. De vergelijking met vorig jaar kunnen we "
        "daardoor nog niet tonen.",
    "💡 Waiting for GA4 (monthly organic revenue per page). The authority view below already works with Ahrefs.":
        "💡 Wachten op GA4 (maandelijkse organische omzet per pagina). De autoriteitsweergave hieronder werkt al met Ahrefs.",
    "Not enough data to compare (needs link dates and at least a year of monthly history).":
        "Te weinig data om te vergelijken (nodig: linkdatums en minimaal een jaar aan maandcijfers).",
    "before campaign: {v}": "vóór de campagne: {v}",
    "no baseline before": "geen vergelijking vooraf",
    "Last 3 complete months versus the same 3 months a year earlier.":
        "De laatste 3 volledige maanden vergeleken met dezelfde 3 maanden een jaar eerder.",
    "These are all other pages of the site with "
    "organic traffic, not a matched control group; see the ⓘ under the chart.":
        "Dit zijn alle andere pagina's van de site met organisch verkeer, geen vergelijkbare controlegroep. "
        "Zie de ⓘ onder de grafiek.",
    "Domain since first links": "Domein sinds de eerste links",
    "was {before}, now {now}": "was {before}, nu {now}",
    "Change in year-over-year growth of the whole domain: now versus the months just before the "
    "first link. Links to the homepage and categories lift the whole site, so this is the "
    "broadest signal. Season, prices and site changes play a part too.":
        "Verandering in de groei t.o.v. vorig jaar van het hele domein: nu vergeleken met de maanden vlak voor de "
        "eerste link. Links naar de homepage en categorieën tillen de hele site op, dus dit is het breedste signaal. "
        "Seizoen, prijzen en wijzigingen aan de site spelen ook mee.",
    "Rough estimate: linked pages versus the trend of pages without links":
        "Ruwe schatting: pagina's met links tegenover de trend van pagina's zonder links",
    "Last 3 months: **{v}**. This is what the linked pages did "
    "minus what they would have done if they had grown exactly like the pages WITHOUT links.":
        "Laatste 3 maanden: **{v}**. Dit is wat de pagina's met links deden, min wat ze hadden gedaan als ze precies "
        "zo waren gegroeid als de pagina's ZONDER links.",
    "Read with care: the pages without links are thousands of small pages that grow from a low base, "
    "while the linked pages are the largest pages with the most competition. Links to the homepage "
    "and categories also lift the unlinked pages. So this number can understate the effect of links.":
        "Lees dit met een slag om de arm: de pagina's zonder links zijn duizenden kleine pagina's die vanaf een laag "
        "niveau groeien, terwijl de pagina's met links de grootste pagina's zijn, met de meeste concurrentie. Links "
        "naar de homepage en categorieën tillen bovendien ook de pagina's zonder links op. Dit cijfer kan het effect "
        "van links dus onderschatten.",
    "ⓘ **Which pages are the grey line (pages without links)?** Hover the question mark.":
        "ⓘ **Welke pagina's vormen de grijze lijn (pagina's zonder links)?** Ga met je muis over het vraagteken.",
    "Yellow band = first 3 months after the first link: too early to expect an effect. If the pink line rises above the "
    "grey one after the dashed line, linked pages are doing better than the rest.":
        "Gele band = de eerste 3 maanden na de eerste link: te vroeg om effect te verwachten. Komt de roze lijn na de "
        "gestreepte lijn boven de grijze uit, dan doen de pagina's met links het beter dan de rest.",
    "Share before the campaign: {a} → now {b}. "
    "Works for new pages too: if the linked pages take a growing share of the site's organic results, they are "
    "doing better than the rest, whatever the season.":
        "Aandeel vóór de campagne: {a} → nu {b}. Werkt ook voor nieuwe pagina's: krijgen de pagina's met links een "
        "groter aandeel in de organische resultaten van de site, dan doen ze het beter dan de rest, in elk seizoen.",

    # ── evidence_ui: by type of page ─────────────────────────────────────────
    "By type of page": "Per type pagina",
    "Homepage and category links also lift the whole domain; commercial pages show "
    "their own development. Pages younger than 3 months are not counted.":
        "Links naar de homepage en categorieën tillen ook het hele domein op. Commerciële pagina's laten hun eigen "
        "ontwikkeling zien. Pagina's jonger dan 3 maanden tellen niet mee.",
    "Pages (old enough)": "Pagina's (oud genoeg)",
    "Pages with baseline": "Pagina's met vergelijking",
    "Accelerating": "Versnelt",
    "Stable": "Stabiel",
    "Slowing": "Vertraagt",
    "Too early": "Te vroeg",
    "No baseline (new page)": "Geen vergelijking (nieuwe pagina)",
    "YoY now (pooled)": "T.o.v. vorig jaar, nu (samen)",
    "YoY before": "T.o.v. vorig jaar, vóór",
    "YoY now": "T.o.v. vorig jaar, nu",
    "Homepage": "Homepage",
    "Content / blog": "Content / blog",
    "Commercial page": "Commerciële pagina",
    "**{n} linked pages had little or no {what} a year ago** "
    "(new or rebuilt pages). A year-over-year comparison is not possible for them; together they delivered "
    "{v} in the last 3 months.":
        "**{n} pagina's met links hadden een jaar geleden weinig of geen {what}** (nieuwe of vernieuwde pagina's). "
        "Een vergelijking met vorig jaar kan voor deze pagina's niet. Samen leverden ze in de laatste 3 maanden {v} op.",
    "📋 All linked pages ({n})": "📋 Alle pagina's met links ({n})",
    "Months since": "Maanden sinds",
    "Last 3 months": "Laatste 3 maanden",

    # ── evidence_ui: whole domain ────────────────────────────────────────────
    "The whole domain: authority and search visibility": "Het hele domein: autoriteit en zichtbaarheid in Google",
    "Links also lift the entire site. Authority and total visibility show that part of the story, "
    "including links to the homepage.":
        "Links tillen ook de hele site op. Autoriteit en totale zichtbaarheid laten dat deel zien, inclusief links "
        "naar de homepage.",
    "**Domain Rating development per market**": "**Ontwikkeling van de Domain Rating per markt**",
    "DR at first link": "DR bij eerste link",
    "DR now": "DR nu",
    "Change in DR": "Verandering in DR",
    "Referring domains at first link": "Verwijzende domeinen bij eerste link",
    "Referring domains now": "Verwijzende domeinen nu",
    "Source: Ahrefs, one point per month, each market has its own domain. Domain Rating is logarithmic: "
    "every next point takes more referring domains than the one before, and links outside this campaign "
    "count too. Details per domain are below.":
        "Bron: Ahrefs, één meetpunt per maand. Elke markt heeft een eigen domein. Domain Rating is logaritmisch: voor "
        "elk volgend punt zijn meer verwijzende domeinen nodig dan voor het vorige, en links buiten deze campagne "
        "tellen ook mee. Details per domein staan hieronder.",
    "{n} since campaign start": "{n} sinds start campagne",
    "Organic traffic (Ahrefs estimate)": "Organisch verkeer (schatting Ahrefs)",
    "Domain Rating moves slowly and on a logarithmic scale, so a small campaign rarely moves it by itself; referring "
    "domains and traffic are the more sensitive signals. Referring domains also grow from links outside this "
    "campaign. Ahrefs numbers are estimates.":
        "Domain Rating beweegt langzaam en op een logaritmische schaal. Een kleine campagne verandert de score zelden "
        "in zijn eentje. Verwijzende domeinen en verkeer reageren sneller. Verwijzende domeinen groeien ook door links "
        "buiten deze campagne. De cijfers van Ahrefs zijn schattingen.",
    "Ahrefs history is not loaded for this domain (use the load button above, once Ahrefs is switched on).":
        "De Ahrefs-historie is voor dit domein niet geladen (gebruik de laadknop hierboven zodra Ahrefs aanstaat).",
    "Search Console history for {market} is not connected yet.":
        "De Search Console-historie voor {market} is nog niet gekoppeld.",
    "🧭 How to read this: what else moves organic results":
        "🧭 Zo lees je dit: wat beïnvloedt organische resultaten nog meer",
    "- **Delay:** links take weeks to months to work; for commercial terms often 6–12 months. Young pages are never counted as a miss.\n"
    "- **Homepage and category links** raise the authority of the whole domain, so the pages *without* links also benefit. That is why "
    "the domain and authority views matter next to the page view.\n"
    "- **Other causes:** competition, technical issues, content, cannibalisation, internal links, page speed, indexability, "
    "Google updates, seasonality and promotions. Use the health check in *Links & health* to rule out the technical ones.\n"
    "- **Not proof:** a better development is a reason to keep investing, a weaker one is a reason to look closer, not to stop.":
        "- **Vertraging:** links hebben weken tot maanden nodig om te werken, bij commerciële zoektermen vaak 6 tot 12 "
        "maanden. Jonge pagina's tellen nooit als misser.\n"
        "- **Links naar de homepage en categorieën** verhogen de autoriteit van het hele domein. Daar profiteren ook de "
        "pagina's *zonder* links van. Daarom zijn de domein- en autoriteitsweergave belangrijk naast de paginaweergave.\n"
        "- **Andere oorzaken:** concurrentie, technische problemen, content, kannibalisatie, interne links, laadsnelheid, "
        "indexeerbaarheid, Google-updates, seizoen en acties. Sluit de technische oorzaken uit met de health check in "
        "*Links en status*.\n"
        "- **Geen bewijs:** een betere ontwikkeling is een reden om te blijven investeren. Een zwakkere is een reden om "
        "beter te kijken, niet om te stoppen.",

    # ── growth_ui ────────────────────────────────────────────────────────────
    "📈 Revenue growth on linked pages": "📈 Omzetgroei op pagina's met links",
    "💡 Revenue history is not connected yet. Once it is, this section shows the monthly "
    "**organic revenue** per landing page, per category and for the whole domain — with the date of every "
    "placed link — and whether linked pages grew faster than the rest of the site.":
        "💡 De omzethistorie is nog niet gekoppeld. Zodra dat zo is, zie je hier de maandelijkse **organische omzet** "
        "per landingspagina, per categorie en voor het hele domein, met de datum van elke geplaatste link. Je ziet dan "
        "ook of pagina's met links sneller groeiden dan de rest van de site.",
    "Compare ± months around first link": "Vergelijk ± maanden rond de eerste link",
    "Average monthly revenue in N months before vs. N months after the first link to a page.":
        "Gemiddelde maandomzet in N maanden vóór en N maanden na de eerste link naar een pagina.",
    "Level": "Niveau",
    "Growth linked pages": "Groei pagina's met links",
    "Not enough months of data before/after the first link yet.": "Nog te weinig maanden data voor en na de eerste link.",
    "Average monthly organic revenue on linked pages: N months after vs. N months before the first link.":
        "Gemiddelde organische maandomzet op pagina's met links: N maanden na vergeleken met N maanden vóór de eerste link.",
    "Growth whole domain": "Groei hele domein",
    "Same months, all landing pages.": "Dezelfde maanden, alle landingspagina's.",
    "Outperformance": "Verschil met domein",
    "Outperformance (pp)": "Verschil met domein (procentpunt)",
    "Linked-page growth minus domain growth (percentage points). A first control for seasonality — "
    "not proof of cause.":
        "Groei van de pagina's met links min de groei van het domein (in procentpunten). Een eerste correctie voor "
        "seizoen, geen bewijs van oorzaak.",
    "Pages with enough history": "Pagina's met genoeg historie",
    "Pages whose first link is at least 2 full months ago. Younger links are 'too early' to judge.":
        "Pagina's waarvan de eerste link minstens 2 volledige maanden oud is. Jongere links zijn nog te vroeg om te "
        "beoordelen.",
    "**Signal per page:** "
    "🟢 {ahead} ahead of domain &nbsp;·&nbsp; "
    "⚪ {inline} in line &nbsp;·&nbsp; "
    "🟠 {behind} behind &nbsp;·&nbsp; "
    "⏳ {early} too early to say":
        "**Signaal per pagina:** "
        "🟢 {ahead} voor op het domein &nbsp;·&nbsp; "
        "⚪ {inline} gelijk op &nbsp;·&nbsp; "
        "🟠 {behind} achter &nbsp;·&nbsp; "
        "⏳ {early} te vroeg om te zeggen",
    "Link spend": "Uitgaven aan links",
    "Monthly organic revenue ({currency}) — dashed lines = links placed":
        "Organische omzet per maand ({currency}). Gestreepte lijnen = geplaatste links",
    "Domain revenue": "Omzet domein",
    "No linked pages with enough revenue history around their first link yet.":
        "Er zijn nog geen pagina's met links met genoeg omzethistorie rond hun eerste link.",
    "Group": "Groep",
    "All linked pages": "Alle pagina's met links",
    "Rev/mo before": "Omzet/mnd vóór",
    "Rev/mo after": "Omzet/mnd na",
    "Growth": "Groei",
    "Domain growth": "Groei domein",
    "Signal": "Signaal",
    "Months after": "Maanden na",
    "Links not live": "Links niet live",
    "Avg DA": "Gem. DA",
    "Ahead of domain": "Voor op domein",
    "In line with domain": "Gelijk met domein",
    "Behind domain": "Achter op domein",
    "Too early / no baseline": "Te vroeg / geen vergelijking",
    "🔎 A page is behind or flat? Check these causes before blaming the links":
        "🔎 Blijft een pagina achter of beweegt die niet? Loop eerst deze oorzaken na voordat je naar de links wijst",
    "Link building works with a delay (weeks to months) and is only one of many factors. For a page that lags:\n"
    "1. **Too early?** Links younger than ~3 months often have not shown their effect yet.\n"
    "2. **Links themselves:** are they live (status 200), dofollow, topically relevant, decent DA? "
    "(columns *Links not live* and *Avg DA* above)\n"
    "3. **Indexability & technique:** is the page indexed, canonical correct, not blocked, fast enough (PageSpeed)?\n"
    "4. **Content:** does the page match search intent and compete with what ranks now?\n"
    "5. **Cannibalisation:** does another page of the site compete for the same keyword?\n"
    "6. **Internal links:** does the page receive enough internal links from strong pages?\n"
    "7. **Competition & seasonality:** did competitors improve, or is demand falling?\n\n"
    "Also remember the other direction: links to a deep page can strengthen the **whole domain** even when that "
    "page itself does not grow — compare with the domain view (spend bars vs. total revenue).":
        "Linkbuilding werkt met vertraging (weken tot maanden) en is maar één van de vele factoren. Voor een pagina die "
        "achterblijft:\n"
        "1. **Te vroeg?** Links jonger dan ongeveer 3 maanden laten hun effect vaak nog niet zien.\n"
        "2. **De links zelf:** staan ze live (status 200), zijn ze dofollow, passen ze bij het onderwerp en is de DA "
        "redelijk? (kolommen *Links niet live* en *Gem. DA* hierboven)\n"
        "3. **Indexeerbaarheid en techniek:** is de pagina geïndexeerd, klopt de canonical, is de pagina niet "
        "geblokkeerd en snel genoeg (PageSpeed)?\n"
        "4. **Content:** sluit de pagina aan op de zoekintentie en kan die op tegen wat nu bovenaan staat?\n"
        "5. **Kannibalisatie:** concurreert een andere pagina van de site op hetzelfde zoekwoord?\n"
        "6. **Interne links:** krijgt de pagina genoeg interne links van sterke pagina's?\n"
        "7. **Concurrentie en seizoen:** zijn concurrenten beter geworden of daalt de vraag?\n\n"
        "Het werkt ook de andere kant op: links naar een diepe pagina kunnen het **hele domein** sterker maken, ook als "
        "die pagina zelf niet groeit. Vergelijk daarom met de domeinweergave (uitgaven als staven naast de totale omzet).",
    "⚠️ A direction, not a proof. Growth after a link does not mean the link caused it, and no growth does not mean "
    "it did nothing. “Ahead / in line / behind” compares a page with the whole domain over the same months "
    "(±10 pp = in line), which only controls for seasonality and site-wide trends. Revenue is organic-search only (GA4).":
        "⚠️ Een richting, geen bewijs. Groei na een link betekent niet dat de link de oorzaak is, en geen groei betekent "
        "niet dat de link niets deed. “Voor / gelijk / achter” vergelijkt een pagina met het hele domein over dezelfde "
        "maanden (±10 procentpunt = gelijk). Dat corrigeert alleen voor seizoen en trends op de hele site. De omzet "
        "komt alleen uit organisch zoekverkeer (GA4).",

    # ── campaign_eval_ui ─────────────────────────────────────────────────────
    "Search Console data is not available yet, so the campaign cannot be evaluated.":
        "De Search Console-data is er nog niet. De campagne kunnen we daardoor nog niet evalueren.",
    "Clicks from Google per month": "Klikken uit Google per maand",
    "Seen in Google per month": "Gezien in Google per maand",
    "impressions": "vertoningen",
    "Non-brand search terms on page 1": "Zoektermen zonder merknaam op pagina 1",
    'terms without "{brand}" in the top 10': 'zoektermen zonder "{brand}" in de top 10',
    "Links live": "Live links",
    "€{n} invested": "€ {n} geïnvesteerd",
    "first link {m}": "eerste link {m}",
    "Campaign evaluation": "Campagne-evaluatie",
    "What the link campaign did for the domain and the focus pages":
        "Wat de linkcampagne deed voor het domein en de focuspagina's",
    "Measured with Google Search Console. Links work together with the launch, content "
    "and seasonality, so this shows direction and size, not proof of cause per link.":
        "Gemeten met Google Search Console. Links werken samen met de lancering, de content en het seizoen. Dit laat "
        "dus richting en omvang zien, geen bewijs van oorzaak per link.",
    "1 · The whole domain": "1 · Het hele domein",
    "Clicks from Google per month (bars) and the number of live links (line).":
        "Klikken uit Google per maand (staven) en het aantal live links (lijn).",
    "Clicks from Google": "Klikken uit Google",
    "Links live (total)": "Live links (totaal)",
    "Seen in Google (impressions)": "Gezien in Google (vertoningen)",
    "From the month marked as capped, Google returned its maximum of 25,000 search terms, so the real "
    "number of page-1 terms is higher than shown.":
        "Vanaf de maand waarin de limiet is bereikt, gaf Google het maximum van 25.000 zoektermen terug. Het echte "
        "aantal zoektermen op pagina 1 ligt dus hoger dan hier staat.",
    "2 · The pages that received links": "2 · De pagina's die links kregen",
    "Per page the search term it is seen for most (without the brand name) and "
    "its average Google position in the month of its first link vs. {m}. Lower is better.":
        "Per pagina de zoekterm waarop die het vaakst gezien wordt (zonder de merknaam) en de gemiddelde positie in "
        "Google in de maand van de eerste link en in {m}. Lager is beter.",
    "Rising": "Stijgt",
    "Falling": "Daalt",
    "Google position": "Positie in Google",
    "page 1": "pagina 1",
    "Spent": "Besteed",
    "Main search term": "Belangrijkste zoekterm",
    "Position then": "Positie toen",
    "Position now": "Positie nu",
    "Verdict": "Oordeel",
    "Clicks then": "Klikken toen",
    "Clicks now": "Klikken nu",
    "Top-10 terms then": "Zoektermen in top 10 toen",
    "Top-10 terms now": "Zoektermen in top 10 nu",
    "Position in month of first link": "Positie in maand van eerste link",
    "Position {m}": "Positie {m}",
    "Page-1 terms then": "Zoektermen op pagina 1 toen",
    "Page-1 terms now": "Zoektermen op pagina 1 nu",
    "3 · Where to build on next": "3 · Waar we op verder bouwen",
    "Pages that are seen often in Google but are not in the top 3 yet. The full "
    "ranking and its reasoning are in the Budget advice tab.":
        "Pagina's die vaak in Google gezien worden maar nog niet in de top 3 staan. De volledige ranglijst met "
        "onderbouwing staat in het tabblad Budgetadvies.",
    "Name": "Naam",
    "Links so far": "Links tot nu toe",
    "Position": "Positie",
    "Impressions (90d)": "Vertoningen (90 dagen)",
    "Share of next budget": "Aandeel van het volgende budget",
    "Avg. position": "Gem. positie",
    "Seen in Google (90d)": "Gezien in Google (90 dagen)",
    "Share (proposal)": "Aandeel (voorstel)",
    "📐 How this is measured": "📐 Zo is dit gemeten",
    "- Clicks and impressions: Google Search Console, whole property, complete months.\n"
    "- Search terms: Google hides rare (anonymised) terms, so term counts and term clicks are lower than the "
    "property total. From 25,000 terms per month Google stops returning more rows.\n"
    "- Average position of the whole site gets 'worse' when the site starts to show up for many more search "
    "terms. That is growth, not decline; the page-1 term count is the better measure.\n"
    "- Per page: the main term is the non-brand term the page was seen for most in the latest month.":
        "- Klikken en vertoningen: Google Search Console, hele property, volledige maanden.\n"
        "- Zoektermen: Google verbergt zeldzame (geanonimiseerde) zoektermen. Aantallen zoektermen en klikken per "
        "zoekterm komen daardoor lager uit dan het totaal van de property. Vanaf 25.000 zoektermen per maand geeft "
        "Google geen extra rijen meer terug.\n"
        "- De gemiddelde positie van de hele site wordt 'slechter' zodra de site op veel meer zoektermen zichtbaar "
        "wordt. Dat is groei, geen daling. Het aantal zoektermen op pagina 1 is de betere maatstaf.\n"
        "- Per pagina: de belangrijkste zoekterm is de zoekterm zonder merknaam waarop de pagina in de laatste maand "
        "het vaakst gezien is.",
}
