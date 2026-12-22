"""Builds the TrueLife Stays static website into ./docs.
Edit the PROPERTIES / REVIEWS data below, then run: python3 build.py
"""
import html, json, os
from picks import PICKS

# Live domain. Change to "https://truelifestays.com" when that domain is switched over (also update docs/CNAME).
SITE = "https://truelifehomestays.com"
PHONE1, PHONE2 = "+91 91741 79999", "+91 93470 54979"
TEL1, TEL2 = "+919174179999", "+919347054979"
WA = "919174179999"
EMAIL = "info@truelifestays.com"
BE = "https://bookingengine.stayflexi.com/?hotel_id="
SALESIQ_WC = "siq9c77faabc85d3493cd2fa83118f4a0588b4c38db5779a35acb386da5155073b37f7a8da603fc4b583b277d4fba0278f7"
GOOGLE_TAG = "GTM-WB5XR5C3"  # Google Analytics (admin@truelifehomestays.com)
# "Starting at" prices: Stayflexi direct rate (the Google "Official site" price), before taxes, for 21 Jan 2027, 2 guests. Checked 22 Dec 2026.
PRICES_CHECKED = "22 Nov 2026"
GROUP_BE ="https://bookingengine.stayflexi.com/group-be/?groupId=20002"

PROPERTIES = [
    dict(slug="nexus-suites", name="TrueLife Nexus Suites", city="Tirupati", area="Avilala, Tirupati",
         kind="Hotel suites", badge="Breakfast included", hid=35844, img="nexus", from_price=2600, n=8, card=2,
         short="28 AC hotel rooms with free buffet breakfast and a 24-hour front desk.",
         facts=["28 rooms: Executive and Superior", "Up to 3 guests per room", "Free buffet breakfast, 8–10 AM",
                "80 Mbps WiFi", "AC, lift and parking", "24-hour front desk"],
         body="A modern hotel in Avilala with Executive and Superior rooms. Breakfast is free for every room — a buffet from 8 to 10 AM, served by a partner restaurant (there is no in-house restaurant).",
         addr="98 Tirumala Nagar Road No. 1, Avilala, Tirupati"),
    dict(slug="presidential-suites", name="TrueLife Presidential Suites", city="Tirupati", area="Near Taj Hotel, Tirupati",
         kind="3BHK AC apartments", badge="Airbnb 4.91 · 337 reviews", hid=32487, img="presidential", from_price=4475, n=8, card=2,
         short="Ten 3BHK apartments — three king bedrooms with attached baths, a large hall and a kitchen.",
         facts=["3 bedrooms, each with a king bed and attached bath", "Up to 10 guests · 2400 sq ft", "Hall, kitchen and balcony",
                "Lift and onsite caretaker", "WiFi and Smart TV"],
         body="Ten spacious 3BHK apartments built for families and pilgrim groups. Each bedroom has a king bed and its own bathroom, and the hall sleeps extra guests on floor beds. Cook light meals in the kitchen; coffee, tea and milk are provided.",
         addr="Sanjeevani Nagar, EVM Road, 1st Cross, Thanapalli Cross, Tirupati"),
    dict(slug="majestic-suites", name="TrueLife Majestic Suites", city="Tirupati", area="Padmavathi Puram, Tirupati",
         kind="3BHK AC apartments", badge="Booking.com 9.5 · Traveller Award 2025", hid=26929, img="majestic", from_price=4250, n=8, card=1,
         short="Large 3BHK apartments 0.1 km from the Alipiri flyover, on the way to the temple.",
         facts=["3 bedrooms · up to 10 guests", "2450 sq ft with a large hall", "0.1 km from Alipiri flyover",
                "Modular kitchen", "WiFi, Smart TV, 250+ channels", "Parking"],
         body="Our signature 3BHK apartments, right by the Alipiri flyover on the road to Tirumala, with pure-veg restaurants nearby.",
         addr="8-75, Sai Nivas, 5th Cross Road, Padmavathi Puram, Tirupati"),
    dict(slug="summit-suites", name="TrueLife Summit Suites", city="Tirupati", area="Near Taj Hotel, Tirupati",
         kind="2BHK AC apartments", badge="Airbnb 4.88 · 380 reviews", hid=33441, img="summit", from_price=3875, n=8, card=2,
         short="Premium 2BHK apartments for up to 8 guests, with a modular kitchen and RO water.",
         facts=["2 bedrooms · up to 8 guests", "1800 sq ft", "Modular kitchen, microwave, RO water",
                "WiFi, 55\" Smart TV, 250 channels", "Near PS4 and A2B veg restaurants", "Parking"],
         body="Premium 2BHK apartments in Sanjeevani Nagar, close to the Taj Hotel and popular pure-veg restaurants.",
         addr="Sanjeevani Nagar, 91, EVM Road, 2nd Cross, Thanapalli Cross, Tirupati"),
    dict(slug="comfort-inn", name="TrueLife Comfort Inn", city="Tirupati", area="Padmavathi Puram, Tirupati",
         kind="2BHK AC apartments", badge="Booking.com 9.2 · Traveller Award 2026", hid=24125, img="comfort", from_price=3150, n=8, card=1,
         short="2BHK family apartments near PS4 restaurant, with a direct flyover to Alipiri.",
         facts=["2 bedrooms · up to 6 guests", "1600 sq ft", "Kitchen and dining", "Free coffee and tea",
                "WiFi and Smart TV", "Parking"],
         body="Fully furnished 2BHK family apartments near PS4 pure-veg restaurant, convenient for the railway station, bus stand and the flyover to Alipiri.",
         addr="8-153, 1st Cross Road, Motor Workers Colony, Padmavathi Puram, Tirupati"),
    dict(slug="chinmai-nivas", name="TrueLife Chinmai Nivas", city="Tirupati", area="KSR Nagar, Tirupati",
         kind="2BHK AC apartments", badge="Tirumala mountain view", hid=24116, img="chinmai", from_price=3375, n=8, card=2,
         short="Modern 2BHK homes for families with views of the Tirumala hills.",
         facts=["2 bedrooms · up to 10 guests", "2400 sq ft", "Hall, AC bedrooms, modular kitchen",
                "WiFi, Android TV, 250 channels", "Many restaurants nearby", "Parking"],
         body="Modern 2BHK homes for families, with views of the Tirumala hills and plenty of restaurants nearby.",
         addr="30 Road No. 2, KSR Nagar, Tirupati"),
    dict(slug="bhavya-manor", name="TrueLife Bhavya Manor", city="Tirupati", area="Tirupati",
         kind="2BHK homes with garden", badge="Panoramic hill view", hid=24767, img="bhavya", from_price=3255, n=8, card=2,
         short="2500 sq ft homes with a garden and panoramic views of the Tirumala hills.",
         facts=["2 bedrooms · up to 10 guests", "2500 sq ft with garden", "Large hall, AC bedrooms, kitchen",
                "WiFi and Android TV", "Peaceful location", "Parking"],
         body="Spacious homes with a garden and a panoramic view of the Tirumala hills, in a quiet neighbourhood.",
         addr="Road Number 2, Tirupati"),
    dict(slug="grand-royale", name="TrueLife Grand Royale", city="Tirupati", area="Near Railway Station, Tirupati",
         kind="2BHK AC apartments", badge="Booking.com 9.3 · Traveller Award 2025", hid=20002, img="grandroyale", from_price=4325, n=8, card=2,
         short="Large 2BHK apartments 0.6 km from Tirupati railway station.",
         facts=["2 bedrooms · up to 8 guests", "2000 sq ft", "Modular kitchen",
                "Morning coffee, tea and milk", "WiFi and Smart TV", "Parking"],
         body="Large 2BHK apartments in Royal Nagar, a short walk from the railway station and on the way to the temple.",
         addr="23-10-78/A, 5th Lane, Royal Nagar, Tirupati"),
    dict(slug="avi-residences", name="TrueLife Avi Residences", city="Bengaluru", area="Whitefield, Bengaluru",
         kind="Premium 1BHK apartments", badge="Near Kadugodi Metro", hid=30469, img="avi", from_price=2520, n=8, card=3,
         short="Premium 1BHK apartments in Whitefield, near Kadugodi Metro and ITPL.",
         facts=["1 bedroom · up to 4 guests", "Kitchen", "Fast WiFi and Smart TV", "Power backup",
                "Near Kadugodi Metro and ITPL", "Road parking"],
         body="Comfortable 1BHK apartments in Bengaluru's IT hub, with easy access to the main road, Kadugodi Metro and ITPL.",
         addr="Outer Circle, 4th A Cross, Whitefield, Bengaluru"),
]

