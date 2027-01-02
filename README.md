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
hace que `main.py` falle entero, que es lo que pasó con la etiqueta de Analytics
entre el 25/12/2026 y el 02/01/2027. Si el texto que se inserta lleva llaves (por
ejemplo javascript), hay que duplicarlas para que `BASE.format()` las respete.

## Despliegue

Hostinger tiene el repositorio conectado con implementación automática de
`main` sobre `public_html`: lo que entra en `main` se publica en segundos. No
hay GitHub Actions ni ningún paso manual, así que no hay nada que comprobar con
`gh run`. Para deshacer algo ya publicado, `git revert` del commit y subirlo.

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
medios suyos (`territorio.py`), así que ampliar `medios.py` da páginas nuevas
por sí solo, sin tocar nada más.

## Pendiente

- Crear la cuenta de correo `hola@comunicadosdeprensa.es` en Hostinger (el
  formulario de contacto envía ahí).
- Ampliar el directorio de medios por tandas verificadas. Navarra es la única
  comunidad que sigue sin página: tiene 2 medios en el directorio y hacen falta
  3. Con una cabecera navarra más, verificada, su página sale sola. Descartados
  por no acreditar que sigan publicando: Navarra Capital. Descartado por ámbito:
  naiz.eus, que es de toda Euskal Herria y no navarro.
- Banner de consentimiento. La web lleva Google Analytics 4 y lo declara en
  `/cookies/` y en `/privacidad/`, pero no pide consentimiento previo, que es lo
  que exigen el artículo 22.2 de la LSSI y el RGPD para las cookies de analítica.
  Declararlas es necesario, pero no basta. Falta un banner que bloquee la
  etiqueta hasta que la persona acepte, con rechazar tan fácil como aceptar.
  Mientras no esté, ese es el punto flojo del cumplimiento.
- Si se cambia la propiedad de Analytics, hay que cambiar también el nombre de
  la cookie declarado en `legal.py`: es `_ga_` más el ID sin el `G-`.
