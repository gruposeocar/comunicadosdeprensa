# -*- coding: utf-8 -*-
"""Paginas legales y contacto"""
from build import escribir, migas, FORMULARIO

EMPRESA = "Grupo Seocar S.L."
DIR = "Rua Republica Argentina 30-32, 3 Izq, 15404 Ferrol (A Coruna)"
MAIL = "hola@comunicadosdeprensa.es"
NIF = "B70592050"
REG = ("Registro Mercantil de A Coruna, tomo 3.692, folio 96, inscripcion 2, hoja C-58.674")


def simple(ruta, h1, titulo, desc, cuerpo_html):
    bar, bar_ld = migas([("Inicio", "/"), (h1, None)])
    cuerpo = """
{bar}
<main><div class="wrap">
<article class="contenido" style="padding-top:26px">
<h1>{h1}</h1>
{c}
</article>
</div></main>
""".format(bar=bar, h1=h1, c=cuerpo_html)
    return escribir(ruta, titulo, desc, cuerpo, [bar_ld])


def contacto():
    bar, bar_ld = migas([("Inicio", "/"), ("Contacto", None)])
    cuerpo = """
{bar}
<main><div class="wrap"><div class="cols">
<article class="contenido">
<h1>Contacto</h1>
<p class="entradilla">Cuentanos que quieres anunciar y te decimos si da para noticia, que plan encaja y
cuanto costaria. Respondemos en menos de 24 horas laborables.</p>
{form}
<h2>Otros datos</h2>
<p><strong>Correo:</strong> <a href="mailto:{mail}">{mail}</a><br>
<strong>Empresa:</strong> {emp}<br>
<strong>Direccion:</strong> {dir}</p>
<h2>Si eres periodista</h2>
<p>Si trabajas en un medio y quieres recibir las notas de prensa que distribuimos de tu sector o tu
provincia, escribenos y te damos de alta en el envio. Puedes darte de baja cuando quieras con un
solo correo.</p>
<h2>Si quieres aparecer en el directorio</h2>
<p>Si llevas un medio que no esta en nuestro <a href="/medios/">directorio</a> y crees que deberia
estar, dinoslo. Es gratuito y no pedimos nada a cambio.</p>
</article>
<aside class="aside">
  <div class="card">
    <h3>Respuesta rapida</h3>
    <p>De lunes a viernes respondemos el mismo dia. Si tienes un lanzamiento con fecha, dilo en el
    mensaje y lo priorizamos.</p>
  </div>
</aside>
</div></div></main>
""".format(bar=bar, form=FORMULARIO, mail=MAIL, emp=EMPRESA, dir=DIR)
    return escribir("/contacto/", "Contacto | ComunicadosdePrensa.es",
                    "Contacta con nosotros para publicar y distribuir tu nota de prensa. Respuesta en "
                    "menos de 24 horas laborables.", cuerpo, [bar_ld])