REVIEWS = [
    ("The property was amazing, clean, well maintained, and in a great + very accessible location. It helped us to relax with our infant who loved to crawl across the large and spacious living areas. Will definitely recommend for families and with kids also.", "Venkata", "Nov 2026"),
    ("The place was very near the main road but still in a very calm and quiet area. The caretaker was very proactive and helpful. The place was very clean and very well maintained. Value for money. Highly recommended.", "Prasanna", "Nov 2026"),
    ("I had a wonderful stay at this property and can confidently say it's one of the best places to stay in Tirupati. The location is peaceful and quiet, making it perfect for both pilgrims and tourists who want to relax after a long day.", "Venkatesh", "Apr 2026"),
    ("The home was spotless and extremely well-maintained, which made us feel comfortable right away. They even provided milk, which was such a thoughtful touch.", "Toshi, Pune", "Mar 2026"),
    ("Each area was well-maintained, clean, and thoughtfully arranged, making it feel like a true home away from home.", "Akhilesh", "Mar 2026"),
]

e = html.escape
from urllib.parse import quote

def maps(p):
    return "https://www.google.com/maps/search/?api=1&query=" + quote(p["name"] + ", " + p["addr"])

LOGO = '<span class="logo">truel<span class="i">ı</span>fe</span>'


def head(title, desc, path, depth):
    r = "../" * depth
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<script async src="https://www.googletagmanager.com/gtm.js?id={GOOGLE_TAG}"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
</script>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}/{path}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}/{path}">
<meta property="og:image" content="{SITE}/img/share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:site_name" content="TrueLife Stays">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{r}favicon.svg" type="image/svg+xml">
<link rel="icon" href="{r}favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{r}apple-touch-icon.png">
<meta name="theme-color" content="#121212">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}style.css">
</head>
<body>
<div class="tonight"><div class="wrap"><strong>Need a room tonight?</strong> <span>We answer 24/7 —</span> <a href="tel:{TEL1}">Call {PHONE1}</a> · <a href="https://wa.me/{WA}">WhatsApp</a></div></div>
<header class="top">
  <div class="wrap nav">
    <a href="{r}index.html" aria-label="TrueLife Stays home">{LOGO}<span class="tag">apartments | suites</span></a>
    <nav>
      <a href="{r}index.html#stays">Stays</a>
      <a href="{r}index.html#amenities">Amenities</a>
      <a href="{r}index.html#reviews">Reviews</a>
      <a href="{r}index.html#find-us">Find us</a>
      <a href="{r}index.html#contact">Contact</a>
      <a class="btn btn-pink" href="{GROUP_BE}">Book now</a>
    </nav>
  </div>
