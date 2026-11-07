#!/usr/bin/env python3
# Genera la tarea de la CLASE 8 del electivo Innovación: Ideas Disruptivas.
# Tema: portafolio de innovación de su empresa (Tres Horizontes + Ambition Matrix),
# con cada apuesta sacada de los patrones de modelo de negocio ya trabajados en la clase 4.
#
# Fuentes de contenido:
#   - gen_ppts.py, entrada CLASES n=8 (lo que Victor dictó: 3 horizontes, ambition matrix,
#     "En detalle", el 70/20/10, el error típico, la tarea y el testeo).
#   - _patrones_bmn_es.py (60 patrones en español) -> selector de la parte 3.
#   - Cifras de la matriz: Nagji & Tuff, "Managing Your Innovation Portfolio", HBR mayo 2012,
#     reprint R1205C, leído del PDF original (70/20/10 de inversión; 10/20/70 de retorno;
#     prima P/E de 10% a 20%; ejes = novedad de la oferta y novedad del mercado).
# NO importa gen_ppts: no regenera ningún deck del curso.
import json, pathlib, re

BASE = pathlib.Path(__file__).parent
OUT = BASE / "tarea-innovacion-clase-8-portafolio-tres-horizontes-ambition-matrix.html"
CSS = BASE / "tarea-innovacion-clases-5-6.html"

css = CSS.read_text(encoding="utf-8").split("<style>")[1].split("</style>")[0]
# El CSS heredado trae reglas de banner-insumo que esta pagina no usa.
css = "\n".join(l for l in css.splitlines() if "banner-insumo" not in l) + "\n"

# ── Patrones: se leen del catálogo publicado, no se escriben a mano ──────────
_pat = (BASE / "patrones-modelo-negocio.html").read_text(encoding="utf-8")
PATRONES = [(int(n), nombre, en) for nombre, en, n in
            re.findall(r'<article class="card" data-nombre="([^"]+)" data-en="([^"]+)"'
                       r'>.*?<span class="num">(\d+)</span>', _pat, re.S)]
assert len(PATRONES) == 60, len(PATRONES)
assert [p[0] for p in PATRONES] == list(range(1, 61))

