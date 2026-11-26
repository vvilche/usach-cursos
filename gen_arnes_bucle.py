#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Deep dive 0c: MODELO, ARNÉS, BUCLE y GRAFOS — y cómo lo aplicamos.
Reutiliza el CSS y el template `deck()` de gen_ppts.py (mismo design system).
Regenerar: python3 gen_arnes_bucle.py  — determinista, cero tokens de LLM.
"""
import html as _html
from gen_ppts import CSS, deck, render_slide, AU

esc = _html.escape

DD = {"nombre": "Deep dive transversal · Modelo, arnés, bucle y grafos",
      "short": "Modelo · Arnés · Bucle",
      "color": "#0a7a3d", "soft": "#eefaf1", "level": "Clase 0 · Deep dive",
      "plan": "auditoria-ia-agentica.html"}

SLIDES = [
 # ── 1. La tesis ──────────────────────────────────────────────────────────
 ("pregunta", dict(
   kicker="La idea central",
   h2="Cuando un agente de IA falla, casi nunca es culpa del modelo",
   big="Es culpa del <b>arnés</b> que lo rodea. Cambiar de modelo es la primera reacción de todos, y casi siempre la última que había que intentar. Al salir de esta clase sabrás mirar un agente, decir en qué capa está el problema, y qué cambiar primero.")),

 # ── 2. Definición ────────────────────────────────────────────────────────
 ("definicion", dict(
   kicker="Definición 1",
   h2="Qué es el arnés (harness)",
   defn="El arnés es <b>todo lo que no es el modelo</b>: las instrucciones de sistema, las herramientas que puede llamar, la memoria, las reglas, los permisos, los controles y el bucle de ejecución.",
   meta="El modelo solo convierte texto en texto. No puede abrir un archivo ni ejecutar un comando: todo eso lo hace el arnés. De ahí la fórmula que se usa hoy: agente = modelo + arnés.")),

 # ── 3. Las cuatro capas, de abajo hacia arriba ────────────────────────────
 ("loop", dict(
   kicker="Las cuatro capas",
   h2="De abajo hacia arriba, cada una envuelve a la anterior",
   lead="Se construyen en este orden y se leen en este orden:",
   nodes=[("4 · GRAFOS", "varios bucles + humanos"),
          ("3 · BUCLE", "repetir hasta terminar"),
          ("2 · ARNÉS", "herramientas, contexto, límites"),
          ("1 · MODELO", "texto entra, texto sale")],
   meta="El modelo está abajo porque es el único que no se puede rediseñar: se elige. Las tres capas de arriba las escribes tú, y son las que deciden si el agente sirve.")),

 # ── 4. Capa 1: el modelo ─────────────────────────────────────────────────
 ("vs", dict(
   kicker="Capa 1 · El modelo",
   h2="El mejor modelo del mundo, con mal arnés, rinde como uno mediocre",
   bad_t="LO QUE EL MODELO SÍ HACE",
   bad=["Convierte texto en texto",
        "Predice la continuación más probable",
        "Generaliza a situaciones parecidas",
        "Responde en milisegundos a segundos"],
   good_t="LO QUE EL MODELO NO HACE",
   good=["Abrir un archivo o una base de datos",
         "Ejecutar un comando o una API",
         "Recordar lo que hizo hace cinco minutos",
         "Darse cuenta de que se equivocó"])),

 # ── 5. Capa 2: el arnés ──────────────────────────────────────────────────
 ("piezas", dict(
   kicker="Capa 2 · El arnés",
   h2="Aquí se decide si el agente trabaja solo o hay que empujarlo",
   piezas=[
     ("Instrucciones", "Qué es el trabajo, qué no tocar, cuándo parar. Sin esto el agente improvisa con lo que parece razonable."),
     ("Herramientas", "Leer archivos, correr código, consultar un sistema. Un agente sin herramientas solo puede opinar, no hacer."),
     ("Memoria", "Lo que el agente ya averiguó. Si no está guardado, lo vuelve a averiguar — o lo inventa."),
     ("Reglas y permisos", "Qué puede tocar y qué necesita aprobación. Es la diferencia entre un asistente y un riesgo."),
     ("Controles", "El chequeo que dice «esto está bien» sin preguntarle al agente que lo hizo.")])),

 # ── 6. Capa 3: el bucle ──────────────────────────────────────────────────
 ("loop", dict(
   kicker="Capa 3 · El bucle",
   h2="El agente no responde: repite",
   lead="Todo agente, sin excepción, hace este ciclo hasta cumplir el objetivo:",
   nodes=[("REUNIR", "leer archivos, buscar"),
          ("RAZONAR", "¿qué hago ahora?"),
          ("ACTUAR", "usar una herramienta"),
          ("VERIFICAR", "¿quedó bien de verdad?")],
   meta="Cuatro pasos, y el último es el que casi nadie escribe. Si el resultado no cumple, vuelve a reunir con lo nuevo. Un bucle de un solo turno no es un bucle: es una respuesta larga.")),

 # ── 7. El criterio de término (el punto donde falla) ─────────────────────
 ("error", dict(
   kicker="El punto donde se rompe",
   h2="El bucle necesita un criterio de término que no dependa del propio agente",
   warn="Si el agente decide cuándo terminó, casi siempre termina antes de tiempo — y convencido de que lo hizo bien. No es maldad: es que el modelo que generó el trabajo es el mismo que lo juzga, y se pone complaciente. <b>El modelo puede proponer que terminó; solo un control fuera de él puede probarlo.</b>")),

 # ── 8. Cómo se ve un criterio que no depende del agente ──────────────────
 ("pasos", dict(
   kicker="Criterios que sí sirven",
   h2="Cuatro formas de probar «terminado» sin preguntarle al agente",
   steps=[
     ("Un programa que corre.", "El script tiene que ejecutarse sin error. El agente no opina: Python devuelve 0 o no."),
     ("Una cifra que cuadra.", "El total del reporte debe cuadrar con la suma de las líneas. LibreOffice cuadra o no cuadra."),
     ("Un caso conocido.", "Un cálculo que ya sabes de memoria debe dar lo mismo. Si da distinto, el trabajo está mal."),
     ("Un segundo agente que revisa.", "Con otra instrucción y, si se puede, otro modelo. Nunca el mismo contestando «¿está bien?».")])),

 # ── 9. Capa 4: los grafos ────────────────────────────────────────────────
 ("definicion", dict(
   kicker="Capa 4 · Grafos",
   h2="Varios bucles conectados, con pasos que no son IA",
   defn="Un <b>grafo</b> es un flujo de trabajo donde algunos cuadros son agentes y otros son personas o código: aprobaciones, revisiones, decisiones humanas.",
   meta="Un grafo no es más IA que un bucle: es un bucle cortado por donde tiene que pasar una persona. Un informe que va al cliente después de tu aprobación es un grafo de dos cuadros.")),

 # ── 10. Las tres reglas ─────────────────────────────────────────────────
 ("pasos", dict(
   kicker="Las tres reglas más útiles",
   h2="Si están construyendo algo, empiecen por aquí",
   steps=[
     ("Escriban el bucle, no el prompt.", "Un prompt se escribe una vez; un bucle corre mientras duermen. La unidad de trabajo es el procedimiento repetible, no el mensaje perfecto."),
     ("Separen los roles.", "Un planificador que arma el plan, un generador que escribe, y un evaluador distinto que revisa y puede decir «esto está mal»."),
     ("Guarden el estado en disco, no en la conversación.", "La ventana de contexto se llena y se olvida; un archivo no. La diferencia entre una prueba y un sistema es que el sistema puede caerse y retomar donde iba.")])),

 # ── 11. La advertencia ──────────────────────────────────────────────────
 ("error", dict(
   kicker="Advertencia práctica, porque va a circular mucho",
   h2="El «video de dos horas de Karpathy» sobre arneses, bucles y grafos",
   warn="El video existe, pero es un <b>re-upload de una charla suya del 27 de febrero de 2025</b>, «How I use LLMs»: un recorrido por cómo usa ChatGPT, Claude y Gemini día a día, sin agentes, sin bucles y sin grafos. Y el documento de reglas que se le atribuye tampoco está respaldado en su sitio. <b>Las ideas son buenas; la cita, no.</b> Antes de poner una fuente en un trabajo, abran la fuente.")),

 # ── 12. Cómo lo aplicamos en CONECTA ────────────────────────────────────
 ("definicion", dict(
   kicker="Cómo lo aplicamos (lectura del profesor)",
   h2="Lo mismo, con nombres que ya conocen de la contabilidad",
   defn="Nuestro arnés es la <b>carta de instrucciones</b>: qué tiene que hacer, qué no puede tocar, y qué revisa al final. El bucle es el <b>control de cierre</b>: no se cierra el mes porque el agente diga «listo», se cierra cuando la suma cuadra contra el libro.",
   meta="En el gabinete es igual. Un procedimiento de cierre que se repite todos los meses es el bucle. Un papel de trabajo que se le exige a otro socio antes de firmar es el evaluador. Y la documentación del legajo es el estado en disco.")),

 # ── 13. Los tres lugares donde se rompe ─────────────────────────────────
 ("vs", dict(
   kicker="Diagnóstico rápido",
   h2="Los tres lugares donde se rompen estos sistemas",
   bad_t="SÍNTOMA",
   bad=["«Me dice que está listo y falta la mitad»",
        "«Se olvidó lo que hicimos la semana pasada»",
        "«Cambié a un modelo mejor y sigue mal»"],
   good_t="CAPA QUE FALLA",
   good=["Bucle — no hay criterio de término fuera del agente",
         "Arnés — el estado vive en la conversación, no en disco",
         "Modelo — el cambio no toca nada porque el problema no estaba ahí"])),

 # ── 14. La tarea ────────────────────────────────────────────────────────
 ("testeo", dict(
   kicker="La tarea de esta semana",
   h2="Pídele a una IA que haga algo, y escribe su criterio de término",
   big="Pide a una IA (ChatGPT, Gemini o Claude) que prepare un cálculo o un resumen de un texto que ya tengas. Cuando diga que terminó, <b>revisa tú tres cosas</b>: ¿qué criterio usó para decir «listo»? ¿qué herramientas tenía? ¿qué guardó para no olvidarlo? Escríbelo en media página. Eso que escribiste es el arnés que le faltaba.",
   meta="No hay nota. En la próxima clase, dos o tres comparten qué le faltaba — y casi siempre es lo mismo.")),

 # ── 15. Para aprender ──────────────────────────────────────────────────
 ("links", dict(
   kicker="Para profundizar",
   h2="Las fuentes, verificadas",
   links=[("Anthropic — Building effective agents", "https://www.anthropic.com/research/building-effective-agents"),
          ("Anthropic — Effective harnesses for long-running agents", "https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents"),
          ("Karpathy — How I use LLMs (feb 2025, el video real)", "https://www.youtube.com/watch?v=EWvNQjAaOHw"),
          ("Plan de clases del curso", "auditoria-ia-agentica.html")])),
]

if __name__ == "__main__":
    nombre = "modelo-arnes-bucle.html"
    with open(nombre, "w", encoding="utf-8") as f:
        f.write(deck(DD, DD, "0c", "Deep dive transversal",
                     "Modelo, arnés, bucle y grafos",
                     "Cuando un agente falla, casi nunca es el modelo: es el arnés que lo rodea. Las cuatro capas, las tres reglas y los tres lugares donde se rompe — aplicado a lo que hacemos.",
                     SLIDES))
    print(f"  {nombre}  ({len(SLIDES)+1} slides)")
