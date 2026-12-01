#!/usr/bin/env python3
"""build_pages.py — deterministic generator for The Noble Duck Japanese Sushi & Steakhouse
(Clinton Township, MI — The Mall at Partridge Creek).
Emits public/*.html (8 core pages + 404 + thanks) + sitemap.xml + robots.txt.
Facts-only copy: every claim traces to grounding.json. Unknowns omitted
(no hours, no phone, no menu, no prices — none published by any source).
Design: custom ink/ember Japanese live-fire theme, unique to this site.
Run: python3 build_pages.py
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(HERE, "public")
ORIGIN = "https://the-noble-duck-demo.up.railway.app"
BUILT = "2026-11-30"

SITE = "The Noble Duck"
LONG_NAME = "The Noble Duck Japanese Sushi & Steakhouse"
CITY_LINE = "Clinton Township, Michigan"
MALL = "The Mall at Partridge Creek"
STREET = "36500 Michigan Ave"
SUITE = "Location 152"
CITYST = "Clinton Township, MI 48035"
LAT, LON = 42.625790, -82.945875
MAPQ = "The+Mall+at+Partridge+Creek,+Clinton+Township,+MI"
DIRECTIONS = ("https://www.google.com/maps/search/?api=1&query="
              "The+Mall+at+Partridge+Creek+36500+Michigan+Ave+Clinton+Township+MI+48035")
OG = ORIGIN + "/og.png"
CHEF = "Omar Mitchell"
FLAGSHIP = "Table No. 2"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def ld(obj):
    return '<script type="application/ld+json">\n' + json.dumps(obj, indent=2, ensure_ascii=False) + "\n</script>"


REST = {
    "@type": ["Restaurant", "LocalBusiness"],
    "@id": ORIGIN + "/#restaurant",
    "name": LONG_NAME,
    "image": OG,
    "address": {
        "@type": "PostalAddress",
        "streetAddress": f"{MALL}, {SUITE}, {STREET}",
        "addressLocality": "Clinton Township",
        "addressRegion": "MI",
        "postalCode": "48035",
        "addressCountry": "US",
    },
    "geo": {"@type": "GeoCoordinates", "latitude": LAT, "longitude": LON},
    "hasMap": DIRECTIONS,
    "servesCuisine": ["Japanese", "Sushi", "Steakhouse"],
    "url": ORIGIN + "/",
}

FAQ = {
    "@type": "FAQPage",
    "mainEntity": [
        {
            "@type": "Question",
            "name": "When does The Noble Duck open?",
            "acceptedAnswer": {"@type": "Answer", "text": "This holiday season, at The Mall at Partridge Creek in Clinton Township. Hours and the full menu are announced at opening — send us a note and we will answer as soon as we can."},
        },
        {
            "@type": "Question",
            "name": "Where exactly is it inside the mall?",
            "acceptedAnswer": {"@type": "Answer", "text": "Location 152, on the east end of The Mall at Partridge Creek near Cooper's Hawk and Powerhouse Gym, in the space formerly home to Bar Louie Tavern & Grill."},
        },
        {
            "@type": "Question",
            "name": "What kind of food will you serve?",
            "acceptedAnswer": {"@type": "Answer", "text": "Modern Japanese dining: live-fire cooking, sushi built with craftsmanship, prime steaks, premium ingredients, and a craft beverage list."},
        },
        {
            "@type": "Question",
            "name": "Will there be a patio?",
            "acceptedAnswer": {"@type": "Answer", "text": "Yes — an outdoor patio is planned for summer 2027."},
        },
        {
            "@type": "Question",
            "name": "Who is behind The Noble Duck?",
            "acceptedAnswer": {"@type": "Answer", "text": "Chef Omar Mitchell, the creator of Table No. 2 Restaurant in Detroit. This is his new concept at Partridge Creek."},
        },
    ],
}


def crumbs(items):
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": ORIGIN + p}
            for i, (n, p) in enumerate(items)
        ],
    }


def service(name, desc):
    return {
        "@type": "Service",
        "@id": ORIGIN + "/#service",
        "name": name,
        "description": desc,
        "areaServed": {
            "@type": "Place",
            "name": "Clinton Township, Michigan",
        },
        "provider": {"@type": "Restaurant", "name": LONG_NAME, "url": ORIGIN + "/"},
    }


NAV = [
    ("Dining", "/dining"),
    ("Live-Fire", "/live-fire-kitchen"),
    ("Sushi", "/sushi"),
    ("Craft Beverages", "/craft-beverages"),
    ("Opening", "/opening"),
    ("Contact", "/contact"),
]


def nav(current):
    out = ['<header class="site"><div class="wrap">',
           '<a class="brand" href="/"><span class="b1">THE NOBLE DUCK</span><span class="b2">SUSHI · STEAKHOUSE · LIVE FIRE</span></a>',
           '<nav class="main">']
    for name, href in NAV:
        cur = ' aria-current="page"' if href == current else ""
        out.append(f'<a{cur} href="{href}">{name}</a>')
    out.append('<a class="call" href="/contact">Contact us</a>')
    out.append("</nav></div></header>")
    return "".join(out)


def head(title, desc, path, extra_ld=None):
    u = ORIGIN + path
    tags = [
        "<!DOCTYPE html>",
        f"<!-- BUILT-{BUILT} -->",
        '<html lang="en">',
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f"<title>{esc(title)}</title>",
        f'<meta name="description" content="{esc(desc)}">',
        '<meta name="robots" content="noindex, nofollow">',
        f'<link rel="canonical" href="{u}">',
        '<meta property="og:type" content="website">',
        f'<meta property="og:site_name" content="{esc(SITE)}">',
        f'<meta property="og:title" content="{esc(title)}">',
        f'<meta property="og:description" content="{esc(desc)}">',
        f'<meta property="og:url" content="{u}">',
        f'<meta property="og:image" content="{OG}">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{esc(title)}">',
        f'<meta name="twitter:description" content="{esc(desc)}">',
        '<link rel="icon" href="/favicon.svg" type="image/svg+xml">',
        '<link rel="stylesheet" href="/style.css">',
    ]
    if extra_ld:
        tags.append(ld(extra_ld))
    tags.append("</head>")
    return "\n".join(tags)


def footer():
    return "\n".join([
        '<footer class="foot"><div class="wrap">',
        "<div>",
        "<h4>The Noble Duck</h4>",
        f'<p class="fl-line">Japanese Sushi &amp; Steakhouse<br>{MALL} — {SUITE}<br>{STREET}<br>{CITYST}</p>',
        "</div>",
        "<div>",
        "<h4>Pages</h4>",
        "<ul>",
        '<li><a href="/dining">The Dining Experience</a></li>',
        '<li><a href="/live-fire-kitchen">Live-Fire Kitchen</a></li>',
        '<li><a href="/sushi">Sushi Craftsmanship</a></li>',
        '<li><a href="/craft-beverages">Craft Beverages</a></li>',
        '<li><a href="/opening">Opening This Holiday Season</a></li>',
        '<li><a href="/contact">Contact &amp; Directions</a></li>',
        "</ul>",
        "</div>",
        "<div>",
        "<h4>Find Us</h4>",
        "<ul>",
        f'<li><a href="{DIRECTIONS}">Get directions</a></li>',
        f'<li>{MALL}, {SUITE}</li>',
        "<li>East end, near Cooper's Hawk &amp; Powerhouse Gym</li>",
        "</ul>",
        "</div>",
        "</div>",
        f'<div class="footbar">© 2026 {esc(SITE)} · Clinton Township, Michigan · <a href="/privacy">Privacy</a></div>',
        "</footer>",
    ])


def cta(primary="Send us a note", href="/contact", ghost="See the dining experience", ghref="/dining"):
    return (
        f'<div class="ctarow"><a class="btn" href="{href}">{primary}</a>'
        f'<a class="btn ghost" href="{ghref}">{ghost}</a></div>'
    )


def visit_block(with_h="Find us at Partridge Creek"):
    return f"""<section class="visit" id="visit"><div class="wrap"><h2>{with_h}</h2>