# ── Quiz: 8 preguntas, cuota exacta de 2 correctas por posición ──────────────
QS = [
 {
  "q": "Su empresa fabrica envases plásticos hace 20 años. Proponen «una máquina que hace el mismo envase pero 15% más rápido». En la Ambition Matrix, ¿dónde va?",
  "opts": [
   "Core: mejora de un producto existente para un mercado existente",
   "Adyacente: usa capacidades existentes en un mercado que no es el suyo",
   "Transformacional: cambia la propuesta de valor completa",
   "No se puede ubicar sin conocer el tamaño del mercado"
  ],
  "ok": 0,
  "why": "La matriz no mide cuánto dinero mueve la iniciativa ni cuán buena es: mide novedad del producto y novedad del mercado. Un envase más rápido para el mismo cliente es lo más cerca del origen (abajo a la izquierda), o sea core."
 },
 {
  "q": "La misma fábrica de envases proponen: «vender nuestro know-how de moldeo como servicio de diseño a una marca de cosméticos». ¿Por qué es adyacente y no core?",
  "opts": [
   "Porque el cliente es más grande que los actuales",
   "Porque aplica capacidades que ya tiene a un mercado al que hoy no le vende",
   "Porque todavía no tiene el equipo para hacerlo",
   "Porque el servicio se cobra distinto que el envase"
  ],
  "ok": 1,
  "why": "Adyacente significa exactamente eso: no inventa una capacidad nueva, pero la pone a servir a un mercado nuevo. Si además tuviera que aprender a hacer algo que no sabe hacer, se corre hacia transformacional."
 },
 {
  "q": "Según la evidencia que cita la clase para el portafolio de innovación (Nagji y Tuff, HBR 2012), ¿qué relación hay entre lo que se INVIERTE y lo que RETORNA?",
  "opts": [
   "Se invierte y retorna en la misma proporción: 70/20/10 en ambos",
   "Se invierte 70% en core y ese core es el que genera el 70% del retorno de largo plazo",
   "Se invierte 70% en core pero el retorno se invierte: el core aporta cerca del 10% y lo transformacional cerca del 70%",
   "No hay relación medida; el reparto depende de cada industria"
  ],
  "ok": 2,
  "why": "El artículo de Nagji y Tuff documenta las dos caras: la asignación 70/20/10 (core/adyacente/transformacional) correlaciona con mejor desempeño, y el retorno acumulado de largo plazo es aproximadamente el inverso: 10% core, 20% adyacente, 70% transformacional. Por eso un portafolio 100% core es rentable hoy y frágil mañana."
 },
 {
  "q": "Un equipo entrega su portafolio de 10 iniciativas así: 9 core y 1 transformacional, cero adyacente. ¿Qué es lo más grave?",
  "opts": [
   "Que no tiene ninguna iniciativa transformacional",
   "Que no tiene puente: sin adyacente, la apuesta transformacional no tiene de dónde financiarse ni quién la ejecute",
   "Que nueve iniciativas core es demasiado poco para una empresa grande",
   "Nada: el 70/20/10 admite cualquier reparto mientras haya al menos una apuesta"
  ],
  "ok": 1,
  "why": "El H2 (adyacente) no es relleno: es el que convierte el flujo de caja del core en una capacidad nueva y el que aprende a operar lo que después será transformacional. Saltar de H1 a H3 sin H2 es apostar sin músculo."
 },
 {
  "q": "El equipo elige el patrón «Pago por uso» para su apuesta transformacional y escribe: «cobraremos por hora de máquina en vez de por equipo». ¿Qué le falta a esa apuesta para ser del horizonte 2 o 3 y no una simple rebaja?",
  "opts": [
   "Nada: cambiar el modelo de cobro ya es un modelo de negocio distinto",
   "Darle un nombre comercial y un logo",
   "Decir qué capacidad tiene que construir (financiar el activo, medir el consumo, cobrar) y qué cliente nuevo se vuelve atendible con eso",
   "Bajar el precio un 20% para que el cliente note el cambio"
  ],
  "ok": 2,
  "why": "Un patrón es una receta, no un eslogan: lo que lo vuelve apuesta es nombrar la capacidad que hay que construir y el cliente que hoy no puede comprar. Cambiar solo la forma de cobrar es core con otra etiqueta."
 },
 {
  "q": "Alguien dice: «no podemos aplicar el 70/20/10, somos una pyme; eso es para Google». ¿Cuál es la respuesta correcta según la clase?",
  "opts": [
   "Tiene razón: el 70/20/10 solo aplica a empresas con departamento de innovación",
   "El 70/20/10 de Google es su reparto; el artículo muestra empresas que se desvían con razones estratégicas (una tecnológica en etapa media 45/40/15, una de consumo masivo 80/18/2). Lo que no se puede es tener 0% en algo, y el reparto se mide en recursos, no en cantidad de ideas",
   "Se aplica exactamente igual, cambiando los porcentajes por cantidad de empleados",
   "Solo se puede aplicar si la empresa cotiza en bolsa, porque la evidencia original es el precio de la acción"
  ],
  "ok": 1,
  "why": "El 70/20/10 es un punto de partida empírico, no una ley. El propio artículo da tres repartos válidos distintos según la situación, y el que importa es el de recursos (plata, horas, gente), no el de número de ideas: diez ideas core sin plata encima no son 70% de nada."
 },
 {
  "q": "En el diagrama del portafolio, cada apuesta lleva anotado «qué tendría que ser cierto» y el supuesto que ya testearon en el bloque 5-6. ¿Para qué sirve eso?",
  "opts": [
   "Para descartar las apuestas que tengan supuestos sin testear y dejar solo las seguras",
   "Para que el portafolio no sea solo un dibujo: cada punto dice qué se cayó ya y qué falta, y eso define el orden en que se financian las apuestas",
   "Para que la presentación se vea más completa",
   "Para reemplazar la Ambition Matrix: si hay supuestos, no hace falta ubicar la apuesta"
  ],
  "ok": 1,
  "why": "La matriz ordena, pero no decide: lo que decide es la evidencia. Una apuesta transformacional con su supuesto más riesgoso todavía sin testear no se financia igual que una cuyo experimento ya arrojó un número. Sin esa columna, el portafolio es un póster."
 },
 {
  "q": "El equipo ubica su idea del curso (la que viene trabajando desde la clase 1) en el cuadrante transformacional de su empresa. ¿Qué la hace transformacional y no adyacente?",
  "opts": [
   "Que es la idea que más les entusiasma al equipo",
   "Que cambia a la vez el producto que se ofrece y el mercado al que se le vende, o crea una oferta que hoy no existe en la industria",
   "Que necesita financiamiento externo para realizarse",
   "Que compite con empresas mucho más grandes"
  ],
  "ok": 1,
  "why": "Los dos ejes son novedad del producto y novedad del mercado. Transformacional es la esquina opuesta al origen: lo que la empresa hace y a quién se lo vende cambian, no solo se mejoran. El entusiasmo y el monto de inversión no mueven el punto en la matriz."
 },
]

CUOTA = [2, 2, 2, 2]
def _balancear(qs):
    """Mueve la opción correcta a su posición objetivo, sin perder alternativas."""
    dist = [sum(1 for q in qs if q["ok"] == p) for p in range(4)]
    objetivo = []
    for p, c in enumerate(CUOTA):
        objetivo += [p] * c
    faltan = list(objetivo)
    for q in qs:
        pos = q["ok"]
        if pos in faltan:
            faltan.remove(pos)
        else:
            nueva = faltan.pop(0)
            q["opts"][pos], q["opts"][nueva] = q["opts"][nueva], q["opts"][pos]
            q["ok"] = nueva
    return qs

QS = _balancear(QS)
assert len(QS) == 8 and sum(CUOTA) == 8
assert all(len(q["opts"]) == 4 for q in QS)
assert [sum(1 for q in QS if q["ok"] == p) for p in range(4)] == CUOTA


