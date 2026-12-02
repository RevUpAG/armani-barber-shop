#!/usr/bin/env python3
"""Genera index.html (EN) y es/index.html (ES) desde una sola plantilla.
Uso: python3 build.py   — editar textos abajo y volver a correr."""
import json, re, pathlib

ROOT = pathlib.Path(__file__).parent
DOMAIN = "https://armanibarbershop.com"
BOOK = "https://booksy.com/en-us/1100585_armani-barber-shop_barber-shop_22412_boston"
MAPS = "https://www.google.com/maps/search/?api=1&query=Armani+Barber+Shop+399+Dorchester+St+South+Boston+MA+02127"
PHONE, TEL = "(617) 269-0607", "+16172690607"

# (precio, nombre EN, descripción EN, nombre ES, descripción ES)
SERVICES = [
    (35, "Regular Haircut", "A clean, classic cut shaped to your head and finished with a sharp neckline.",
         "Corte Regular", "Un corte clásico y limpio, adaptado a tu cabeza y terminado con un contorno definido."),
    (40, "Taper Fade Haircut", "Low, mid or high taper blended smooth from skin to length. Our most requested cut.",
         "Corte Taper Fade", "Taper bajo, medio o alto, difuminado de piel a largo. Nuestro corte más pedido."),
    (60, "Scissors Only Haircut", "A full scissor cut for longer styles, texture and natural movement. No clippers.",
         "Corte Solo a Tijera", "Corte completo a tijera para estilos largos, textura y movimiento natural. Sin máquina."),
    (55, "Scissors, Taper Fade & Towels", "Scissor work on top, a taper fade on the sides and a towel finish.",
         "Tijera, Taper Fade y Toallas", "Tijera arriba, taper fade a los lados y acabado con toallas."),
    (50, "Haircut, Shave & Towels", "The full service: haircut, razor shave and towels. Walk out brand new.",
         "Corte, Afeitado y Toallas", "El servicio completo: corte, afeitado a navaja y toallas. Sales como nuevo."),
    (30, "Lineup & Shave", "Crisp edges on your hairline and beard plus a clean shave between cuts.",
         "Perfilado y Afeitado", "Líneas marcadas en frente y barba, más un afeitado limpio entre cortes."),
    (35, "Lineup, Shave & Towels", "Lineup and shave with a towel treatment to soften the skin.",
         "Perfilado, Afeitado y Toallas", "Perfilado y afeitado con tratamiento de toallas para suavizar la piel."),
    (30, "Head Shave", "A smooth, even head shave done with care and precision.",
         "Rapado de Cabeza", "Un rapado de cabeza suave y parejo, hecho con cuidado y precisión."),
    (35, "Head Shave & Beard", "Head shave plus a beard trim and shape-up to match.",
         "Rapado y Barba", "Rapado de cabeza más recorte y perfilado de barba a juego."),
    (50, "Head Shave, Beard & Towels", "Head shave, beard sculpting and towels. The complete reset.",
         "Rapado, Barba y Toallas", "Rapado, diseño de barba y toallas. El cambio completo."),
    (20, "Women Eyebrows", "Clean, defined eyebrow shaping for women.",
         "Cejas para Mujer", "Perfilado de cejas limpio y definido para mujer."),
]

# Reseñas reales del sitio actual, en su idioma original
REVIEWS = [
    ("Best place for a real, clean, stylish haircut! We drove all the way from Hingham to the best haircuts!", "Perry Bonnet"),
    ("One of the best barber Wilson he’s killing it and on top of that the place is nice and clean best service in South boston.", "Jonnack Gutierrez"),
    ("Got well what i was describing and even ask me questions related to the style I asked for. I got a lot of compliments afterwards.", "Karl D"),
]

