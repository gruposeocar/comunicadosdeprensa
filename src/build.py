#!/usr/bin/env python3
"""Generador estatico de comunicadosdeprensa.es"""
import os, re, shutil, html, json

SITE = "https://comunicadosdeprensa.es"
BRAND = "Comunicados de Prensa"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dist")

NAV = [
    ("Servicios", "/publicar-nota-de-prensa/"),
    ("Comunicados", "/comunicados/"),
    ("Enlaces en prensa", "/comprar-enlaces-prensa/"),
    ("Medios", "/medios/"),
    ("Guia", "/guia/"),
    ("Precios", "/precios/"),
]

from estilos import CSS  # noqa: E402  (la hoja de estilos vive en estilos.py)

BASE = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
<meta property="og:type" content="{ogtype}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:site_name" content="{brand}">
<meta property="og:locale" content="es_ES">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="/estilo.css">
{schema}
</head>
<body>
<header class="top">
  <div class="wrap">
    <a href="/" class="logo" aria-label="ComunicadosdePrensa.es, inicio">
      <span class="logo-txt">comunicados<span>deprensa</span></span>
    </a>
    <nav class="main" id="nav">{nav}</nav>
    <div style="display:flex;gap:10px;align-items:center">
      <a href="/precios/#cotizar" class="btn">Publicar mi nota</a>
      <button class="menu-btn" onclick="document.getElementById('nav').classList.toggle('abierto')" aria-label="Menu">&#9776;</button>
    </div>
  </div>
</header>
<div class="tira">
  <div class="wrap">
    <span class="garantia"><span class="punto"></span>Publicacion garantizada</span>
    <span>50 periodicos digitales como minimo</span>
    <span class="sep opcional">&middot;</span>
    <span class="opcional">Borrador en 48 horas laborables</span>
    <span class="sep opcional">&middot;</span>
    <span class="opcional">Sin permanencia</span>
  </div>
</div>
{body}
<footer class="pie">
  <div class="wrap">
    <div class="pie-rejilla">
      <div>
        <div class="pie-logo">comunicados<span>deprensa.es</span></div>
        <p style="color:var(--claro-2);line-height:1.65;margin:0">Redaccion, publicacion y distribucion de notas de prensa para empresas y profesionales en Espana.</p>
      </div>
      <div>
        <h4>Servicios</h4>
        <ul>
          <li><a href="/publicar-nota-de-prensa/">Publicar nota de prensa</a></li>
          <li><a href="/enviar-nota-de-prensa/">Enviar a medios</a></li>
          <li><a href="/comprar-nota-de-prensa/">Comprar nota de prensa</a></li>
          <li><a href="/comprar-enlaces-prensa/">Enlaces en prensa</a></li>
          <li><a href="/comunicados/">Comunicados por sector</a></li>
          <li><a href="/precios/">Precios</a></li>
        </ul>
      </div>
      <div>
        <h4>Recursos</h4>
        <ul>
          <li><a href="/guia/">Guia completa</a></li>
          <li><a href="/guia/ejemplos-de-notas-de-prensa/">Ejemplos</a></li>
          <li><a href="/guia/plantilla-nota-de-prensa/">Plantillas</a></li>
          <li><a href="/medios/">Directorio de medios</a></li>
          <li><a href="/notas-de-prensa-gratis/">Publicar gratis</a></li>
        </ul>
      </div>
      <div>
        <h4>Legal</h4>
        <ul>
          <li><a href="/aviso-legal/">Aviso legal</a></li>
          <li><a href="/privacidad/">Privacidad</a></li>
          <li><a href="/cookies/">Cookies</a></li>
          <li><a href="/contacto/">Contacto</a></li>
        </ul>
      </div>
    </div>
    <div class="pie-abajo">
      <div>&copy; 2026 ComunicadosdePrensa.es &middot; Grupo Seocar S.L.</div>
      <div>Ferrol, Galicia &middot; Espana</div>
    </div>
  </div>
