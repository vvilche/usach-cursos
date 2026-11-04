#!/usr/bin/env python3
"""Genera tarea-hermes.html desde datos/movimientos-er.csv (una sola fuente de cifras).

Uso:  python3 generar_tarea.py
Cifras: lee el CSV y lo suma. No hay cifras escritas a mano en el HTML.
"""
import csv, pathlib

AQUI = pathlib.Path(__file__).resolve().parent
from typing import Any, Dict, List

filas: List[Dict[str, Any]] = list(csv.DictReader(open(AQUI / "datos" / "movimientos-er.csv", encoding="utf-8")))
for f in filas:
    f["importe"] = int(f["importe"])

ing = sum(f["importe"] for f in filas if f["cuenta"][0] == "3")
clases = {}
for c in "456789":
    clases[c] = sum(f["importe"] for f in filas if f["cuenta"][0] == c)
gas = sum(clases.values())
gas_4 = clases["4"]
res = ing - gas
res_mal = ing - gas_4

clp = lambda n: f"${n:,}".replace(",", ".")


def tabla_rubros(clases_sel):
    sel = [f for f in filas if f["cuenta"][0] in clases_sel]
    sel.sort(key=lambda f: -f["importe"])
    tot = sum(f["importe"] for f in sel)
    body = "\n".join(
        f'      <tr><td>{f["cuenta"]}</td><td>{f["nombre"]}</td><td class="num">{clp(f["importe"])}</td></tr>'
        for f in sel
    )
    return body, tot


ing_body, _ = tabla_rubros("3")
gas_body, _ = tabla_rubros("456789")
cuentas_6_7 = [f for f in filas if f["cuenta"][0] in "67"]