T = {
"en": dict(
    lang="en", locale="en_US", root="", url=DOMAIN + "/", other_url="es/", other_label="Español", other_lang="es",
    title="Armani Barber Shop | Barber in South Boston, MA 02127 – Fades, Haircuts & Shaves",
    desc="Armani Barber Shop at 399 Dorchester St, South Boston. Taper fades, scissor cuts, beard trims and razor shaves since 2010. Walk-ins welcome. Call (617) 269-0607 or book online.",
    skip="Skip to content", menu="Menu", swipe="Swipe to see more", n_services="Services", n_about="About", n_gallery="Gallery", n_reviews="Reviews", n_faq="FAQ", n_contact="Contact",
    book="Book Appointment", call="Call " + PHONE, call_short="Call",
    eyebrow="South Boston · Since 2010",
    h1="The best barber shop in <em>Southie</em>",
    hero="Sharp fades, classic scissor cuts and clean razor shaves at 399 Dorchester St. Six professional barbers, one standard: you leave looking your best. Walk-ins welcome, appointments recommended.",
    rating="<b>4.8 out of 5</b> based on 365 reviews",
    s1="Established", s2="Professional barbers", s3="Years of experience",
    sv_eyebrow="Barber services & prices", sv_h2="Haircuts, fades and shaves in South Boston",
    sv_lead="Clear prices, no surprises. Every service starts with a quick consultation so your barber understands exactly what you want before the clippers turn on.",
    ab_eyebrow="Our story", ab_h2="A South Boston barber shop built on consistency",
    ab_p1="Armani Barber Shop has been cutting hair in South Boston since 2010. What started as a neighborhood shop on Dorchester Street is now the go-to spot for men across Southie, Dorchester and the rest of Boston who want a cut that looks right every single time.",
    ab_p2="We keep a modern, clean and relaxed shop where you can sit back and recharge. Our team of skilled barbers handles everything from a classic regular haircut to skin fades, taper fades, scissor cuts, beard trims and razor shaves, all tailored to your hair type, face shape and style.",
    ab_p3="Whether you want a timeless cut or the latest trend, come in and get a fresh cut at the best shop in Southie.",
    why_eyebrow="Why Armani", why_h2="What makes the difference",
    why=[("Barbers who listen", "We ask questions before we cut. You describe the style, we deliver it, and we tell you honestly what works with your hair."),
         ("Clean, modern shop", "A spotless, comfortable space with sanitized tools for every client. Customers mention it in their reviews for a reason."),
         ("Walk in or book ahead", "Walk-ins are always welcome. To skip the wait, reserve your barber and time online in under a minute.")],
    g_eyebrow="Gallery", g_h2="Fresh cuts from our chairs",
    g_lead="Real clients, real results. Skin fades, taper fades, textured crops, scissor cuts and beard lineups done at our South Boston shop.",
    g_alts=["Low taper fade with waves", "Mid skin fade with slick back", "Textured curly top with taper fade", "Side-part pompadour with beard fade",
            "Side part scissor cut with low fade", "Mid fade with groomed beard", "Low taper with textured quiff", "High skin fade crew cut"],
    r_eyebrow="Reviews", r_h2="Rated 4.8 out of 5 by 365 clients",
    r_lead="People drive in from across Greater Boston for a cut here. This is what they say.", customer="Customer",
    faq_eyebrow="FAQ", faq_h2="Questions before your visit",
    faq=[("Where is Armani Barber Shop located?", "We are at 399 Dorchester St, South Boston, MA 02127, close to Andrew Square. We serve clients from South Boston, Dorchester, the Seaport and all of Boston."),
         ("Do you take walk-ins?", "Yes. Walk-ins are welcome every day. If you want a specific barber or time, we recommend booking online through Booksy or calling (617) 269-0607."),
         ("How much does a haircut cost?", "A regular haircut is $35, a taper fade is $40 and a scissors-only haircut is $60. Haircut, shave and towels together is $50. See the full price list above."),
         ("What are your hours?", "Monday to Friday 9am to 7pm, Saturday 9am to 6:30pm and Sunday 9am to 3pm. We are open seven days a week."),
         ("Do you do beards and shaves?", "Yes. Lineup and shave is $30, head shave is $30, and head shave with beard is $35. Add towels to any shave service."),
         ("How do I book an appointment?", "Book online any time through Booksy using the Book Appointment button, or call the shop at (617) 269-0607.")],
    c_eyebrow="Contact", c_h2="Visit us in South Boston",
    c_lead="Come by the shop, call us or book online. We are open seven days a week.",
    address="Address", phone="Phone", hours="Hours", directions="Get directions",
    d1="Monday – Friday", d2="Saturday", d3="Sunday", h1v="9am – 7pm", h2v="9am – 6:30pm", h3v="9am – 3pm",
    alt_logo="Armani Barber Shop logo, since 2010", alt_hero1="Pompadour with beard fade by Armani Barber Shop", alt_hero2="Mid fade and beard lineup at Armani Barber Shop South Boston",
    alt_about="Client with a fresh slick back taper at Armani Barber Shop", alt_store="Armani Barber Shop storefront at 399 Dorchester St, South Boston",
    map_title="Map to Armani Barber Shop, 399 Dorchester St, South Boston", rights="All rights reserved.",
),
"es": dict(
    lang="es", locale="es_US", root="../", url=DOMAIN + "/es/", other_url="../", other_label="English", other_lang="en",
    title="Armani Barber Shop | Barbería en South Boston, MA 02127 – Fades, Cortes y Afeitados",
    desc="Armani Barber Shop en 399 Dorchester St, South Boston. Taper fades, cortes a tijera, barba y afeitado a navaja desde 2010. Sin cita o con reserva. Llama al (617) 269-0607.",
    skip="Ir al contenido", menu="Menú", swipe="Desliza para ver más", n_services="Servicios", n_about="Nosotros", n_gallery="Galería", n_reviews="Reseñas", n_faq="Preguntas", n_contact="Contacto",
    book="Reservar Cita", call="Llamar " + PHONE, call_short="Llamar",
    eyebrow="South Boston · Desde 2010",
    h1="La mejor barbería de <em>Southie</em>",
    hero="Fades precisos, cortes clásicos a tijera y afeitados a navaja en 399 Dorchester St. Seis barberos profesionales y un solo estándar: que salgas viéndote mejor que nunca. Atendemos sin cita; recomendamos reservar.",
    rating="<b>4.8 de 5</b> según 365 reseñas",
    s1="Fundada en", s2="Barberos profesionales", s3="Años de experiencia",
    sv_eyebrow="Servicios y precios", sv_h2="Cortes, fades y afeitados en South Boston",
    sv_lead="Precios claros, sin sorpresas. Cada servicio empieza con una consulta rápida para que tu barbero entienda exactamente lo que quieres antes de encender la máquina.",
    ab_eyebrow="Nuestra historia", ab_h2="Una barbería de South Boston construida sobre la constancia",
    ab_p1="Armani Barber Shop corta cabello en South Boston desde 2010. Lo que empezó como una barbería de barrio en Dorchester Street hoy es el lugar de confianza para hombres de Southie, Dorchester y todo Boston que quieren un corte que quede bien siempre.",
    ab_p2="Mantenemos un local moderno, limpio y relajado donde puedes sentarte y desconectar. Nuestro equipo de barberos domina desde el corte regular clásico hasta skin fades, taper fades, cortes a tijera, arreglo de barba y afeitado a navaja, todo adaptado a tu tipo de cabello, tu rostro y tu estilo.",
    ab_p3="Si buscas un corte clásico o la última tendencia, ven por un corte fresco a la mejor barbería de Southie.",
    why_eyebrow="Por qué Armani", why_h2="Lo que marca la diferencia",
    why=[("Barberos que escuchan", "Preguntamos antes de cortar. Tú describes el estilo, nosotros lo logramos y te decimos con honestidad qué funciona con tu cabello."),
         ("Local limpio y moderno", "Un espacio impecable y cómodo, con herramientas desinfectadas para cada cliente. Por algo lo mencionan en las reseñas."),
         ("Llega sin cita o reserva", "Siempre atendemos sin cita. Para no esperar, reserva tu barbero y tu hora en línea en menos de un minuto.")],
    g_eyebrow="Galería", g_h2="Cortes recién hechos en nuestras sillas",
    g_lead="Clientes reales, resultados reales. Skin fades, taper fades, texturizados, cortes a tijera y perfilados de barba hechos en nuestra barbería de South Boston.",
    g_alts=["Taper fade bajo con waves", "Skin fade medio con peinado hacia atrás", "Rizos texturizados con taper fade", "Pompadour con raya y barba difuminada",
            "Corte a tijera con raya y fade bajo", "Fade medio con barba arreglada", "Taper bajo con copete texturizado", "Skin fade alto estilo crew cut"],
    r_eyebrow="Reseñas", r_h2="Calificación de 4.8 sobre 5 por 365 clientes",
    r_lead="Hay clientes que manejan desde todo el área de Boston para cortarse aquí. Esto dicen (reseñas originales en inglés).", customer="Cliente",
    faq_eyebrow="Preguntas frecuentes", faq_h2="Dudas antes de tu visita",
    faq=[("¿Dónde queda Armani Barber Shop?", "Estamos en 399 Dorchester St, South Boston, MA 02127, cerca de Andrew Square. Atendemos clientes de South Boston, Dorchester, Seaport y todo Boston."),
         ("¿Atienden sin cita?", "Sí. Atendemos sin cita todos los días. Si quieres un barbero u horario específico, te recomendamos reservar en línea por Booksy o llamar al (617) 269-0607."),
         ("¿Cuánto cuesta un corte de cabello?", "El corte regular cuesta $35, el taper fade $40 y el corte solo a tijera $60. Corte, afeitado y toallas juntos cuestan $50. Mira la lista completa de precios arriba."),
         ("¿Cuál es el horario?", "Lunes a viernes de 9am a 7pm, sábados de 9am a 6:30pm y domingos de 9am a 3pm. Abrimos los siete días de la semana."),
         ("¿Hacen barba y afeitado?", "Sí. Perfilado y afeitado cuesta $30, rapado de cabeza $30 y rapado con barba $35. Puedes agregar toallas a cualquier servicio de afeitado."),
         ("¿Cómo reservo una cita?", "Reserva en línea a cualquier hora por Booksy con el botón Reservar Cita, o llama a la barbería al (617) 269-0607.")],
    c_eyebrow="Contacto", c_h2="Visítanos en South Boston",
    c_lead="Pasa por la barbería, llámanos o reserva en línea. Abrimos los siete días de la semana.",
    address="Dirección", phone="Teléfono", hours="Horario", directions="Cómo llegar",
    d1="Lunes – Viernes", d2="Sábado", d3="Domingo", h1v="9am – 7pm", h2v="9am – 6:30pm", h3v="9am – 3pm",
    alt_logo="Logo de Armani Barber Shop, desde 2010", alt_hero1="Pompadour con barba difuminada por Armani Barber Shop", alt_hero2="Fade medio y perfilado de barba en Armani Barber Shop South Boston",
    alt_about="Cliente con taper y peinado hacia atrás en Armani Barber Shop", alt_store="Fachada de Armani Barber Shop en 399 Dorchester St, South Boston",
    map_title="Mapa de Armani Barber Shop, 399 Dorchester St, South Boston", rights="Todos los derechos reservados.",
),
}

