# -*- coding: utf-8 -*-
"""Planes mensuales: una sola definicion para la portada y para /precios/."""
from graficos import cobertura

PLANES = [
    ("Basico", "Para empezar y probarlo", 179, 50,
     ["Redaccion periodistica incluida", "Publicacion en 50 medios digitales",
      "Enlace a tu web en cada publicacion", "Indexacion en Google News",
      "Informe con el enlace de cada medio", "Publicacion en 2 a 5 dias"], False),
    ("Alcance", "El que contrata casi todo el mundo", 349, 70,
     ["Todo lo del plan Basico", "Publicacion en 70 medios digitales",
      "Distribucion por agencia nacional", "Optimizacion para buscadores con IA",
      "Publicacion en 1 a 3 dias", "Revision del texto contigo"], True),
    ("Autoridad", "Para lanzamientos y marcas", 599, 80,
     ["Todo lo del plan Alcance", "Publicacion en 80 medios digitales",
      "Distribucion por dos agencias nacionales", "Prioridad de publicacion",
      "Asesoramiento sobre el angulo noticiable", "Informe ampliado de repercusion"], False),
]

TARJETA = """
  <div class="plan{dest}">
    {etq}
    <h3>{nombre}</h3>
    <p style="font-size:15px;margin:0;color:var(--tinta-3)">{lema}</p>
    <div class="precio">{precio}&nbsp;&euro; <small>/mes</small></div>
    <p style="font-size:14px;margin:0;color:var(--tinta-3)">sin IVA, sin permanencia</p>
    <div class="cobertura">{cob}</div>
    <ul>{lis}</ul>
    <a href="{enlace}" class="btn{ghost}">Empezar con {nombre}</a>
  </div>"""


def tarjetas(enlace="#cotizar", puntos_max=None):
    """Las tres tarjetas de plan. puntos_max recorta la lista de ventajas."""
    out = ""
    for nombre, lema, precio, medios_n, puntos, destacado in PLANES:
        lista = puntos[:puntos_max] if puntos_max else puntos
        out += TARJETA.format(
            dest=" destacado" if destacado else "",
            etq='<span class="etiqueta">El mas contratado</span>' if destacado else "",
            nombre=nombre, lema=lema, precio=precio,
            lis="".join("<li>{}</li>".format(p) for p in lista),
            ghost=" ghost" if destacado else " ghost",
            enlace=enlace,
            cob=cobertura(medios_n, "{} MEDIOS".format(medios_n), oscuro=destacado))
    return out


DESCUENTOS = [
    ("Pago trimestral por adelantado", "-10&nbsp;%"),
    ("Pago anual por adelantado", "-20&nbsp;%"),
    ("Agencias y revendedores", "tarifa en marca blanca"),
    ("Asociaciones y colegios profesionales", "condiciones para sus asociados"),
]


def franja_descuentos():
    """Franja compacta de descuentos, para ir justo debajo de las tarjetas."""
    trozos = "".join(
        "<span>{}: <b>{}</b></span>".format(situacion, valor)
        for situacion, valor in DESCUENTOS)
    return '<div class="descuentos">' + trozos + '</div>'