def aviso_legal():
    c = """
<h2>Datos identificativos</h2>
<p>En cumplimiento de la Ley 34/2002, de Servicios de la Sociedad de la Informacion y de Comercio
Electronico, se informa de que este sitio web es titularidad de:</p>
<ul>
  <li><strong>Titular:</strong> {emp}</li>
  <li><strong>NIF:</strong> {nif}</li>
  <li><strong>Domicilio:</strong> {dir}</li>
  <li><strong>Datos registrales:</strong> {reg}</li>
  <li><strong>Correo electronico:</strong> {mail}</li>
  <li><strong>Dominio:</strong> comunicadosdeprensa.es</li>
</ul>

<h2>Objeto</h2>
<p>Este sitio web ofrece servicios de redaccion, publicacion y distribucion de notas de prensa, asi
como contenidos informativos gratuitos sobre comunicacion corporativa.</p>

<h2>Condiciones de uso</h2>
<p>El acceso a este sitio web es gratuito salvo en lo relativo al coste de la conexion. El usuario se
compromete a utilizar el sitio conforme a la ley, a este aviso legal y a la buena fe.</p>

<h2>Propiedad intelectual</h2>
<p>Los contenidos de este sitio (textos, guias, plantillas y diseno) son titularidad de {emp} salvo
indicacion en contrario. Las plantillas y ejemplos publicados pueden utilizarse libremente para
elaborar notas de prensa propias. Queda prohibida su reproduccion masiva o su republicacion como
contenido propio en otros sitios web.</p>
<p>Las marcas, nombres comerciales y logotipos de terceros que puedan aparecer pertenecen a sus
titulares. Su mencion no implica relacion comercial ni recomendacion mutua.</p>

<h2>Enlaces a terceros</h2>
<p>Este sitio incluye enlaces a webs de medios de comunicacion con finalidad informativa. {emp} no se
responsabiliza de sus contenidos ni de su politica de privacidad.</p>

<h2>Responsabilidad</h2>
<p>{emp} no garantiza la publicacion de las notas de prensa distribuidas en medios de comunicacion
ajenos, dado que la decision editorial corresponde exclusivamente a cada medio. Si garantiza la
publicacion en sus propios canales y la realizacion del envio contratado.</p>

<h2>Legislacion aplicable</h2>
<p>Las presentes condiciones se rigen por la legislacion espanola. Para la resolucion de cualquier
controversia las partes se someten a los juzgados y tribunales del domicilio del usuario cuando este
tenga la condicion de consumidor.</p>
""".format(emp=EMPRESA, nif=NIF, reg=REG, dir=DIR, mail=MAIL)
    return simple("/aviso-legal/", "Aviso legal", "Aviso legal | ComunicadosdePrensa.es",
                  "Aviso legal e informacion del titular de comunicadosdeprensa.es.", c)


def privacidad():
    c = """
<h2>Responsable del tratamiento</h2>
<p><strong>{emp}</strong>, con domicilio en {dir} y correo de contacto {mail}.</p>

<h2>Que datos tratamos y para que</h2>
<table>
  <tr><th>Finalidad</th><th>Datos</th><th>Base legal</th><th>Conservacion</th></tr>
  <tr><td>Responder solicitudes de presupuesto</td><td>Nombre, email, telefono y mensaje</td>
      <td>Consentimiento del interesado</td><td>1 ano desde el ultimo contacto</td></tr>
  <tr><td>Prestacion del servicio contratado</td><td>Datos identificativos y de facturacion</td>
      <td>Ejecucion del contrato</td><td>6 anos (obligaciones fiscales)</td></tr>
  <tr><td>Envio de notas de prensa a periodistas</td><td>Datos profesionales de contacto</td>
      <td>Interes legitimo en comunicacion corporativa</td><td>Hasta solicitud de baja</td></tr>
</table>

<h2>Destinatarios</h2>
<p>No vendemos ni cedemos datos a terceros salvo obligacion legal. Utilizamos proveedores de
alojamiento y de correo electronico que actuan como encargados del tratamiento con contrato firmado.</p>
<p>La web usa además Google Analytics para medir su audiencia, de modo que Google trata datos de
navegación (como tu dirección IP y las páginas que visitas) como encargado del tratamiento, y puede
hacerlo fuera del Espacio Economico Europeo. Esos datos no se cruzan con los que nos facilitas en el
formulario. El detalle de las cookies que instala, y cómo rechazarlas, está en la
<a href="/cookies/">política de cookies</a>.</p>
<p>Cuando contratas un servicio de distribucion, los datos de contacto que figuren en tu nota de prensa
se envian a los medios seleccionados, ya que esa es la finalidad del servicio.</p>

<h2>Tus derechos</h2>
<p>Puedes ejercer los derechos de acceso, rectificacion, supresion, oposicion, limitacion y
portabilidad escribiendo a {mail}, indicando el derecho que ejerces. Si consideras que no hemos
atendido correctamente tu solicitud, puedes reclamar ante la Agencia Espanola de Proteccion de Datos
(<a href="https://www.aepd.es" rel="nofollow noopener" target="_blank">aepd.es</a>).</p>

<h2>Periodistas y medios</h2>
<p>Si eres periodista y has recibido una nota de prensa nuestra, tus datos profesionales proceden de
fuentes publicas (la web del propio medio) y los tratamos por interes legitimo en el marco de la
comunicacion corporativa. Puedes solicitar la baja respondiendo a cualquiera de nuestros correos o
escribiendo a {mail}, y la aplicamos de forma inmediata y definitiva.</p>

<h2>Seguridad</h2>
<p>Aplicamos medidas tecnicas y organizativas para proteger los datos. La web utiliza conexion cifrada
mediante certificado SSL.</p>
""".format(emp=EMPRESA, dir=DIR, mail=MAIL)
    return simple("/privacidad/", "Politica de privacidad",
                  "Politica de privacidad | ComunicadosdePrensa.es",
                  "Cómo tratamos tus datos personales: finalidades, base legal, plazos de conservacion y "
                  "cómo ejercer tus derechos.", c)