TEMPLATE = """<!doctype html>
<html lang="{{lang}}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{title}}</title>
<meta name="description" content="{{desc}}">
<link rel="canonical" href="{{url}}">
<link rel="alternate" hreflang="en" href="https://armanibarbershop.com/">
<link rel="alternate" hreflang="es" href="https://armanibarbershop.com/es/">
<link rel="alternate" hreflang="x-default" href="https://armanibarbershop.com/">
<meta name="geo.region" content="US-MA">
<meta name="geo.placename" content="South Boston">
<meta name="geo.position" content="42.329962;-71.056637">
<meta property="og:type" content="website">
<meta property="og:locale" content="{{locale}}">
<meta property="og:site_name" content="Armani Barber Shop">
<meta property="og:title" content="{{title}}">
<meta property="og:description" content="{{desc}}">
<meta property="og:url" content="{{url}}">
<meta property="og:image" content="https://armanibarbershop.com/assets/cut-4.webp">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#121212">
<link rel="icon" href="{{root}}assets/icon-192.png">
<link rel="apple-touch-icon" href="{{root}}assets/icon-192.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600&family=Red+Rose:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{{root}}style.css">
<script type="application/ld+json">{{schema}}</script>
</head>
<body>
<a class="skip" href="#main">{{skip}}</a>
<header>
  <div class="wrap bar">
    <a class="logo" href="#top" aria-label="Armani Barber Shop"><img src="{{root}}assets/logo.png" alt="{{alt_logo}}" width="682" height="600"></a>
    <nav id="nav" aria-label="Main">
      <a href="#services">{{n_services}}</a><a href="#about">{{n_about}}</a><a href="#gallery">{{n_gallery}}</a>
      <a href="#reviews">{{n_reviews}}</a><a href="#faq">{{n_faq}}</a><a href="#contact">{{n_contact}}</a>
    </nav>
    <a class="lang" href="{{other_url}}" hreflang="{{other_lang}}" lang="{{other_lang}}">{{other_label}}</a>
    <a class="btn" href="{{book}}" rel="noopener">{{book_label}}</a>
    <button class="burger" aria-label="{{menu}}" aria-controls="nav" aria-expanded="false"><span></span></button>
  </div>
</header>

<main id="main">
<section class="hero" id="top">
  <div class="wrap">
    <div>
      <span class="eyebrow">{{eyebrow}}</span>
      <h1>{{h1}}</h1>
      <p class="lead">{{hero}}</p>
      <div class="cta-row">
        <a class="btn" href="{{book}}" rel="noopener">{{book_label}}</a>
        <a class="btn ghost" href="tel:{{tel}}">{{call}}</a>
      </div>
      <p class="rating"><span class="stars" aria-hidden="true">★★★★★</span> <span>{{rating}}</span></p>
    </div>
    <div class="hero-pics">
      <img src="{{root}}assets/cut-4.webp" alt="{{alt_hero1}}" width="800" height="800" fetchpriority="high">
      <img src="{{root}}assets/cut-6.webp" alt="{{alt_hero2}}" width="800" height="800">
    </div>
  </div>
</section>

<div class="stats">
  <div><b>2010</b><span>{{s1}}</span></div>
  <div><b>6</b><span>{{s2}}</span></div>
  <div><b>15+</b><span>{{s3}}</span></div>
</div>

<section id="services">
  <div class="wrap">
    <span class="eyebrow">{{sv_eyebrow}}</span>
    <h2>{{sv_h2}}</h2>
    <p class="lead">{{sv_lead}}</p>
    <div class="prices">{{services_html}}</div>
    <div class="cta-row"><a class="btn" href="{{book}}" rel="noopener">{{book_label}}</a></div>
  </div>
</section>

<section class="alt" id="about">
  <div class="wrap split">
    <img src="{{root}}assets/shop-3.webp" alt="{{alt_about}}" width="720" height="882" loading="lazy">
    <div>
      <span class="eyebrow">{{ab_eyebrow}}</span>
      <h2>{{ab_h2}}</h2>
      <p>{{ab_p1}}</p><p>{{ab_p2}}</p><p>{{ab_p3}}</p>
      <div class="cta-row"><a class="btn" href="{{book}}" rel="noopener">{{book_label}}</a></div>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <span class="eyebrow">{{why_eyebrow}}</span>
    <h2>{{why_h2}}</h2>
    <div class="cards">{{why_html}}</div>
  </div>
</section>

<section class="alt" id="gallery">
  <div class="wrap">
    <span class="eyebrow">{{g_eyebrow}}</span>
    <h2>{{g_h2}}</h2>
    <p class="lead">{{g_lead}}</p>
    <div class="gallery swipe">{{gallery_html}}</div>
    <p class="hint">{{swipe}} →</p>
  </div>
</section>

<section id="reviews">
  <div class="wrap">
    <span class="eyebrow">{{r_eyebrow}}</span>
    <h2>{{r_h2}}</h2>
    <p class="lead">{{r_lead}}</p>
    <div class="cards swipe">{{reviews_html}}</div>
    <p class="hint">{{swipe}} →</p>
  </div>
</section>

<section class="alt" id="faq">
  <div class="wrap">
    <span class="eyebrow">{{faq_eyebrow}}</span>
    <h2>{{faq_h2}}</h2>
    <div class="faq">{{faq_html}}</div>
  </div>
</section>

<section id="contact">
  <div class="wrap">
    <span class="eyebrow">{{c_eyebrow}}</span>
    <h2>{{c_h2}}</h2>
    <p class="lead">{{c_lead}}</p>
    <div class="contact">
      <address>
        <dl>
          <dt>{{address}}</dt><dd>399 Dorchester St<br>South Boston, MA 02127</dd>
          <dt>{{phone}}</dt><dd><a href="tel:{{tel}}">{{phone_n}}</a></dd>
          <dt>{{hours}}</dt>
          <dd><table class="hours">
            <tr><td>{{d1}}</td><td>{{h1v}}</td></tr>
            <tr><td>{{d2}}</td><td>{{h2v}}</td></tr>
            <tr><td>{{d3}}</td><td>{{h3v}}</td></tr>
          </table></dd>
        </dl>
        <div class="cta-row">
          <a class="btn" href="{{book}}" rel="noopener">{{book_label}}</a>
          <a class="btn ghost" href="{{maps}}" rel="noopener">{{directions}}</a>
        </div>
      </address>
      <div class="map">
        <iframe title="{{map_title}}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"
          src="https://www.google.com/maps?q=Armani+Barber+Shop,+399+Dorchester+St,+South+Boston,+MA+02127&output=embed"></iframe>
        <img src="{{root}}assets/storefront.webp" alt="{{alt_store}}" width="1024" height="768" loading="lazy">
      </div>
    </div>
  </div>
</section>
</main>

<footer>
  <div class="wrap">
    <img src="{{root}}assets/logo.png" alt="" width="682" height="600" loading="lazy">
    <p>Armani Barber Shop · 399 Dorchester St, South Boston, MA 02127 · <a href="tel:{{tel}}">{{phone_n}}</a></p>
    <p><a href="https://www.instagram.com/armanibarbershop399/" rel="noopener">Instagram</a>
       <a href="https://www.facebook.com/people/Armani-Barber-Shop/100090657633553/" rel="noopener">Facebook</a>
       <a href="{{book}}" rel="noopener">Booksy</a></p>
    <p>© 2026 Armani Barbershop Corp. {{rights}}</p>
  </div>
</footer>

<div class="sticky-cta">
  <a class="btn ghost" href="tel:{{tel}}">{{call_short}}</a>
  <a class="btn" href="{{book}}" rel="noopener">{{book_label}}</a>
</div>
<script>
const b = document.querySelector('.burger'), h = document.querySelector('header');
const menu = open => { h.classList.toggle('open', open); b.setAttribute('aria-expanded', open); };
b.onclick = () => menu(!h.classList.contains('open'));
document.querySelectorAll('#nav a').forEach(a => a.onclick = () => menu(false));
</script>
</body>
</html>
"""


