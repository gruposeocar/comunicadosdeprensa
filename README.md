# comunicadosdeprensa.es

Web estática de ComunicadosdePrensa.es. Servicio de redacción, publicación y
distribución de notas de prensa, más guía de contenidos y directorio de medios.

## Estructura

- Raíz: la web ya generada, lista para servir. Es lo que Hostinger despliega.
- `src/`: el generador en Python que produce esa web.

## Cómo pedir cambios

**Los `.html` de la raíz no se editan nunca a mano.** Son la salida del
generador: la siguiente regeneración los sobrescribe y el cambio se pierde.
Todos los cambios, hasta corregir una coma, van en `src/` y de ahí a la raíz:

```bash
cd src && python3 main.py      # escribe en src/dist/
cd .. && cp -r src/dist/. .    # lleva el resultado a la raíz
```

Antes de publicar, comprobar que `python3 main.py` termina sin errores, que
cada página tocada conserva su `<title>`, su `<meta name="description">` y su
`<link rel="canonical">`, que todos los bloques `application/ld+json` parsean
como JSON y que no quedan llaves de formato sin sustituir en el HTML generado.

Si hay que añadir algo a la plantilla de `build.py`, el hueco `{...}` necesita
su sustitución: o se pasa como argumento en `escribir()`, o se resuelve con un
`BASE.replace()` junto a los de `{css_v}` y `{GA_TAG}`. Un hueco sin rellenar
hace que `main.py` falle entero. Si el texto que se inserta lleva llaves (por
ejemplo javascript), hay que duplicarlas para que `BASE.format()` las respete.

## Ficheros del generador

| Fichero | Contenido |
| --- | --- |
| `build.py` | Plantilla HTML, schema.org, pie, FAQ y utilidades |
| `estilos.py` | La hoja de estilos (la importa `build.py`) |
| `graficos.py` | Los gráficos propios en SVG |
| `paginas.py` | Portada y función base de páginas de servicio |
| `servicios.py` | Páginas comerciales y precios |
| `planes.py` | Los planes y sus precios, en un solo sitio |
| `guias.py` | Índice de la guía, estructura, qué es, cómo hacerla, formato |
| `guias2.py` | Ejemplos, plantilla, eventos, diferencias, inglés |
| `comunicados.py` | Las páginas de comunicados por categoría y sector |
| `notas.py` | Las notas de prensa ya publicadas |
| `medios.py` | Directorio de medios |
| `territorio.py` | Páginas por comunidad, construidas con `medios.py` |
| `legal.py` | Contacto, aviso legal, condiciones, privacidad y cookies |
| `acentos.py` | Pase de acentuación del HTML generado |
| `main.py` | Orquesta todo y genera sitemap, robots, `.htaccess` y 404 |

Los interrogativos (qué, cómo, dónde, cuándo, cuánto, quién) no los puede
acentuar `acentos.py`, porque dependen del contexto: se escriben ya con tilde
en el texto del generador.

Una comunidad solo genera su página si el directorio tiene al menos `MINIMO`
medios suyos (`territorio.py`). Ampliar `medios.py` crea páginas nuevas solo.

## Pendiente

- Crear la cuenta de correo `hola@comunicadosdeprensa.es` en Hostinger (el
  formulario de contacto envía ahí).
- Ampliar el directorio de medios por tandas verificadas. Faltan medios de
  Asturias, Cantabria y Navarra: con uno más verificado en cada una saldría su
  página por comunidad, que hoy no existe.
- La política de cookies dice que la web no usa cookies de analítica, y desde
  el 25/12/2026 lleva Google Analytics en las 52 páginas. Hay que decidir entre
  quitar la analítica, cambiar el texto y pedir consentimiento, o medir sin
  cookies.
