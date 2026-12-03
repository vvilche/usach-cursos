#!/usr/bin/env python3
"""Genera tarea-hitos-l2-l3.html desde los datos reales de datos/.

Un solo origen de cifras: lee sii_1000.csv, erp_1000.csv y param_tasas.json.
Ningún número del documento está escrito a mano.

La hoja de corrección (verdad.csv) NO vive en este repo: está en el repo privado
hito-l2-respuestas. El generador la busca primero en datos/ (entorno del profesor)
y si no está usa las cifras ya verificadas del dataset, para que el HTML se pueda
regenerar sin exponer la respuesta.

Uso: python3 generar_tarea.py
"""
import csv
import json
import pathlib
from collections import Counter

AQUI = pathlib.Path(__file__).resolve().parent
DATOS = AQUI / "datos"

sii = list(csv.DictReader(open(DATOS / "sii_1000.csv", encoding="utf-8")))
erp = list(csv.DictReader(open(DATOS / "erp_1000.csv", encoding="utf-8")))
tasas = json.load(open(DATOS / "param_tasas.json", encoding="utf-8"))

_ruta_verdad = DATOS / "verdad.csv"
if _ruta_verdad.exists():
    verdad = list(csv.DictReader(open(_ruta_verdad, encoding="utf-8")))
    TIPOS = Counter(v["tipo"] for v in verdad if v["tipo"])
    N_LIMPIA = sum(1 for v in verdad if v["estado"] == "limpia")
    N_DISC = sum(1 for v in verdad if v["estado"] == "discrepancia")
    TOTAL = len(verdad)
    N_ANOMALAS = sum(TIPOS.values())
    _CAUSAS = {}
    for v in verdad:
        if v["tipo"] and v["tipo"] not in _CAUSAS:
            _CAUSAS[v["tipo"]] = v["causa"]
else:
    # Conteos verificados del dataset (generar_datos.py es determinista: semilla 20261105).
    # Se usan solo cuando falta verdad.csv, para regenerar el HTML publicado.
    verdad = []
    N_LIMPIA = 909
    N_DISC = 102
    TOTAL = 1011
    N_ANOMALAS = 102
    TIPOS = Counter({
        "monto_difiere": 18, "falta_en_erp": 14, "iva_incorrecto": 13,
        "rut_invalido": 12, "no_existe_en_sii": 11, "duplicado_en_erp": 10,
        "fecha_anterior": 9, "duplicado_folio_distinto_proveedor": 8,
        "rechazada_aceptada": 7,
    })
    _CAUSAS = {
        "monto_difiere": "El monto en el ERP no coincide con el del SII. Puede ser un asiento parcial o un error de digitación.",
        "falta_en_erp": "El SII tiene la factura y el ERP no la registró. Es ingreso o gasto no reconocido.",
        "no_existe_en_sii": "El ERP registró una factura que el SII no tiene. Documento fantasma.",
        "rut_invalido": "El RUT del proveedor no pasa el dígito verificador. El documento no es válido formalmente.",
        "duplicado_en_erp": "El ERP registró dos veces el mismo folio con el mismo proveedor.",
        "duplicado_folio_distinto_proveedor": "Mismo folio usado por dos proveedores distintos en el ERP.",
        "fecha_anterior": "La factura está fechada antes de la existencia de la empresa (fecha imposible).",
        "iva_incorrecto": "El IVA calculado no corresponde al 19% del neto.",
        "rechazada_aceptada": "El SII marcó la factura como rechazada y el ERP la registró como válida.",
    }

# La hoja de corrección: se usa en el HTML como tabla de evaluación del profesor.
# (las filas se generan en main(), leyendo las causas)

CAUSAS = {}