def schema(t, en):
    i = 1 if en else 3
    shop = {
        "@context": "https://schema.org", "@type": "BarberShop", "@id": DOMAIN + "/#barbershop",
        "name": "Armani Barber Shop", "legalName": "Armani Barbershop Corp", "url": t["url"],
        "description": t["desc"], "telephone": TEL, "priceRange": "$20-$60", "foundingDate": "2010",
        "image": [DOMAIN + "/assets/storefront.webp", DOMAIN + "/assets/cut-4.webp"], "logo": DOMAIN + "/assets/logo.png",
        "address": {"@type": "PostalAddress", "streetAddress": "399 Dorchester St", "addressLocality": "South Boston",
                    "addressRegion": "MA", "postalCode": "02127", "addressCountry": "US"},
        "geo": {"@type": "GeoCoordinates", "latitude": 42.329962, "longitude": -71.056637},
        "areaServed": ["South Boston", "Dorchester", "Seaport", "Boston"],
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "09:00", "closes": "19:00"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "09:00", "closes": "18:30"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": "Sunday", "opens": "09:00", "closes": "15:00"}],
        "sameAs": ["https://www.instagram.com/armanibarbershop399/", "https://www.facebook.com/people/Armani-Barber-Shop/100090657633553/", BOOK],
        "potentialAction": {"@type": "ReserveAction", "target": BOOK},
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": t["sv_eyebrow"], "itemListElement": [
            {"@type": "Offer", "price": s[0], "priceCurrency": "USD",
             "itemOffered": {"@type": "Service", "name": s[i], "description": s[i + 1]}} for s in SERVICES]},
    }
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": t["lang"], "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}
    return json.dumps([shop, faq], ensure_ascii=False)