</header>
"""


def foot(depth):
    r = "../" * depth
    links = "".join(f'<li><a href="{r}stays/{p["slug"]}.html">{e(p["name"].replace("TrueLife ", ""))}</a></li>' for p in PROPERTIES)
    return f"""
<footer class="foot">
  <div class="wrap fgrid">
    <div>{LOGO}<p class="muted">Family apartments and suites in Tirupati and Bengaluru.<br>TrueLife Homestays Private Limited.</p></div>
    <div><h4>Our stays</h4><ul>{links}</ul></div>
    <div><h4>Contact</h4><ul>
      <li><a href="tel:{TEL1}">{PHONE1}</a></li>
      <li><a href="tel:{TEL2}">{PHONE2}</a></li>
      <li><a href="https://wa.me/{WA}">WhatsApp {PHONE1}</a></li>
      <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
    </ul></div>
  </div>
  <div class="wrap legal">© 2026 TrueLife Homestays Private Limited. All rights reserved. · <a href="{r}privacy-policy.html">Privacy Policy</a> · <a href="{r}terms.html">Terms &amp; Conditions</a></div>
</footer>
<a class="wa-float" href="https://wa.me/{WA}" aria-label="Chat on WhatsApp">WhatsApp us</a>
<nav class="mbar" aria-label="Quick actions"><a href="tel:{TEL1}">Call</a><a href="https://wa.me/{WA}">WhatsApp</a><a class="mb-book" href="{GROUP_BE}">Book</a></nav>
<script>
// Count Call / WhatsApp / Booking / Directions clicks as leads in Google Analytics
document.addEventListener('click',function(e){{var a=e.target.closest('a');if(!a||!window.gtag)return;var h=a.href||'',t=null;
if(h.indexOf('tel:')===0)t='call';else if(h.indexOf('wa.me')>-1)t='whatsapp';else if(h.indexOf('stayflexi.com')>-1)t='booking';else if(h.indexOf('google.com/maps')>-1)t='directions';
if(t)gtag('event',t==='directions'?'get_directions':'generate_lead',{{method:t,page:location.pathname,link_text:(a.textContent||'').trim().slice(0,60)}});}});
</script>
<!-- Zoho SalesIQ chat (same widget as the previous Lovable site) -->
<script>window.$zoho=window.$zoho || {{}};$zoho.salesiq=$zoho.salesiq||{{ready:function(){{}}}}</script>
<script id="zsiqscript" src="https://salesiq.zohopublic.in/widget?wc={SALESIQ_WC}" defer></script>
</body>
</html>
"""


def inr(n):
    s = str(int(round(n)))
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        head = ",".join([head[max(0, i-2):i] for i in range(len(head), 0, -2)][::-1])
        s = head + "," + tail
    return "₹" + s


def slides(p, r):
    order = [p['card']] + [i for i in range(1, 9) if i != p['card']][:3]
    caps = PICKS[p['img']]
    return "".join(f'<a href="{r}stays/{p["slug"]}.html"><img src="{r}img/{p["img"]}-{i}.jpg" alt="{e(caps[i-1][1])}" loading="lazy"></a>' for i in order)


def card(p, r=""):
    return f"""<article class="card">
  <div class="cimg"><div class="slides">{slides(p, r)}</div><span class="badge">{e(p['badge'])}</span><span class="swipe">Swipe for photos</span></div>
  <div class="cbody">
    <p class="eyebrow">{e(p['kind'])} · {e(p['area'])}</p>
    <h3><a href="{r}stays/{p['slug']}.html">{e(p['name'].replace('TrueLife ', ''))}</a></h3>
    <p>{e(p['short'])}</p>
    <p class="price">Starting at <strong>{inr(p['from_price'])}</strong> <span>/ night + taxes</span></p>
    <div class="cact"><a class="btn btn-dark" href="{BE}{p['hid']}">Check prices &amp; book</a><a class="link" href="{maps(p)}">Directions</a><a class="link" href="{r}stays/{p['slug']}.html">Details →</a></div>
  </div>
