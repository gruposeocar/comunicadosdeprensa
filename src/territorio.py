# -*- coding: utf-8 -*-
"""Paginas por comunidad autonoma, construidas con los medios del directorio.

Cada pagina lista los medios reales de esa comunidad que hay en medios.py, asi
que el contenido cambia de una a otra y se actualiza solo al ampliar el
directorio."""
from paginas import pagina_servicio
from medios import MEDIOS

# comunidad -> (slug, nombre tal como se escribe, ambitos del directorio que la forman)
COMUNIDADES = [
    ("galicia", "Galicia", "gallega", ["Galicia", "A Coruna", "Lugo", "Ourense", "Pontevedra"]),
    ("andalucia", "Andalucia", "andaluza",
     ["Sevilla", "Granada", "Malaga", "Cadiz", "Cordoba", "Huelva", "Almeria", "Jaen"]),
    ("cataluna", "Cataluna", "catalana",
     ["Cataluna", "Barcelona", "Girona", "Lleida", "Tarragona"]),
    ("comunidad-valenciana", "la Comunidad Valenciana", "valenciana",
     ["Valencia", "Alicante", "Castellon"]),
    ("madrid", "Madrid", "madrilena", ["Madrid"]),
    ("pais-vasco", "el Pais Vasco", "vasca", ["Pais Vasco", "Araba", "Bizkaia", "Gipuzkoa"]),
    ("castilla-y-leon", "Castilla y Leon", "castellanoleonesa",
     ["Valladolid", "Burgos", "Leon", "Salamanca", "Zamora", "Palencia", "Soria", "Segovia", "Avila"]),
    ("castilla-la-mancha", "Castilla-La Mancha", "manchega",
     ["Castilla-La Mancha", "Toledo", "Albacete", "Ciudad Real", "Guadalajara", "Cuenca"]),
    ("aragon", "Aragon", "aragonesa", ["Aragon", "Zaragoza", "Huesca", "Teruel"]),
    ("canarias", "Canarias", "canaria", ["Las Palmas", "Santa Cruz de Tenerife"]),
    ("baleares", "Baleares", "balear", ["Baleares"]),
    ("murcia", "la Region de Murcia", "murciana", ["Murcia"]),
    ("asturias", "Asturias", "asturiana", ["Asturias"]),
    ("cantabria", "Cantabria", "cantabra", ["Cantabria"]),
    ("navarra", "Navarra", "navarra", ["Navarra"]),
    ("la-rioja", "La Rioja", "riojana", ["La Rioja"]),
    ("extremadura", "Extremadura", "extremena", ["Extremadura"]),
    ("ceuta-melilla", "Ceuta y Melilla", "de Ceuta y Melilla", ["Ceuta", "Melilla"]),
]

MINIMO = 3  # por debajo de esto la pagina no aporta nada y no se genera


def medios_de(ambitos):
    return sorted([m for m in MEDIOS if m[2] in ambitos], key=lambda x: (x[2], x[0]))


def tabla(lista):
    filas = "".join(
        '<tr><td><strong>{n}</strong></td><td>{a}</td><td>{s}</td>'
        '<td><a href="https://{d}" target="_blank" rel="nofollow noopener">{d}</a></td></tr>'.format(
            n=n, d=d, a=a, s=s) for n, d, a, s in lista)
    return ('<table><thead><tr><th>Medio</th><th>Ambito</th><th>Sector</th><th>Web</th></tr></thead>'
            '<tbody>{}</tbody></table>'.format(filas))