def sec(i, num, title, lead, body):
    return f'''<section id="{i}">
  <div class="sec-num">{num}</div>
  <h2>{title}</h2>
  <p class="lead">{lead}</p>
{body}
</section>'''


def material(*decks):
    links = " · ".join(f'<a href="{h}">{t}</a>' for t, h in decks)
    return ('  <div class="card blue" style="padding:14px 18px">\n'
            '    <h4 style="margin:0 0 6px">Material de la clase</h4>\n'
            f'    <p style="margin-bottom:0;font-size:14.5px">Se lee <b>durante la clase</b>, mientras se hace la tarea: '
            f'{links}. No hay que traerlo leído de antes — el deck es la referencia que se consulta al escribir cada parte.</p>\n'
            '  </div>\n')


# ── Parte 1: el portafolio de su empresa ─────────────────────────────────────
p1 = '''  <div class="card acc">
    <h4>Qué entregar</h4>
    <p style="margin-bottom:0">El <b>inventario completo</b> de las iniciativas de innovación de su empresa —las de verdad, las que consumen plata o horas hoy— con cifras de <b>cuántos recursos</b> recibe cada una. No la lista de lo que les gustaría hacer: la de lo que está pasando.</p>
  </div>
  <h3>Paso a paso</h3>
  <ol>
    <li>Elijan la empresa. Puede ser una real de un integrante del grupo (pyme, negocio familiar, la empresa donde trabajan) o una chilena que puedan investigar. <b>La misma empresa durante todo el trabajo</b>: si cambian a mitad, las partes dejan de calzar.</li>
    <li>Describan en 5 líneas qué vende, a quién le vende y cómo gana plata <b>hoy</b>. Ese es el origen (la esquina de abajo a la izquierda) contra el cual se mide todo lo demás.</li>
    <li>Listen las iniciativas de innovación de los últimos 2 años. Regla de entrada: <b>si no consumió plata, horas de gente o una decisión de alguien, no es una iniciativa</b> — es una intención. Anótenlo aparte si quieren, pero no entra al portafolio.</li>
    <li>Estimá los recursos que recibe cada una: personas, horas o pesos al año. Puede ser una estimación gruesa y <b>digan de dónde sale</b> (presupuesto, número de personas asignadas, lo que contó el dueño).</li>
    <li>Sumen el total y calculen el <b>% de recursos por nivel</b> (core / adyacente / transformacional). Todavía sin clasificar fino: la clasificación es la parte 3.</li>
  </ol>
  <table>
    <thead><tr><th>Iniciativa</th><th>Qué es, en una frase</th><th>Recursos al año</th><th>Origen del dato</th></tr></thead>
    <tbody>
      <tr><td>Cambio de envase a formato PET liviano</td><td>Mismo envase, 12% menos plástico</td><td>2 personas · ~USD 40.000</td><td>Presupuesto 2026</td></tr>
      <tr><td>Servicio de diseño de moldeo a terceros</td><td>Vender el know-how como servicio</td><td>1 persona · ~USD 15.000</td><td>Estimación del dueño</td></tr>
      <tr><td>Planta piloto de envase biodegradable</td><td>Oferta nueva para marca de cosmética</td><td>3 personas · ~USD 120.000</td><td>Proyecto aprobado en directorio</td></tr>
    </tbody>
  </table>
  <div class="card warn">
    <h4>Ojo con esto</h4>
    <ul style="margin-bottom:0">
      <li>Un portafolio de «todas las ideas que hemos pensado»: la clase trabaja sobre lo que <b>ya consume recursos</b>, no sobre el cuaderno.</li>
      <li>Inventar cifras: si el dato no existe, se estima y se dice que es estimación. Una columna sin origen es la primera cosa que se pregunta en el testeo.</li>
      <li>Listar solo los proyectos bonitos: los proyectos de mantención y mejora también son core y también cuentan.</li>
    </ul>
  </div>'''