</article>"""


def reviews_block():
    items = "".join(f'<figure class="rev"><blockquote>“{e(t)}”</blockquote><figcaption><strong>{e(n)}</strong> · via Airbnb, {d}</figcaption></figure>' for t, n, d in REVIEWS)
    return f"""<section class="section alt" id="reviews">
  <div class="wrap">
    <p class="eyebrow">Guest reviews</p>
    <h2>What guests say</h2>
    <p class="lead">Real reviews from guests at TrueLife Presidential Suites on Airbnb, rated 4.91 from 337 reviews.</p>
    <div class="revs">{items}</div>
  </div>
</section>"""


def findus_block():
    def col(city):
        rows = "".join(f'<li><div><strong>{e(p["name"].replace("TrueLife ", ""))}</strong><span>{e(p["addr"])}</span></div><a class="link" href="{maps(p)}">Directions →</a></li>' for p in PROPERTIES if p["city"] == city)
        return f'<div><h3>{city}</h3><ul class="flist">{rows}</ul></div>'
    return f"""<section class="section alt" id="find-us">
  <div class="wrap">
    <p class="eyebrow">Find us</p>
    <h2>Our locations</h2>
    <p class="lead">Tap Directions to open Google Maps from where you are. Need help finding us? Call {PHONE1}.</p>
    <div class="fgrid2">{col("Tirupati")}{col("Bengaluru")}</div>
  </div>
