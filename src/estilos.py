# -*- coding: utf-8 -*-
"""Hoja de estilos del sitio. Sistema visual: Space Grotesk + Inter, cabecera
y portada oscuras, acento azul y verde de garantia.

Los nombres de las variables (--acento, --tinta, --linea, --radio...) se
mantienen porque los SVG de graficos.py los usan directamente."""

CSS = """
/* Tipografias servidas desde el propio dominio (antes venian de Google Fonts,
   que bloqueaba el pintado 750 ms y enviaba la IP del visitante a Google). */
@font-face {
  font-family: 'Inter';
  font-style: normal;
  font-weight: 400 700;
  font-display: swap;
  src: url(/fuentes/inter-latin-ext-400-700.woff2) format('woff2');
  unicode-range: U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2C60-2C7F, U+A720-A7FF;
}
@font-face {
  font-family: 'Inter';
  font-style: normal;
  font-weight: 400 700;
  font-display: swap;
  src: url(/fuentes/inter-latin-400-700.woff2) format('woff2');
  unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD;
}
@font-face {
  font-family: 'Space Grotesk';
  font-style: normal;
  font-weight: 500 700;
  font-display: swap;
  src: url(/fuentes/space-grotesk-latin-ext-500-700.woff2) format('woff2');
  unicode-range: U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2C60-2C7F, U+A720-A7FF;
}
@font-face {
  font-family: 'Space Grotesk';
  font-style: normal;
  font-weight: 500 700;
  font-display: swap;
  src: url(/fuentes/space-grotesk-latin-500-700.woff2) format('woff2');
  unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD;
}

:root{
  --tinta:#0e1220; --tinta-2:#434c62; --tinta-3:#5e6679;
  --linea:#e1e5f0; --fondo:#ffffff; --crema:#f6f7fb;
  --acento:#2f5be0; --acento-2:#1e3fa8; --destacado:#0e9f6e;
  --noche:#161c2e; --noche-2:#222a42; --claro-1:#afb8cb; --claro-2:#8c96ad;
  --radio:12px; --radio-s:9px; --ancho:1140px;
  --sans:Inter,-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif;
  --display:'Space Grotesk',Inter,-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;font-family:var(--sans);color:var(--tinta);background:var(--fondo);
  line-height:1.7;font-size:17px;-webkit-font-smoothing:antialiased}
h1,h2,h3,h4,.display{font-family:var(--display);font-weight:700}
.sans{font-family:var(--sans)}
.wrap{max-width:var(--ancho);margin:0 auto;padding:0 24px}
a{color:var(--acento);text-decoration:none}
a:hover{text-decoration:underline}
img{max-width:100%;height:auto}

/* cabecera */
header.top{background:var(--tinta);position:sticky;top:0;z-index:50}
.top .wrap{display:flex;align-items:center;justify-content:space-between;height:66px;gap:24px}
.logo{display:flex;align-items:center;gap:9px;text-decoration:none!important}
.logo-txt{font-family:var(--display);font-weight:700;font-size:19px;color:#fff;
  letter-spacing:-.3px;white-space:nowrap}
.logo-txt span{color:#6e97ff}
@media(max-width:480px){.logo-txt{font-size:16px}}
nav.main{display:flex;gap:23px;align-items:center}
nav.main a{font-size:14.5px;color:var(--claro-1);font-weight:500}
nav.main a:hover{color:#fff;text-decoration:none}
.btn{display:inline-block;background:var(--acento);color:#fff!important;padding:11px 20px;
  border-radius:var(--radio-s);font-family:var(--sans);font-size:14.5px;font-weight:600;
  text-decoration:none!important;border:0;cursor:pointer;transition:background .15s,border-color .15s}
.btn:hover{background:var(--acento-2)}
.btn.ghost{background:transparent;color:var(--tinta)!important;border:1px solid #c9d0e0}
.btn.ghost:hover{background:var(--crema);border-color:#aab3c8}
.btn.lg{padding:15px 28px;font-size:16px}
.btn.bloque-ancho{display:block;width:100%;text-align:center}
.menu-btn{display:none;background:none;border:0;font-size:24px;cursor:pointer;color:#fff}

/* hero */
.hero{padding:56px 0 50px;border-bottom:1px solid var(--linea)}
.hero h1{font-size:46px;line-height:1.1;margin:0 0 18px;letter-spacing:-1.4px}
.hero .entradilla{font-size:20px;color:var(--tinta-2);max-width:700px;margin:0 0 28px}
.hero-cta{display:flex;gap:13px;flex-wrap:wrap;align-items:center}
.hero-nota{font-size:14px;color:var(--tinta-3);margin:18px 0 0}

.hero.oscuro{background:var(--tinta);color:#fff;border-bottom:0;padding:54px 0 60px}
.hero.oscuro h1{font-size:54px;letter-spacing:-1.8px;color:#fff}
.hero.oscuro .entradilla{color:var(--claro-1);font-size:20px;max-width:560px}
.hero.oscuro .hero-nota{color:var(--claro-2)}
.hero.oscuro .btn.ghost{background:#1a2034;color:#fff!important;border-color:var(--noche-2)}
.hero.oscuro .btn.ghost:hover{background:var(--noche-2)}
.hero-dos{display:flex;flex-wrap:wrap;gap:52px;align-items:flex-start}
.hero-dos .col-texto{flex:999 1 540px;min-width:0}
.hero-dos .col-lado{flex:1 1 380px;min-width:330px}
.badge{display:inline-flex;align-items:center;gap:9px;background:#15301f;border:1px solid #1f5236;
  border-radius:999px;padding:7px 15px;margin-bottom:22px;font-size:12px;font-weight:600;
  letter-spacing:.8px;text-transform:uppercase;color:#6ee7b7}
.badge .punto{width:7px;height:7px;border-radius:999px;background:#34d399;display:inline-block}

/* metricas del hero */
.metricas{display:flex;gap:34px;flex-wrap:wrap;border-top:1px solid var(--noche-2);
  padding-top:22px;margin-top:26px}
.metricas .cifra{font-family:var(--display);font-size:27px;font-weight:700;color:#fff;line-height:1.2}
.metricas .pie-cifra{font-size:13px;color:var(--claro-2)}

/* tarjeta de informe */
.informe{background:var(--noche);border:1px solid #28304a;border-radius:14px;padding:22px}
.informe-top{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:18px}
.informe-eti{font-size:12px;font-weight:600;letter-spacing:.9px;text-transform:uppercase;color:var(--claro-2)}
.informe-cuenta{font-size:12px;font-weight:600;color:#6ee7b7;background:#15301f;border-radius:6px;padding:5px 10px;white-space:nowrap}
.informe-lista{display:flex;flex-direction:column;gap:1px;background:var(--noche-2);border-radius:10px;overflow:hidden}
.informe-fila{background:var(--tinta);padding:13px 15px;display:flex;justify-content:space-between;align-items:center;gap:12px}
.informe-fila .medio{font-size:14.5px;font-weight:600;color:#e7ebf4;line-height:1.4}
.informe-fila .detalle{font-size:12.5px;color:#7f89a0;line-height:1.4}
.informe-fila .marca{font-size:11.5px;font-weight:600;color:#6e97ff;white-space:nowrap}
.informe-fila .marca.verde{color:#6ee7b7}
.informe-fila .marca.gris{color:#8c96ad}
.informe p.nota{margin:16px 0 0;font-size:13px;line-height:1.55;color:#7f89a0}

/* contenido */
main{padding:0 0 64px}
article h1{font-size:42px;line-height:1.12;letter-spacing:-1.3px;margin:0 0 16px}
article h2{font-size:28px;line-height:1.25;margin:46px 0 14px;letter-spacing:-.7px}
article h3{font-size:20px;line-height:1.35;margin:32px 0 10px;letter-spacing:-.3px}
article p{margin:0 0 18px}
article ul,article ol{margin:0 0 20px;padding-left:22px}
article li{margin-bottom:9px}
.entradilla{font-size:20px;color:var(--tinta-2);line-height:1.6}
.contenido{max-width:720px}
.cols{display:grid;grid-template-columns:1fr 330px;gap:56px;align-items:start;padding-top:38px}
/* Las columnas pueden encogerse por debajo del ancho de su contenido; si no,
   una tabla ancha estiraba la pagina hacia los lados en el movil. */
.cols,.cols>*{min-width:0}

/* caja lateral */
.aside{position:sticky;top:90px}
.card{border:1px solid var(--linea);border-radius:var(--radio);padding:22px;background:var(--crema);margin-bottom:18px}
.card h3{font-size:17px;margin:0 0 10px;letter-spacing:-.2px}
.card p{font-size:15px;color:var(--tinta-2);margin:0 0 14px;line-height:1.6}
.card .btn{display:block;width:100%;text-align:center}

/* bloques */
.bloque{padding:54px 0;border-top:1px solid var(--linea)}
.bloque.crema{background:var(--crema);border-top:1px solid var(--linea);border-bottom:1px solid var(--linea)}
.bloque.noche{background:var(--tinta);color:#fff;border:0}
.bloque.noche h2{color:#fff}
.bloque.noche .sub{color:var(--claro-1)}
.bloque h2{font-size:33px;margin:0 0 10px;letter-spacing:-1px;line-height:1.2}
.bloque .sub{font-size:18px;color:var(--tinta-2);max-width:660px;margin:0 0 32px}
.bloque .eti{font-size:12px;font-weight:600;letter-spacing:.9px;text-transform:uppercase;
  color:var(--acento);margin-bottom:10px}
.rejilla{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.rejilla.dos{grid-template-columns:repeat(2,minmax(0,1fr))}
.rejilla.cuatro{grid-template-columns:repeat(4,minmax(0,1fr))}
.caja{border:1px solid var(--linea);border-radius:var(--radio);padding:24px;background:#fff}
.bloque.crema .caja{background:#fff}
.caja.lisa{border:0;background:var(--crema)}
.caja h3{font-size:18px;margin:0 0 9px;line-height:1.3}
.caja p{font-size:15px;color:var(--tinta-2);margin:0;line-height:1.6}
.num{font-size:12px;font-weight:600;color:var(--acento);letter-spacing:.9px;
  text-transform:uppercase;margin-bottom:8px}
.num.circulo{font-family:var(--display);width:32px;height:32px;border-radius:var(--radio-s);
  background:var(--acento);color:#fff;font-size:15px;font-weight:700;display:flex;
  align-items:center;justify-content:center;margin-bottom:14px;letter-spacing:0}
.dato-grande{font-family:var(--display);font-size:62px;font-weight:700;line-height:1;
  letter-spacing:-2px;color:var(--tinta)}

/* precios */
.precios{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;align-items:start}
.plan{border:1px solid var(--linea);border-radius:14px;padding:28px;background:#fff;position:relative}
.plan.destacado{background:var(--tinta);border-color:var(--tinta);color:#fff;
  box-shadow:0 14px 40px rgba(14,18,32,.18)}
.plan.destacado h3,.plan.destacado .precio{color:#fff}
.plan.destacado p{color:var(--claro-1)!important}
.plan.destacado ul li{color:#d3d9e6}
.plan.destacado ul li:before{border-color:#6ee7b7}
.plan .etiqueta{display:block;font-size:12px;font-weight:600;letter-spacing:.9px;
  text-transform:uppercase;color:#6ee7b7;margin-bottom:9px}
.plan h3{font-size:20px;margin:0 0 4px;letter-spacing:-.3px}
.plan .precio{font-family:var(--display);font-size:42px;font-weight:700;letter-spacing:-1.5px;margin:14px 0 4px;line-height:1}
.plan .precio small{font-family:var(--sans);font-size:15px;font-weight:500;color:var(--tinta-3);letter-spacing:0}
.plan.destacado .precio small{color:var(--claro-2)}
.plan ul{list-style:none;padding:0;margin:20px 0 24px;font-size:14.5px}
.plan ul li{padding-left:25px;position:relative;margin-bottom:11px;color:var(--tinta-2);line-height:1.55}
.plan ul li:before{content:"";position:absolute;left:0;top:7px;width:13px;height:7px;
  border-left:2px solid var(--acento);border-bottom:2px solid var(--acento);transform:rotate(-45deg)}
.plan .btn{display:block;width:100%;text-align:center}
.plan.destacado .btn.ghost{background:var(--acento);color:#fff!important;border-color:var(--acento)}
.plan.destacado .btn.ghost:hover{background:var(--acento-2)}

/* franja de descuentos bajo los planes */
.descuentos{background:var(--crema);border:1px solid var(--linea);border-radius:14px;
  padding:20px 24px;display:flex;gap:14px 30px;flex-wrap:wrap;font-size:14.5px;color:var(--tinta-2)}
.descuentos b{color:var(--tinta);font-weight:600}

/* tablas */
table{width:100%;border-collapse:collapse;margin:24px 0;font-size:15px}
/* Movil: las tablas anchas se deslizan dentro de su caja en vez de empujar
   la pagina hacia los lados. */
@media(max-width:760px){table{display:block;overflow-x:auto;-webkit-overflow-scrolling:touch;font-size:14px}}
th{text-align:left;padding:13px 14px;background:var(--crema);border-bottom:1px solid var(--linea);
  font-weight:600;font-family:var(--display);font-size:14px}
td{padding:13px 14px;border-bottom:1px solid var(--linea);vertical-align:top;color:var(--tinta-2)}
tr:hover td{background:#fafbfe}

/* faq */
.faq{border-top:1px solid var(--linea);margin-top:16px}
.faq details{border-bottom:1px solid var(--linea);padding:18px 0}
.faq summary{font-weight:600;font-family:var(--display);cursor:pointer;font-size:17.5px;
  list-style:none;position:relative;padding-right:32px;letter-spacing:-.2px}
.faq summary::-webkit-details-marker{display:none}
.faq summary:after{content:"+";position:absolute;right:4px;top:-4px;font-size:25px;
  color:var(--acento);font-weight:400;font-family:var(--sans)}
.faq details[open] summary:after{content:"\\2212"}
.faq p{margin:14px 0 0;color:var(--tinta-2)}

/* migas */
.migas{font-size:14px;color:var(--tinta-3);padding:18px 0 0}
.migas a{color:var(--tinta-3)}

/* formulario */
form.cot{display:grid;grid-template-columns:minmax(0,1fr);gap:14px;max-width:560px}
form.cot label{font-size:13.5px;font-weight:600;margin-bottom:-8px}
form.cot input,form.cot select,form.cot textarea{width:100%;max-width:100%;padding:13px 14px;border:1px solid #d3d9e6;
  border-radius:var(--radio-s);font-size:16px;font-family:inherit;background:#fff;color:var(--tinta)}
form.cot input:focus,form.cot select:focus,form.cot textarea:focus{outline:2px solid var(--acento);
  outline-offset:1px;border-color:var(--acento)}
form.cot textarea{min-height:110px;resize:vertical}
form.cot .legal{font-size:13px;color:var(--tinta-3);line-height:1.55}

/* directorio */
.filtros{display:flex;gap:10px;flex-wrap:wrap;margin:24px 0}
.filtros select,.filtros input{padding:11px 13px;border:1px solid #d3d9e6;
  border-radius:var(--radio-s);font-size:15px;font-family:inherit}
.contador{font-size:14px;color:var(--tinta-3);margin-bottom:10px}

/* pie */
footer.pie{background:var(--tinta);color:var(--claro-1);padding:52px 0 28px;font-size:15px}
footer.pie a{color:var(--claro-1)}
footer.pie a:hover{color:#fff}
.pie-rejilla{display:grid;grid-template-columns:2fr 1fr 1fr 1fr;gap:36px;margin-bottom:36px}
.pie-rejilla h4{color:#fff;font-size:14px;margin:0 0 14px;font-weight:600;
  letter-spacing:.7px;text-transform:uppercase}
.pie-rejilla ul{list-style:none;padding:0;margin:0}
.pie-rejilla li{margin-bottom:9px}
.pie-logo{font-family:var(--display);font-size:19px;color:#fff;font-weight:700;margin-bottom:12px;letter-spacing:-.3px}
.pie-logo span{color:#6e97ff}
.pie-abajo{border-top:1px solid var(--noche-2);padding-top:22px;font-size:13px;color:var(--claro-2);
  display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap}

/* figuras y monogramas */
.fig{margin:32px 0;padding:0}
.fig svg{width:100%;height:auto;display:block;border:1px solid var(--linea);
  border-radius:var(--radio);background:#fff}
.fig figcaption{font-size:14px;color:var(--tinta-3);margin-top:10px;line-height:1.55}
.svg-t{font-family:var(--sans)}
.mono{display:inline-flex;align-items:center;justify-content:center;width:34px;height:34px;
  border-radius:8px;font-family:var(--display);font-size:12px;font-weight:700;color:#fff;
  letter-spacing:.2px;flex:0 0 34px}
.medio-cel{display:flex;align-items:center;gap:11px}
.plan .cobertura{margin:16px 0 4px}
.plan .cobertura svg{width:100%;height:auto}

@media(max-width:900px){
  .cols{grid-template-columns:1fr;gap:34px}
  .aside{position:static}
  .rejilla,.rejilla.dos,.rejilla.cuatro,.precios{grid-template-columns:1fr}
  .pie-rejilla{grid-template-columns:1fr 1fr;gap:28px}
  nav.main{display:none}
  nav.main.abierto{display:flex;position:absolute;top:66px;left:0;right:0;background:var(--tinta);
    flex-direction:column;align-items:flex-start;padding:18px 24px;gap:16px;border-bottom:1px solid var(--noche-2)}
  .menu-btn{display:block}
  .hero h1,.hero.oscuro h1{font-size:34px;letter-spacing:-1px}
  .hero-dos{gap:34px}
  .hero-dos .col-lado{min-width:0;flex:1 1 100%}
  article h1{font-size:31px;letter-spacing:-.8px}
  article h2{font-size:24px}
  .bloque h2{font-size:27px}
  .hero .entradilla,.hero.oscuro .entradilla,.entradilla{font-size:18px}
  .dato-grande{font-size:48px}
  body{font-size:16.5px}
}

@media(max-width:560px){
  .top .wrap{gap:12px}
  .top .btn{padding:9px 13px;font-size:13.5px;white-space:nowrap}
  .logo-txt{font-size:15px}
}
/* Movil estrecho: la cabecera (logo + boton + menu) y el pie a dos columnas
   no cabian y la pagina se movia hacia los lados. */
@media(max-width:560px){
  .pie-rejilla{grid-template-columns:1fr;gap:24px}
}
@media(max-width:400px){
  .top .wrap{gap:8px}
  .logo-txt{font-size:13.5px}
  .top .btn{white-space:normal;padding:8px 10px;font-size:12.5px;line-height:1.25}
}
"""