# ── Parte 2: los tres horizontes ─────────────────────────────────────────────
p2 = '''  <div class="card acc">
    <h4>Qué entregar</h4>
    <p style="margin-bottom:0">Cada iniciativa de la parte 1 asignada a un <b>horizonte</b> con su justificación, y el <b>hueco del portafolio</b> escrito en una línea: qué horizonte está vacío o desproporcionado, con el % al lado.</p>
  </div>
  <h3>Paso a paso</h3>
  <ol>
    <li>Clasifiquen cada iniciativa en <b>H1, H2 o H3</b>. El criterio no es cuánto tarda ni cuánto cuesta: es <b>qué tendría que pasar para que funcione</b>. Si funciona con lo que la empresa ya sabe hacer, es H1.</li>
    <li>Para cada una, escriban la frase de horizonte: <i>«es H2 porque defiende el core con la capacidad X y necesita construir Y para crecer»</i>. Si no pueden escribirla, la clasificación es una corazonada.</li>
    <li>Calculen el <b>% de recursos por horizonte</b> sobre el total de la parte 1. El reparto se mide en plata, horas o gente — <b>nunca en cantidad de ideas</b>.</li>
    <li>Comparen contra el <b>70/20/10</b> de la investigación que cita la clase. La comparación no es para copiar el número: es para saber en qué dirección está desbalanceado.</li>
    <li>Escriban el hueco: <b>«nuestro H2 es 4% y el H3 es 0%; el portafolio está parado en el hoy»</b>. Una línea, con el número.</li>
    <li>Digan qué debería pasar para cerrar el hueco, <b>sin contar la plata que no existe</b>: qué iniciativa sale, cuál se reduce, cuál se protege.</li>
  </ol>
  <table>
    <thead><tr><th>Horizonte</th><th>Qué es</th><th>Plazo</th><th>Qué tiene que pasar para que funcione</th></tr></thead>
    <tbody>
      <tr><td><b>H1 · core</b></td><td>Defender y extender el negocio actual: optimizar, defender margen, mejorar lo que ya funciona</td><td>Hoy</td><td>Que el cliente actual siga comprando y que la operación no se rompa</td></tr>
      <tr><td><b>H2 · emergente</b></td><td>Construir el siguiente motor: escalar lo que ya mostró tracción</td><td>1 a 3 años</td><td>Que lo que hoy es piloto demuestre que puede operar a escala sin el fundador encima</td></tr>
      <tr><td><b>H3 · transformacional</b></td><td>Apostar a lo que aún no existe: explorar opciones, aceptando que la mayoría fallará</td><td>3+ años</td><td>Que exista un cliente que hoy no se puede atender con la oferta actual, y que la empresa aprenda algo que no sabe hacer</td></tr>
    </tbody>
  </table>
  <div class="card violet">
    <h4>Por qué H2 es el que casi siempre falta</h4>
    <p style="margin-bottom:0">H1 se financia solo con el negocio, y H3 es atractivo de contar. <b>H2 es incómodo</b>: exige plata del core, gente del core y resultados que no llegan este año. Pero es el único horizonte donde una capacidad nueva se vuelve operable. Un portafolio que salta de H1 a H3 sin H2 tiene una apuesta y ningún puente para ejecutarla.</p>
  </div>
  <div class="card warn">
    <h4>Ojo con esto</h4>
    <ul style="margin-bottom:0">
      <li>Clasificar todo como H3 para que suene ambicioso: si funciona con lo que ya saben hacer, es H1.</li>
      <li>Medir el reparto en número de ideas. Diez ideas core sin plata encima no son 70% de nada.</li>
      <li>Un portafolio «sano» pintado para la presentación: la clase pide el diagnóstico real, aunque diga que la empresa tiene 97% en H1.</li>
    </ul>
  </div>'''


# ── Parte 3: Ambition Matrix + patrones ──────────────────────────────────────
opts_pat = "\n".join(
    f'      <li>{n} · {nombre} ({en})</li>' for n, nombre, en in PATRONES)