</section>"""


def contact_block():
    return f"""<section class="section dark" id="contact">
  <div class="wrap cgrid">
    <div>
      <p class="eyebrow pink">Plan your stay</p>
      <h2>Talk to us directly</h2>
      <p class="lead">Tell us your dates and group size and we will suggest the right property. Our team answers 24/7.</p>
      <ul class="clist">
        <li><span>Call</span><a href="tel:{TEL1}">{PHONE1}</a> · <a href="tel:{TEL2}">{PHONE2}</a></li>
        <li><span>WhatsApp</span><a href="https://wa.me/{WA}">{PHONE1}</a></li>
        <li><span>Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><span>Locations</span>Tirupati · Bengaluru</li>
      </ul>
    </div>
    <form class="enq" id="enq">
      <h3>Send an enquiry on WhatsApp</h3>
      <label>Name<input name="name" required></label>
      <div class="two"><label>Check-in<input name="in" type="date" required></label><label>Check-out<input name="out" type="date" required></label></div>
      <div class="two"><label>Guests<input name="guests" type="number" min="1" value="4" required></label>
      <label>Property<select name="prop"><option>Any — suggest one</option>{''.join(f'<option>{e(p["name"])}</option>' for p in PROPERTIES)}</select></label></div>
      <button class="btn btn-pink" type="submit">Continue in WhatsApp</button>
      <p class="small" id="enq-out"></p>
    </form>
  </div>
</section>
<script>
document.getElementById('enq').addEventListener('submit',function(ev){{ev.preventDefault();var f=ev.target;
var msg='Hello TrueLife, I would like to book.%0AName: '+encodeURIComponent(f.name.value)+'%0ADates: '+f['in'].value+' to '+f.out.value+'%0AGuests: '+f.guests.value+'%0AProperty: '+encodeURIComponent(f.prop.value);
var url='https://wa.me/{WA}?text='+msg;var o=document.getElementById('enq-out');
o.innerHTML='<a class="btn btn-pink" href="'+url+'" target="_blank" rel="noopener">Open WhatsApp to send</a>';}});
</script>"""


AMEN = [("Full kitchen", "Cook light meals with utensils provided (all apartments; not at Nexus Suites)."),
        ("Coffee, tea and milk", "Supplies provided so you can make your own (apartments)."),
        ("Fast WiFi", "Stay connected for work, video calls and streaming."),
        ("Smart TV", "250+ channels for evenings together."),
        ("24/7 service", "Our team is a call away, day and night."),
        ("Parking", "Free parking at Tirupati properties; road parking in Whitefield."),
        ("Clean linens", "Fresh bedsheets and towels for every stay."),
        ("Breakfast", "Free buffet breakfast at Nexus Suites.")]


def index():
    cards = "\n".join(card(p) for p in PROPERTIES)
    amen = "".join(f'<div class="am"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in AMEN)
    out = head("TrueLife Stays — Family apartments & suites in Tirupati and Bengaluru",
               "Spacious 2BHK and 3BHK AC apartments and hotel suites in Tirupati near Alipiri, the railway station and Tirumala, plus 1BHK apartments in Whitefield, Bengaluru. Book direct with TrueLife Stays.",
               "", 0)
    out += f"""
<section class="hero">
  <img src="img/nexus-1.jpg" alt="TrueLife Nexus Suites with the Tirumala hills behind">
  <div class="hero-in wrap">
    <p class="eyebrow pink">TrueLife Stays · Tirupati & Bengaluru</p>
    <h1>Family apartments &amp; suites in Tirupati</h1>
    <p class="lead">Spacious AC apartments and hotel suites near Alipiri, the railway station and the road to Tirumala — with kitchens, fast WiFi and a team that answers 24/7.</p>
    <div class="hact"><a class="btn btn-pink" href="{GROUP_BE}">Check prices &amp; book</a><a class="btn btn-ghost" href="tel:{TEL1}">Call {PHONE1}</a></div>
  </div>