def build(code):
    t = dict(T[code])
    en = code == "en"
    i = 1 if en else 3
    r = t["root"]
    t.update(
        book_label=t["book"], book=BOOK, maps=MAPS, tel=TEL, phone_n=PHONE, schema=schema(t, en),
        services_html="".join(f'<div class="price"><h3>{s[i]}</h3><b>${s[0]}</b><p>{s[i+1]}</p></div>' for s in SERVICES),
        why_html="".join(f'<div class="card"><h3>{h}</h3><p>{p}</p></div>' for h, p in t["why"]),
        gallery_html="".join(f'<img src="{r}assets/cut-{n}.webp" alt="{a}" width="800" height="800" loading="lazy">'
                             for n, a in enumerate(t["g_alts"], 1)),
        reviews_html="".join(f'<blockquote class="card" lang="en"><span class="stars" aria-hidden="true">★★★★★</span>'
                             f'<p>“{q}”</p><cite>{n} · {t["customer"]}</cite></blockquote>' for q, n in REVIEWS),
        faq_html="".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in t["faq"]),
    )
    html = re.sub(r"\{\{(\w+)\}\}", lambda m: str(t[m.group(1)]), TEMPLATE)
    assert "{{" not in html
    out = ROOT / ("index.html" if en else "es/index.html")
    out.parent.mkdir(exist_ok=True)
    out.write_text(html, encoding="utf-8")


for c in T:
    build(c)
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
(ROOT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    + "".join(f'<url><loc>{DOMAIN}{p}</loc><xhtml:link rel="alternate" hreflang="en" href="{DOMAIN}/"/>'
              f'<xhtml:link rel="alternate" hreflang="es" href="{DOMAIN}/es/"/></url>\n' for p in ("/", "/es/"))
    + "</urlset>\n")
print("ok")
