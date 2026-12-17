"""Dutch texts for app.py (header, sidebar, tabs, the Links tab, the page deep-dive, footer).
Key = the exact English text passed to t(); placeholders, HTML, markdown and emoji stay in the Dutch text."""

NL = {
    # ── loading screen, header, footer ──
    "Loading your dashboard": "Je dashboard wordt geladen",
    "Fetching the latest data from the link database, Search Console and Analytics.\nThe first load can take a couple of minutes. After that it is fast.":
        "We halen de nieuwste data op uit de linkdatabase, Search Console en Analytics.\nDe eerste keer laden kan een paar minuten duren. Daarna gaat het snel.",
    "All markets": "Alle markten",
    "All quarters": "Alle kwartalen",
    "All": "Alle",
    "{start} – {end}": "{start} t/m {end}",
    "🧪 Demo data": "🧪 Demodata",
    "🟢 Live · Google Sheets": "🟢 Live · Google Sheets",
    "Updated {date}": "Bijgewerkt op {date}",
    "Artefact — Professional Link Building Intelligence": "Artefact · Linkbuilding in cijfers",
    "👈 Upload your Excel database in the sidebar to get started.": "👈 Upload je Excel-database in de zijbalk om te beginnen.",
    "Client:": "Klant:",

    # ── sidebar: filters ──
    "↩ Other campaign / sign out": "↩ Andere campagne / uitloggen",
    "🔍 Filters": "🔍 Filters",
    "⚙️ Set-up": "⚙️ Instellingen",
    "Year": "Jaar",
    "Quarter": "Kwartaal",
    "Month": "Maand",
    "Campaign": "Campagne",
    "Only links placed in this month (and the spend on them). Combine with Year.":
        "Alleen links die in deze maand zijn geplaatst (en wat daaraan is besteed). Combineer met Jaar.",
    "e.g. Paid linkbuilding": "bijv. Paid linkbuilding",
    "Market": "Markt",
    "Pick one country to see only its links, spend, revenue and effect.":
        "Kies één land om alleen de links, uitgaven, omzet en het effect van dat land te zien.",

    # ── sidebar: set-up (analyst view) ──
    "**📂 Data source**": "**📂 Databron**",
    "Shows the dashboard with SYNTHETIC data — no credentials needed. Never show demo numbers as real results.":
        "Toont het dashboard met VERZONNEN data, zonder inloggegevens. Laat democijfers nooit zien als echte resultaten.",
    "DEMO MODE — all data is synthetic": "DEMOMODUS: alle data is verzonnen",
    "🟢 Google Sheets (live)": "🟢 Google Sheets (live)",
    "Auto-refreshes every 5 minutes": "Ververst automatisch elke 5 minuten",
    "Sheet details": "Details van de sheet",
    "[Open Google Sheet]({url})": "[Google Sheet openen]({url})",
    "🔄 Refresh now": "🔄 Nu verversen",
    "Upload Excel database": "Excel-database uploaden",
    "Excel loaded ✓": "Excel geladen ✓",
    "Using: {file}": "In gebruik: {file}",
    "**🔌 API connections**": "**🔌 API-koppelingen**",
    "Ahrefs API key": "Ahrefs API-sleutel",
    "(connected)": "(gekoppeld)",
    "(no key)": "(geen sleutel)",
    "**📊 Search Console data**": "**📊 Search Console-data**",
    "🟢 Search Console API (configured)": "🟢 Search Console API (ingesteld)",
    "Auto-refreshes every 6 hours — no manual work needed. Shows no data until the service account is granted access in Search Console.":
        "Ververst automatisch elke 6 uur, zonder handwerk. Er verschijnt pas data als het serviceaccount toegang heeft in Search Console.",
    "📎 No API access yet? Upload exports (CSV/ZIP)": "📎 Nog geen API-toegang? Upload exports (CSV/ZIP)",
    "Per market: Performance → Pages → Export (CSV or ZIP, last 3 months). Used only while the API returns no data. Upload all markets together.":
        "Per markt: Prestaties → Pagina's → Exporteren (CSV of ZIP, laatste 3 maanden). Wordt alleen gebruikt zolang de API geen data geeft. Upload alle markten tegelijk.",
    "GSC exports": "GSC-exports",
    "Upload GSC export (Pages CSV)": "GSC-export uploaden (CSV van Pagina's)",
    "In GSC: Performance → Pages → Export as CSV": "In GSC: Prestaties → Pagina's → Exporteren als CSV",
    "🔴 Manual upload (configure the API to automate this)": "🔴 Handmatige upload (stel de API in om dit te automatiseren)",
    "How to connect the API instead?": "Hoe koppel je de API?",
    "1. Enable **Search Console API** in Google Cloud (same project as Sheets)\n2. In Search Console: Settings → Users and permissions → Add user →\n   paste the service account email → Restricted (read-only)\n3. Add the site URL(s) under `gsc_properties` in config.json\n\nOnce set up, this upload disappears and data refreshes automatically.":
        "1. Zet de **Search Console API** aan in Google Cloud (hetzelfde project als Sheets)\n2. In Search Console: Instellingen → Gebruikers en rechten → Gebruiker toevoegen →\n   plak het e-mailadres van het serviceaccount → Beperkt (alleen lezen)\n3. Zet de site-URL('s) onder `gsc_properties` in config.json\n\nDaarna verdwijnt deze upload en ververst de data automatisch.",
    "**💰 Revenue & conversions (GA4)**": "**💰 Omzet en conversies (GA4)**",
    "🟢 Google Analytics 4 (live)": "🟢 Google Analytics 4 (live)",
    "Revenue, conversions & ROI per landing page": "Omzet, conversies en ROI per landingspagina",
    "🔴 GA4 not connected": "🔴 GA4 niet gekoppeld",
    "How to connect GA4?": "Hoe koppel je GA4?",
    "1. Enable **Google Analytics Data API** in Google Cloud (same project as Sheets)\n2. In GA4: Admin → Property Access Management → Add users →\n   paste the service account email → role: Viewer\n3. Add the GA4 Property ID under `ga4.property_id` in config.json":
        "1. Zet de **Google Analytics Data API** aan in Google Cloud (hetzelfde project als Sheets)\n2. In GA4: Beheer → Toegangsbeheer voor property → Gebruikers toevoegen →\n   plak het e-mailadres van het serviceaccount → rol: Kijker\n3. Zet de GA4 Property-ID onder `ga4.property_id` in config.json",
    "📎 Or upload a GA4 export (CSV)": "📎 Of upload een GA4-export (CSV)",
    "Per market: last 90 days, dimensions *Landing page + query string* and *Session default channel group*, metrics *Sessions*, *Key events*, *Total revenue*.":
        "Per markt: laatste 90 dagen, dimensies *Landing page + query string* en *Session default channel group*, statistieken *Sessions*, *Key events* en *Total revenue*.",
    "GA4 export {lang}": "GA4-export {lang}",
    "**🔗 Share this dashboard**": "**🔗 Dit dashboard delen**",
    "📡 How to share with colleagues": "📡 Zo deel je het met collega's",
    "\n    **Same network (office / VPN)**\n    Your colleague opens this URL in their browser:\n    ```\n    http://{local_ip}:8502\n    ```\n    Works as long as you are on the same network.\n\n    ---\n\n    **Outside the network — ngrok (free, temporary)**\n    1. Download [ngrok.com](https://ngrok.com/download)\n    2. Open a new terminal window\n    3. Run: `ngrok http 8502`\n    4. Copy the `https://xxxx.ngrok.io` URL\n    5. Share it — anyone can access it\n\n    ---\n\n    **Always online — Streamlit Cloud (free)**\n    1. Push this project to a GitHub repo (private)\n    2. Go to [share.streamlit.io](https://share.streamlit.io)\n    3. Connect your repo → deploy\n    4. Add your Ahrefs API key under *App settings → Secrets*\n    ":
        "\n    **Zelfde netwerk (kantoor / VPN)**\n    Je collega opent deze URL in de browser:\n    ```\n    http://{local_ip}:8502\n    ```\n    Dit werkt zolang jullie op hetzelfde netwerk zitten.\n\n    ---\n\n    **Buiten het netwerk: ngrok (gratis, tijdelijk)**\n    1. Download [ngrok.com](https://ngrok.com/download)\n    2. Open een nieuw terminalvenster\n    3. Voer uit: `ngrok http 8502`\n    4. Kopieer de URL `https://xxxx.ngrok.io`\n    5. Deel die URL. Iedereen met de link kan erbij\n\n    ---\n\n    **Altijd online: Streamlit Cloud (gratis)**\n    1. Push dit project naar een GitHub-repo (privé)\n    2. Ga naar [share.streamlit.io](https://share.streamlit.io)\n    3. Koppel je repo → deploy\n    4. Zet je Ahrefs API-sleutel onder *App settings → Secrets*\n    ",
    "Client: **{client}**  \nGenerated: {when}": "Klant: **{client}**  \nGemaakt op: {when}",

    # ── connection chips (analyst view) ──
    "Links & costs": "Links en kosten",
    "Ahrefs rankings": "Posities uit Ahrefs",
    "add API key": "voeg een API-sleutel toe",
    "GA4 revenue": "Omzet uit GA4",
    "unlocks real ROI, growth, referral visitors": "nodig voor echte ROI, groei en bezoekers via verwijzingen",
    "unlocks click & position trend": "nodig voor de trend in klikken en posities",

    # ── KPI tiles ──
    "Domains in pipeline": "Voorgestelde domeinen",
    "Domains proposed for link building. Nothing is placed yet.": "Domeinen die zijn voorgesteld voor linkbuilding. Er is nog niets geplaatst.",
    "Proposed budget": "Voorgesteld budget",
    "Sum of the prices in the proposal. Not spent yet: the investment only counts placed links.":
        "Optelsom van de prijzen in het voorstel. Nog niet besteed: de investering telt alleen geplaatste links.",
    "Avg. DR of proposed domains": "Gem. DR van voorgestelde domeinen",
    "Average Ahrefs Domain Rating of the proposed domains.": "Gemiddelde Domain Rating (Ahrefs) van de voorgestelde domeinen.",
    "Approved so far": "Tot nu toe goedgekeurd",
    "Proposed domains marked as approved. No links are placed yet.": "Voorgestelde domeinen die zijn goedgekeurd. Er zijn nog geen links geplaatst.",
    "No links are placed yet, so these figures describe the proposal, not results.":
        "Er zijn nog geen links geplaatst. Deze cijfers gaan dus over het voorstel, niet over resultaten.",
    "Live links placed": "Geplaatste live links",
    "Total number of live backlinks placed in the selected period, across all languages.":
        "Totaal aantal live backlinks dat in de gekozen periode is geplaatst, in alle markten.",
    "Total investment": "Totale investering",
    "Sum of all costs for placed backlinks in the filtered period.": "Alle kosten van de geplaatste backlinks in de gekozen periode bij elkaar.",
    "Avg. DA": "Gem. DA",
    "Domain Authority (DA) is a Moz score (0–100) measuring a domain's authority. A higher DA means more authority and therefore more SEO value for the backlink. This is the average DA of all domains linking to your pages.":
        "Domain Authority (DA) is een score van Moz (0 tot 100) voor de autoriteit van een domein. Hoe hoger de DA, hoe meer autoriteit en dus hoe meer SEO-waarde de backlink heeft. Dit is de gemiddelde DA van alle domeinen die naar jullie pagina's linken.",
    "Dofollow %": "Dofollow %",
    "Dofollow links pass 'link juice' to the target page and are directly valuable for SEO. Nofollow links do not. A higher dofollow percentage is better for organic rankings.":
        "Dofollow-links geven linkwaarde door aan de pagina waar ze naar verwijzen en zijn direct waardevol voor SEO. Nofollow-links doen dat niet. Een hoger aandeel dofollow is beter voor de organische posities.",
    "Organic revenue · {scope} · {period}": "Organische omzet · {scope} · {period}",
    "Organic-search revenue (GA4) of the WHOLE site for the selected market(s) in the period set by the Year / Quarter / Month filters (never beyond yesterday).":
        "Omzet uit organisch zoekverkeer (GA4) van de HELE site voor de gekozen markt(en), in de periode van de filters Jaar / Kwartaal / Maand (nooit later dan gisteren).",
    "…of which on pages with links": "…waarvan op pagina's met links",
    "The part of that revenue landing on pages that received at least one link (all time).":
        "Het deel van die omzet dat binnenkomt op pagina's die ooit minstens één link kregen.",
    "Share from pages with links": "Aandeel van pagina's met links",
    "Pages with links as a share of all organic revenue. See the 'Effect on organic' tab for how this develops.":
        "Pagina's met links als aandeel van alle organische omzet. In het tabblad 'Effect op organisch' zie je hoe dit zich ontwikkelt.",

    # ── tabs ──
    "📊 Campaign evaluation": "📊 Campagne-evaluatie",
    "🧭 Budget advice": "🧭 Budgetadvies",
    "🏆 Effect on organic": "🏆 Effect op organisch",
    "💶 Revenue vs. budget": "💶 Omzet t.o.v. budget",
    "🔎 Search performance": "🔎 Prestaties in Google",
    "📈 Results": "📈 Resultaten",
    "🌍 Reach (referral & mentions)": "🌍 Bereik (referral en vermeldingen)",
    "🔗 Links & health": "🔗 Links en status",
    "🔬 Page deep-dive": "🔬 Pagina in detail",

    # ── texts handed to other sections ──
    "💡 No revenue data yet (waiting for GA4). You can get an **indicative** return based on the Ahrefs traffic estimate of the linked pages. It takes about a minute the first time and uses Ahrefs API units.":
        "💡 Nog geen omzetdata (GA4 is nog niet gekoppeld). Je kunt een **indicatief** rendement laten berekenen op basis van de verkeersschatting van Ahrefs voor de pagina's met links. De eerste keer duurt dat ongeveer een minuut en het kost Ahrefs API-units.",
    "▶ Estimate return from Ahrefs traffic": "▶ Schat het rendement met Ahrefs-verkeer",
    "Estimating organic traffic via Ahrefs...": "Organisch verkeer schatten via Ahrefs...",
    "last 90 days": "laatste 90 dagen",
    "demo data": "demodata",
    "Domain authority and traffic history (Ahrefs)": "Historie van domeinautoriteit en verkeer (Ahrefs)",
    "Competition per keyword: links needed, and URL Rating of the linked pages":
        "Concurrentie per zoekwoord: benodigde links en URL Rating van de pagina's met links",
    "Ahrefs columns for {lang} landing pages": "Ahrefs-kolommen voor de landingspagina's van {lang}",
    "Ahrefs position history ({n} months)": "Positiehistorie uit Ahrefs ({n} maanden)",

    # ── Links tab: overview ──
    "Links to check": "Links om te controleren",
    "All good": "Alles in orde",
    "Nothing placed yet": "Nog niets geplaatst",
    "Number of backlinks returning a non-200 HTTP status code (e.g. 403 or 404). The link may have been removed or blocked. Contact the publisher to resolve this.":
        "Aantal backlinks dat een andere HTTP-statuscode dan 200 geeft (bijvoorbeeld 403 of 404). De link is mogelijk verwijderd of geblokkeerd. Neem contact op met de beheerder van de website om dit op te lossen.",
    "Overview by language": "Overzicht per markt",
    "Links placed per language": "Geplaatste links per markt",
    "No links found for the selected filters.": "Geen links gevonden voor de gekozen filters.",
    "{n} links &nbsp;·&nbsp; avg {avg}/link": "{n} links &nbsp;·&nbsp; gem. {avg} per link",

    # ── Links tab: proposed domains ──
    "🎯 Opportunities pipeline — {lang} ({n})": "🎯 Voorgestelde domeinen: {lang} ({n})",
    "Total in pipeline: **{n}** &nbsp;·&nbsp; Approved: **{m}**": "Totaal voorgesteld: **{n}** &nbsp;·&nbsp; Goedgekeurd: **{m}**",
    "Proposed budget in this list: **{amount}** (not spent yet; the investment above only counts placed links)":
        "Voorgesteld budget in deze lijst: **{amount}** (nog niet besteed, de investering hierboven telt alleen geplaatste links)",

    # ── Links tab: per market ──
    "No live links found for {lang} with the current filters.": "Geen live links gevonden voor {lang} met de huidige filters.",
    "Live links": "Live links",
    "Number of live backlinks placed for {lang} in the selected period.": "Aantal live backlinks dat in de gekozen periode voor {lang} is geplaatst.",
    "Investment": "Investering",
    "Total cost of all placed backlinks for this language.": "Totale kosten van alle geplaatste backlinks voor deze markt.",
    "Average Domain Authority of the domains linking to your pages. Scale: 0–100. Above 40 is good; above 60 is excellent.":
        "Gemiddelde Domain Authority van de domeinen die naar jullie pagina's linken. Schaal: 0 tot 100. Boven 40 is goed, boven 60 is heel goed.",
    "Broken links": "Kapotte links",
    "Links not returning HTTP 200. Check whether they are still live.": "Links die geen HTTP 200 geven. Controleer of ze nog live staan.",
    "Links": "Links",
    "Cost (€)": "Kosten (€)",
    "# Links": "Aantal links",
    "Number of links": "Aantal links",
    "Links & cost per month — {lang}": "Links en kosten per maand: {lang}",
    "Domain Authority distribution — {lang}": "Verdeling Domain Authority: {lang}",
    "Cost per landing page — {lang}": "Kosten per landingspagina: {lang}",
    "Revenue per landing page — {lang} (GA4)": "Omzet per landingspagina: {lang} (GA4)",
    "Revenue (€)": "Omzet (€)",
    "No GA4 revenue data matched to these landing pages yet.": "Voor deze landingspagina's is nog geen omzet uit GA4 gevonden.",
    "Revenue per landing page is not connected yet.": "Omzet per landingspagina is nog niet gekoppeld.",
    "💡 Connect **Google Analytics 4** to see revenue per landing page here — fully automatic once configured, no manual work. See sidebar for setup steps.":
        "💡 Koppel **Google Analytics 4** om hier de omzet per landingspagina te zien. Na het instellen gaat dat automatisch, zonder handwerk. De stappen staan in de zijbalk.",

    # ── Links tab: landing page table ──
    "Landing page performance": "Prestaties per landingspagina",
    "ℹ️ What do these columns mean?": "ℹ️ Wat betekenen deze kolommen?",
    "\n| Column | Description |\n|--------|-------------|\n| **# Links** | Number of backlinks pointing to this landing page |\n| **Total Cost (€)** | Sum of all costs for links to this page |\n| **Avg DA** | Average Domain Authority of linking domains (0–100, higher = better) |\n| **URL Rating** | Ahrefs URL Rating of the landing page itself (0–100): how strong the links to this exact page are. Avg DA is about the sites that link; URL Rating is about the page that receives the links |\n| **Websites linking to page** | Referring domains to this exact page according to Ahrefs (all links, not only ours) |\n| **Top keyword / Ranking keywords / In top 10 / Opportunities** | Search terms the page ranks for (source: Search Console, last 90 days). Opportunities are terms on positions 4–20 that were seen at least 100 times. The full list per page is below the table |\n| **Dofollow** | Number of links passing link authority (valuable for SEO) |\n| **Live (200)** | Number of links returning HTTP 200 — confirmed live and reachable |\n| **Ahrefs Avg. Pos.** | Average organic position across all keywords this page ranks for, right now (source: Ahrefs) |\n| **Ahrefs Traffic** | Estimated monthly organic traffic to this page (source: Ahrefs) |\n| **GSC Position** | Average Google Search position (source: Search Console) |\n| **Revenue (GA4)** | Total revenue attributed to this landing page (source: Google Analytics 4) |\n| **Conversions** | Number of conversions/goal completions on this page (source: GA4) |\n| **Revenue vs. cost** | Revenue divided by link-building cost for this page — above 1.0x means the revenue of the linked page is higher than its link budget (an indication, not proof that the links caused it) |\n\n> **Tip:** Low avg. DA + poor GSC position = more high-quality links needed. High DA + strong position + high revenue vs. cost = campaign is working.\n":
        "\n| Kolom | Uitleg |\n|--------|-------------|\n| **Aantal links** | Aantal backlinks naar deze landingspagina |\n| **Kosten** | Alle kosten van de links naar deze pagina bij elkaar |\n| **Gem. DA** | Gemiddelde Domain Authority van de domeinen die linken (0 tot 100, hoger is beter) |\n| **URL Rating** | URL Rating van Ahrefs voor de landingspagina zelf (0 tot 100): hoe sterk de links naar precies deze pagina zijn. Gem. DA gaat over de sites die linken, URL Rating over de pagina die de links krijgt |\n| **Websites die naar de pagina linken** | Verwijzende domeinen naar precies deze pagina volgens Ahrefs (alle links, niet alleen die van ons) |\n| **Belangrijkste zoekwoord / Aantal zoekwoorden / In top 10 / Kansen** | Zoektermen waarop de pagina wordt gevonden (bron: Search Console, laatste 90 dagen). Kansen zijn zoektermen op positie 4 tot en met 20 die minstens 100 keer zijn vertoond. De volledige lijst per pagina staat onder de tabel |\n| **Dofollow** | Aantal links dat linkwaarde doorgeeft (waardevol voor SEO) |\n| **Live (200)** | Aantal links dat HTTP 200 geeft: live en bereikbaar |\n| **Gem. positie (Ahrefs)** | Gemiddelde organische positie van alle zoekwoorden waarop deze pagina nu wordt gevonden (bron: Ahrefs) |\n| **Verkeer (Ahrefs)** | Geschat organisch verkeer per maand naar deze pagina (bron: Ahrefs) |\n| **Positie (GSC)** | Gemiddelde positie in Google (bron: Search Console) |\n| **Omzet (GA4)** | Totale omzet die aan deze landingspagina is toegeschreven (bron: Google Analytics 4) |\n| **Conversies** | Aantal conversies op deze pagina (bron: GA4) |\n| **Omzet t.o.v. kosten** | Omzet gedeeld door de linkbuildingkosten van deze pagina. Boven 1,0x is de omzet van de pagina hoger dan het linkbudget (een aanwijzing, geen bewijs dat de links dit hebben veroorzaakt) |\n\n> **Tip:** Lage gem. DA en een zwakke positie in GSC: er zijn meer sterke links nodig. Hoge DA, sterke positie en veel omzet t.o.v. kosten: de campagne werkt.\n",
    "Landing Page": "Landingspagina",
    "Landing page": "Landingspagina",
    "Ahrefs URL Rating of the landing page itself (0-100): the strength of the links pointing to this exact page.":
        "URL Rating van Ahrefs voor de landingspagina zelf (0-100): de kracht van de links naar precies deze pagina.",
    "Websites linking to page": "Websites die naar de pagina linken",
    "Referring domains to this exact page according to Ahrefs: all links, not only the ones we placed.":
        "Verwijzende domeinen naar precies deze pagina volgens Ahrefs: alle links, niet alleen de links die wij hebben geplaatst.",
    "Top keyword": "Belangrijkste zoekwoord",
    "The search term this page is seen for most (Search Console, 90 days).":
        "De zoekterm waarop deze pagina het vaakst wordt vertoond (Search Console, 90 dagen).",
    "Ranking keywords": "Aantal zoekwoorden",
    "Search terms this page was shown for at least 10 times in 90 days (Search Console).":
        "Zoektermen waarop deze pagina in 90 dagen minstens 10 keer is vertoond (Search Console).",
    "In top 10": "In top 10",
    "Opportunities (pos. 4-20)": "Kansen (pos. 4-20)",
    "Search terms on positions 4 to 20 that were seen at least 100 times in 90 days. See the list below the table.":
        "Zoektermen op positie 4 tot en met 20 die in 90 dagen minstens 100 keer zijn vertoond. De lijst staat onder de tabel.",
    "Cost": "Kosten",
    "Avg DA": "Gem. DA",
    "GSC Position": "Positie (GSC)",
    "GSC Clicks": "Klikken (GSC)",
    "GSC Impressions": "Vertoningen (GSC)",
    "Sessions (GA4)": "Sessies (GA4)",
    "Ahrefs Avg. Pos.": "Gem. positie (Ahrefs)",
    "Ahrefs Traffic": "Verkeer (Ahrefs)",
    "Revenue (GA4)": "Omzet (GA4)",
    "Conversions": "Conversies",
    "Revenue vs. cost": "Omzet t.o.v. kosten",

    # ── Links tab: keywords per landing page ──
    "Keywords per landing page": "Zoekwoorden per landingspagina",
    "Which search terms a page ranks for in Google (Search Console, last 90 days). Terms on positions 4 to 20 that are seen often are the opportunities: the page is already shown, a higher position brings the clicks.":
        "Op welke zoektermen een pagina in Google wordt gevonden (Search Console, laatste 90 dagen). Zoektermen op positie 4 tot en met 20 die vaak worden vertoond zijn de kansen: de pagina wordt al getoond, een hogere positie levert de klikken op.",
    "{url}  ({n} keywords)": "{url}  ({n} zoekwoorden)",
    "Opportunities only": "Alleen kansen",
    "Only search terms on positions 4 to 20 that were seen at least 100 times.":
        "Alleen zoektermen op positie 4 tot en met 20 die minstens 100 keer zijn vertoond.",
    "{n} opportunities for this page: search terms on positions 4 to 20 that were seen at least {min} times in 90 days.":
        "{n} kansen voor deze pagina: zoektermen op positie 4 tot en met 20 die in 90 dagen minstens {min} keer zijn vertoond.",
    "Keyword": "Zoekwoord",
    "Avg. position": "Gem. positie",
    "Seen in Google (90d)": "Gezien in Google (90 dagen)",
    "Clicks (90d)": "Klikken (90 dagen)",
    "Click rate": "CTR",
    "Where it stands": "Stand",
    # values of the 'Opportunity' column (keyword_model.LABELS), translated where the table is shown
    "": "",
    "In the top 3": "In de top 3",
    "Page 1: push to top 3": "Pagina 1: naar de top 3 brengen",
    "Page 2: close to page 1": "Pagina 2: dicht bij pagina 1",
    "Beyond page 2": "Voorbij pagina 2",

    # ── Links tab: link tables ──
    "📋 All live links — {lang} ({n})": "📋 Alle live links: {lang} ({n})",
    "Date live": "Datum live",
    "Live link": "Live link",
    "Links to": "Linkt naar",
    "Link to": "Link naar",
    "Price": "Prijs",
    "Status": "Status",
    "Domain": "Domein",
    "DA": "DA",
    "DR": "DR",
    "Link Type": "Type link",
    "Anchor text": "Anchortekst",
    "Anchor": "Anchortekst",
    "Target campaign": "Campagne",
    "Topic": "Onderwerp",
    "Proposed month": "Voorgestelde maand",
    "Approved?": "Goedgekeurd?",
    "Language": "Markt",
    "{n} link(s)": "{n} link(s)",
    "did not load normally at the last check.": "niet goed geladen bij de laatste controle.",
    "returned a non-200 status code. Check whether they are still live and contact the publisher if needed.":
        "met een andere statuscode dan 200. Controleer of ze nog live staan en neem zo nodig contact op met de beheerder van de website.",

    # ── page deep-dive (analyst view) ──
    "📈 Impact analysis: ranking over time": "📈 Impactanalyse: positie door de tijd",
    "ℹ️ How does this chart work?": "ℹ️ Hoe werkt deze grafiek?",
    "\n    **Purpose:** Shows whether placed backlinks are actually improving the organic ranking of a landing page.\n\n    **How to read the chart:**\n    - The **blue line** shows the average organic position of the landing page over time (source: Ahrefs).\n      *Higher on the chart = better ranking (position 1 is at the top).*\n    - The **pink dashed lines** mark the exact date a backlink to this page was placed.\n    - The **background colours** indicate ranking quality:\n      - 🟩 Green = Top 3 (excellent)\n      - 🟨 Yellow = Top 10 (good)\n      - 🟧 Orange = Position 11–20 (fair)\n      - 🟥 Red = Outside top 20 (needs improvement)\n\n    **How it works technically:**\n    Ahrefs stores monthly snapshots of all organic rankings.\n    This dashboard fetches those historical snapshots and calculates the average position per month.\n    You can directly see whether a link placed in month X leads to a ranking improvement in month X+1 or X+2.\n\n    **Note:** Link building typically takes 4–12 weeks before its effect becomes visible in rankings.\n    ":
        "\n    **Doel:** laat zien of de geplaatste backlinks de organische positie van een landingspagina echt verbeteren.\n\n    **Zo lees je de grafiek:**\n    - De **blauwe lijn** is de gemiddelde organische positie van de landingspagina door de tijd (bron: Ahrefs).\n      *Hoger in de grafiek = betere positie (positie 1 staat bovenaan).*\n    - De **roze stippellijnen** markeren de datum waarop een backlink naar deze pagina is geplaatst.\n    - De **achtergrondkleuren** laten zien hoe goed de positie is:\n      - 🟩 Groen = top 3 (heel goed)\n      - 🟨 Geel = top 10 (goed)\n      - 🟧 Oranje = positie 11 tot en met 20 (redelijk)\n      - 🟥 Rood = buiten de top 20 (kan beter)\n\n    **Hoe het technisch werkt:**\n    Ahrefs bewaart elke maand een momentopname van alle organische posities.\n    Dit dashboard haalt die momentopnames op en berekent de gemiddelde positie per maand.\n    Zo zie je direct of een link die in maand X is geplaatst in maand X+1 of X+2 een betere positie oplevert.\n\n    **Let op:** het duurt meestal 4 tot 12 weken voordat het effect van linkbuilding zichtbaar wordt in de posities.\n    ",
    "Select a landing page to visualise the ranking impact of placed backlinks.":
        "Kies een landingspagina om te zien wat de geplaatste backlinks met de positie doen.",
    "No landing pages available for analysis yet.": "Er zijn nog geen landingspagina's om te analyseren.",
    "No landing pages available for analysis. Upload the Excel database.":
        "Er zijn geen landingspagina's om te analyseren. Upload de Excel-database.",
    "No landing pages available for {lang}.": "Geen landingspagina's beschikbaar voor {lang}.",
    "Months back": "Maanden terug",
    "No position history for this page yet.": "Voor deze pagina is nog geen positiehistorie.",
    "No historical position data available. Upload a GSC export with the date dimension enabled, or check the Ahrefs API connection.":
        "Geen historische positiedata beschikbaar. Upload een GSC-export met de dimensie Datum aan, of controleer de koppeling met de Ahrefs API.",
    "Top 3": "Top 3",
    "Top 10": "Top 10",
    "Top 20": "Top 20",
    "Outside top 20": "Buiten top 20",
    "Avg. position (Ahrefs)": "Gem. positie (Ahrefs)",
    "<b>%{x|%b %Y}</b><br>Position: %{y:.1f}<extra></extra>": "<b>%{x|%b %Y}</b><br>Positie: %{y:.1f}<extra></extra>",
    "Avg. position (GSC)": "Gem. positie (GSC)",
    "<b>%{x|%d %b %Y}</b><br>GSC position: %{y:.1f}<extra></extra>": "<b>%{x|%d %b %Y}</b><br>Positie in GSC: %{y:.1f}<extra></extra>",
    "Ranking over time: {page}": "Positie door de tijd: {page}",
    "Average organic position": "Gemiddelde organische positie",
    "Date": "Datum",
    "Position start of period": "Positie begin van de periode",
    "Average organic position at the start of the selected period.": "Gemiddelde organische positie aan het begin van de gekozen periode.",
    "Position now": "Positie nu",
    "Current average organic position. Green = improvement vs. start of period.":
        "Huidige gemiddelde organische positie. Groen = verbetering t.o.v. het begin van de periode.",
    "Backlinks built": "Geplaatste backlinks",
    "Number of backlinks placed to this landing page in the visible period.":
        "Aantal backlinks dat in de zichtbare periode naar deze landingspagina is geplaatst.",
    "Avg. DA of placed links": "Gem. DA van geplaatste links",
    "Average Domain Authority of the domains that placed links. Higher DA = more authority transferred to the landing page.":
        "Gemiddelde Domain Authority van de domeinen die de links hebben geplaatst. Hoe hoger de DA, hoe meer autoriteit de landingspagina krijgt.",
    "💡 **Tip:** Upload a GSC export with the date dimension enabled for daily position data. In Search Console: Performance → enable 'Date' → Export CSV.":
        "💡 **Tip:** upload een GSC-export met de dimensie Datum aan voor positiedata per dag. In Search Console: Prestaties → 'Datum' aanzetten → CSV exporteren.",
}