</section>
<section class="stats wrap">
  <div><strong>15+</strong><span>years hosting</span></div>
  <div><strong>9.5</strong><span>on Booking.com</span></div>
  <div><strong>2 lakh+</strong><span>happy guests</span></div>
  <div><strong>10+</strong><span>properties</span></div>
</section>
<section class="walkin wrap">
  <div><p class="eyebrow pink">Arriving without a booking?</p><h2>Rooms tonight, confirmed in minutes</h2>
  <p>Just reached Tirupati by train, bus or car? Call or WhatsApp us with your group size. We will tell you which property has a room free right now and send you the location.</p></div>
  <div class="wact"><a class="btn btn-pink" href="tel:{TEL1}">Call {PHONE1}</a><a class="btn btn-dark" href="https://wa.me/{WA}?text=Hello%20TrueLife%2C%20I%20need%20a%20room%20tonight.%20Guests%3A%20">WhatsApp now</a><a class="btn btn-ghost-dark" href="{GROUP_BE}">Check all prices &amp; book</a></div>
</section>
<section class="section" id="stays">
  <div class="wrap">
    <p class="eyebrow">Our stays</p>
    <h2>Choose your stay</h2>
    <p class="lead">Eight properties in Tirupati and one in Bengaluru. Book online in a minute, or call us for help choosing.</p>
    <div class="cards">{cards}</div>
  </div>
</section>
<section class="section alt" id="amenities">
  <div class="wrap">
    <p class="eyebrow">Amenities</p>
    <h2>Everything a family needs</h2>
    <div class="amens">{amen}</div>
  </div>
</section>
{reviews_block()}
<section class="section" id="host">
  <div class="wrap host">
    <div>
      <p class="eyebrow">Meet your host</p>
      <h2>Chandra Kandra</h2>
      <p>Welcome to TrueLife Stays! I'm Chandra Kandra, and it's my pleasure to be your host during your stay in the beautiful city of Tirupati.</p>
      <p>With years of experience in hospitality, I've dedicated myself to creating a home away from home for all our guests. Our properties are carefully maintained to ensure your comfort and convenience, whether you're visiting for a pilgrimage, business, or leisure.</p>
      <p>I believe that <em>a family that eats together stays together</em>, and that's the spirit we bring to TrueLife Stays. Our team is committed to providing you with 24/7 support. Looking forward to welcoming you!</p>
    </div>
    <img src="img/avi-2.jpg" alt="TrueLife reception" loading="lazy">
  </div>
</section>
{findus_block()}
{contact_block()}
"""
    out += foot(0)
    return out


def prop_page(p):
    caps = PICKS[p["img"]]
    gal = "".join(f'<button class="gimg" data-i="{i-1}"><img src="../img/{p["img"]}-{i}.jpg" alt="{e(caps[i-1][1])}"{"" if i == 1 else " loading=\'lazy\'"}></button>' for i in range(1, 6))
    gal += f'<button class="gall" data-i="0">See all {len(caps)} photos</button>'
    lb = "".join(f'<figure><img src="../img/{p["img"]}-{i}.jpg" alt="{e(c)}" loading="lazy"><figcaption>{i} / {len(caps)} · {e(c)}</figcaption></figure>' for i, (_, c) in enumerate(caps, 1))
    facts = "".join(f"<li>{e(f)}</li>" for f in p["facts"])
    others = "\n".join(card(o, "../") for o in PROPERTIES if o is not p and o["city"] == p["city"])[:0]
    ld = {"@context": "https://schema.org", "@type": "LodgingBusiness", "name": p["name"],
          "address": {"@type": "PostalAddress", "streetAddress": p["addr"], "addressLocality": p["city"], "addressCountry": "IN"},
          "telephone": TEL1, "url": f"{SITE}/stays/{p['slug']}.html", "image": f"{SITE}/img/{p['img']}-1.jpg"}
    out = head(f"{p['name']} — {p['kind']} in {p['area']}", f"{p['name']}: {p['short']} Book direct with TrueLife Stays.",
               f"stays/{p['slug']}.html", 1)
    out += f"""