p3 = material(("Clase 8 · Portafolio: Tres Horizontes + Ambition Matrix", "innovacion-08.html"),
              ("Clase 4 · Patrones de modelo de negocio", "innovacion-04.html")) + '''  <div class="card acc">
    <h4>Qué entregar</h4>
    <p style="margin-bottom:0">La <b>Ambition Matrix dibujada</b>, con cada iniciativa en su punto (tamaño del punto = recursos que recibe), y <b>6 apuestas nuevas</b> —dos por horizonte—, cada una declarando el <b>patrón</b> del catálogo que la generó.</p>
  </div>
  <h3>Los dos ejes, y la trampa</h3>
  <p>La matriz del artículo en que se basa la clase es un refinamiento de la de Ansoff: reemplaza las dos opciones fijas (producto viejo/nuevo, mercado viejo/nuevo) por <b>un rango de valores</b>. Los ejes son:</p>
  <table>
    <thead><tr><th>Eje</th><th>Qué mide</th><th>Origen (abajo a la izquierda)</th><th>La esquina opuesta</th></tr></thead>
    <tbody>
      <tr><td><b>Horizontal</b></td><td>Novedad de la <b>oferta</b>: cuánto se aleja el producto o servicio de lo que la empresa ya vende</td><td>El producto actual, sin cambios de fondo</td><td>Una oferta que hoy no existe en la empresa ni en la industria</td></tr>
      <tr><td><b>Vertical</b></td><td>Novedad del <b>mercado</b>: cuánto se aleja el cliente de los que ya atiende</td><td>El cliente actual, con las mismas necesidades</td><td>Un cliente que hoy la empresa no sabe atender</td></tr>
    </tbody>
  </table>
  <div class="card bad">
    <h4>La trampa: la matriz no mide cuánto cuesta ni cuán buena es la idea</h4>
    <p style="margin-bottom:0">Un proyecto carísimo para el mismo cliente es core. Una idea gratis para un cliente nuevo es adyacente. Ubicar un punto lejos del origen <b>no lo hace más innovador</b>: solo dice cuánta distancia hay entre lo que la empresa sabe hacer y lo que la apuesta exige. Si la distancia es grande y el equipo no lo reconoce, el punto está mal puesto.</p>
  </div>
  <h3>Dibujar la matriz</h3>
  <ol>
    <li>Dibujar los dos ejes y las tres bandas (core / adyacente / transformacional). No hace falta software: una hoja cuadriculada o una planilla alcanzan.</li>
    <li>Ubicar <b>todas</b> las iniciativas de la parte 1. Cada punto con etiqueta y tamaño según recursos. Esta es la foto de hoy.</li>
    <li>Ubicar la <b>idea del curso</b> (la que vienen trabajando desde la clase 1) en la misma matriz. Si cae en core, decirlo: significa que la idea es una mejora, no una disrupción, y la clase 1 lo habría detectado antes.</li>
    <li>Marcar el cuadrante vacío. Ese hueco es el que hay que llenar con las 6 apuestas nuevas del paso siguiente.</li>
  </ol>
  <h3>6 apuestas nuevas, cada una con su patrón</h3>
  <p>Las apuestas <b>no se inventan de cero</b>: se generan aplicando a la empresa de la parte 1 los patrones de modelo de negocio que ya trabajaron en la clase 4. La regla es dura: <b>si una apuesta no puede declarar su patrón, no es una apuesta, es una opinión</b>.</p>
  <ol>
    <li>Elijan <b>2 patrones para H2</b> y <b>2 para H3</b>, y <b>2 más del horizonte que quieran reforzar</b>. Total: 6 patrones distintos, no 6 variaciones del mismo.</li>
    <li>Por cada patrón, escriban la apuesta en una frase con esta forma: <code>con el patrón [N · nombre], la empresa [qué hace distinto] para [qué cliente nuevo se vuelve atendible], y tendría que construir [qué capacidad no tiene hoy]</code>.</li>
    <li>Verifiquen que la apuesta <b>le cambie algo al modelo de negocio</b>, no solo al producto: cómo entra la plata, a quién le vende, o quién paga. Si solo cambia una funcionalidad, es H1 con el nombre de un patrón encima.</li>
    <li>Descarten las que ya existen en la empresa. Una apuesta que la empresa ya hace no es una apuesta: es un punto del portafolio actual, y ya está en la parte 1.</li>
    <li>Pongan las 6 en la matriz y miren el portafolio resultante: con las 6, ¿el reparto se acerca a algo equilibrado o siguen todas del mismo lado?</li>
  </ol>
  <div class="card blue">
    <h4>El catálogo, para elegir</h4>
    <p style="margin-bottom:10px">Los <b>60 patrones</b> están publicados en español, con su descripción completa y su ficha original: <a href="patrones-modelo-negocio.html">patrones de modelo de negocio</a>. Las 55 fichas del libro original quedan identificadas por su número; las 5 últimas las agregó después el sitio. Abran el catálogo y lean la descripción <b>antes</b> de elegir, no solo el nombre.</p>
    <p style="margin-bottom:6px"><b>Buscar un patrón en esta página:</b></p>
    <input id="busca-patron" type="search" placeholder="Escribe un nombre: suscripción, licencia, pago por uso…" style="width:100%;max-width:420px;padding:9px 12px;border:1px solid #cbd5e1;border-radius:8px;font-size:14.5px;font-family:inherit">
    <ul id="lista-patrones" style="margin:12px 0 0;columns:2;column-gap:28px;list-style:none;max-width:none;padding:0;font-size:14px">''' + opts_pat + '''
      </ul>
    <p id="sin-patron" style="display:none;font-size:13.5px;color:#b91c1c;margin:8px 0 0">No aparece ningún patrón con ese nombre. Prueba con una palabra más corta o revisa el <a href="patrones-modelo-negocio.html">catálogo completo</a>.</p>
  </div>
  <div class="card warn">
    <h4>Ojo con esto</h4>
    <ul style="margin-bottom:0">
      <li>Seis apuestas que son seis variaciones de «una app para el cliente»: el patrón se eligió después de tener la idea.</li>
      <li>Aplicar un patrón <b>sin</b> nombrar la capacidad que hay que construir: es un eslogan, no un modelo.</li>
      <li>Confundir horizonte con plazo. No es «H3 porque es para el 2030»: es H3 porque lo que la empresa sabe hacer hoy no alcanza.</li>
      <li>Ubicar la idea del curso lejos del origen por entusiasmo. Se pregunta: ¿qué cliente nuevo se vuelve atendible y qué capacidad no tienen?</li>
    </ul>
  </div>'''