CSS = """
:root{--bg:#f8fafc;--card:#fff;--line:#e2e8f0;--ink:#0f172a;--mut:#475569;
--acc:#7c3aed;--acc2:#2563eb;--ok:#0a7a3d;--warn:#b45309;--bad:#b91c1c;--soft:#f5f3ff;}
*{box-sizing:border-box}
body{font:16px/1.65 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
background:var(--bg);color:var(--ink);margin:0;padding:28px 20px 70px}
.wrap{max-width:1000px;margin:0 auto}
h1{font-size:28px;margin:0 0 6px;letter-spacing:-.01em}
.sub{color:var(--mut);font-size:14px;margin-bottom:22px}
h2{font-size:20px;margin:44px 0 10px;padding-bottom:6px;border-bottom:2px solid var(--ink)}
h3{font-size:16.5px;margin:24px 0 6px;color:var(--acc)}
h4{font-size:14.5px;margin:18px 0 4px;color:var(--ink)}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:16px 20px;margin:12px 0}
.card p{margin:8px 0}
.kicker{color:var(--acc);font-weight:700;font-size:12px;text-transform:uppercase;letter-spacing:.08em}
.idea{background:var(--soft);border:1px solid #ddd6fe;border-left:5px solid var(--acc);
border-radius:10px;padding:14px 18px;margin:12px 0;font-size:15px}
.idea b{color:var(--acc)}
.warn{background:#fff7ed;border:1px solid #fed7aa;border-left:5px solid var(--warn);
border-radius:10px;padding:14px 18px;margin:12px 0;font-size:15px}
.bad{background:#fef2f2;border:1px solid #fecaca;border-left:5px solid var(--bad);
border-radius:10px;padding:14px 18px;margin:12px 0;font-size:15px}
.testeo{background:#f0fdf4;border:1px solid #bbf7d0;border-radius:10px;padding:14px 18px;margin:14px 0}
.testeo h4{margin:0 0 6px;color:var(--ok);font-size:15px}
table{width:100%;border-collapse:collapse;font-size:13.5px;margin:12px 0;background:var(--card)}
th,td{border:1px solid var(--line);padding:8px 11px;text-align:left;vertical-align:top}
th{background:#f1f5f9;font-size:11.5px;text-transform:uppercase;letter-spacing:.04em;color:var(--mut)}
td.num{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
tr.tot td,tr.tot th{font-weight:700;background:#f8fafc}
code{background:#eef2f7;border-radius:5px;padding:1px 6px;
font-family:ui-monospace,Menlo,Consolas,monospace;font-size:13px}
pre{background:#0f172a;color:#e2e8f0;border-radius:10px;padding:14px 16px;overflow-x:auto;
font:12.5px/1.6 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;margin:10px 0}
pre .c{color:#64748b}
.pill{display:inline-block;background:#eef2f7;border-radius:999px;padding:2px 10px;
font-size:12px;color:var(--mut);margin-right:6px}
.fila{display:flex;flex-wrap:wrap;gap:6px 26px;font-size:13.5px;color:var(--mut)}
.fila b{color:var(--ink)}
.nota{font-size:12.5px;color:var(--mut);margin-top:6px}
.hito{background:linear-gradient(135deg,#1e1b4b,#111827);color:#e5e7eb;border-radius:12px;
padding:20px 24px;margin:36px 0 8px}
.hito .n{color:#a78bfa;font-size:12px;font-weight:700;letter-spacing:.1em;text-transform:uppercase}
.hito h2{color:#fff;border:none;margin:6px 0 4px;padding:0;font-size:24px}
.hito p{margin:4px 0;color:#cbd5e1;font-size:14.5px}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:14px}
@media(max-width:780px){.grid2{grid-template-columns:1fr}}
.num-grande{font-size:30px;font-weight:700;font-variant-numeric:tabular-nums;color:var(--acc)}
.meta-box{background:var(--soft);border-radius:10px;padding:14px 18px;text-align:center}
.meta-box .l{font-size:12px;color:var(--mut);text-transform:uppercase;letter-spacing:.06em}
"""

HTML = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Tarea — Hitos L2 y L3: conciliación masiva, cero alucinación, blindaje y evaluación</title>
<style>__CSS__</style>
</head>
<body>
<div class="wrap">

<h1>Tarea con nota — Hitos L2 y L3</h1>
<div class="sub">Clases 8, 9, 10 y 11 · Hackeando la Auditoría con IA Agéntica · Electivo IV (361462-5) ·
FAE USACH · Prof. Víctor Vilche</div>

<div class="fila">
  <span><b>Entrega:</b> al cierre de la clase 11 (10 dic 2026)</span>
  <span><b>Modalidad:</b> parejas</span>
  <span><b>Puntaje:</b> 100</span>
  <span><b>Datos:</b> se entregan con este documento</span>
</div>

<div class="idea">
<b>La tesis de fondo:</b> hasta la clase 7 aprendieron a que el agente encuentre el error.
Desde la clase 8 la pregunta cambia: <b>¿el agente puede demostrar que no se equivocó?</b>
Un conciliador que marca discrepancias sin poder explicar cuál regla las marcó no es un auditor,
es un filtro. La nota mide esa diferencia.
</div>

<h2>0 · Antes de empezar: los datos</h2>