<main class="section">
  <div class="wrap">
    <p class="crumb"><a href="../index.html#stays">← All stays</a></p>
    <p class="eyebrow">{e(p['kind'])} · {e(p['area'])}</p>
    <h1 class="ph">{e(p['name'])}</h1>
    <div class="gallery">{gal}</div>
    <div class="lb" id="lb" hidden><button class="lbx" aria-label="Close">✕</button><button class="lbp" aria-label="Previous">‹</button><div class="lbs">{lb}</div><button class="lbn" aria-label="Next">›</button></div>
    <div class="pgrid">
      <div>
        <p class="lead">{e(p['body'])}</p>
        <h2 class="h3">At a glance</h2>
        <ul class="facts">{facts}</ul>
        <h2 class="h3">Good to know</h2>
        <ul class="rules"><li><strong>Check-in</strong> 11:00 AM</li><li><strong>Check-out</strong> 10:00 AM</li><li><strong>ID</strong> Valid government photo ID for every adult guest</li></ul>
        <p class="small">Need an early check-in or late check-out? Call or WhatsApp us and we will try to arrange it.</p>
        <p class="muted">{e(p['addr'])}</p>
      </div>
      <aside class="book">
        <span class="badge static">{e(p['badge'])}</span>
        <h3>Book {e(p['name'].replace('TrueLife ', ''))}</h3>
        <p class="price big">Starting at <strong>{inr(p['from_price'])}</strong> <span>/ night + taxes</span></p>
        <p class="small">Prices change with dates and festivals. See the exact price on the booking page.</p>
        <p>Arriving today without a booking? Call or WhatsApp and we will confirm a room in minutes.</p>
        <a class="btn btn-pink wide" href="{BE}{p['hid']}">Check prices &amp; book</a>
        <a class="btn btn-ghost-dark wide" href="tel:{TEL1}">Call now · {PHONE1}</a>
        <a class="btn btn-ghost-dark wide" href="{maps(p)}">Get directions</a>
        <a class="btn btn-ghost-dark wide" href="https://wa.me/{WA}?text={'Hello TrueLife, I would like to book ' + p['name'].replace(' ', '%20')}">Ask on WhatsApp</a>
      </aside>
    </div>
  </div>
</main>
<script type="application/ld+json">{json.dumps(ld)}</script>
<script>
(function(){{var lb=document.getElementById('lb'),s=lb.querySelector('.lbs');
function go(i){{lb.hidden=false;document.body.style.overflow='hidden';s.scrollTo({{left:i*s.clientWidth,behavior:'instant'}});}}
document.querySelectorAll('.gimg,.gall').forEach(function(b){{b.addEventListener('click',function(){{go(+b.dataset.i)}})}});
function close(){{lb.hidden=true;document.body.style.overflow='';}}
lb.querySelector('.lbx').onclick=close;
lb.querySelector('.lbp').onclick=function(){{s.scrollBy({{left:-s.clientWidth,behavior:'smooth'}})}};
lb.querySelector('.lbn').onclick=function(){{s.scrollBy({{left:s.clientWidth,behavior:'smooth'}})}};
document.addEventListener('keydown',function(e){{if(lb.hidden)return;if(e.key==='Escape')close();if(e.key==='ArrowRight')lb.querySelector('.lbn').click();if(e.key==='ArrowLeft')lb.querySelector('.lbp').click();}});
}})();
</script>
"""
    out += foot(1)
    return out


def legal_page(slug, title, body_md):
    paras, items = [], []
    def flush():
        if items:
            paras.append("<ul>" + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"); items.clear()
    for line in body_md.strip().split("\n"):
        line = line.strip()
        if not line:
            flush(); continue
        if line.startswith("- "):
            items.append(line[2:]); continue
        flush()
        if line.startswith("## "):
            paras.append(f"<h2 class='h3'>{e(line[3:])}</h2>")
        else:
            paras.append(f"<p>{e(line)}</p>")
    flush()
    out = head(f"{title} — TrueLife Stays", f"{title} for truelifestays.com", f"{slug}.html", 0)
    out += f'<main class="section"><div class="wrap legalpage"><p class="crumb"><a href="index.html">← Home</a></p><h1 class="ph">{e(title)}</h1><p class="muted">Last updated: 22 November 2026</p>{"".join(paras)}</div></main>'
    out += foot(0)
    return out


PRIVACY = f"""
This website is run by TrueLife Homestays Private Limited ("TrueLife Stays", "we", "us"), which operates serviced apartments and hotel suites in Tirupati and Bengaluru, India. This policy explains what information we collect through this website and how we use it.