# ── Parte 4: qué se financia primero, con la evidencia del curso ─────────────
p4 = material(("Clase 8 · Portafolio: Tres Horizontes + Ambition Matrix", "innovacion-08.html"),
              ("Clase 6 · Lean Startup + MVP", "innovacion-06.html")) + '''  <div class="card acc">
    <h4>Qué entregar</h4>
    <p style="margin-bottom:0">El portafolio final con una <b>columna de evidencia</b> por apuesta: qué supuesto ya se testearon, cuál sigue sin evidencia y qué experimento los resolvería. Más el <b>orden de financiamiento</b> en una tabla, y la <b>conexión con su idea del curso</b>.</p>
  </div>
  <p>Un portafolio ordenado sigue siendo un dibujo si no dice <b>qué se financia primero</b>. La clase 8 llega después de que el bloque anterior ya corrió un experimento real con umbral escrito antes: ese instrumento es el que se usa ahora, sobre las apuestas, no solo sobre la idea del curso.</p>
  <h3>Paso a paso</h3>
  <ol>
    <li>Por cada una de las 6 apuestas, escriban <b>el supuesto más riesgoso</b>: el que, si es falso, tumba la apuesta. Use el mismo formato del bloque anterior: daño alto, evidencia baja.</li>
    <li>Marquen si ese supuesto <b>ya tiene evidencia</b> (un experimento corrido, un cliente que pagó, un piloto con números) o <b>no</b>. La mayoría va a tener cero. Decirlo es el resultado, no un defecto.</li>
    <li>Para las que no tienen evidencia, escriban <b>el experimento más chico</b> que la conseguiría, en la forma que ya conocen: <code>si [acción], entonces [métrica] cambia a [umbral] en [plazo]</code>.</li>
    <li>Ordenen las apuestas en una tabla de financiamiento con tres columnas: <b>ahora</b> (arranca esta semana), <b>después de un experimento</b>, y <b>no todavía</b> (no por mala, sino por falta de evidencia).</li>
    <li>Tomen la <b>idea del curso</b> —la de la clase 1, con su Canvas, su entrevista y su experimento— y ubíquenla en ese orden. Justifiquen con los números que ya tienen: qué experimento corrió, qué resultado dio, si alcanzó el umbral.</li>
    <li>Cierren con la frase que ordena todo: <b>qué apuesta de este portafolio es la idea del curso, si es que lo es</b>. Si la idea del curso no aparece en el portafolio de la empresa, digan por qué: o no es de esta empresa, o no es una apuesta de innovación.</li>
  </ol>
  <table>
    <thead><tr><th>Apuesta</th><th>Horizonte</th><th>Patrón</th><th>Supuesto más riesgoso</th><th>Evidencia hoy</th><th>Cuándo se financia</th></tr></thead>
    <tbody>
      <tr><td>Servicio de diseño de moldeo a cosmética</td><td>H2</td><td>47 · Proveedor de soluciones</td><td>La marca paga por diseño y no solo por envase</td><td>3 conversaciones, 0 pagos</td><td>Después de un experimento: 5 propuestas pagadas</td></tr>
      <tr><td>Envase bajo suscripción mensual</td><td>H3</td><td>48 · Suscripción</td><td>El cliente acepta dejar de comprar por lote</td><td>Ninguna</td><td>No todavía</td></tr>
    </tbody>
  </table>
  <div class="card warn">
    <h4>Ojo con esto</h4>
    <ul style="margin-bottom:0">
      <li>Un portafolio sin columna de evidencia: todas las apuestas parecen igual de listas, y la que se financia termina siendo la del que habló más fuerte.</li>
      <li>«Financiar todo un poco»: repartir la plata entre seis apuestas sin evidencia es la forma más rápida de no aprender nada de ninguna.</li>
      <li>Descartar la idea del curso para que calce el portafolio. Si calza, se dice; si no, se explica por qué — el trabajo del semestre no se tira en la última clase.</li>
    </ul>
  </div>'''

# ── Cierre ───────────────────────────────────────────────────────────────────
cierre = '''  <table>
    <thead><tr><th>Pieza</th><th>Qué debe mostrar</th><th>Clase</th></tr></thead>
    <tbody>
      <tr><td>1 · El portafolio de hoy</td><td>Empresa descrita en 5 líneas, inventario de iniciativas con recursos y origen del dato, y el % por horizonte</td><td>8</td></tr>
      <tr><td>2 · Diagnóstico por horizontes</td><td>Cada iniciativa en H1/H2/H3 con su frase de justificación, la comparación con el 70/20/10 y el hueco escrito en una línea con número</td><td>8</td></tr>
      <tr><td>3 · Ambition Matrix y apuestas</td><td>Matriz dibujada con las iniciativas y la idea del curso ubicadas; 6 apuestas nuevas, dos por horizonte, cada una con su patrón del catálogo y la capacidad que hay que construir</td><td>4 y 8</td></tr>
      <tr><td>4 · Qué se financia primero</td><td>Supuesto más riesgoso por apuesta, evidencia que hay hoy, experimento que la resolvería, orden de financiamiento y la posición de la idea del curso con sus números</td><td>6 y 8</td></tr>
      <tr><td>Síntesis</td><td>Media página: el hueco del portafolio → las 6 apuestas que lo cierran → cuál se financia primero → qué le pasa a la idea del curso</td><td>8</td></tr>
    </tbody>
  </table>
  <div class="card acc">
    <h4>Cómo se ve un trabajo bien hecho</h4>
    <p>El portafolio describe una empresa que existe, con cifras que tienen origen. El hueco está dicho con el número al lado, sin maquillaje. Cada apuesta nueva declara un patrón distinto y nombra la capacidad que hay que construir.</p>
    <p style="margin-bottom:0"><b>Señal de que todavía no está:</b> las seis apuestas son mejoras del mismo producto, el reparto se mide en cantidad de ideas, o la idea del curso aparece en el cuadrante transformacional sin que nadie pueda decir qué cliente nuevo se vuelve atendible con ella.</p>
  </div>'''