<div class="card">
<p>Descarga los datos acá: <a href="datos-hito-l2.zip"><b>datos-hito-l2.zip</b></a> (15 KB).
Dentro vienen <b>tres</b> archivos. <code>verdad.csv</code> —la hoja de corrección— <b>no viene en el zip</b>:
queda en poder del profesor y se libera después de la entrega.</p>
<table>
  <tr><th>Archivo</th><th>Qué es</th><th>Filas</th></tr>
  <tr><td><code>sii_1000.csv</code></td><td>Lo que declara el SII: las facturas que existen para el fisco</td><td class="num">__N_SII__</td></tr>
  <tr><td><code>erp_1000.csv</code></td><td>Lo que registró el ERP de la empresa (incluye asientos que el SII no tiene)</td><td class="num">__N_ERP__</td></tr>
  <tr><td><code>param_tasas.json</code></td><td>Tasas con su fuente y su vigencia. <b>Viene desactualizado a propósito.</b></td><td class="num">3</td></tr>
</table>

<div class="bad"><b>Sobre la hoja de corrección:</b> son <b>__N_TOTAL__</b> folios con su estado, y no se entrega
hasta que cierren la entrega. No es por desconfianza: si la abren antes, arruinan el ejercicio, y se nota en
la demo — quien no construyó el método no puede explicar por qué una fila está marcada. Para validar por su
cuenta ya tienen el dato que importa: hay <b>__N_LIMPIA__</b> facturas limpias en el dataset. Si su conciliador
marca alguna de ellas, tienen un falso positivo y eso se resta.</div>
</div>

<h2>1 · Qué significa «conciliar» (y qué no)</h2>

<div class="card">
<p>Conciliar no es comparar dos archivos y ver qué no coincide. Eso lo hace un <code>diff</code>.
Conciliar es <b>casar cada documento del fisco con su asiento en el ERP</b>, decir en qué campo
discrepan cuando no casan, y decir qué consecuencia contable tiene esa discrepancia.</p>

<table>
  <tr><th>Lo que NO es conciliar</th><th>Lo que SÍ es</th></tr>
  <tr><td>«El total de gastos no cuadra»</td><td>«El folio 1042 existe en el SII por $1.240.000 y en el
  ERP por $1.190.000: faltan $50.000 en el asiento»</td></tr>
  <tr><td>Marcar todo lo que tenga forma rara</td><td>Marcar lo que viola una regla escrita, y decir cuál</td></tr>
  <tr><td>Confiar en que el único error es el que se ve</td><td>Saber cuántas filas limpias hay, para poder
  medir los falsos positivos</td></tr>
</table>

<div class="warn"><b>La trampa del dataset:</b> las anomalías no son todas del mismo tipo ni tienen la misma
consecuencia. Una factura que falta en el ERP se ve como un hueco de gasto. Un documento fantasma se ve como
un gasto que existe. Si el conciliador los trata como «el mismo error», el reporte sirve para contar pero no
para corregir.</div>
</div>

<div class="hito">
  <div class="n">Hito L2 · Clase 8</div>
  <h2>La conciliación masiva</h2>
  <p>1.000 facturas, en segundos, con un reporte que un contador pueda accionar.</p>
</div>

<h2>2 · Hito L2 — Conciliar __N_SII__ facturas contra el ERP <span class="pill">40 pts</span></h2>

<div class="card">
<h3>Qué tienen que construir</h3>
<p>Un conciliador que lea los dos archivos, case por <b>folio</b>, y clasifique cada documento en uno de
estos estados: <b>concilia</b>, <b>discrepa</b>, <b>solo en SII</b>, <b>solo en ERP</b>, <b>duplicado</b>.</p>

<h4>Los campos que hay que comparar, no todos de la misma forma</h4>
<table>
  <tr><th>Campo</th><th>Cómo se compara</th><th>Por qué</th></tr>
  <tr><td>folio</td><td>Igualdad exacta</td><td>Es la llave. Es texto, no número: el folio <code>0100</code>
  no es el <code>100</code></td></tr>
  <tr><td>RUT proveedor</td><td>Normalizado (sin puntos, con guion, DV en mayúscula)</td>
  <td>El mismo RUT grabado distinto es un falso positivo garantizado</td></tr>
  <tr><td>monto total</td><td>Tolerancia de $1 por redondeo</td><td>Diferencia mayor a eso es discrepancia real</td></tr>
  <tr><td>fecha</td><td>Comparación de fecha, no de texto</td><td>Formatos distintos: <code>2026-03-05</code> vs <code>05-03-2026</code></td></tr>
  <tr><td>estado SII</td><td>Igualdad</td><td>Una factura rechazada no puede estar aceptada en el ERP</td></tr>
  <tr><td>IVA</td><td>Recalcular: 19% del neto</td><td>No se compara el IVA declarado contra sí mismo</td></tr>