<div class="visit-grid">
<div class="nap">
<h3>{esc(SITE)} — Clinton Township</h3>
<div class="row"><b>Address</b>{MALL} — {SUITE}<br>{STREET}, {CITYST}<br><a href="{DIRECTIONS}">Get directions</a></div>
<div class="row"><b>Finding us</b>East end of the mall, near Cooper's Hawk &amp; Powerhouse Gym — the space formerly home to Bar Louie Tavern &amp; Grill.</div>
<div class="row"><b>Opening</b>This holiday season. Outdoor patio planned for summer 2027.</div>
<div class="row"><b>Hours &amp; menu</b>Announced at opening. Send us a note below and we will answer as soon as we can.</div>
</div>
<div class="mapframe"><iframe title="Map — {esc(SITE)}, {esc(MALL)}, {STREET}, {CITYST}" src="https://www.google.com/maps?q={MAPQ}&output=embed" loading="eager"></iframe></div>
</div>
{cta("Ask us anything — send a note", "/contact", "Opening details", "/opening")}
</div></section>"""


def page(title, desc, path, body, current, extra_ld=None, out="index.html"):
    html = head(title, desc, path, extra_ld) + '\n<body>\n<a class="skip" href="#main">Skip to content</a>\n' + nav(current) + '\n<main id="main">\n' + body + "\n</main>\n" + footer() + "\n</body>\n</html>\n"
    open(os.path.join(PUB, out), "w", encoding="utf-8").write(html)


# ---------------- HOME ----------------
home_body = f"""<section class="hero"><div class="wrap">
<p class="kicker">Clinton Township, Michigan · {MALL}</p>
<h1>Fire. Sushi. Prime cuts.</h1>
<p class="lead">{esc(SITE)} is a Japanese sushi and steakhouse from Chef {CHEF} — the creator of Detroit's {FLAGSHIP} Restaurant. Live-fire cooking, premium ingredients, craft beverages, and sushi built with craftsmanship. Opening this holiday season at {MALL}.</p>
{cta()}
<p class="note"><span class="tag">Opening this holiday season</span><span class="tag">{SUITE} · east end of the mall</span><span class="tag">Patio dining planned summer 2027</span></p>
</div></section>
<section class="pillars"><div class="wrap"><h2>Four crafts, one table</h2>
<div class="grid3">
<a class="pcard" href="/live-fire-kitchen"><span class="gl" aria-hidden="true">火</span><h3>Live-fire cooking</h3><p>Premium ingredients finished over open flame — the heart of the kitchen.</p><span class="more">See the fire →</span></a>
<a class="pcard" href="/sushi"><span class="gl" aria-hidden="true">鮨</span><h3>Sushi craftsmanship</h3><p>Sushi treated as its own craft: technique, care, and premium fish.</p><span class="more">See the sushi →</span></a>
<a class="pcard" href="/craft-beverages"><span class="gl" aria-hidden="true">酒</span><h3>Craft beverages</h3><p>A craft beverage list made to sit alongside the fire and the sushi.</p><span class="more">See the bar →</span></a>
</div></div></section>
<section class="chef"><div class="wrap"><h2>The chef behind it</h2>
<div class="chef-grid">
<p class="big">{CHEF} created Detroit's {FLAGSHIP} Restaurant. {esc(SITE)} is his new concept — modern Japanese dining that runs sushi, prime steaks, and live-fire cooking through the same kitchen, at {MALL}.</p>
<ul class="marks"><li>4,831 square feet on location {SUITE}</li><li>Opening this holiday season</li><li>Outdoor patio planned for summer 2027</li></ul>
</div></div></section>
{visit_block()}"""

page(
    "The Noble Duck — Japanese Sushi & Steakhouse, Clinton Township MI",
    f"A Japanese sushi and steakhouse from the creator of Detroit's {FLAGSHIP} — live-fire cooking, premium ingredients, craft beverages, and sushi craftsmanship. Opening this holiday season at {MALL}, Clinton Township, Michigan.",
    "/",
    home_body,
    "/",
    [REST, FAQ, crumbs([("Home", "/")])],
)

# ---------------- DINING HUB ----------------
dining_body = f"""<section class="phero"><div class="wrap">
<p class="kicker">The dining experience</p>
<h1>Everything points at the same table.</h1>
<p class="lead">{esc(SITE)} is modern Japanese dining with premium ingredients, live-fire cooking, craft beverages and sushi craftsmanship. Here is each part of it, and where it stands.</p>
</div></section>
<section class="pillars"><div class="wrap">
<div class="grid3">
<a class="pcard" href="/live-fire-kitchen"><span class="gl" aria-hidden="true">火</span><h3>The live-fire kitchen</h3><p>Open flame, premium ingredients, and a Japanese steakhouse's sense of the grill.</p><span class="more">Live-fire cooking →</span></a>
<a class="pcard" href="/sushi"><span class="gl" aria-hidden="true">鮨</span><h3>The sushi program</h3><p>A craft of its own — technique, repetition, and the best fish the market will part with.</p><span class="more">Sushi craftsmanship →</span></a>
<a class="pcard" href="/craft-beverages"><span class="gl" aria-hidden="true">酒</span><h3>The beverage list</h3><p>Craft beverages for the whole table, from the first pour to the last one after dessert.</p><span class="more">Craft beverages →</span></a>
</div>
<p class="strip">Not sure where to start? The <a href="/opening">opening details</a> cover where, when, and how big — or just <a href="/contact">send us a note</a>.</p>
</div></section>"""

page(
    "The Dining Experience — The Noble Duck, Clinton Township MI",
    f"Live-fire cooking, a sushi program built on craftsmanship, and a craft beverage list — how each part of {esc(SITE)} works. Opening this holiday season at {MALL}, Clinton Township, Michigan.",
    "/dining",
    dining_body,
    "/dining",
    [crumbs([("Home", "/"), ("Dining", "/dining")])],
    "dining.html",
)

# ---------------- LIVE-FIRE ----------------
lf_body = f"""<section class="phero"><div class="wrap">
<p class="kicker">Live-fire cooking</p>
<h1>Most of the answer is fire.</h1>
<p class="lead">{esc(SITE)} is built on live-fire cooking — premium ingredients taken straight over open flame, the way a Japanese steakhouse should do its steaks and the way live-fire kitchens do everything else.</p>
</div></section>
<section class="prose"><div class="wrap">
<p>Open flame does something a flat-top cannot: char, smoke, and a crust you can hear when it lands. Prime cuts, skewers, and vegetables all pass through the same fire, and the kitchen seasons with that fire first.</p>
<p>This is the cooking style the concept was announced with — live-fire cooking at the center of a modern Japanese menu. It sits in the same building as the sushi program, the steaks, and the bar, and all of it comes out of the same kitchen at {MALL}.</p>
{cta("Ask about a booking — send a note", "/contact", "See the sushi program", "/sushi")}
</div></section>"""

page(
    "Live-Fire Cooking — The Noble Duck, Clinton Township MI",
    f"Live-fire cooking is the heart of {esc(SITE)}: prime cuts and premium ingredients finished over open flame at {MALL}, Clinton Township, Michigan.",
    "/live-fire-kitchen",
    lf_body,
    "/live-fire-kitchen",
    [service("Live-fire cooking", "Prime cuts, skewers, and premium ingredients finished over open flame."),
     crumbs([("Home", "/"), ("Dining", "/dining"), ("Live-Fire Kitchen", "/live-fire-kitchen")])],
    "live-fire-kitchen.html",
)

# ---------------- SUSHI ----------------
sushi_body = f"""<section class="phero"><div class="wrap">
<p class="kicker">Sushi craftsmanship</p>
<h1>Sushi, treated as a craft.</h1>
<p class="lead">The name of this restaurant puts sushi first for a reason. {esc(SITE)} runs its sushi program as its own discipline — craftsmanship, technique, and premium fish, kept separate from the fire but plated on the same tables.</p>
</div></section>
<section class="prose"><div class="wrap">
<p>Good sushi is repetition and restraint: the right fish, cut the right way, seasoned just enough. That is the standard the sushi counter is built to hold, with the same premium-ingredient rule the live-fire kitchen works under.</p>
<p>Expect the counter and the fire to share one menu — nigiri and rolls alongside steaks and skewers, at {SUITE}, {MALL}.</p>
{cta("Ask about the counter — send a note", "/contact", "See the fire program", "/live-fire-kitchen")}
</div></section>"""

page(
    "Sushi Craftsmanship — The Noble Duck, Clinton Township MI",
    f"A sushi program built on craftsmanship, technique, and premium fish at {esc(SITE)}, {MALL}, Clinton Township, Michigan.",
    "/sushi",
    sushi_body,
    "/sushi",
    [service("Sushi craftsmanship", "A sushi program built on technique, care, and premium fish."),
     crumbs([("Home", "/"), ("Dining", "/dining"), ("Sushi Craftsmanship", "/sushi")])],
    "sushi.html",
)

# ---------------- CRAFT BEVERAGES ----------------
bev_body = f"""<section class="phero"><div class="wrap">
<p class="kicker">Craft beverages</p>
<h1>A list that works with the fire.</h1>
<p class="lead">{esc(SITE)} announced craft beverages as one of its four pillars — a beverage list made for a long dinner: something alongside raw fish, something beside a prime steak, and something to end the night.</p>
</div></section>
<section class="prose"><div class="wrap">
<p>The bar is not an afterthought bolted onto a kitchen — it is one of the four things this concept was built around, named right next to the sushi and the live-fire cooking. Expect a list made to round out the meal, poured at the same table.</p>
<p>The full beverage list posts with the menu at opening. Send us a note and we will answer whatever you want to ask before then.</p>
{cta("Ask about the bar — send a note", "/contact", "See the dining experience", "/dining")}
</div></section>"""

page(
    "Craft Beverages — The Noble Duck, Clinton Township MI",
    f"Craft beverages are one of the four pillars of {esc(SITE)} — a beverage list made for the whole meal at {MALL}, Clinton Township, Michigan.",
    "/craft-beverages",
    bev_body,
    "/craft-beverages",
    [service("Craft beverages", "A craft beverage list built to sit alongside the sushi and the live-fire menu."),
     crumbs([("Home", "/"), ("Dining", "/dining"), ("Craft Beverages", "/craft-beverages")])],
    "craft-beverages.html",
)

# ---------------- OPENING ----------------
open_body = f"""<section class="phero"><div class="wrap">
<p class="kicker">Opening details</p>
<h1>Opening this holiday season, at Partridge Creek.</h1>
<p class="lead">{esc(SITE)} takes over location {SUITE} on the east end of {MALL} — the {4831:,}-square-foot space formerly home to Bar Louie Tavern &amp; Grill — with an outdoor patio planned for summer 2027.</p>
</div></section>
<section class="odo"><div class="wrap">
<div class="odogrid">
<div class="ocard"><b>Where</b>{MALL} — {SUITE}. East end, near Cooper's Hawk &amp; Powerhouse Gym. {STREET}, {CITYST}. The mall sits at Hall Road (M-59) between Garfield Avenue and Romeo Plank Road.</div>
<div class="ocard"><b>When</b>Opening this holiday season. First-come details — hours, reservations, the grand-opening week — get announced as opening week arrives.</div>
<div class="ocard"><b>What</b>A {4831:,}-square-foot Japanese sushi and steakhouse: live-fire kitchen, sushi counter, prime steaks, and a craft beverage list under one roof.</div>
<div class="ocard"><b>Patio</b>Outdoor patio dining is planned for summer 2027 — fire and sushi outside, at the east end of the mall.</div>
<div class="ocard"><b>The chef</b>{CHEF}, creator of Detroit's {FLAGSHIP} Restaurant, launched this concept. More about him on the <a href="/dining">dining page</a>.</div>
<div class="ocard"><b>Hours &amp; menu</b>Announced at opening — nothing on this site is guessed. For anything you want to know early, <a href="/contact">send us a note</a>.</div>
</div>
</div></section>
{visit_block("The map — location 152, east end")}"""

page(
    "Opening This Holiday Season — The Noble Duck at Partridge Creek, Clinton Township MI",
    f"{esc(SITE)} opens this holiday season at {MALL} location {SUITE} — a {4831:,}-square-foot Japanese sushi and steakhouse with live-fire cooking, with a patio planned for summer 2027.",
    "/opening",
    open_body,
    "/opening",
    [crumbs([("Home", "/"), ("Opening", "/opening")])],
    "opening.html",
)

# ---------------- CONTACT ----------------
contact_body = f"""<section class="phero"><div class="wrap">
<p class="kicker">Contact &amp; directions</p>
<h1>Send us a note.</h1>
<p class="lead">Bookings, the menu, private events, press — anything. Fill this out and it goes straight to the people running {esc(SITE)}. We will answer as soon as we can.</p>
</div></section>
<section class="cgrid"><div class="wrap">
<form class="cform" method="post" action="/contact">
<div class="frow"><label for="f-name">Your name</label><input id="f-name" name="name" type="text" autocomplete="name" maxlength="120" required></div>
<div class="frow"><label for="f-contact">Email or phone</label><input id="f-contact" name="contact" type="text" autocomplete="email" maxlength="160" required></div>
<div class="frow"><label for="f-message">Message</label><textarea id="f-message" name="message" rows="6" maxlength="4000" required></textarea></div>
<input type="hidden" name="hop" value="">
<button class="btn" type="submit">Send note</button>
</form>
<div class="nap">
<h3>{esc(SITE)} — Clinton Township</h3>
<div class="row"><b>Address</b>{MALL} — {SUITE}<br>{STREET}, {CITYST}<br><a href="{DIRECTIONS}">Get directions</a></div>
<div class="row"><b>Finding us</b>East end of the mall, near Cooper's Hawk &amp; Powerhouse Gym — the space formerly home to Bar Louie Tavern &amp; Grill.</div>
<div class="row"><b>Opening</b>This holiday season. Outdoor patio planned for summer 2027.</div>
<div class="row"><b>Hours &amp; menu</b>Announced at opening.</div>
</div>
</div></section>
<section class="mapfull"><div class="wrap"><div class="mapframe"><iframe title="Map — {esc(SITE)}, {esc(MALL)}, {STREET}, {CITYST}" src="https://www.google.com/maps?q={MAPQ}&output=embed" loading="eager"></iframe></div></div></section>"""

page(
    "Contact & Directions — The Noble Duck, Clinton Township MI",
    f"Contact {esc(SITE)} — Japanese sushi and steakhouse at {MALL} location {SUITE}, {STREET}, {CITYST}. Opening this holiday season; send a note about bookings, menus, or events.",
    "/contact",
    contact_body,
    "/contact",
    [crumbs([("Home", "/"), ("Contact", "/contact")])],
    "contact.html",
)

# ---------------- PRIVACY ----------------
priv_body = f"""<section class="phero"><div class="wrap">
<p class="kicker">Privacy</p>
<h1>Short and plain.</h1>
</div></section>
<section class="prose"><div class="wrap">
<p>This site sets no cookies of its own and runs no tracking scripts. Pages are static files; the only thing you hand over here is what you type into the contact form.</p>
<p><b>The contact form.</b> Your name, your email or phone, and your message are sent by email to the team running {esc(SITE)} and used only to answer you. Nothing is sold, and nothing is added to a mailing list on its own.</p>
<p><b>Directions map.</b> The embedded map on the visit and contact pages is served by Google, which may set its own cookies when you interact with it. Google explains that at <a href="https://policies.google.com/privacy">policies.google.com/privacy</a>.</p>
<p><b>Questions.</b> Use the <a href="/contact">contact form</a> to ask about anything on this page, including removing your message from the team's mailbox.</p>
</div></section>"""

page(
    "Privacy — The Noble Duck, Clinton Township MI",
    f"Privacy, short and plain: {esc(SITE)}'s site sets no cookies, runs no tracking scripts, and uses contact-form notes only to reply.",
    "/privacy",
    priv_body,
    "/privacy",
    [crumbs([("Home", "/"), ("Privacy", "/privacy")])],
    "privacy.html",
)

# ---------------- 404 / THANKS (utility) ----------------
e404_body = """<section class="phero"><div class="wrap">
<p class="kicker">404</p>
<h1>This page isn't on the menu.</h1>
<p class="lead">Whatever you were looking for isn't here. Try one of these instead:</p>
<div class="ctarow"><a class="btn" href="/">Home</a><a class="btn ghost" href="/dining">Dining experience</a><a class="btn ghost" href="/contact">Contact us</a></div>
</div></section>"""

page(
    "Page Not Found — The Noble Duck, Clinton Township MI",
    "The page you were looking for does not exist on this site — jump back to The Noble Duck home, the dining experience, or contact.",
    "/404",
    e404_body,
    "",
    None,
    "404.html",
)

thanks_body = """<section class="phero"><div class="wrap">
<p class="kicker">Received</p>
<h1>Your note is on its way.</h1>
<p class="lead">Thanks for writing — the team running The Noble Duck has it, and will answer as soon as they can. Meanwhile:</p>
<div class="ctarow"><a class="btn" href="/">Back to home</a><a class="btn ghost" href="/opening">Opening details</a></div>
</div></section>"""

page(
    "Thanks — Your Note Was Sent, The Noble Duck",
    "Your contact-form note reached the team running The Noble Duck. We will answer as soon as we can.",
    "/thanks",
    thanks_body,
    "",
    None,
    "thanks.html",
)

# ---------------- sitemap / robots ----------------
core = ["/", "/dining", "/live-fire-kitchen", "/sushi", "/craft-beverages", "/opening", "/contact", "/privacy"]
sm = ['<?xml version="1.0" encoding="UTF-8"?>',
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for pp in core:
    sm.append(f"  <url><loc>{ORIGIN}{pp}</loc><lastmod>{BUILT}</lastmod></url>")
sm.append("</urlset>")
open(os.path.join(PUB, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(sm) + "\n")

robots = f"""User-agent: *
Allow: /
Disallow: /open
Disallow: /pixel.gif
Disallow: /shot/

Sitemap: {ORIGIN}/sitemap.xml
"""
open(os.path.join(PUB, "robots.txt"), "w", encoding="utf-8").write(robots)

print("BUILD OK —", len(os.listdir(PUB)), "files in public/")