QUIZ_HTML = """  <div id="quiz"></div>
  <button id="btnCheck" onclick="checkTest()">Revisar respuestas</button>
  <button class="ghost" onclick="location.reload()" style="margin-left:10px">Reiniciar</button>
  <div id="score"></div>"""

nav = '''<nav>
  <div class="brand">Innovación: Ideas Disruptivas</div>
  <h1>Tarea · Clase 8</h1>
  <div class="sub">Portafolio de innovación de una empresa: Tres Horizontes, Ambition Matrix y patrones de modelo de negocio. Electivo VI · FAE USACH · grupos de hasta 2 personas.</div>
  <div class="grp">Las cuatro partes</div>
  <a href="#p1"><span class="n">1</span>El portafolio de hoy</a>
  <a href="#p2"><span class="n">2</span>Los tres horizontes</a>
  <a href="#p3"><span class="n">3</span>La matriz y las apuestas</a>
  <a href="#p4"><span class="n">4</span>Qué se financia primero</a>
  <div class="grp">Cierre</div>
  <a href="#cierre"><span class="n">·</span>Entregable final</a>
  <a href="#testeo"><span class="n">·</span>Testeo: demostrar</a>
  <a class="foot" href="innovacion-disruptiva.html">← Plan del electivo</a>
</nav>'''

head = '''<section id="top">
  <div class="sec-num">Tarea de la clase 8 · Sáb 28 nov 2026</div>
  <h2>El portafolio de tu empresa, no el de tu idea</h2>
  <p class="lead">Hasta acá trabajaron una idea. Esta clase da la herramienta para mirar <b>todas</b> las apuestas de una empresa a la vez y decidir cuáles se financian. La tarea se hace sobre una empresa real: primero el diagnóstico de hoy, después las apuestas que faltan — sacadas de los patrones que ya conocen—, y al final el orden en que se financian.</p>
  <div class="bloque-horas">
    <div class="bh"><b>Clase 8</b> · Tres Horizontes + Ambition Matrix</div>
    <div class="bh t">Trabajo en clase</div>
    <div class="bh e">6 apuestas nuevas con patrón declarado</div>
  </div>
  <h3>Cómo se trabaja</h3>
  <div class="grid3">
    <div class="card"><h4>Grupos</h4><p style="margin-bottom:0">Hasta 2 personas. Cualquier integrante explica cualquier parte: se pregunta al azar en el testeo.</p></div>
    <div class="card"><h4>Sobre qué</h4><p style="margin-bottom:0">Una empresa real: la de un integrante del grupo o una chilena que puedan investigar. La misma durante las cuatro partes.</p></div>
    <div class="card"><h4>La idea del curso</h4><p style="margin-bottom:0">No se abandona: se ubica en la matriz y en el orden de financiamiento, con los números del experimento que ya corrieron.</p></div>
  </div>
  <div class="card violet">
    <h4>La regla que ordena todo el trabajo</h4>
    <p style="margin-bottom:0">Todo lo que aparece en la matriz <b>consume recursos</b>, y todo lo que se propone como apuesta nueva <b>declara el patrón que la generó</b>. Si un punto no tiene plata ni horas detrás, no es una iniciativa. Si una apuesta no puede declarar su patrón, no es una apuesta: es una opinión. Entre las dos reglas, el portafolio deja de ser un dibujo.</p>
  </div>
  <div class="src">Plan de clases: <a href="innovacion-disruptiva.html">Innovación: Ideas Disruptivas · 2S 2026</a> · Catálogo usado: <a href="patrones-modelo-negocio.html">60 patrones de modelo de negocio</a> · Base de la clase anterior: <a href="tarea-innovacion-clases-5-6.html">tarea de las clases 5 y 6</a> · <a href="tarea-innovacion-clase-7-hito-mitad-presenta-tu-modelo-disruptivo.html">hito de mitad de curso</a></div>
</section>'''

fuentes = '''<div class="card" style="margin-top:26px">
  <h4>De dónde salen las cifras de esta tarea</h4>
  <p style="margin-bottom:8px;font-size:14px">Las cifras del portafolio se transcriben del artículo en que se basa la clase, leído en su edición original:</p>
  <ul style="margin-bottom:0;font-size:14px">
    <li><b>Nagji, B. y Tuff, G. (2012).</b> «Managing Your Innovation Portfolio». <i>Harvard Business Review</i>, mayo 2012, reprint R1205C. De ahí vienen el reparto <b>70/20/10</b> de inversión (core/adyacente/transformacional), el retorno aproximado e inverso <b>10/20/70</b>, la prima de P/E de <b>10% a 20%</b> de las empresas que asignan así, y los dos ejes de la matriz: <b>novedad de la oferta</b> y <b>novedad del mercado</b>, como un rango y no como dos opciones fijas de la matriz de Ansoff.</li>
    <li><b>Repartos que se desvían del 70/20/10</b> que el mismo artículo da como válidos: una tecnológica en etapa media <b>45/40/15</b>, una empresa de consumo masivo líder <b>80/18/2</b>, y una industrial diversificada en el 70/20/10.</li>
    <li><b>Patrones:</b> catálogo del Business Model Navigator (Gassmann y otros, Universidad de St. Gallen) traducido al español en este mismo sitio. Las 55 fichas del libro original quedan identificadas por su número; el sitio agregó después 5 más, que también están incluidas.</li>
  </ul>
</div>'''