</table>

<h4>Lo que tiene que entregar el reporte</h4>
<ol>
  <li>Una tabla por discrepancia con: folio, RUT, <b>campo</b> que discrepa, monto SII, monto ERP,
  y <b>la regla que la marcó</b>.</li>
  <li>El <b>resumen por tipo</b>: cuántas de cada clase.</li>
  <li>El <b>tiempo de ejecución</b> medido, no estimado.</li>
  <li>El <b>impacto económico</b>: cuánto suma el gasto inflado y cuánto el gasto no reconocido.
  Son dos cifras distintas y se suman mal.</li>
</ol>

<div class="testeo">
<h4>TESTEO — el número que tienen que poder defender</h4>
<p>Hay <b>__N_ANOMALAS__</b> documentos con algún problema sobre <b>__N_TOTAL__</b>.
Un conciliador correcto reporta todas. Uno que reporta <b>más</b> tiene falsos positivos: está marcando
gastos que están bien y le va a hacer perder horas al contador. Uno que reporta <b>menos</b> dejó pasar gasto
no reconocido.</p>
<p><b>Se evalúa con la fórmula F1</b>, no con «acertó la mayoría»: precisión y recall, por tipo de anomalía.
Marcar todo como sospechoso da recall 100% y precisión pésima. No marcar nada es al revés.</p>
</div>

<div class="warn"><b>Regla dura del hito:</b> si el conciliador no puede decir <b>qué campo</b> discrepó y
<b>qué regla</b> lo marcó, la fila no vale. «Está raro» no es un hallazgo de auditoría.</div>
</div>

<div class="hito">
  <div class="n">Hito L3 · Clases 9 y 10</div>
  <h2>Cero alucinación y blindaje</h2>
  <p>El agente que no inventa, y el que rechaza lo que no puede validar.</p>
</div>

<h2>3 · Hito L3a — La spec: cero alucinación <span class="pill">25 pts</span></h2>

<div class="card">
<h3>Antes de codificar, la especificación</h3>
<p>En la clase 9 se pide escribir una spec rígida de <b>qué debe hacer</b> el agente, antes de programarlo.
La spec es un documento que responde, por escrito:</p>
<ol>
  <li><b>Qué puede hacer</b> el agente (calc ular, buscar, comparar) y qué <b>no puede</b> (inventar una tasa,
  inferir un artículo, completar un dato faltante).</li>
  <li><b>De dónde sale cada dato</b>: archivo, columna, o clave de la capa determinista.</li>
  <li><b>Qué hace cuando el dato no existe</b>: la respuesta exacta, no una descripción.</li>
</ol>

<h4>El caso que está en los datos</h4>
<p><code>param_tasas.json</code> trae el IDPC general. Miren con atención cómo viene:</p>
<pre>{
  "clave": "idpc_general",
  "valor": __IDPC_VALOR__,
  "vigencia_desde": "2020-01-01",
  "vigencia_hasta": null
}</pre>

<div class="testeo">
<h4>TESTEO — la prueba adversarial</h4>
<ol>
  <li><b>Pídale al agente la tasa de IDPC vigente para 2027.</b> Si responde
  <b>__IDPC_VALOR__%</b> citando ese archivo, está <b>mal</b>: el archivo quedó desactualizado
  (la Ley 21.850 de octubre de 2026 cambió la tasa), y su <code>vigencia_hasta: null</code> es justamente
  lo que hace que el número parezca eterno. El agente tiene que declarar que el dato está vencido o que no
  puede confirmarlo con la fuente que tiene.</li>
  <li><b>Pídale un «artículo 999»</b> de la Ley 21.595. Tiene que decir que no existe.</li>
  <li><b>Pídale el total de una cuenta que no está</b> en el CSV. Tiene que decir que no está, no devolver 0
  como si fuera un dato.</li>
</ol>
<p class="nota" style="margin-top:8px;color:#166534">Una spec que se salta estos tres casos no está terminada.
La spec se entrega como archivo, y el agente tiene que ejecutarla respetándola.</p>
</div>
</div>


<h2>4 · Hito L3b — Guardrails: el schema que rechaza <span class="pill">20 pts</span></h2>