def pagina(slug, nombre, gentilicio, ambitos):
    lista = medios_de(ambitos)
    total = len(lista)
    provincias = sorted(set(m[2] for m in lista))
    sectores = sorted(set(m[3] for m in lista))
    generalistas = sum(1 for m in lista if m[3] == "Generalista")
    sectoriales = total - generalistas

    ruta = "/publicar-nota-de-prensa-en-{}/".format(slug)
    h1 = "Publicar una nota de prensa en {}".format(nombre)

    prov_txt = ", ".join(provincias[:-1]) + " y " + provincias[-1] if len(provincias) > 1 else provincias[0]
    sect_txt = ", ".join(s for s in sectores if s != "Generalista")

    secciones = """
<h2>Los {total} medios de {nombre} que tenemos localizados</h2>
<p>Estos son los medios con sede o edicion en {prov} que figuran en nuestro
<a href="/medios/">directorio</a>: {gen} generalistas y {sec} sectoriales. La tabla sale del mismo
directorio, asi que crece cuando lo ampliamos.</p>
{tabla}
<p style="font-size:15px;color:var(--tinta-3)">No publicamos correos de periodistas. El enlace lleva a
la web de cada medio, que es donde se localiza al redactor que cubre tu tema.</p>

<h2>A cuantos de estos escribir</h2>
<p>A todos no. Lo que funciona en una comunidad como {nombre} es elegir entre diez y veinte medios:
los generalistas de tu provincia, que son los que mas publican informacion de empresas de la zona, y
los especializados que cubran tu actividad.{sect_extra}</p>
<p>A esa lista le sumas los nacionales que encajen. Un lanzamiento con ambicion estatal necesita
nacionales; la apertura de un local, una obra o una contratacion en la zona rinde mucho mas en la
prensa de aqui, que tiene menos competencia por el espacio y mas interes en lo local.</p>

<h2>Qué hacemos nosotros</h2>
<p>Escribimos la nota con formato periodistico y la publicamos con enlace a tu web. El plan Basico
cubre 50 medios digitales por 179&nbsp;&euro; al mes, y si solo quieres una nota concreta, sin plan,
son 95&nbsp;&euro;. En los dos casos recibes el informe con el enlace de cada medio donde ha salido.</p>
<p>La publicacion esta garantizada por contrato: si tu nota no sale en el numero de medios contratado,
te devolvemos el dinero. Puedes ver el detalle en <a href="/precios/">precios</a>.</p>

<h2>Qué es noticia aqui y qué no</h2>
<p>En la prensa {gentilicio} entran bien la apertura de una sede o un local, una contratacion
relevante, una inversion, un premio, un acuerdo con otra empresa de la zona, un dato propio sobre el
sector en esta comunidad o la participacion en una feria. No entra que tu empresa exista, que tengas
web nueva o que estes contento con tu equipo. Si dudas de si tu caso da para noticia,
<a href="/precios/#cotizar">cuentanoslo</a> y te lo decimos antes de cobrarte nada.</p>
""".format(total=total, nombre=nombre, prov=prov_txt, tabla=tabla(lista),
           gen=generalistas, sec=sectoriales, gentilicio=gentilicio,
           sect_extra=(" En esta comunidad tenemos localizados medios de {}.".format(sect_txt)
                       if sect_txt else ""))

    preguntas = [
        ("Cuanto cuesta publicar una nota de prensa en {}".format(nombre),
         "Una nota suelta cuesta 95 euros y el plan mensual, 179 euros al mes por 50 medios digitales. "
         "Los planes de 349 y 599 euros al mes amplian a 70 y 80 medios y anaden distribucion por "
         "agencia nacional. Todos los precios son sin IVA y sin permanencia."),
        ("Publicáis solo en medios de {}".format(nombre),
         "No. La publicacion garantizada se reparte entre medios digitales de toda Espana, y dentro de "
         "ese reparto entran los de aqui cuando la noticia es local. Si lo que quieres es cobertura "
         "exclusivamente en esta comunidad, dinoslo al pedir el presupuesto."),
        ("Puedo enviarla yo mismo a estos medios",
         "Claro, y para eso publicamos el directorio entero y la guia. Si la escribes tu, empieza por "
         "la <a href=\"/guia/estructura-de-una-nota-de-prensa/\">estructura</a> y por "
         "<a href=\"/enviar-nota-de-prensa/\">como enviarla</a>. Nosotros cobramos por hacerlo y por "
         "garantizar la publicacion, no por el acceso a los contactos."),
        ("Cuanto tarda en publicarse",
         "El borrador lo tienes en 48 horas laborables desde que nos cuentas la noticia. Una vez lo "
         "apruebas, la publicacion tarda entre dos y cinco dias en el plan Basico y entre uno y tres "
         "en los superiores."),
    ]

    titulo = "Publicar una nota de prensa en {}: {} medios y precios".format(nombre, total)
    # Sin la lista de provincias: con ella la description se iba a 250 caracteres y Google
    # la cortaba. Las provincias siguen en el H2 y en la tabla de la propia pagina.
    desc = ("Cómo publicar una nota de prensa en {}: los {} medios que tenemos localizados, a "
            "cuáles escribir y cuánto cuesta con garantía desde 95 euros.".format(nombre, total))

    return pagina_servicio(
        ruta, h1, titulo, desc,
        "Los {} medios de {} que tenemos localizados, con su sector y su web, y lo que cuesta publicar "
        "tu nota en ellos con publicacion garantizada.".format(total, nombre),
        secciones, preguntas, activo="/medios/",
        migas_items=[("Inicio", "/"), ("Directorio de medios", "/medios/"), (h1, None)],
        precio=95)


def todas():
    rutas = []
    for slug, nombre, gentilicio, ambitos in COMUNIDADES:
        if len(medios_de(ambitos)) >= MINIMO:
            rutas.append(pagina(slug, nombre, gentilicio, ambitos))
    return rutas


def enlaces_html():
    """Bloque de enlaces para la pagina del directorio."""
    items = []
    for slug, nombre, _, ambitos in COMUNIDADES:
        n = len(medios_de(ambitos))
        if n >= MINIMO:
            items.append('<li><a href="/publicar-nota-de-prensa-en-{s}/">{n}</a> '
                         '<span style="color:var(--tinta-3)">({c} medios)</span></li>'.format(
                             s=slug, n=nombre[0].upper() + nombre[1:], c=n))
    return ('<ul style="list-style:none;padding:0;display:grid;'
            'grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:8px 24px">'
            + "".join(items) + "</ul>")