def condiciones():
    """Condiciones de contratacion: informacion previa, pago, plazos y
    desistimiento. Obligatorias al vender servicios por via electronica
    (arts. 27 y 28 LSSI) y, si el cliente es consumidor, por los arts. 97
    y 102 a 104 del TRLGDCU."""
    c = """
<p class="entradilla">Estas condiciones regulan la contratacion de los servicios de redaccion,
publicacion y distribucion de notas de prensa y de enlaces en medios que ofrece
comunicadosdeprensa.es. Al aceptar un presupuesto, el cliente acepta tambien estas condiciones.</p>

<h2>1. Quien presta el servicio</h2>
<p>{emp}, NIF {nif}, con domicilio en {dir} y correo electronico
<a href="mailto:{mail}">{mail}</a>. {reg}.</p>

<h2>2. Que se contrata</h2>
<p>Segun el plan o el servicio elegido:</p>
<ul>
  <li><strong>Redaccion:</strong> escribimos la nota en formato periodistico a partir de lo que nos
  cuentas. Nada se publica sin tu visto bueno previo.</li>
  <li><strong>Publicacion y distribucion:</strong> publicamos la nota en el numero de medios
  digitales que indique el plan contratado y la distribuimos por las agencias que correspondan.</li>
  <li><strong>Enlaces en medios de prensa:</strong> se presupuestan por separado, porque el precio
  depende de la autoridad de cada cabecera. El presupuesto indica el medio o los medios concretos.</li>
  <li><strong>Informe:</strong> al terminar recibes el enlace directo a cada publicacion.</li>
</ul>
<p>No garantizamos la publicacion en medios ajenos cuya decision editorial no controlamos, salvo en
el numero de medios que el plan recoja expresamente como publicacion garantizada.</p>

<h2>3. Precios e impuestos</h2>
<p>Los precios publicados en la pagina de <a href="/precios/">precios</a> no incluyen el IVA, que se
anade en la factura al tipo que corresponda. El presupuesto que te enviamos indica siempre el precio
final con impuestos, lo que incluye cada servicio y el plazo de publicacion.</p>

<h2>4. Como se contrata</h2>
<p>Pides presupuesto por el formulario o por correo. Te enviamos el presupuesto con el detalle del
servicio, el precio con impuestos, el plazo y estas condiciones. El contrato queda formalizado
cuando aceptas ese presupuesto por escrito, por correo electronico. Te confirmamos la recepcion de
tu aceptacion en las 24 horas laborables siguientes, conforme al articulo 28 de la Ley 34/2002.</p>
<p>Guardamos el presupuesto aceptado y el intercambio de correos. Puedes pedirnos una copia cuando
quieras.</p>

<h2>5. Pago</h2>
<p>Los planes mensuales se pagan por adelantado, por transferencia o por domiciliacion, y se renuevan
mes a mes sin permanencia: puedes pausar o dar de baja el plan avisando antes de la siguiente
renovacion. Los pagos trimestrales y anuales por adelantado llevan el descuento publicado en la
pagina de precios. Las notas sueltas y los enlaces se pagan una sola vez, antes de la publicacion.</p>

<h2>6. Plazos</h2>
<p>El plazo de publicacion es el que figure en el presupuesto y empieza a contar desde que apruebas
el texto de la nota. Si no podemos cumplirlo por una causa que nos sea imputable, te lo decimos y
puedes elegir entre esperar a una nueva fecha o recuperar el importe de la parte no prestada.</p>

<h2>7. Garantia de publicacion</h2>
<p>En los planes con publicacion garantizada, si tu nota no sale en el numero de medios contratado te
devolvemos el importe del plan de ese mes. La devolucion se hace por la misma via por la que pagaste,
en un plazo maximo de 14 dias naturales desde que lo comprobamos.</p>

<h2>8. Derecho de desistimiento</h2>
<p>Si contratas como <strong>consumidor</strong>, es decir, al margen de una actividad empresarial o
profesional, tienes derecho a desistir del contrato en el plazo de <strong>14 dias naturales</strong>
desde que lo formalizas, sin necesidad de justificarlo y sin penalizacion. Para ejercerlo basta con
que nos lo comuniques por correo a <a href="mailto:{mail}">{mail}</a>; te confirmaremos la recepcion
y te devolveremos el importe en un plazo maximo de 14 dias naturales desde que recibamos tu
comunicacion.</p>
<p>Ahora bien, la mayor parte de nuestros clientes quiere que empecemos cuanto antes, y el servicio
suele estar terminado antes de que acaben esos 14 dias. Por eso, al aceptar el presupuesto te
pedimos que indiques <strong>expresamente</strong> si quieres que empecemos de inmediato. Si lo
pides, la ley nos obliga a advertirte de dos cosas:</p>
<ul>
  <li>Si el servicio se presta <strong>por completo</strong> dentro de esos 14 dias, con tu
  consentimiento previo y expreso, <strong>pierdes el derecho de desistimiento</strong> una vez
  ejecutado (articulo 103.a del Real Decreto Legislativo 1/2007).</li>
  <li>Si desistes con el servicio <strong>empezado pero no terminado</strong>, nos debes la parte
  proporcional de lo ya ejecutado hasta ese momento (articulo 108.3).</li>
</ul>
<p>Si prefieres no renunciar, no pasa nada: esperamos los 14 dias y empezamos despues. La nota se
publica igual, solo que mas tarde. Si contratas como empresa o como autonomo en el ejercicio de tu
actividad, este derecho no te aplica.</p>
<p>Puedes usar este texto para desistir, aunque no es obligatorio:
<em>"Por la presente le comunico que desisto del contrato de prestacion del servicio de [servicio
contratado], solicitado el [fecha]. Nombre del consumidor: [nombre]. Fecha: [fecha]."</em></p>

<h2>9. Contenido de las notas</h2>
<p>Respondes de que la informacion que nos facilitas es veraz y de que tienes derecho a difundir los
textos, las imagenes y las marcas que nos envies. No publicamos contenido enganoso, difamatorio, que
infrinja derechos de terceros o que vulnere la legislacion de publicidad. Si detectamos algo asi,
te lo decimos y, si no se corrige, cancelamos el encargo devolviendo la parte no prestada.</p>
<p>Las notas publicadas quedan en los medios de forma indefinida. Si necesitas retirar una, lo
pedimos al medio, pero la decision final es suya.</p>

<h2>10. Reclamaciones y resolucion de conflictos</h2>
<p>Para cualquier reclamacion escribe a <a href="mailto:{mail}">{mail}</a>. Te responderemos en un
plazo maximo de un mes. Si eres consumidor, puedes acudir tambien a la plataforma de resolucion de
litigios en linea de la Comision Europea en
<a href="https://ec.europa.eu/consumers/odr" target="_blank" rel="noopener">ec.europa.eu/consumers/odr</a>,
o a las juntas arbitrales de consumo.</p>

<h2>11. Ley aplicable</h2>
<p>Se aplica la legislacion espanola. Si el cliente es consumidor, seran competentes los juzgados de
su domicilio; en los demas casos, los de A Coruna.</p>

<h2>12. Cambios</h2>
<p>Podemos modificar estas condiciones. La version aplicable a cada contrato es la vigente el dia en
que se acepta el presupuesto, que te enviamos junto con el.</p>
""".format(emp=EMPRESA, nif=NIF, reg=REG, dir=DIR, mail=MAIL)
    return simple("/condiciones-de-contratacion/", "Condiciones de contratacion",
                  "Condiciones de contratacion | ComunicadosdePrensa.es",
                  "Como se contrata, precios e impuestos, formas de pago, plazos, garantia de "
                  "publicacion y derecho de desistimiento de los servicios de comunicadosdeprensa.es.", c)

