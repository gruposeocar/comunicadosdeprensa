# -*- coding: utf-8 -*-
"""Notas de prensa publicadas en el portal, por categoria.

Solo notas originales que nos envian las empresas: nunca copiadas de otros
portales. Para publicar una, se anade aqui y se regenera el sitio.

Cada entrada es un diccionario:
    slug        parte final de la URL, en minusculas y con guiones
    categoria   uno de los slugs de CATS en comunicados.py
    titulo      titular de la nota, tal como se publica
    entradilla  primer parrafo, con las cinco W resueltas
    cuerpo      HTML del resto de la nota (parrafos, cita, datos)
    empresa     quien la firma
    web         dominio de la empresa, sin https:// (opcional)
    dofollow    True solo si la empresa ha contratado el enlace seguido
    fecha       AAAA-MM-DD
"""
from build import escribir, migas, SITE, CAJA_LATERAL

NOTAS = []


def de_categoria(slug):
    return sorted([n for n in NOTAS if n["categoria"] == slug],
                  key=lambda n: n["fecha"], reverse=True)


def _fecha_larga(iso):
    meses = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
             "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
    a, m, d = iso.split("-")
    return "{} de {} de {}".format(int(d), meses[int(m) - 1], a)


def listado_html(cat_slug, cat_nombre):
    """Lista las notas publicadas de una categoria, o invita a enviar la primera."""
    notas = de_categoria(cat_slug)
    if not notas:
        return ('<p style="color:var(--tinta-3);border:1px dashed var(--linea);'
                'border-radius:var(--radio);padding:20px;background:var(--crema)">'
                'Todavia no hemos publicado ninguna nota de {}. Publicamos solo notas originales que '
                'nos envian las empresas, nunca copiadas de otros portales: si quieres que la tuya sea '
                'de las primeras, <a href="/comunicados/#enviar">cuentanos tu noticia</a>.</p>'.format(
                    cat_nombre.lower()))
    filas = []
    for n in notas:
        filas.append(
            '<li style="border-bottom:1px solid var(--linea);padding:18px 0">'
            '<a href="/comunicados/{c}/{s}/" style="font-weight:600;font-size:17.5px">{t}</a>'
            '<div style="font-size:14px;color:var(--tinta-3);margin-top:4px">{e} &middot; {f}</div>'
            '</li>'.format(c=n["categoria"], s=n["slug"], t=n["titulo"],
                           e=n["empresa"], f=_fecha_larga(n["fecha"])))
    return '<ul style="list-style:none;padding:0;margin:0">' + "".join(filas) + "</ul>"


def pagina(n, cat_nombre):
    ruta = "/comunicados/{}/{}/".format(n["categoria"], n["slug"])
    bar, bar_ld = migas([("Inicio", "/"), ("Comunicados", "/comunicados/"),
                         (cat_nombre, "/comunicados/{}/".format(n["categoria"])),
                         (n["titulo"], None)])
    rel = "" if n.get("dofollow") else ' rel="nofollow"'
    web = ('<p><a href="https://{w}" target="_blank"{r}>{w}</a></p>'.format(w=n["web"], r=rel)
           if n.get("web") else "")
    cuerpo = """
{bar}
<main><div class="wrap"><div class="cols">
<article class="contenido">
<p class="num">Nota de prensa &middot; {cat}</p>
<h1>{titulo}</h1>
<p class="entradilla">{entradilla}</p>
<p style="font-size:14px;color:var(--tinta-3);border-bottom:1px solid var(--linea);
   padding-bottom:16px;margin-bottom:28px">Enviada por <strong style="color:var(--tinta-2)">{empresa}</strong>
   &middot; {fecha}</p>
{cuerpo}
<div style="border-top:1px solid var(--linea);margin-top:38px;padding-top:20px">
<h2 style="font-size:19px;margin:0 0 8px">Sobre {empresa}</h2>
{web}
<p style="font-size:14px;color:var(--tinta-3)">Esta nota de prensa la ha enviado {empresa} y se publica
tal como la remite su emisor. ComunicadosdePrensa.es no responde de su contenido.</p>
</div>
<div class="card" style="margin-top:38px">
  <h3>Publica tambien tu nota</h3>
  <p>La redactamos, la publicamos aqui y la enviamos a los medios de tu sector. Desde 95&nbsp;&euro; la
  nota suelta.</p>
  <a href="/precios/#cotizar" class="btn">Pedir presupuesto</a>
</div>
</article>
{caja}
</div></div></main>
""".format(bar=bar, cat=cat_nombre, titulo=n["titulo"], entradilla=n["entradilla"],
           empresa=n["empresa"], fecha=_fecha_larga(n["fecha"]), cuerpo=n["cuerpo"],
           web=web, caja=CAJA_LATERAL)

    ld = {
        "@context": "https://schema.org", "@type": "NewsArticle",
        "headline": n["titulo"], "description": n["entradilla"],
        "datePublished": n["fecha"], "dateModified": n["fecha"],
        "mainEntityOfPage": {"@type": "WebPage", "@id": SITE + ruta},
        "author": {"@type": "Organization", "name": n["empresa"]},
        "publisher": {"@type": "Organization", "name": "ComunicadosdePrensa.es", "url": SITE},
        "inLanguage": "es-ES",
    }
    titulo = "{} | Nota de prensa".format(n["titulo"])
    return escribir(ruta, titulo, n["entradilla"][:155], cuerpo, [bar_ld, ld],
                    "/comunicados/", "article")


def todas(cats):
    """cats: lista (slug, nombre) de comunicados.CATS"""
    nombres = dict(cats)
    return [pagina(n, nombres.get(n["categoria"], "Comunicados")) for n in NOTAS]