</footer>
</body>
</html>"""


def nav_html(activo=""):
    out = []
    for nombre, url in NAV:
        est = ' style="color:var(--acento);font-weight:600"' if url == activo else ""
        out.append('<a href="{}"{}>{}</a>'.format(url, est, nombre))
    return "".join(out)


def migas(items):
    """items: [(nombre, url|None)]"""
    trozos, ld = [], []
    for i, (nombre, url) in enumerate(items, 1):
        if url:
            trozos.append('<a href="{}">{}</a>'.format(url, nombre))
        else:
            trozos.append('<span>{}</span>'.format(nombre))
        ld.append({"@type": "ListItem", "position": i, "name": nombre,
                   "item": SITE + (url or "")})
    bar = '<div class="wrap"><div class="migas">' + ' &rsaquo; '.join(trozos) + '</div></div>'
    schema = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": ld}
    return bar, schema


def faq_html(pares):
    if not pares:
        return "", None
    filas = []
    ld = []
    for p, r in pares:
        filas.append("<details><summary>{}</summary><p>{}</p></details>".format(p, r))
        ld.append({"@type": "Question", "name": re.sub("<[^>]+>", "", p),
                   "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", r)}})
    bloque = ('<h2>Preguntas frecuentes</h2><div class="faq">' + "".join(filas) + '</div>')
    schema = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": ld}
    return bloque, schema


def escribir(ruta, titulo, desc, cuerpo, schemas=None, activo="", ogtype="website"):
    canon = SITE + ruta
    bloques = ""
    for s in (schemas or []):
        if s:
            bloques += '<script type="application/ld+json">' + json.dumps(s, ensure_ascii=False) + '</script>\n'
    doc = BASE.format(title=titulo, desc=desc, canon=canon, brand=BRAND,
                      nav=nav_html(activo), body=cuerpo, schema=bloques, ogtype=ogtype)
    destino = os.path.join(OUT, ruta.strip("/"), "index.html") if ruta != "/" else os.path.join(OUT, "index.html")
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with open(destino, "w", encoding="utf-8") as f:
        f.write(doc)
    return ruta


ORG = {
    "@context": "https://schema.org",
    "@type": "Organization",
    "name": "ComunicadosdePrensa.es",
    "url": SITE,
    "description": "Servicio de redaccion, publicacion y distribucion de notas de prensa en Espana.",
    "address": {"@type": "PostalAddress", "addressLocality": "Ferrol",
                "addressRegion": "A Coruna", "addressCountry": "ES"},
    "areaServed": {"@type": "Country", "name": "Espana"},
}


def servicio_schema(nombre, desc, precio=None):
    s = {
        "@context": "https://schema.org", "@type": "Service",
        "serviceType": nombre, "name": nombre, "description": desc,
        "provider": {"@type": "Organization", "name": "ComunicadosdePrensa.es", "url": SITE},
        "areaServed": {"@type": "Country", "name": "Espana"},
    }
    if precio:
        s["offers"] = {"@type": "Offer", "price": str(precio), "priceCurrency": "EUR"}
    return s


def articulo_schema(titulo, desc, ruta):
    return {
        "@context": "https://schema.org", "@type": "Article",
        "headline": titulo, "description": desc,
        "mainEntityOfPage": {"@type": "WebPage", "@id": SITE + ruta},
        "author": {"@type": "Organization", "name": "ComunicadosdePrensa.es"},
        "publisher": {"@type": "Organization", "name": "ComunicadosdePrensa.es"},
        "inLanguage": "es-ES",
    }


FORMULARIO = """
<form class="cot" id="cotizar" action="https://formsubmit.co/hola@comunicadosdeprensa.es" method="POST">
  <input type="hidden" name="_subject" value="Nueva solicitud desde ComunicadosdePrensa.es">
  <input type="hidden" name="_captcha" value="true">
  <input type="hidden" name="_template" value="table">
  <label for="f-nombre">Nombre y empresa</label>
  <input id="f-nombre" type="text" name="nombre" required placeholder="Nombre y nombre de la empresa">
  <label for="f-email">Email</label>
  <input id="f-email" type="email" name="email" required placeholder="tucorreo@empresa.com">
  <label for="f-tel">Telefono</label>
  <input id="f-tel" type="tel" name="telefono" placeholder="Opcional, para llamarte">
  <label for="f-serv">Que necesitas</label>
  <select id="f-serv" name="servicio">
    <option>Redaccion y publicacion de una nota de prensa</option>
    <option>Solo distribucion (ya tengo la nota escrita)</option>
    <option>Enlaces en medios de prensa</option>
    <option>Plan mensual de notas de prensa</option>
    <option>No lo tengo claro, quiero que me asesoren</option>
  </select>
  <label for="f-msg">Cuentanos la noticia</label>
  <textarea id="f-msg" name="mensaje" placeholder="Que quieres anunciar, en que sector trabajas y si tienes fecha limite."></textarea>
  <button class="btn lg" type="submit">Pedir presupuesto sin compromiso</button>
  <p class="legal">Respondemos en menos de 24&nbsp;horas laborables. Sin compromiso y sin permanencia.
  Tus datos los trata Grupo Seocar S.L. para responderte. Mas informacion en la <a href="/privacidad/">politica de privacidad</a>.</p>
</form>
"""

CAJA_LATERAL = """
<aside class="aside">
  <div class="card">
    <h3>Publicamos tu nota de prensa</h3>
    <p>La redactamos, la publicamos y la enviamos a los medios que interesan a tu sector. Desde 95&nbsp;&euro; la nota suelta
    y 179&nbsp;&euro; al mes el plan con publicacion garantizada.</p>
    <a href="/precios/#cotizar" class="btn">Ver precios</a>
  </div>
  <div class="card">
    <h3>Directorio de medios</h3>
    <p>Consulta a que medios espanoles puedes enviar tu nota, por provincia y por sector.</p>
    <a href="/medios/" class="btn ghost">Abrir directorio</a>
  </div>
</aside>
"""