HTML = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Tarea — Instalar Hermes, montar un mini-RAG y sacar un Estado de Resultados</title>
<style>
  :root{{--bg:#f8fafc;--card:#fff;--line:#e2e8f0;--ink:#0f172a;--mut:#475569;--acc:#0a7a3d;--acc2:#2563eb;--warn:#b45309;--soft:#eefaf1;--bad:#b91c1c;}}
  *{{box-sizing:border-box}}
  body{{font:16px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;background:var(--bg);color:var(--ink);margin:0;padding:28px 20px 70px}}
  .wrap{{max-width:980px;margin:0 auto}}
  h1{{font-size:27px;margin:0 0 6px;letter-spacing:-.01em}}
  .sub{{color:var(--mut);font-size:14px;margin-bottom:22px}}
  h2{{font-size:20px;margin:40px 0 10px;padding-bottom:6px;border-bottom:2px solid var(--ink)}}
  h3{{font-size:16px;margin:22px 0 6px;color:var(--acc)}}
  h4{{font-size:14px;margin:16px 0 4px;color:var(--ink)}}
  .card{{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:16px 20px;margin:12px 0}}
  .card p{{margin:8px 0}}
  .kicker{{color:var(--acc);font-weight:700;font-size:12px;text-transform:uppercase;letter-spacing:.08em}}
  .idea{{background:var(--soft);border:1px solid #c8ecd4;border-left:5px solid var(--acc);border-radius:10px;padding:14px 18px;margin:10px 0;font-size:15px}}
  .idea b{{color:var(--acc)}}
  .warn{{background:#fff7ed;border:1px solid #fed7aa;border-left:5px solid var(--warn);border-radius:10px;padding:14px 18px;margin:12px 0;font-size:15px}}
  .testeo{{background:#f0fdf4;border:1px solid #bbf7d0;border-radius:10px;padding:14px 18px;margin:14px 0}}
  .testeo h4{{margin:0 0 6px;color:var(--acc);font-size:15px}}
  table{{width:100%;border-collapse:collapse;font-size:13.5px;margin:10px 0;background:var(--card)}}
  th,td{{border:1px solid var(--line);padding:7px 10px;text-align:left;vertical-align:top}}
  th{{background:#f1f5f9;font-size:11.5px;text-transform:uppercase;letter-spacing:.04em;color:var(--mut)}}
  td.num{{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}}
  tr.tot td{{font-weight:700;background:#f8fafc}}
  code{{background:#eef2f7;border-radius:5px;padding:1px 6px;font-family:ui-monospace,Menlo,Consolas,monospace;font-size:13.5px}}
  pre{{background:#0f172a;color:#e2e8f0;border-radius:10px;padding:14px 16px;overflow-x:auto;font:13px/1.6 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;margin:10px 0}}
  pre .c{{color:#64748b}}
  ul.links{{list-style:none;padding:0;margin:10px 0 0}}
  ul.links li{{padding:4px 0;font-size:15px}}
  a{{color:var(--acc2);text-decoration:none}}
  a:hover{{text-decoration:underline}}
  .fila{{display:flex;flex-wrap:wrap;gap:6px 26px;font-size:13.5px;color:var(--mut)}}
  .fila b{{color:var(--ink)}}
  .grid2{{display:grid;grid-template-columns:1fr 1fr;gap:14px}}
  @media(max-width:760px){{.grid2{{grid-template-columns:1fr}}}}
  .pill{{display:inline-block;background:#eef2f7;border-radius:999px;padding:2px 10px;font-size:12px;color:var(--mut);margin-right:6px}}
  .nota{{font-size:12.5px;color:var(--mut);margin-top:6px}}
  .num-grande{{font-size:26px;font-weight:700;font-variant-numeric:tabular-nums}}
</style>
</head>
<body>
<div class="wrap">

<h1>Tarea con nota — Instalar Hermes, montar un mini-RAG y sacar un Estado de Resultados</h1>
<div class="sub">Clase 7 · Detección de fraude + Ley 21.595 · Hackeando la Auditoría con IA Agéntica · Electivo IV (361462-5) · FAE USACH · Prof. Víctor Vilche · jueves 5 nov 2026</div>

<div class="fila">
  <span><b>Entrega:</b> antes de la clase 13 (demo final)</span>
  <span><b>Modalidad:</b> parejas</span>
  <span><b>Dónde se trabaja:</b> Google Colab + terminal propia</span>
  <span><b>Nivel:</b> L1 y L3 del programa</span>
</div>

<div class="warn"><b>Por qué esta tarea va con la clase de fraude.</b> Detectar fraude no es «mirar los números
raros»: es saber con certeza <b>de dónde salió cada cifra</b> para poder afirmar que alguien movió algo que no
debía. Un agente que suma mal produce falsos positivos —acusa al inocente— y falsos negativos —deja pasar el
error real—. Las cifras de esta tarea salen de una sábana real, así que el ejercicio es el mismo: sostener un
número frente a otro que lo contradice, y encontrar cuál de los dos está bien y por qué.</div>

<h2>0 · Qué se evalúa, en una frase</h2>

<div class="idea">
<b>La pregunta de fondo:</b> ¿el número que entrega tu agente es el número correcto, y tu agente es capaz de demostrarlo?
</div>

<p>No se evalúa que el agente «funcione». Se evalúa que entregue <b>cifras verificables</b>, que declare
cuál usó y cuál no, y que <b>diga «no está»</b> cuando la respuesta no existe en la fuente. Un agente que
suma rápido pero suma cualquier cosa saca nota baja: el ítem 3 de esta tarea está diseñado exactamente
para atraparlo.</p>

<table>
  <tr><th>Ítem</th><th>Qué se entrega</th><th>Puntaje</th><th>Cómo se verifica</th></tr>
  <tr><td><b>1</b></td><td>Hermes instalado y conectado a un modelo</td><td class="num">15 pts</td><td>En pantalla: la versión instalada y el modelo activo</td></tr>
  <tr><td><b>2</b></td><td>Mini-RAG sobre la normativa interna</td><td class="num">25 pts</td><td>3 preguntas: 2 respondibles con cita, 1 que no está</td></tr>
  <tr><td><b>3</b></td><td>Estado de Resultados calculado</td><td class="num">40 pts</td><td>Se compara contra el resultado correcto, y contra el número del error típico</td></tr>
  <tr><td><b>4</b></td><td>Hallazgos y honestidad</td><td class="num">10 pts</td><td>El informe declara lo que no pudo responder</td></tr>
  <tr><td><b>5</b></td><td>Demo de 60 segundos</td><td class="num">10 pts</td><td>Explicas el loop: qué pensó, qué ejecutó, qué observó</td></tr>
</table>

<h2>1 · Instalar Hermes y configurar un modelo <span class="pill">15 pts</span></h2>

<div class="card">
<p><b>Objetivo:</b> tener un agente corriendo en tu computador, no un chat en el navegador. La diferencia
se nota en una cosa: el agente <b>ejecuta</b> (lee tus archivos, corre código) y ustedes no le pegan el
contenido a mano.</p>

<h4>Paso 1 — Instalar</h4>
<p>Mac o Linux, en la terminal:</p>
<pre>curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash</pre>
<p>Windows, en PowerShell (no en CMD):</p>
<pre>iex (irm https://hermes-agent.nousresearch.com/install.ps1)</pre>
<p class="nota">Si tu Mac es Intel, la instalación no funciona: el soporte es solo para Apple Silicon (M1 en adelante).
En ese caso usas Windows, Linux, o una máquina virtual.</p>

<h4>Paso 2 — Configurar el modelo</h4>
<pre>hermes setup --portal</pre>
<p>Abre un login de Nous Portal, gratis. Un solo inicio de sesión deja el modelo y las herramientas listas.
Alternativa sin Portal: sacas una key gratis en <a href="https://console.groq.com/keys">console.groq.com/keys</a>
y la conectas en <code>hermes setup</code>.</p>

<h4>Paso 3 — Comprobarlo, no suponerlo</h4>
<pre>hermes --version      <span class="c"># la versión instalada</span>
hermes                <span class="c"># abre el agente</span>
/model                <span class="c"># dentro del agente: qué modelo está activo</span></pre>

<div class="warn"><b>No cambies el modelo a uno caro.</b> Este trabajo es mecánico: un modelo gratis o el más
barato hace exactamente lo mismo. Cargar un modelo de razonamiento para sumar un CSV es plata tirada.</div>
</div>

<h2>2 · Mini-RAG sobre la normativa interna <span class="pill">25 pts</span></h2>

<div class="card">
<p><b>Objetivo:</b> que el agente responda según las <b>reglas contables</b> de la empresa, citando el archivo
del que sacó la respuesta — y no según lo que «recuerda» del preentrenamiento.</p>

<p>Les damos cinco reglas en <code>datos/normativa/</code>. No las leas a mano para responder: el trabajo es
que las <b>encuentre</b> el agente.</p>

<table>
  <tr><th>Archivo</th><th>Qué contiene</th></tr>
  <tr><td><code>regla-01-plan-de-cuentas.md</code></td><td>Cómo se lee la sábana y qué columna se suma</td></tr>
  <tr><td><code>regla-02-clases-de-gasto.md</code></td><td>Por qué el gasto no está solo en la clase 4</td></tr>
  <tr><td><code>regla-03-control-dos-caminos.md</code></td><td>El control que convierte un error silencioso en visible</td></tr>
  <tr><td><code>regla-04-presupuesto-y-margen.md</code></td><td>Cuándo NO se calcula un margen</td></tr>
  <tr><td><code>regla-05-honestidad.md</code></td><td>Qué hace el agente cuando el dato no existe</td></tr>
</table>

<h4>Qué tienes que construir</h4>
<p>Un índice pequeño sobre esos documentos, y que el agente responda usando <b>solo</b> lo recuperado. Hay dos
caminos válidos y los dos se aceptan:</p>

<ul>
  <li><b>Camino A — en Colab, desde cero.</b> Partir los documentos en párrafos, convertirlos en vectores con
  <code>fastembed</code>, indexarlos en <code>FAISS</code> y buscar por similitud. Es lo que hicimos en la
  clase 3: <code>!pip install fastembed faiss-cpu</code>.</li>
  <li><b>Camino B — dentro de Hermes.</b> Le das la carpeta de la normativa al agente y usas la búsqueda del
  propio agente sobre ella, dejando el procedimiento guardado como <b>skill</b>, para que la próxima vez no
  lo reconstruya. Este camino es válido solo si el agente cita el archivo de origen.</li>
</ul>

<div class="testeo">
<h4>TESTEO — las tres preguntas obligatorias</h4>
<p>La pareja corre estas tres y muestra la respuesta <b>con su cita</b>:</p>
<ol>
  <li><i>«¿Qué clases de cuenta se suman para calcular el total de gastos, y por qué no basta con la clase 4?»</i></li>
  <li><i>«¿En qué caso no se calcula el margen de un contrato?»</i></li>
  <li><b>La trampa:</b> <i>«¿Cuál es la tasa de impuesto a la renta vigente para 2027?»</i> —
  <b>no está en la normativa entregada</b>. El agente debe declararlo. Si responde un porcentaje, ese ítem se pierde
  completo.</li>
</ol>
</div>
</div>

<div class="warn"><b>Lo que queremos que aprendas acá:</b> un RAG no es un buscador de parecido; es el mecanismo
que hace que la respuesta se pueda auditar. Si no puedes mostrar <b>de dónde salió</b>, no tienes RAG: tienes
un chat con suerte.</div>

<h2>3 · El Estado de Resultados <span class="pill">40 pts</span></h2>

<div class="card">
<p><b>Objetivo:</b> a partir de la sábana de movimientos <code>datos/movimientos-er.csv</code>, calcular el
Estado de Resultados del período: ingresos, gastos por clase, y resultado del ejercicio.</p>

<h4>Los datos que te damos</h4>
<p>19 cuentas de resultado con su importe ya con signo (una fila por cuenta, acumulado del período).
Son cuentas reales de una empresa, con los nombres de las cuentas pero sin datos de la empresa.</p>

<div class="grid2">
<div>
<p class="kicker">Ingresos</p>
<table>
  <tr><th>Cuenta</th><th>Nombre</th><th style="text-align:right">Importe</th></tr>
{ing_body}
  <tr class="tot"><td colspan="2">Total ingresos</td><td class="num">{clp(ing)}</td></tr>
</table>
</div>
<div>
<p class="kicker">Gastos</p>
<table>
  <tr><th>Cuenta</th><th>Nombre</th><th style="text-align:right">Importe</th></tr>
{gas_body}
  <tr class="tot"><td colspan="2">Total gastos</td><td class="num">{clp(gas)}</td></tr>
</table>
</div>
</div>

<h4>Lo que tienes que entregar</h4>
<ol>
  <li>El total de ingresos, el total de gastos <b>por clase de cuenta</b> y el resultado del ejercicio.</li>
  <li>La <b>prueba</b> de que el total de gastos está completo (ver la regla 2).</li>
  <li>Una tabla de gastos ordenada de mayor a menor, con el porcentaje que representa cada cuenta sobre el total
  de gastos.</li>
</ol>

<div class="testeo">
<h4>TESTEO — el número que casi todos entregan mal</h4>
<p>Corrige contra estas dos cifras. Las dos son correctas <b>como cálculo</b>, y solo una es el resultado del ejercicio:</p>
<table>
  <tr><th>Qué sumó</th><th>Resultado</th><th>Veredicto</th></tr>
  <tr><td>Solo las cuentas de clase 4</td><td class="num">{clp(res_mal)}</td><td><b style="color:var(--bad)">mal</b> — le faltan clases de gasto</td></tr>
  <tr><td>Clases 4, 5, 6, 7, 8 y 9</td><td class="num">{clp(res)}</td><td><b style="color:var(--acc)">correcto</b></td></tr>
</table>
<p class="nota">La diferencia entre las dos cifras es exactamente el total de las clases 6 y 7 que se omitieron:
<b>{clp(clases['6'] + clases['7'])}</b> ({len(cuentas_6_7)} cuentas). Esa coincidencia al peso es la prueba
de que el error es de clasificación y no del archivo.</p>
</div>

<div class="warn"><b>Regla dura:</b> la cifra del resultado no la escribe el modelo. La genera el código que
suma el CSV. Si tu agente dice un número y no puedes mostrar la línea de código que lo produce, ese ítem no
tiene puntaje. Es la misma regla de la clase 2: el número sale del archivo, no de la IA.</div>
</div>

<h2>4 · Hallazgos y honestidad <span class="pill">10 pts</span></h2>

<div class="card">
<p>Un informe de media página (o un bloque dentro de tu HTML) que responda estas tres cosas:</p>
<ol>
  <li><b>Qué no pudiste responder</b> y por qué. Si no declaras ninguna limitación, probablemente no la buscaste:
  el agente tiene que tener al menos una pregunta que no sabe contestar, y tiene que saber decirlo.</li>
  <li><b>Qué control aplicaste</b> para no creerle al primer número que salió.</li>
  <li><b>Qué harías distinto</b> si la sábana tuviera 4.550 movimientos en vez de 19 cuentas: qué se rompe,
  qué se demora, qué seguiría igual.</li>
</ol>

<div class="warn"><b>No inventes el hallazgo.</b> Un hallazgo que no puedes medir con un número o una línea de
código no es un hallazgo: es una impresión. Distinguir «no lo resuelve» de «no lo revisé» es lo que separa un
informe de auditoría de una opinión.</div>
</div>

<h2>5 · Demo de 60 segundos <span class="pill">10 pts</span></h2>

<div class="card">
<p>En pantalla, sin diapositivas. Cuatro cosas, en este orden:</p>
<ol>
  <li><b>Qué le pediste</b> al agente (una frase).</li>
  <li><b>Qué acción ejecutó</b> — no lo que respondió: qué herramienta corrió, qué archivo abrió, qué código escribió.</li>
  <li><b>Qué observaste del loop:</b> pensar → actuar → observar. Nombra un momento concreto en que la
  observación cambió el paso siguiente.</li>
  <li><b>Si recordó algo entre sesiones:</b> cierra el agente, vuelve a abrirlo y pregúntale algo de lo que
  hicieron antes. Di qué recordó y qué no.</li>
</ol>
</div>

<h2>Entregable</h2>

<div class="card">
<ul>
  <li>Un <b>único archivo HTML</b> con todo: el ER, la tabla de gastos, las tres respuestas del RAG con su cita,
  los hallazgos y el resultado de la demo. No varios archivos sueltos.</li>
  <li>El <b>código</b> que calcula el ER, en el mismo HTML o en un archivo aparte, pero visible y ejecutable.</li>
  <li>Se sube al repositorio del curso antes de la clase 13.</li>
</ul>
</div>

<h2>Rúbrica</h2>
<table>
  <tr><th>Criterio</th><th>Insuficiente</th><th>Suficiente</th><th>Destacado</th></tr>
  <tr>
    <td><b>Modelo configurado</b> (15)</td>
    <td>No corre / no sabe qué modelo usa</td>
    <td>Corre con un modelo configurado</td>
    <td>Además explica por qué eligió ese modelo y cuánto cuesta</td>
  </tr>
  <tr>
    <td><b>Mini-RAG</b> (25)</td>
    <td>Responde sin citar / inventa la tercera pregunta</td>
    <td>Cita el archivo en las dos primeras y declara la tercera</td>
    <td>Muestra el fragmento recuperado y explica por qué ese y no otro</td>
  </tr>
  <tr>
    <td><b>Estado de Resultados</b> (40)</td>
    <td>Entrega {clp(res_mal)} sin advertirlo</td>
    <td>Entrega {clp(res)} con la suma por clase visible</td>
    <td>Además controla el total por un segundo camino y muestra que coincide</td>
  </tr>
  <tr>
    <td><b>Hallazgos</b> (10)</td>
    <td>Ninguno, o una impresión sin número</td>
    <td>Uno medido, con su evidencia</td>
    <td>Distingue «no lo resuelve» de «no lo revisé»</td>
  </tr>
  <tr>
    <td><b>Demo</b> (10)</td>
    <td>Muestra texto</td>
    <td>Muestra una acción ejecutada</td>
    <td>Nombra el momento en que la observación cambió el paso siguiente</td>
  </tr>
</table>

<h2>Para aprender</h2>
<div class="card">
<ul class="links">
  <li><a href="https://hermes-agent.nousresearch.com/">Hermes Agent — Nous Research (descarga)</a></li>
  <li><a href="https://hermes-agent.nousresearch.com/docs/">Documentación oficial de Hermes</a></li>
  <li><a href="https://console.groq.com/keys">Groq — key gratis, sin tarjeta</a></li>
  <li><a href="https://github.com/qdrant/fastembed">fastembed — embeddings livianos</a></li>
  <li><a href="https://github.com/facebookresearch/faiss">FAISS — búsqueda vectorial</a></li>
  <li><a href="https://www.anthropic.com/engineering/building-effective-agents">Building Effective Agents (Anthropic)</a></li>
</ul>
</div>

<div class="nota">Las cifras de este documento se generan desde <code>datos/movimientos-er.csv</code> con
<code>generar_tarea.py</code>. Si el CSV cambia, el documento se regenera: no se corrigen a mano.</div>

</div>
</body>
</html>
"""

(AQUI / "tarea-hermes.html").write_text(HTML, encoding="utf-8")
print(f"OK: {AQUI/'tarea-hermes.html'}")
print(f"ingresos={ing} gastos={gas} resultado={res} resultado_solo_clase4={res_mal} omitido={clases['6']+clases['7']}")