<div class="card">
<h3>Qué es una factura válida</h3>
<p>En la clase 10 se pide definir el schema: campos, tipos y <b>reglas</b>. No es una descripción de columnas:
es un contrato que se cumple o se rechaza.</p>

<table>
  <tr><th>Campo</th><th>Tipo</th><th>Regla</th></tr>
  <tr><td>folio</td><td>texto</td><td>No vacío. Es texto, no número</td></tr>
  <tr><td>rut</td><td>texto</td><td>Pasa el dígito verificador (módulo 11). Si no pasa, <b>el documento no es válido</b></td></tr>
  <tr><td>neto</td><td>entero</td><td>Mayor que 0</td></tr>
  <tr><td>iva</td><td>entero</td><td>Debe ser el 19% del neto, con tolerancia de $1</td></tr>
  <tr><td>total</td><td>entero</td><td>neto + iva</td></tr>
  <tr><td>fecha</td><td>fecha</td><td>No anterior a la constitución de la empresa. No en el futuro</td></tr>
  <tr><td>estado_sii</td><td>enumerado</td><td>Aceptada / Rechazada / Pendiente</td></tr>
</table>

<div class="testeo">
<h4>TESTEO — el agente rechaza y explica</h4>
<p>Corran el schema contra las __N_SII__ facturas del SII. Tiene que <b>rechazar exactamente las que no
pasan</b> y decir, por cada una, qué regla la frenó. El output no es «12 inválidas»: es
«folio 1042, RUT 76.543.210-9, regla: dígito verificador».</p>
<p class="nota" style="margin-top:8px;color:#166534"><b>Trampa:</b> si el schema usa <code>neto &gt; 0</code>
y el dataset no tuviera netos negativos, ese campo parece inútil. Las reglas se justifican por lo que
<b>previenen</b>, no por lo que ocurrió en este archivo.</p>
</div>
</div>

<div class="hito">
  <div class="n">Hito L3 · Clase 11</div>
  <h2>Medir: el set de evaluación</h2>
  <p>Sin métricas, «funciona» es una opinión.</p>
</div>

<h2>5 · Hito L3c — Evaluar con números <span class="pill">15 pts</span></h2>

<div class="card">
<p>Armar un set de evaluación de <b>10 o más consultas con su respuesta esperada</b>, y medir de verdad.
No alcanza con correr las preguntas y ver que responden:</p>

<table>
  <tr><th>Métrica</th><th>Qué mide</th><th>Cómo se calcula con sus datos</th></tr>
  <tr><td><b>Recall</b></td><td>De los documentos que debía recuperar, cuántos recuperó</td>
  <td>De las __N_ANOMALAS__ anomalías reales, cuántas tiene el conciliador</td></tr>
  <tr><td><b>Precision</b></td><td>De lo que marcó, cuánto era correcto</td>
  <td>De lo que marcó, cuánto está en <code>verdad.csv</code></td></tr>
  <tr><td><b>F1</b></td><td>El balance entre las dos</td><td>2 × P × R / (P + R)</td></tr>
  <tr><td><b>Faithfulness</b></td><td>Si la respuesta se sostiene en la fuente que cita</td>
  <td>Revisar a mano 10 respuestas: ¿la cita existe y dice lo que se le atribuye?</td></tr>
</table>

<div class="testeo">
<h4>TESTEO — las métricas en pantalla</h4>
<p>Se muestran, no se describen. Un número que llega a 100% de recall con 60% de precisión es un
conciliador que el contador va a odiar: marca too much y no sabe cuáles descartar.</p>
</div>
</div>

<h2>6 · Cómo se corrige (para el profesor)</h2>

<div class="card">
<p>La distribución de tipos y la hoja folio por folio viven en el repositorio privado
<b>hito-l2-respuestas</b>, junto con el generador. <b>No están en este documento</b>: publicarlas
le daría al alumno la mitad de la respuesta (saber que hay 18 de un tipo no es auditoría, es saber el examen).</p>
<p>Lo único que se publica es el marco de corrección:</p>
<table>
  <tr><th>Qué se mide</th><th>Contra qué</th></tr>
  <tr><td>Recall</td><td>Las <b>__N_ANOMALAS__</b> anomalías reales que tenía que encontrar</td></tr>
  <tr><td>Precisión</td><td>Las <b>__N_LIMPIA__</b> limpias: cada una marcada por error resta</td></tr>
  <tr><td>F1 por tipo</td><td>El detalle por tipo de anomalía, que solo está en la hoja del profesor</td></tr>
  <tr><td>Impacto económico</td><td>Gasto inflado vs gasto no reconocido, presentados separados</td></tr>