## Information we collect
- Details you send us: your name, phone number, travel dates, number of guests and any message, when you call us, chat with us or send an enquiry on WhatsApp.
- Chat conversations: if you use the chat window on this site, your messages are handled by Zoho SalesIQ on our behalf.
- Booking details: bookings are made on our booking engine provided by Stayflexi. The information you enter there (name, contact details, ID and payment details) is collected and processed under Stayflexi's terms and privacy policy, and shared with us so we can host your stay.
- Basic technical data: like most websites, our hosting and chat providers may record your IP address, browser type and pages visited, and may use cookies, to keep the site and chat working.
- Website statistics: we use Google Analytics, which uses cookies to count visits and see which pages and buttons (such as Call, WhatsApp and Book) are used. This helps us improve the site. You can block these cookies in your browser settings.

## How we use your information
- To answer your enquiries and confirm bookings.
- To manage your stay, including check-in, guest registration required by law, and support during your stay.
- To send you booking updates and, if you agree, occasional offers. You can opt out at any time.
- To improve our website and service.

We do not sell your personal information.

## Sharing
We share information only with service providers who help us run our business (such as Stayflexi for bookings, Zoho for customer communication, WhatsApp, and Google Analytics for website statistics), and with government authorities where the law requires it (for example, guest registration).

## How long we keep it
We keep enquiry and booking records for as long as needed for the purposes above and to meet legal, tax and accounting requirements.

## Your choices
You can ask us to access, correct or delete the personal information we hold about you, or to stop sending you offers, by writing to {EMAIL}.

## Contact
TrueLife Homestays Private Limited · Tirupati, Andhra Pradesh, India · {EMAIL} · {PHONE1}
"""

TERMS = f"""
These terms apply to your use of this website, run by TrueLife Homestays Private Limited ("TrueLife Stays").

## Bookings
- Bookings made through the "Book now" and "Check prices & book" buttons are processed on our Stayflexi booking engine. The price, inclusions, payment terms and cancellation policy shown at the time of booking apply to your reservation.
- Bookings made through other websites (such as Booking.com, MakeMyTrip or Airbnb) follow that website's terms and cancellation policy.
- Bookings made by phone or WhatsApp are confirmed only when we send you a written confirmation.

## At the property
- A valid government photo ID is required for every adult guest at check-in, as required by law.
- Check-in and check-out times are shown on your booking confirmation and may differ between properties.
- Guests must follow the house rules of each property, which are shared at booking or check-in. We may refuse or end a stay where house rules are broken.
- Guests are responsible for any damage to the property caused during their stay.

## Website information
We try to keep the information on this website (photos, facilities and descriptions) accurate and up to date, but facilities can change. The details on your booking confirmation take priority over this website.

## Contact
For any question about these terms, write to {EMAIL} or call {PHONE1}.
"""


if __name__ == "__main__":
    os.makedirs("docs/stays", exist_ok=True)
    open("docs/index.html", "w").write(index())
    for p in PROPERTIES:
        open(f"docs/stays/{p['slug']}.html", "w").write(prop_page(p))
    open("docs/privacy-policy.html", "w").write(legal_page("privacy-policy", "Privacy Policy", PRIVACY))
    open("docs/terms.html", "w").write(legal_page("terms", "Terms & Conditions", TERMS))
    urls = [""] + [f"stays/{p['slug']}.html" for p in PROPERTIES] + ["privacy-policy.html", "terms.html"]
    open("docs/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                       + "".join(f"<url><loc>{SITE}/{u}</loc></url>" for u in urls) + "</urlset>\n")
    open("docs/robots.txt", "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    print("built", len(PROPERTIES) + 1, "pages")