html = f'''<!DOCTYPE html>
<html lang="es-CL">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Tarea clase 8 · Portafolio de innovación · Innovación: Ideas Disruptivas</title>
<style>{css}</style>
</head>
<body>
<div class="layout">
{nav}
<main>
{head}
{sec("p1","Parte 1 · Clase 8","El portafolio de hoy","Antes de proponer hay que ver qué está pasando. Un portafolio es lo que la empresa financia, no lo que la empresa dice que le gustaría hacer.",p1)}
{sec("p2","Parte 2 · Clase 8","Los tres horizontes","Cada horizonte pide una cosa distinta de la empresa. El diagnóstico empieza por saber cuánto pesa cada uno, medido en recursos.",p2)}
{sec("p3","Parte 3 · Clases 4 y 8","La matriz y las apuestas","Dos ejes: cuán nueva es la oferta y cuán nuevo es el mercado. Las apuestas que faltan no se inventan de cero: se generan con los patrones que ya conocen.",p3)}
{sec("p4","Parte 4 · Clases 6 y 8","Qué se financia primero","Un portafolio sin orden de financiamiento es un póster. La evidencia decide el orden, y la evidencia se consigue con experimentos que ya saben diseñar.",p4)}
{sec("cierre","Cierre","Entregable final de la clase 8","Una sola pieza sobre una empresa real. Lo que se lee es la cadena: qué hay hoy → qué falta → de dónde sale la apuesta → con qué evidencia se financia.",cierre + fuentes)}
{sec("testeo","Demostrar aprendizaje","Testeo: 8 preguntas","No es nota: es para saber si pueden defender cada decisión ante alguien más. Al responder, cada pregunta explica el por qué.", QUIZ_HTML)}
<div class="src" style="margin-top:40px">Tarea de la clase 8 · <a href="innovacion-disruptiva.html">ver el plan del electivo</a> · <a href="tarea-innovacion-clases-5-6.html">tarea de las clases 5 y 6</a> · <a href="patrones-modelo-negocio.html">los 60 patrones</a></div>
</main>
</div>
<script>
const QS = {json.dumps(QS, ensure_ascii=False, indent=2)};

const quiz = document.getElementById('quiz');
QS.forEach((q, i) => {{
  const div = document.createElement('div');
  div.className = 'q';
  let h = '<div class="qh">' + (i+1) + '. ' + q.q + '</div>';
  q.opts.forEach((o, j) => {{
    h += '<label><input type="radio" name="q'+i+'" value="'+j+'">' + o + '</label>';
  }});
  h += '<div class="why" id="why'+i+'"></div>';
  div.innerHTML = h;
  quiz.appendChild(div);
}});

function checkTest(){{
  let hits = 0, sinResponder = 0;
  QS.forEach((q, i) => {{
    const labels = document.querySelectorAll('input[name="q'+i+'"]');
    let picked = -1;
    labels.forEach((inp, j) => {{
      const lab = inp.parentElement;
      lab.classList.remove('correct','wrong');
      if (inp.checked){{ picked = j; }}
    }});
    labels.forEach((inp, j) => {{
      if (j === q.ok) inp.parentElement.classList.add('correct');
      else if (j === picked) inp.parentElement.classList.add('wrong');
    }});
    const why = document.getElementById('why'+i);
    if (picked === -1){{ sinResponder++; }}
    else if (picked === q.ok){{ hits++; }}
    why.textContent = 'Por qué: ' + q.why;
    why.classList.add('show');
  }});
  const sc = document.getElementById('score');
  sc.innerHTML = '<span class="n">' + hits + '/' + QS.length + '</span> correctas.' +
    (sinResponder ? ' Quedaron ' + sinResponder + ' sin responder.' : '') +
    '<br>El puntaje no es la nota. Lo que importa es que puedas explicar cada por qué sin leerlo.';
  sc.classList.add('show');
}}

// Buscador del catalogo de patrones (normaliza tildes y mayusculas).
(function(){{
  const inp = document.getElementById('busca-patron');
  const items = Array.from(document.querySelectorAll('#lista-patrones li'));
  const norm = s => s.normalize('NFD').replace(/[\\u0300-\\u036f]/g, '').toLowerCase();
  inp.addEventListener('input', () => {{
    const q = norm(inp.value.trim());
    let vis = 0;
    items.forEach(li => {{
      const hit = !q || norm(li.textContent).includes(q);
      li.style.display = hit ? '' : 'none';
      if (hit) vis++;
    }});
    document.getElementById('sin-patron').style.display = vis ? 'none' : 'block';
  }});
}})();
</script>
</body>
</html>
'''
OUT.write_text(html, encoding="utf-8")
print("escrito", OUT.name, len(html), "bytes")
print("quiz ok por posicion:", [sum(1 for q in QS if q["ok"] == p) for p in range(4)])
print("patrones en selector:", len(PATRONES))
