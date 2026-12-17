"""Dutch texts for the scorecard, revenue vs. budget (roi_model.py, roi_ui.py), rankings, search performance, Ahrefs
status, brand mentions, health check and referral traffic. Key = the exact English text passed to t(), cols(), keys()
or tr_values()."""

NL = {
    # ── scorecard_ui.py ───────────────────────────────────────────────────────
    "🎯 Campaign scorecard — what the signals say so far": "🎯 Campagnescorecard: wat de signalen tot nu toe laten zien",
    "What do we advise for the budget?": "Wat adviseren we voor het budget?",
    " Details in the Budget advice tab.": " De details staan in het tabblad Budgetadvies.",
    "Is the budget visible in revenue?": "Zie je het budget terug in de omzet?",
    "Do we see organic growth?": "Zien we organische groei?",
    "Are rankings getting better?": "Worden de posities beter?",
    "Is the site growing in Google?": "Groeit de site in Google?",
    " (indicative — traffic estimate)": " (indicatief, op basis van een verkeersschatting)",
    "Revenue above budget": "Omzet boven budget",
    "Linked pages bring ≈ {x}x their link budget{ind}. An indication, not proof of cause.":
        "De pagina's met links leveren ≈ {x}x hun linkbudget op{ind}. Een aanwijzing, geen bewijs dat de links de oorzaak zijn.",
    "Around break-even": "Rond break-even",
    "Revenue ≈ {x}x budget{ind}. Direction unclear yet.": "Omzet ≈ {x}x het budget{ind}. De richting is nog niet duidelijk.",
    "Not yet visible": "Nog niet zichtbaar",
    "Revenue ≈ {x}x budget{ind} on the linked pages. Links also lift the whole domain and act with a delay.":
        "Omzet ≈ {x}x het budget{ind} op de pagina's met links. Links versterken ook het hele domein en werken met vertraging.",
    "Not enough data": "Te weinig data",
    "Needs revenue data (or a traffic estimate) and spend.": "Hiervoor zijn omzetdata (of een verkeersschatting) en uitgaven nodig.",
    "Linked pages {g} year-over-year (change vs. before the campaign: {acc} pp); whole domain {d}":
        "Pagina's met links {g} t.o.v. vorig jaar (verschil met vóór de campagne: {acc} procentpunt); hele domein {d}",
    " (before: {b}).": " (daarvoor: {b}).",
    "Growing faster than before": "Groeit sneller dan voorheen",
    "No clear change yet": "Nog geen duidelijke verandering",
    "Not outgrowing the past yet": "Groeit nog niet sneller dan voorheen",
    "Too early to judge": "Te vroeg om te beoordelen",
    "Not enough history": "Te weinig historie",
    "Links need months to work; most linked pages are young or had no traffic a year ago.":
        "Links hebben maanden nodig om te werken. De meeste pagina's met links zijn nieuw of hadden een jaar geleden nog geen verkeer.",
    "Linked pages {g} vs. domain {dg} (same months, around first link).":
        "Pagina's met links {g}, domein {dg} (dezelfde maanden, rond de eerste link).",
    "Linked pages {g}.": "Pagina's met links {g}.",
    "Ahead of the domain": "Voor op het domein",
    "Behind the domain": "Achter op het domein",
    "In line with the domain": "Gelijk op met het domein",
    " Check other causes.": " Kijk ook naar andere oorzaken.",
    "Revenue data pending": "Omzetdata volgt nog",
    "Needs monthly organic revenue per page; it is not connected yet.":
        "Hiervoor is de organische omzet per pagina per maand nodig. Die is nog niet gekoppeld.",
    "Growing": "Groeit",
    "Stable": "Stabiel",
    "Fewer clicks": "Minder klikken",
    "{c} clicks in {m} vs. {c0} in {m0} ({ch}). Search Console, whole site.":
        "{c} klikken in {m}, tegen {c0} in {m0} ({ch}). Search Console, hele site.",
    "More terms on page 1": "Meer zoektermen op pagina 1",
    "Search terms without the brand name in Google's top 10: {a} in {m0} vs. {least}{b} in {m1}. The average position "
    "drops because the site now shows up for far more terms. See Campaign evaluation.":
        "Zoektermen zonder merknaam in de top 10 van Google: {a} in {m0}, tegen {least}{b} in {m1}. De gemiddelde positie "
        "zakt omdat de site nu op veel meer zoektermen wordt vertoond. Zie Campagne-evaluatie.",
    "at least ": "minstens ",
    "Avg. position {a} → {b}": "Gem. positie {a} → {b}",
    "top-10 queries {a} → {b}": "zoektermen in de top 10 {a} → {b}",
    "Ahrefs top-3 keywords {a} → {b}": "zoekwoorden in de top 3 volgens Ahrefs {a} → {b}",
    "Ahrefs traffic estimate {x}": "verkeersschatting van Ahrefs {x}",
    ". Position and top-10 from Search Console, the rest Ahrefs estimates; see the Results tab.":
        ". Positie en top 10 komen uit Search Console, de rest zijn schattingen van Ahrefs. Zie het tabblad Resultaten.",
    ". Measured by Google Search Console; see the Results tab.":
        ". Gemeten door Google Search Console. Zie het tabblad Resultaten.",
    "Improving": "Verbetert",
    "Mixed signals": "Wisselend beeld",
    "Mixed to weaker": "Wisselend tot zwakker",
    "No data yet": "Nog geen data",
    "Needs placed links in the selected market and ranking data.":
        "Hiervoor zijn geplaatste links in de gekozen markt en positiedata nodig.",
    " <br><b>Note:</b> the revenue-vs-budget figure counts 100% of the linked pages revenue, while those "
    "pages are growing slower than the domain. Treat it as an <b>upper bound</b>, not as proof.":
        " <br><b>Let op:</b> het cijfer voor omzet t.o.v. budget telt 100% van de omzet op de pagina's met links mee, terwijl "
        "die pagina's langzamer groeien dan het domein. Lees het als een <b>bovengrens</b>, niet als bewijs.",
    "Read together: <b>{positive} of {known}</b> available signals point the right way. "
    "This is direction, not proof — links work with a delay and rankings and revenue also depend on content, "
    "technique and competition.":
        "Alles bij elkaar: <b>{positive} van de {known}</b> beschikbare signalen wijzen de goede kant op. "
        "Dit is een richting, geen bewijs. Links werken met vertraging, en posities en omzet hangen ook af van content, "
        "techniek en concurrentie.",
    " <b>DEMO DATA.</b>": " <b>DEMODATA.</b>",
    " **DEMO DATA.**": " **DEMODATA.**",

    # ── roi_model.py: budget signal and management summary ────────────────────
    "Low": "Laag",
    "Realistic": "Realistisch",
    "High": "Hoog",
    "NOT ENOUGH DATA": "TE WEINIG DATA",
    "There is not enough measurable spend or organic value in the selected period "
    "to give a responsible budget signal. Revenue or traffic data is not connected yet, or the period is too short.":
        "In de gekozen periode zijn er te weinig meetbare uitgaven of te weinig organische waarde om een verantwoord "
        "budgetsignaal te geven. De omzet- of verkeersdata is nog niet gekoppeld, of de periode is te kort.",
    "SIGNAL: ROOM TO INCREASE": "SIGNAAL: RUIMTE OM TE VERHOGEN",
    "Even the cautious scenario covers the investment ({low}x) and the realistic scenario "
    "is at {base}x. This points towards room to increase budget — to be weighed against "
    "the pages that lag (see below).":
        "Zelfs het voorzichtige scenario dekt de investering ({low}x) en het realistische scenario komt uit op {base}x. "
        "Dat wijst op ruimte om het budget te verhogen. Weeg dat wel af tegen de pagina's die achterblijven (zie hieronder).",
    "SIGNAL: REVIEW BUDGET": "SIGNAAL: BUDGET HERZIEN",
    "The realistic scenario is at {base}x (< {limit}x) on the linked "
    "pages. That does not mean the money was wasted — links also lift the whole domain and "
    "work with a delay — but it is a reason to review where the budget goes.":
        "Het realistische scenario komt uit op {base}x (< {limit}x) op de pagina's met links. Dat betekent niet dat het geld "
        "is weggegooid: links versterken ook het hele domein en werken met vertraging. Het is wel een reden om te bekijken "
        "waar het budget naartoe gaat.",
    "SIGNAL: KEEP BUDGET STEADY": "SIGNAAL: BUDGET GELIJK HOUDEN",
    "The realistic scenario is at {base}x, but the cautious scenario ({low}x) does not "
    "clearly clear the bar for extra spend. Keep the budget and re-evaluate next quarter.":
        "Het realistische scenario komt uit op {base}x, maar het voorzichtige scenario ({low}x) is niet overtuigend genoeg "
        "voor extra uitgaven. Houd het budget gelijk en evalueer volgend kwartaal opnieuw.",
    "# Link building — management summary: {client}": "# Linkbuilding, managementsamenvatting: {client}",
    "Period: {period}": "Periode: {period}",
    "## Advice: {verdict}": "## Advies: {verdict}",
    "Investment in period: {inv}": "Investering in de periode: {inv}",
    "| Scenario | Attribution | Value ({n} mo) | ROI | Net result |":
        "| Scenario | Attributie | Waarde ({n} mnd) | ROI | Nettoresultaat |",
    "GA4 organic revenue on the linked landing pages": "organische omzet uit GA4 op de landingspagina's met links",
    "organic visits x assumed conversion rate x assumed value per conversion (no GA4 revenue available)":
        "organische bezoeken x aangenomen conversieratio x aangenomen waarde per conversie (geen omzet uit GA4 beschikbaar)",
    "Value basis: {basis}.": "Basis voor de waarde: {basis}.",
    "## Data & assumptions": "## Data en aannames",
    "## Disclaimer": "## Disclaimer",
    "These figures are projections based on stated assumptions, not guarantees. Google's ranking "
    "algorithm is a black box and organic results are influenced by many factors besides link building. "
    "Attribution shares are estimates and must be validated with the client.":
        "Deze cijfers zijn prognoses op basis van de genoemde aannames, geen garanties. Het algoritme van Google is een "
        "black box en organische resultaten hangen van veel meer af dan linkbuilding. De attributie-aandelen zijn "
        "schattingen en moeten met de klant worden afgestemd.",

    # ── roi_ui.py ─────────────────────────────────────────────────────────────
    "🎛️ ROI assumptions": "🎛️ ROI-aannames",
    "Placeholders until validated with the client and pillar leads. Change them live to see the effect.":
        "Voorlopige waarden totdat ze zijn afgestemd met de klant en de pillar leads. Pas ze aan en je ziet direct het effect.",
    "Value horizon (months)": "Looptijd van de waarde (maanden)",
    "How many months of value after placement are counted. 12 is conservative.":
        "Hoeveel maanden waarde na plaatsing we meetellen. 12 is voorzichtig.",
    "**Share of organic revenue credited to link building**": "**Aandeel van de organische omzet dat we aan linkbuilding toerekenen**",
    "Of the organic revenue on the linked pages, what share do we assume is due to the links "
    "(rest = content, technique, brand, seasonality)?":
        "Welk deel van de organische omzet op de pagina's met links komt naar onze aanname door de links "
        "(de rest = content, techniek, merk, seizoen)?",
    "Low %": "Laag %",
    "Real. %": "Real. %",
    "High %": "Hoog %",
    "**Only if there is no GA4 revenue** (traffic mode)": "**Alleen als er geen omzet uit GA4 is** (berekening op verkeer)",
    "CR low %": "CR laag %",
    "CR real. %": "CR real. %",
    "CR high %": "CR hoog %",
    "Value per conversion ({sym})": "Waarde per conversie ({sym})",
    "Average order value (webshop) or average lead value (B2B). 0 = no value known: "
    "no indicative return is then calculated from traffic.":
        "Gemiddelde orderwaarde (webshop) of gemiddelde waarde van een lead (B2B). 0 = geen waarde bekend: "
        "er wordt dan geen indicatieve opbrengst uit verkeer berekend.",
    "💼 Business value & budget signal": "💼 Zakelijke waarde en budgetsignaal",
    "Revenue vs. budget · {share} of page revenue counted": "Omzet t.o.v. budget · {share} van de pagina-omzet meegeteld",
    "{label} · {share} credited to links": "{label} · {share} toegerekend aan links",
    "value {v} · net {n}": "waarde {v} · netto {n}",
    "{n} months": "{n} maanden",
    "Investment": "Investering",
    "payback (realistic): {pay}": "terugverdientijd (realistisch): {pay}",
    "Management summary · {client} · {period}": "Managementsamenvatting · {client} · {period}",
    "INDICATIVE · based on traffic estimate": "INDICATIEF · op basis van een verkeersschatting",
    "💡 Connect **GA4** (revenue) or **Search Console** (organic clicks) to show revenue against budget. "
    "Until then the investment is shown but no value can be estimated.":
        "💡 Koppel **GA4** (omzet) of **Search Console** (organische klikken) om de omzet naast het budget te zetten. "
        "Tot die tijd zie je wel de investering, maar kunnen we geen waarde schatten.",
    "measured **GA4 organic revenue** on the linked landing pages":
        "gemeten **organische omzet uit GA4** op de landingspagina's met links",
    "**estimated** from organic visits × assumed conversion rate × assumed value per conversion "
    "(no GA4 revenue available — treat as indicative)":
        "**geschat** uit organische bezoeken × aangenomen conversieratio × aangenomen waarde per conversie "
        "(geen omzet uit GA4 beschikbaar, dus indicatief)",
    "Value basis: {mode}. **How the bar is built:** revenue on the linked pages in {window} "
    "({rev}) × {scale} = projected over {months} months, "
    "set against the investment of the selected links ({inv}).":
        "Basis voor de waarde: {mode}. **Zo is de balk opgebouwd:** omzet op de pagina's met links "
        "({window}: {rev}) × {scale} = doorgerekend naar {months} maanden, "
        "afgezet tegen de investering in de geselecteerde links ({inv}).",
    "Projected revenue, {n} months": "Verwachte omzet, {n} maanden",
    "{label} scenario": "{label} scenario",
    "break-even": "break-even",
    "Investment vs. projected value (revenue on linked pages)": "Investering t.o.v. verwachte waarde (omzet op pagina's met links)",
    "Attribution %{x}<br>Value base %{y}<br>Revenue vs. budget %{z:.2f}x<extra></extra>":
        "Attributie %{x}<br>Waardebasis %{y}<br>Omzet t.o.v. budget %{z:.2f}x<extra></extra>",
    "Sensitivity: revenue vs. budget by attribution & value base (break-even = 1.0x)":
        "Gevoeligheid: omzet t.o.v. budget per attributie en waardebasis (break-even = 1,0x)",
    "Share attributed to link building": "Aandeel toegerekend aan linkbuilding",
    "Measured value ×": "Gemeten waarde ×",
    "GA4 revenue": "Omzet uit GA4",
    "Traffic estimate": "Verkeersschatting",
    "—": "—",
    "**Per market**": "**Per markt**",
    "Budget": "Budget",
    "Basis": "Basis",
    "Revenue vs. budget (cautious)": "Omzet t.o.v. budget (voorzichtig)",
    "Revenue vs. budget (realistic)": "Omzet t.o.v. budget (realistisch)",
    "Revenue vs. budget (optimistic)": "Omzet t.o.v. budget (optimistisch)",
    "Signal": "Signaal",
    "DEMO MODE — all numbers are synthetic.": "DEMOMODUS: alle cijfers zijn verzonnen.",
    "GA4: {ga4}; Search Console: {gsc}.": "GA4: {ga4}; Search Console: {gsc}.",
    "connected": "gekoppeld",
    "not connected": "niet gekoppeld",
    "Value basis: {mode}. Revenue/traffic window: {window} ({days} days), extrapolated to {months} months.":
        "Basis voor de waarde: {mode}. Meetperiode voor omzet en verkeer: {window} ({days} dagen), doorgerekend naar {months} maanden.",
    "revenue": "omzet",
    "traffic": "verkeer",
    "none available": "niet beschikbaar",
    "Share of page revenue counted for link building per scenario (cautious / realistic / optimistic): "
    "{shares}. These are working assumptions.":
        "Aandeel van de pagina-omzet dat we per scenario aan linkbuilding toerekenen (voorzichtig / realistisch / optimistisch): "
        "{shares}. Dit zijn werkaannames.",
    "Attribution shares ({shares}) are PLACEHOLDERS — not yet validated with BWJ, colleagues or pillar leads.":
        "De attributie-aandelen ({shares}) zijn VOORLOPIG: nog niet afgestemd met BWJ, collega's of pillar leads.",
    "Revenue is organic-search only and matched to linked landing pages by URL path; "
    "cross-page halo effects and brand-search lift are not counted (conservative).":
        "De omzet is alleen die uit organisch zoekverkeer en is op URL-pad gekoppeld aan de landingspagina's met links. "
        "Effecten op andere pagina's en extra zoekverkeer op de merknaam tellen niet mee (voorzichtig gerekend).",
    "📐 Assumptions & data quality": "📐 Aannames en datakwaliteit",
    "- Advice rule: increase if realistic ROI ≥ {inc}x **and** low ROI ≥ "
    "{low}x; decrease if realistic ROI < {dec}x; "
    "otherwise maintain. Thresholds are configurable in `config.json → roi.thresholds`.":
        "- Adviesregel: verhogen als de realistische ROI ≥ {inc}x is **en** de lage ROI ≥ "
        "{low}x; verlagen als de realistische ROI < {dec}x is; "
        "anders gelijk houden. De drempels stel je in via `config.json → roi.thresholds`.",
    "🧭 How to read this — steering, not proof": "🧭 Zo lees je dit: om op te sturen, geen bewijs",
    "- **This is decision support.** The signal points a direction; it does not prove that links caused revenue.\n"
    "- **Effects come with a delay.** Links often need weeks to months before rankings and revenue move. A recent "
    "link may simply not have had time to show.\n"
    "- **Pages can fall for reasons unrelated to links:** competition, technical issues (indexability, "
    "PageSpeed), weak content, internal cannibalisation, too few internal links.\n"
    "- **Links also lift the whole domain.** An expensive link to a deep page may not pay back on that page, "
    "yet strengthens the domain — the page-level figure therefore *understates* the total effect. Look at the "
    "domain trend below as well.\n"
    "- **Budget does not need to return 100 %.** Treat revenue vs. budget as a compass: is the direction good, and where "
    "does the money work best?\n"
    "- **“Credited to links” ({shares})** is the share of organic revenue on the linked pages that we "
    "assume is due to link building. ":
        "- **Dit helpt bij het beslissen.** Het signaal geeft een richting aan. Het bewijst niet dat de links de omzet "
        "hebben veroorzaakt.\n"
        "- **Het effect komt met vertraging.** Links hebben vaak weken tot maanden nodig voordat posities en omzet "
        "bewegen. Een recente link heeft misschien gewoon nog geen tijd gehad.\n"
        "- **Pagina's kunnen ook dalen door iets anders dan links:** concurrentie, technische problemen (indexeerbaarheid, "
        "PageSpeed), zwakke content, interne kannibalisatie of te weinig interne links.\n"
        "- **Links versterken ook het hele domein.** Een dure link naar een diepe pagina verdient zich op die pagina "
        "misschien niet terug, maar maakt het domein wel sterker. Het cijfer per pagina *onderschat* daardoor het totale "
        "effect. Kijk daarom ook naar de domeintrend hieronder.\n"
        "- **Het budget hoeft niet voor 100% terug te komen.** Gebruik omzet t.o.v. budget als kompas: klopt de richting, "
        "en waar levert het geld het meeste op?\n"
        "- **\"Toegerekend aan links\" ({shares})** is het deel van de organische omzet op de pagina's met links dat naar "
        "onze aanname door linkbuilding komt. ",
    "It is a working assumption.": "Het is een werkaanname.",
    "It is an assumption to agree with the client and pillar leads.":
        "Het is een aanname die we nog afstemmen met de klant en de pillar leads.",
    "⚠️ <strong>Disclaimer.</strong> These are projections based on stated assumptions, "
    "not guarantees. Google's algorithm is a black box and organic results depend on many factors besides link "
    "building. Use the scenarios as decision support, not as a promise.":
        "⚠️ <strong>Disclaimer.</strong> Dit zijn prognoses op basis van de genoemde aannames, geen garanties. "
        "Het algoritme van Google is een black box en organische resultaten hangen van veel meer af dan linkbuilding. "
        "Gebruik de scenario's als hulp bij het beslissen, niet als belofte.",
    "⬇️ Download management summary (.md)": "⬇️ Managementsamenvatting downloaden (.md)",

    # ── ranking_ui.py ─────────────────────────────────────────────────────────
    "🏁 Rankings of all pages we build links to": "🏁 Posities van alle pagina's waarvoor we links bouwen",
    "All landing pages that received links, per market: are their organic rankings better now than "
    "when we started? Same set of pages at every point in time.":
        "Alle landingspagina's die links hebben gekregen, per markt: staan ze organisch nu beter dan toen we begonnen? "
        "We vergelijken steeds dezelfde set pagina's.",
    "No landing pages with links in the selected data.": "Geen landingspagina's met links in de gekozen data.",
    "ℹ️ What am I looking at? (source and how to read it)": "ℹ️ Waar kijk ik naar? (bron en hoe je het leest)",
    "- **Source: Ahrefs, not GA4 and not Google.** For every landing page that received a link, Ahrefs gives a monthly "
    "snapshot of the keywords it ranks for. We compare the first snapshot in the look-back window with the latest one.\n"
    "- **Keywords ranked / in top 3 (Ahrefs):** how many keywords these pages rank for, and how many of them in positions 1–3.\n"
    "- **Avg. position and queries in top 10 come from Search Console** (measured; lower number = higher up).\n"
    "- **Est. organic traffic:** Ahrefs' *model* (position × search volume × expected click rate). It is **not** measured "
    "visits, so it can differ strongly from GA4.\n"
    "- **Why signals can disagree:** the keyword set changes every month (long-tail keywords appear and disappear), "
    "volumes shift and AI answers take clicks. A page can rank higher on its core keywords while the total keyword count and "
    "the traffic *estimate* fall. That is why a mix is shown as 'Mixed signals' and not as a failure.\n"
    "- **Search Console (second column) is Google's own measured data** for the same pages: average position over "
    "all queries, queries on positions 1–10 and impressions, last complete month versus the first month of the "
    "look-back. Google hides rare queries, so its counts are lower than Ahrefs'; Ahrefs models, Google measures. "
    "Where both point the same way the signal is strong; where they differ, the truth is usually in between.\n"
    "- **What to do with it:** use it as an early, indirect signal. The decisive evidence is revenue (tab *Effect on organic*).":
        "- **Bron: Ahrefs, niet GA4 en niet Google.** Voor elke landingspagina die een link kreeg, geeft Ahrefs per maand "
        "een meting van de zoekwoorden waarop de pagina scoort. We vergelijken de eerste meting in de terugkijkperiode met "
        "de laatste.\n"
        "- **Zoekwoorden met een positie / in de top 3 (Ahrefs):** op hoeveel zoekwoorden deze pagina's scoren, en hoeveel "
        "daarvan op positie 1 t/m 3 staan.\n"
        "- **Gem. positie en zoektermen in de top 10 komen uit Search Console** (gemeten; een lager getal = hoger in Google).\n"
        "- **Geschat organisch verkeer:** een *model* van Ahrefs (positie × zoekvolume × verwachte klikkans). Het zijn "
        "**geen** gemeten bezoeken, dus het kan flink afwijken van GA4.\n"
        "- **Waarom signalen elkaar kunnen tegenspreken:** de set zoekwoorden verandert elke maand (longtail-zoekwoorden "
        "komen en gaan), volumes verschuiven en AI-antwoorden nemen klikken weg. Een pagina kan hoger staan op haar "
        "belangrijkste zoekwoorden terwijl het totale aantal zoekwoorden en de verkeers*schatting* dalen. Daarom tonen we "
        "zo'n mix als 'Wisselend beeld' en niet als een mislukking.\n"
        "- **Search Console (tweede kolom) is de eigen, gemeten data van Google** voor dezelfde pagina's: gemiddelde positie "
        "over alle zoektermen, zoektermen op positie 1 t/m 10 en vertoningen, de laatste volledige maand vergeleken met de "
        "eerste maand van de terugkijkperiode. Google verbergt zeldzame zoektermen, dus de aantallen zijn lager dan bij "
        "Ahrefs. Ahrefs rekent met een model, Google meet. Wijzen beide dezelfde kant op, dan is het signaal sterk. "
        "Verschillen ze, dan ligt de waarheid meestal in het midden.\n"
        "- **Wat doe je ermee:** gebruik het als vroeg, indirect signaal. Het doorslaggevende bewijs is omzet (tabblad "
        "*Effect op organisch*).",
    "Look back (months)": "Terugkijken (maanden)",
    "How far back to compare. The campaign has been running for about six months.":
        "Hoe ver terug we vergelijken. De campagne loopt nu ongeveer zes maanden.",
    "No Ahrefs key: only the Search Console side is shown.": "Geen Ahrefs-sleutel: je ziet alleen de kant van Search Console.",
    "Ahrefs keyword and traffic summary of the linked pages":
        "Het Ahrefs-overzicht van zoekwoorden en verkeer van de pagina's met links",
    "**Ahrefs** · modelled": "**Ahrefs** · modelschatting",
    "Not part of this report yet.": "Zit nog niet in dit rapport.",
    "Not loaded (see the button above).": "Niet geladen (zie de knop hierboven).",
    "No Ahrefs key.": "Geen Ahrefs-sleutel.",
    "Not enough Ahrefs data.": "Te weinig Ahrefs-data.",
    "Keywords ranked": "Zoekwoorden met een positie",
    "Keywords these pages rank for in Google's top 100, per Ahrefs.":
        "Zoekwoorden waarop deze pagina's volgens Ahrefs in de top 100 van Google staan.",
    "Keywords in top 3": "Zoekwoorden in de top 3",
    "Est. organic traffic": "Geschat organisch verkeer",
    "Ahrefs model (position x volume x click rate), not measured visits.":
        "Model van Ahrefs (positie x volume x klikkans), geen gemeten bezoeken.",
    "**Search Console** · measured by Google": "**Search Console** · gemeten door Google",
    "No Search Console access for this market yet.": "Nog geen toegang tot Search Console voor deze markt.",
    "No impressions recorded for these pages in the compared months.":
        "Geen vertoningen gemeten voor deze pagina's in de vergeleken maanden.",
    "Avg. position": "Gem. positie",
    "{d} places": "{d} plaatsen",
    "Impression-weighted average position of these pages over all queries, last complete month "
    "versus the first month of the look-back.":
        "Gemiddelde positie van deze pagina's over alle zoektermen, gewogen naar vertoningen. De laatste volledige maand "
        "vergeleken met de eerste maand van de terugkijkperiode.",
    "Queries in top 10": "Zoektermen in de top 10",
    "Page + search query pairs on positions 1-10. Google hides rare queries, so this is "
    "lower than a keyword tool shows.":
        "Combinaties van pagina en zoekterm op positie 1 t/m 10. Google verbergt zeldzame zoektermen, dus dit aantal is "
        "lager dan in een zoekwoordtool.",
    "Impressions": "Vertoningen",
    "Times these pages were shown in Google results (a measured number).":
        "Hoe vaak deze pagina's in de zoekresultaten van Google zijn vertoond (een gemeten aantal).",
    "📋 All pages we build links to: Ahrefs, first vs. latest snapshot":
        "📋 Alle pagina's waarvoor we links bouwen: Ahrefs, eerste en laatste meting",
    "Market": "Markt",
    "Landing Page": "Landingspagina",
    "Keywords start": "Zoekwoorden start",
    "Keywords now": "Zoekwoorden nu",
    "Top-3 start": "Top 3 start",
    "Top-3 now": "Top 3 nu",
    "Traffic start": "Verkeer start",
    "Traffic now": "Verkeer nu",
    "Change": "Verandering",
    "Traffic change (est.)": "Verandering in verkeer (schatting)",
    "⚠️ A direction, not proof. Rankings also move because of content, technique and competition. Ahrefs figures are "
    "model estimates; Search Console figures are measured by Google but hide rare queries.":
        "⚠️ Een richting, geen bewijs. Posities bewegen ook door content, techniek en concurrentie. De cijfers van Ahrefs "
        "zijn modelschattingen. De cijfers van Search Console zijn door Google gemeten, maar zeldzame zoektermen ontbreken.",

    # ── search_ui.py ──────────────────────────────────────────────────────────
    "🔎 How the site performs in Google": "🔎 Hoe de site presteert in Google",
    "Measured by Google Search Console for the whole site. This is the baseline the "
    "links have to move: more search terms on page 1, more clicks without the brand name.":
        "Gemeten door Google Search Console voor de hele site. Dit is het vertrekpunt dat de links in beweging moeten "
        "brengen: meer zoektermen op pagina 1, meer klikken zonder merknaam.",
    "Search Console data is not available yet.": "De data uit Search Console is nog niet beschikbaar.",
    "Clicks · {m}": "Klikken · {m}",
    "Impressions · {m}": "Vertoningen · {m}",
    "Avg. position · {m}": "Gem. positie · {m}",
    "{ch} vs. month before": "{ch} t.o.v. de maand ervoor",
    "Average over all search terms. It goes UP (worse) when the site starts to show for many new terms "
    "on lower positions, so read it together with impressions.":
        "Gemiddelde over alle zoektermen. Het getal loopt OP (slechter) als de site op veel nieuwe zoektermen met een "
        "lagere positie wordt vertoond. Lees het dus samen met de vertoningen.",
    "Clicks without brand name (90d)": "Klikken zonder merknaam (90 dagen)",
    "Share of clicks from search terms that do not contain {terms}. "
    "This is where link building helps most; brand searches come anyway.":
        "Aandeel van de klikken uit zoektermen waar {terms} niet in voorkomt. "
        "Hier helpt linkbuilding het meest. Zoekopdrachten op de merknaam komen toch wel.",
    "Clicks": "Klikken",
    "Clicks and impressions per month": "Klikken en vertoningen per maand",
    "Average position per month (lower is better)": "Gemiddelde positie per maand (lager is beter)",
    "Complete months only. The current month is added once it is over.":
        "Alleen volledige maanden. De lopende maand komt erbij zodra die voorbij is.",
    "**Which parts of the site get the clicks** (last 90 days)": "**Welke delen van de site de klikken krijgen** (laatste 90 dagen)",
    "Group": "Groep",
    "Pages": "Pagina's",
    "Share of clicks": "Aandeel klikken",
    "Homepage": "Homepage",
    "Category pages": "Categoriepagina's",
    "Product pages": "Productpagina's",
    "Inspiration & advice": "Inspiratie en advies",
    "Blog": "Blog",
    "Services": "Services",
    "Store pages": "Vestigingspagina's",
    "News": "Nieuws",
    "**Top search terms without the brand name** (last 90 days)": "**Belangrijkste zoektermen zonder merknaam** (laatste 90 dagen)",
    "Query": "Zoekterm",
    "Position": "Positie",
    "CTR": "CTR",
    "**Top pages** (last 90 days)": "**Best bezochte pagina's** (laatste 90 dagen)",
    "Page": "Pagina",
    "Avg Position": "Gem. positie",

    # ── ahrefs_ui.py, ahrefs_guard.py, ahrefs_client.py ───────────────────────
    "**Ahrefs is on hold.** No Ahrefs requests are made; only results stored earlier are shown. "
    "Set `AHREFS_ENABLED=1` when credits are available.":
        "**Ahrefs staat uit.** Er gaan geen verzoeken naar Ahrefs. Je ziet alleen eerder opgeslagen resultaten. "
        "Zet `AHREFS_ENABLED=1` zodra er credits beschikbaar zijn.",
    "**Ahrefs paused** for {minutes} min ({reason}).": "**Ahrefs gepauzeerd** voor {minutes} min ({reason}).",
    "**Ahrefs refresh limit.** Data for this client was refreshed on {last}. A refresh "
    "is possible once every {days} days, so the next one can run from "
    "{next}. Stored results are shown; no credits are used.":
        "**Limiet op verversen van Ahrefs.** De data voor deze klant is ververst op {last}. Verversen kan één keer per "
        "{days} dagen, dus de volgende keer kan vanaf {next}. Je ziet de opgeslagen resultaten. Dat kost geen credits.",
    "Last Ahrefs refresh: {last}. After a refresh the next one is possible {days} days later.":
        "Ahrefs voor het laatst ververst: {last}. Na een verversing kan de volgende pas {days} dagen later.",
    "This client, this month: **{used} / {budget} credits** "
    "(requests today: {calls} / {cap}). Fetched results are stored for "
    "{ttl} days and cost nothing again.":
        "Deze klant, deze maand: **{used} / {budget} credits** "
        "(verzoeken vandaag: {calls} / {cap}). Opgehaalde resultaten blijven "
        "{ttl} dagen opgeslagen en kosten in die tijd niets extra.",
    "Whole Ahrefs subscription (all users): {used} / {limit} credits, resets {reset}.":
        "Hele Ahrefs-abonnement (alle gebruikers): {used} / {limit} credits, wordt gereset op {reset}.",
    "{what}: not loaded. ": "{what}: niet geladen. ",
    "Ahrefs is on hold.": "Ahrefs staat uit.",
    "Ahrefs paused ({reason}).": "Ahrefs is gepauzeerd ({reason}).",
    "{what}: not loaded. Ahrefs was refreshed on {last}; to protect credits the next "
    "refresh is possible from {next} (once every {days} days).":
        "{what}: niet geladen. Ahrefs is ververst op {last}. Om credits te sparen kan verversen pas weer vanaf {next} "
        "(één keer per {days} dagen).",
    "{what} needs about {need} credits, but this client has {left} left this month (budget {budget}).":
        "{what} kost ongeveer {need} credits, maar deze klant heeft deze maand nog {left} over (budget {budget}).",
    "{what} needs about {pending} Ahrefs requests, but only {left} are left today "
    "(limit {cap}). Narrow the selection or raise `AHREFS_DAILY_CAP`.":
        "{what} vraagt ongeveer {pending} verzoeken aan Ahrefs, maar vandaag kunnen er nog maar {left} bij "
        "(limiet {cap}). Maak de selectie kleiner of verhoog `AHREFS_DAILY_CAP`.",
    "**{what}** is not loaded. It needs about **{pending} Ahrefs requests = ~{need} credits**; the result is "
    "stored afterwards. After loading, the next refresh for this client is possible in "
    "{days} days.":
        "**{what}** is niet geladen. Dit vraagt ongeveer **{pending} verzoeken aan Ahrefs = ~{need} credits**. Het resultaat "
        "wordt daarna opgeslagen. Na het laden kan deze klant pas over {days} dagen opnieuw worden ververst.",
    "Load from Ahrefs (~{need} credits)": "Laden uit Ahrefs (~{need} credits)",
    "Fetching from Ahrefs…": "Ophalen uit Ahrefs…",
    "Refreshing Ahrefs data…": "Ahrefs-data verversen…",
    "The Ahrefs data could not be refreshed right now. The latest stored data is shown.":
        "De Ahrefs-data kon nu niet worden ververst. Je ziet de laatst opgeslagen data.",
    "Publish Ahrefs data to the online dashboard": "Ahrefs-data naar het online dashboard zetten",
    "The online dashboard never calls Ahrefs. It shows the results stored here. Copy the block below to the "
    "very bottom of the app's secrets on Streamlit Cloud. If there already is an `[ahrefs_snapshots]` block, "
    "keep that heading once and replace only the `{name} = ...` line. Size: {size} KB.":
        "Het online dashboard roept Ahrefs nooit aan. Het toont de resultaten die hier zijn opgeslagen. Kopieer het blok "
        "hieronder helemaal onderaan in de secrets van de app op Streamlit Cloud. Staat er al een blok "
        "`[ahrefs_snapshots]`, laat die kop dan één keer staan en vervang alleen de regel `{name} = ...`. Grootte: {size} KB.",
    "**Ahrefs data**": "**Ahrefs-data**",
    "Last update: {date}": "Laatst bijgewerkt: {date}",
    "↻ Refresh Ahrefs data": "↻ Ahrefs-data verversen",
    "Fetches the newest Ahrefs numbers (Domain Rating, URL Rating, competitors per keyword). "
    "Possible once every {days} days, to limit the use of Ahrefs credits.":
        "Haalt de nieuwste cijfers uit Ahrefs op (Domain Rating, URL Rating, concurrenten per zoekwoord). "
        "Kan één keer per {days} dagen, om het gebruik van Ahrefs-credits te beperken.",
    "A refresh is possible once every {days} days, to limit the use of Ahrefs credits. "
    "Next refresh possible from {date}.":
        "Verversen kan één keer per {days} dagen, om het gebruik van Ahrefs-credits te beperken. "
        "De volgende keer kan vanaf {date}.",
    "Ahrefs is on hold (set AHREFS_ENABLED=1 to switch it on). Only stored results are shown.":
        "Ahrefs staat uit (zet AHREFS_ENABLED=1 om het aan te zetten). Je ziet alleen opgeslagen resultaten.",
    "Ahrefs calls are paused for {minutes} more minutes ({reason}).":
        "Verzoeken aan Ahrefs zijn nog {minutes} minuten gepauzeerd ({reason}).",
    "Ahrefs data for {client} was refreshed on {last}. To protect credits a "
    "refresh is possible once every {days} days; next from {next}. "
    "Stored results are shown.":
        "De Ahrefs-data voor {client} is ververst op {last}. Om credits te sparen kan verversen één keer per {days} dagen. "
        "De volgende keer kan vanaf {next}. Je ziet de opgeslagen resultaten.",
    "Monthly Ahrefs budget of {budget} credits for {client} is used up. "
    "Stored results still work; raise AHREFS_MONTHLY_UNITS to continue.":
        "Het maandbudget van {budget} Ahrefs-credits voor {client} is op. "
        "Opgeslagen resultaten blijven werken. Verhoog AHREFS_MONTHLY_UNITS om verder te gaan.",
    "Daily Ahrefs limit of {cap} requests reached. Stored results still work.":
        "De daglimiet van {cap} verzoeken aan Ahrefs is bereikt. Opgeslagen resultaten blijven werken.",
    "Ahrefs refused the request ({last}: rate limit or out of credits). "
    "All Ahrefs calls are paused for {minutes} minutes.":
        "Ahrefs weigerde het verzoek ({last}: te veel verzoeken of geen credits meer). "
        "Alle verzoeken aan Ahrefs zijn {minutes} minuten gepauzeerd.",
    "Ahrefs request failed ({last})": "Verzoek aan Ahrefs mislukt ({last})",

    # ── citations_ui.py ───────────────────────────────────────────────────────
    "🗣️ Brand mentions (citations without a link)": "🗣️ Merkvermeldingen (vermeldingen zonder link)",
    "No link-type column found in the data (expected 'Backlink/ Brand Mention').":
        "Geen kolom met het linktype gevonden in de data (verwacht: 'Backlink/ Brand Mention').",
    "Brand mentions placed": "Geplaatste merkvermeldingen",
    "Placements where the brand is named on another site without a link. They build brand presence "
    "and are likely to matter for being cited in AI answers (GEO).":
        "Plaatsingen waarbij het merk op een andere site wordt genoemd zonder link. Ze maken het merk zichtbaarder "
        "en tellen waarschijnlijk mee om genoemd te worden in AI-antwoorden (GEO).",
    "Backlinks placed": "Geplaatste backlinks",
    "Backlinks": "Backlinks",
    "Brand mentions": "Merkvermeldingen",
    "No brand mentions placed yet.": "Nog geen merkvermeldingen geplaatst.",
    "No brand mentions registered yet. To show them here, set **Brand Mention** in the column "
    "'Backlink/ Brand Mention' of the Live_links tab when a placement names the brand without a link.":
        "Nog geen merkvermeldingen geregistreerd. Wil je ze hier zien, vul dan **Brand Mention** in de kolom "
        "'Backlink/ Brand Mention' van het tabblad Live_links in als een plaatsing het merk noemt zonder link.",
    "📋 All brand mentions ({n})": "📋 Alle merkvermeldingen ({n})",
    "LL Date": "Datum live",
    "Live Link": "Live link",
    "Domain": "Domein",
    "DA": "DA",
    "Price": "Prijs",
    "Target campaign": "Campagne",
    "Mentions raise brand presence and likely help visibility in AI answers (GEO), but this dashboard counts "
    "placements only — it does not measure AI citations themselves.":
        "Vermeldingen maken het merk zichtbaarder en helpen waarschijnlijk bij de zichtbaarheid in AI-antwoorden (GEO). "
        "Dit dashboard telt alleen de plaatsingen. Het meet niet of AI het merk ook echt noemt.",

    # ── health_ui.py (values come from health_check.py and stay English there) ─
    "🩺 Health check: are the links and pages doing their job?": "🩺 Health check: doen de links en pagina's hun werk?",
    "Free checks that rule out technical reasons when a page does not move: is the landing page reachable and "
    "indexable, and is each placed link still live and followed? Runs only when you press the button.":
        "Gratis controles om technische oorzaken uit te sluiten als een pagina niet beweegt: is de landingspagina bereikbaar "
        "en indexeerbaar, en staat elke geplaatste link nog live en zonder nofollow? Draait alleen als je op de knop klikt.",
    "No placements to check.": "Geen plaatsingen om te controleren.",
    "No placements with a target URL yet.": "Nog geen plaatsingen met een doel-URL.",
    "▶ Run health check ({pages} landing pages + {links} links)": "▶ Health check starten ({pages} landingspagina's + {links} links)",
    "Checking pages and links…": "Pagina's en links controleren…",
    "Landing pages OK": "Landingspagina's in orde",
    "Landing pages with an issue": "Landingspagina's met een probleem",
    "Links OK": "Links in orde",
    "Links missing / dead": "Links weg of dood",
    "Article is gone (HTTP error) or our link is no longer in it.":
        "Het artikel is weg (HTTP-fout) of onze link staat er niet meer in.",
    "⚠️ Landing pages with issues ({n})": "⚠️ Landingspagina's met problemen ({n})",
    "⚠️ Links to follow up ({n})": "⚠️ Links om op te volgen ({n})",
    "Everything checked looks fine technically.": "Alles wat is gecontroleerd ziet er technisch goed uit.",
    "Indicative: some sites block automated requests (shown as errors), and a canonical or redirect is not always "
    "a problem. Use this as a to-do list for follow-up with the publisher or the site team.":
        "Indicatief: sommige sites blokkeren geautomatiseerde verzoeken (die zie je als fout), en een canonical of redirect "
        "is niet altijd een probleem. Gebruik dit als actielijst voor de opvolging met de uitgever of het siteteam.",
    "Status": "Status",
    "Issues": "Problemen",
    "Seconds": "Seconden",
    "Result": "Resultaat",
    "OK": "OK",
    "noindex": "noindex",
    "canonical points elsewhere": "canonical wijst naar een andere URL",
    "redirects": "redirect",
    "slow ({s}s)": "traag ({s}s)",
    "HTTP error": "HTTP-fout",
    "article HTTP {code}": "artikel HTTP {code}",
    "article HTTP error": "artikel geeft een HTTP-fout",
    "link NOT found": "link NIET gevonden",
    "present ({rel})": "aanwezig ({rel})",

    # ── referral_ui.py ────────────────────────────────────────────────────────
    "🔗 Visitors coming through the placed links (referral traffic)": "🔗 Bezoekers die via de geplaatste links komen (referralverkeer)",
    "Period: **{period}**. Counts visitors from sites where a link "
    "was placed at any time, so a link placed later in the year still shows its visitors for the whole period.":
        "Periode: **{period}**. Telt bezoekers van sites waar op enig moment een link is geplaatst. Bij een link die later "
        "in het jaar is geplaatst, zie je dus toch de bezoekers over de hele periode.",
    "💡 Visitor and revenue data is not connected yet. Once it is, this shows how many visitors, and how much revenue, arrive via "
    "the articles where we placed links — per site and per market.":
        "💡 De bezoekers- en omzetdata is nog niet gekoppeld. Zodra dat zo is, zie je hier hoeveel bezoekers en hoeveel omzet "
        "binnenkomen via de artikelen waarin we links hebben geplaatst, per site en per markt.",
    "GA4 has referral traffic, but none from the domains where we placed links (yet).":
        "GA4 laat referralverkeer zien, maar (nog) niet van de domeinen waar we links hebben geplaatst.",
    "Visitors via placed links": "Bezoekers via geplaatste links",
    "GA4 sessions with medium 'referral' from domains where we placed a link ({period}).":
        "Sessies in GA4 met medium 'referral' van domeinen waar we een link hebben geplaatst ({period}).",
    "Revenue from them": "Omzet van deze bezoekers",
    "Conversions": "Conversies",
    "Sites sending visitors": "Sites die bezoekers sturen",
    "Top sites sending visitors (referral sessions)": "Sites die de meeste bezoekers sturen (referralsessies)",
    "📋 Per site": "📋 Per site",
    "Sessions": "Sessies",
    "Revenue": "Omzet",
    "Sessions from placed article": "Sessies vanaf het geplaatste artikel",
    "Placements": "Plaatsingen",
    "Referral visitors are a bonus effect of a link, separate from the SEO effect. GA4 sometimes hides the exact "
    "referring page, so matching is by site; 'from placed article' counts only exact matches.":
        "Referralbezoekers zijn een bijkomend effect van een link, los van het SEO-effect. GA4 verbergt soms de exacte "
        "verwijzende pagina, daarom koppelen we op site. 'Vanaf het geplaatste artikel' telt alleen exacte overeenkomsten.",

    # ── keyword_model.py: LABELS (stay English in the model, translated where a table shows them) ──
    # "Page 1: push to top 3" and the column "Link to" are in app.py's dictionary (i18n_nl/app.py): one source per text.
    "In the top 3": "In de top 3",
    "Page 2: close to page 1": "Pagina 2: dicht bij pagina 1",
    "Beyond page 2": "Voorbij pagina 2",
}