def cookies():
    c = """
<h2>Qué cookies usamos</h2>
<p>Esta web utiliza <strong>cookies de analitica</strong> de Google Analytics 4, para saber cuánta
gente nos visita y qué páginas lee. <strong>No usamos cookies de publicidad</strong>: no hay pixeles
publicitarios, ni remarketing, ni venta de datos, ni perfilado para anunciarte nada.</p>

<h2>Cookies de analitica</h2>
<p>Son cookies propias, instaladas desde este dominio, cuyo contenido se envía a Google para elaborar
las estadísticas de uso de la web.</p>
<table>
<thead><tr><th>Cookie</th><th>Para qué sirve</th><th>Duración</th><th>Quién la trata</th></tr></thead>
<tbody>
<tr><td><code>_ga</code></td><td>Distinguir una visita de otra, para no contar dos veces a la misma
persona</td><td>2 anos</td><td>Google</td></tr>
<tr><td><code>_ga_YS4TGE2FR8</code></td><td>Mantener el estado de la sesión de Google Analytics 4
</td><td>2 anos</td><td>Google</td></tr>
</tbody>
</table>
<p>La analítica está configurada para medir audiencia, no para identificarte: no cruzamos estos datos
con los que nos das en el formulario, ni los usamos para tomar decisiones sobre ti. Los informes que
vemos son agregados (páginas más vistas, de qué país llega la gente, qué buscaron).</p>

<h2>Cookies tecnicas</h2>
<p>El servidor puede generar cookies estrictamente necesarias para el funcionamiento del sitio y para
la seguridad de la conexion. Estas cookies están exentas del deber de consentimiento previo segun el
articulo 22.2 de la LSSI y la guia de la Agencia Espanola de Proteccion de Datos. Las de analítica
de la tabla de arriba no están exentas.</p>

<h2>Servicios de terceros</h2>
<p>Google Analytics lo presta Google, que actúa como encargado del tratamiento y puede tratar los
datos fuera del Espacio Economico Europeo. Puedes consultar cómo trata Google los datos de
Analytics en su propia politica de privacidad.</p>
<p>El formulario de contacto se procesa mediante un servicio externo de envio de formularios, que trata
unicamente los datos que tu introduces para hacernoslos llegar.</p>
<p>Las tipografias de la web se sirven desde este mismo dominio, asi que tu navegador no se conecta a
ningun servidor de terceros para cargarlas.</p>
<p>Los enlaces a medios de comunicacion que aparecen en el directorio llevan a webs de terceros que si
pueden utilizar cookies propias. Te recomendamos consultar sus respectivas politicas.</p>

<h2>Cómo rechazar o eliminar las cookies</h2>
<p>Puedes configurar tu navegador para bloquear o eliminar cookies en cualquier momento desde las
opciones de privacidad de Chrome, Firefox, Safari o Edge. También puedes instalar el complemento de
inhabilitación de Google Analytics para navegadores, que impide que cualquier web envíe tus datos de
navegacion a Google Analytics.</p>
<p>Bloquear o eliminar estas cookies no impide navegar por esta web: todo sigue funcionando igual, y
lo único que pasa es que tu visita no se cuenta en nuestras estadísticas.</p>

<h2>Actualizaciones</h2>
<p>Esta politica se actualiza cuando cambian las cookies que instala la web. Ultima revision: 2 de
enero de 2027, al declarar las cookies de analitica.</p>
"""
    return simple("/cookies/", "Politica de cookies", "Politica de cookies | ComunicadosdePrensa.es",
                  "Qué cookies instala esta web, para qué sirven y cuánto duran, y cómo rechazarlas o "
                  "eliminarlas desde tu navegador.", c)