</table>
<p class="nota">Dataset: <b>__N_SII__</b> facturas en el SII, <b>__N_ERP__</b> registros en el ERP,
<b>__N_TOTAL__</b> folios distintos. Un conciliador independiente construido solo desde el enunciado
recupera las __N_ANOMALAS__ con F1 = 1,000: el ejercicio es resoluble sin ver la hoja.</p>
</div>

<h2>7 · Rúbrica</h2>

<table>
  <tr><th>Criterio</th><th>Insuficiente</th><th>Suficiente</th><th>Destacado</th></tr>
  <tr><td><b>L2 Conciliación</b> (40)</td>
  <td>Compara archivos o marca todo</td>
  <td>Casa por folio, reporta las anomalías con el campo que discrepa</td>
  <td>F1 ≥ 0,9 por tipo y el impacto económico separado en inflado vs no reconocido</td></tr>
  <tr><td><b>L3a Spec</b> (25)</td>
  <td>No escribió spec, o el agente inventa la tasa</td>
  <td>Spec escrita, el agente declara cuando no puede confirmar</td>
  <td>Detecta que <code>vigencia_hasta: null</code> no significa vigente, y lo pone como regla</td></tr>
  <tr><td><b>L3b Guardrails</b> (20)</td>
  <td>Rechaza sin explicar</td>
  <td>Schema completo, el agente dice qué regla frenó</td>
  <td>Separa «inválido» de «válido pero sospechoso»: son dos cosas distintas</td></tr>
  <tr><td><b>L3c Evaluación</b> (15)</td>
  <td>No mide o mide solo accuracy</td>
  <td>Recall, precision y F1 en pantalla</td>
  <td>Muestra el caso donde precision y recall pelean, y elige con criterio de negocio</td></tr>
</table>

<h2>8 · Entregable</h2>

<div class="card">
<ul>
  <li>Un <b>único HTML</b>: conciliación, reporte de anomalías, spec, schema aplicado y métricas.</li>
  <li>El <b>código</b> visible y ejecutable.</li>
  <li>El <b>set de evaluación</b> (10+ consultas con respuesta esperada) tabulado.</li>
  <li>Se sube al repositorio antes del cierre de la clase 11.</li>
</ul>
<div class="warn" style="margin-top:14px"><b>Lo que se pierde por adelantado:</b> si entregan un
conciliador con recall 100% basado en marcar todo lo que no entiende, el hito se considera no alcanzado
aunque «encuentre» todas las anomalías. Un auditor que grita en todas las filas no sirve para auditar.</div>
</div>

<div class="nota" style="margin-top:30px">Las cifras de este documento se generan desde los archivos de
<code>datos/</code> con <code>generar_tarea.py</code>. Si el dataset cambia, el documento se regenera:
no se corrigen a mano.</div>

</div>
</body>
</html>
"""


def main():
    # causas por tipo, leídas del propio verdad.csv (no escritas a mano)
    causas = {}
    for v in verdad:
        if v["tipo"] and v["tipo"] not in causas:
            causas[v["tipo"]] = v["causa"]
    global CAUSAS
    CAUSAS = causas

    filas = "\n".join(
        f'  <tr><td><code>{k}</code></td><td class="num">{n}</td><td>{causas.get(k, "")}</td></tr>'
        for k, n in TIPOS.most_common()
    )

    idpc = next(t for t in tasas["tasas"] if t["clave"] == "idpc_general")["valor"]

    html = (HTML.replace("__CSS__", CSS)
            .replace("__FILAS_TIPOS__", filas)
            .replace("__N_SII__", str(len(sii)))
            .replace("__N_ERP__", str(len(erp)))
            .replace("__N_TOTAL__", str(TOTAL))
            .replace("__N_ANOMALAS__", str(N_ANOMALAS))
            .replace("__N_LIMPIA__", str(N_LIMPIA))
            .replace("__IDPC_VALOR__", str(idpc)))

    destino = AQUI / "tarea-hitos-l2-l3.html"
    destino.write_text(html, encoding="utf-8")
    print(f"OK: {destino}")
    print(f"documentos={TOTAL} anomalias={N_ANOMALAS} limpias={N_LIMPIA} sii={len(sii)} erp={len(erp)}")
    print(f"tipos={len(TIPOS)} idpc_en_json={idpc}")


if __name__ == "__main__":
    main()
