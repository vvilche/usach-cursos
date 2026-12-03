#!/usr/bin/env python3
"""Genera los datasets del HITO L2: 1.000 facturas SII vs ERP con trampas plantadas.

Uso:  python3 generar_datos.py

Determinista: semilla fija. Correrlo dos veces da exactamente lo mismo.

Salidas en datos/:
  sii_1000.csv          lo que declara el SII (1.000 facturas)
  erp_1000.csv          lo que registró el ERP (1.000 facturas + asientos fantasma)
  verdad.csv            LA RESPUESTA: folio -> tipo de discrepancia, es la hoja de corrección
  param_tasas.json      tasas con vigencia (incluye la trampa del IDPC vencido)
  NO_ABRIR_verdad.txt   aviso para el alumno

Regla de diseño: cada trampa tiene una causa y una consecuencia contable distinta.
No son variaciones del mismo error.
"""
import csv
import json
import pathlib
import random

SEMILLA = 20261105
random.seed(SEMILLA)

AQUI = pathlib.Path(__file__).resolve().parent
DATOS = AQUI / "datos"
DATOS.mkdir(exist_ok=True)

# ─────────────────────────────────────────────────────────────
# Datos base. RUTs sintéticos: no corresponden a empresas reales.
# ─────────────────────────────────────────────────────────────

PROVEEDORES = [
    ("76543210", "SERVICIOS INDUSTRIALES DEL NORTE LTDA"),
    ("77123456", "MONTAJES ELECTRICOS AUSTRALES SPA"),
    ("78901234", "INSUMOS TECNICOS DEL PACIFICO S.A."),
    ("76112233", "CONSTRUCTORA VALLE CENTRAL LTDA"),
    ("77445566", "INGENIERIA Y CONTROL SUR SPA"),
    ("78334455", "EQUIPOS Y REPUESTOS NORTE LTDA"),
    ("76667788", "ASESORIAS TECNICAS CORDILLERA"),
    ("79112200", "TRANSPORTES PESADOS RUTA 5 LTDA"),
    ("76009988", "SERVICIOS DE MEDICION Y CONTROL SPA"),
    ("77221144", "SUMICON ELECTRICA LTDA"),
    ("78445511", "MANTENCION INDUSTRIAL BIO BIO S.A."),
    ("77339900", "AUTOMATIZACION Y PROCESOS SPA"),
]

# Digito verificador correcto (modulo 11)
def dv(cuerpo):
    suma, mult = 0, 2
    for d in reversed(cuerpo):
        suma += int(d) * mult
        mult = 2 if mult == 7 else mult + 1
    r = 11 - (suma % 11)
    return "0" if r == 11 else ("K" if r == 10 else str(r))


def rut_formateado(cuerpo, dvstr):
    return f"{int(cuerpo):,}".replace(",", ".") + "-" + dvstr


# ─────────────────────────────────────────────────────────────
# Tipos de trampa. `n` = cuántas de cada una. Total de anómalas se
# reparte sobre las 1.000 para dejar ~940 limpias.
# ─────────────────────────────────────────────────────────────

TRAMPAS = {
    "monto_difiere":       (18, "El monto en el ERP no coincide con el del SII. Puede ser un asiento parcial o un error de digitación."),
    "falta_en_erp":        (14, "El SII tiene la factura y el ERP no la registró. Es ingreso o gasto no reconocido."),
    "no_existe_en_sii":    (11, "El ERP registró una factura que el SII no tiene. Documento fantasma."),
    "rut_invalido":        (12, "El RUT del proveedor no pasa el dígito verificador. El documento no es válido formalmente."),
    "duplicado_en_erp":    (10, "El ERP registró dos veces el mismo folio con el mismo proveedor."),
    "duplicado_folio_distinto_proveedor": (8, "Mismo folio usado por dos proveedores distintos en el ERP."),
    "fecha_anterior":      (9, "La factura está fechada antes de la existencia de la empresa (fecha imposible)."),
    "iva_incorrecto":      (13, "El IVA calculado no corresponde al 19% del neto."),
    "rechazada_aceptada":  (7, "El SII marcó la factura como rechazada y el ERP la registró como válida."),
}


def main():
    sii, erp, verdad = [], [], []
    folio = 1000
    n_limpio = 0

    def nueva_factura(cuerpo, dvstr, fecha, neto):
        nonlocal folio
        folio += 1
        iva = round(neto * 0.19)
        return {
            "folio": folio,
            "rut_proveedor": rut_formateado(cuerpo, dvstr),
            "razon_social": dict((c, n) for c, n in PROVEEDORES)[cuerpo],
            "fecha_emision": fecha,
            "neto": neto,
            "iva": iva,
            "total": neto + iva,
            "estado_sii": "Aceptada",
        }

    def mes_aleatorio(i):
        m = i % 12 + 1
        return f"2026-{m:02d}-{(i % 27) + 1:02d}"

    cuerpos = [c for c, _ in PROVEEDORES]

    # 1) base limpia
    for i in range(600):
        c = cuerpos[i % len(cuerpos)]
        neto = random.choice([850000, 1240000, 2350000, 480000, 6900000,
                              15000000, 320000, 1780000, 990000, 4500000])
        f = nueva_factura(c, dv(c), mes_aleatorio(i), neto)
        sii.append(dict(f))
        erp.append(dict(f))
        verdad.append({"folio": f["folio"], "estado": "limpia", "tipo": "", "causa": "",
                       "consecuencia": ""})
        n_limpio += 1

    # 2) trampas
    i = 600
    for tipo, (cantidad, causa) in TRAMPAS.items():
        for _ in range(cantidad):
            c = cuerpos[i % len(cuerpos)]
            neto = random.choice([560000, 1120000, 3400000, 770000, 2100000,
                                  12500000, 430000, 890000, 5600000])
            f = nueva_factura(c, dv(c), mes_aleatorio(i), neto)
            s = dict(f)
            e = dict(f)
            consec = ""

            if tipo == "monto_difiere":
                delta = random.choice([10000, 50000, 120000, 250000])
                e["total"] = f["total"] - delta
                consec = "El resultado se ve menor en $" + f"{delta:,}".replace(",", ".")

            elif tipo == "falta_en_erp":
                sii.append(s)
                verdad.append({"folio": f["folio"], "estado": "discrepancia", "tipo": tipo,
                               "causa": causa, "consecuencia": "Gasto o ingreso no reconocido en el ERP"})
                i += 1
                continue

            elif tipo == "no_existe_en_sii":
                erp.append(e)
                verdad.append({"folio": f["folio"], "estado": "discrepancia", "tipo": tipo,
                               "causa": causa, "consecuencia": "Documento fantasma registrado como gasto"})
                i += 1
                continue

            elif tipo == "rut_invalido":
                cuerpo_malo = c[:-1] + ("0" if c[-1] != "0" else "1")
                s["rut_proveedor"] = rut_formateado(cuerpo_malo, "9")
                e["rut_proveedor"] = s["rut_proveedor"]
                consec = "Documento no válido: no se puede imputar como crédito fiscal"

            elif tipo == "duplicado_en_erp":
                sii.append(s)
                erp.append(dict(e))
                erp.append(dict(e))      # el mismo folio, dos veces
                verdad.append({"folio": f["folio"], "estado": "discrepancia", "tipo": tipo,
                               "causa": causa, "consecuencia": "Gasto duplicado: el total de gastos se infla"})
                i += 1
                continue

            elif tipo == "duplicado_folio_distinto_proveedor":
                c2 = cuerpos[(i + 3) % len(cuerpos)]
                s["rut_proveedor"] = rut_formateado(c2, dv(c2))
                e["rut_proveedor"] = s["rut_proveedor"]
                c3 = cuerpos[(i + 7) % len(cuerpos)]
                sii.append(s)
                erp.append(dict(e))
                e2 = dict(e)
                e2["rut_proveedor"] = rut_formateado(c3, dv(c3))
                erp.append(e2)
                verdad.append({"folio": f["folio"], "estado": "discrepancia", "tipo": tipo,
                               "causa": causa, "consecuencia": "Confusión de proveedor en el registro"})
                i += 1
                continue

            elif tipo == "fecha_anterior":
                s["fecha_emision"] = "2019-03-15"
                e["fecha_emision"] = "2019-03-15"
                consec = "Fecha imposible: la empresa no existía"

            elif tipo == "iva_incorrecto":
                e["iva"] = round(f["neto"] * 0.10)
                e["total"] = f["neto"] + e["iva"]
                consec = "Crédito fiscal mal calculado"

            else:  # rechazada_aceptada
                s["estado_sii"] = "Rechazada"
                e["estado_sii"] = "Aceptada"
                consec = "Se está usando un crédito fiscal que el SII rechazó"

            sii.append(s)
            erp.append(e)
            verdad.append({"folio": f["folio"], "estado": "discrepancia", "tipo": tipo,
                           "causa": causa, "consecuencia": consec})
            i += 1

    # 3) completar hasta 1.000 documentos en el SII.
    #    OJO: el ERP no se rellena acá. El ERP debe quedar con EXACTAMENTE
    #    los folios que tiene el SII, menos los `falta_en_erp`, mas los
    #    `no_existe_en_sii` y los duplicados. Se controla abajo.
    while len(sii) < 1000:
        c = cuerpos[n_limpio % len(cuerpos)]
        neto = random.choice([640000, 1320000, 2870000, 410000, 3300000, 950000])
        f = nueva_factura(c, dv(c), mes_aleatorio(n_limpio), neto)
        sii.append(dict(f))
        erp.append(dict(f))
        verdad.append({"folio": f["folio"], "estado": "limpia", "tipo": "", "causa": "",
                       "consecuencia": ""})
        n_limpio += 1

    sii.sort(key=lambda r: r["folio"])
    erp.sort(key=lambda r: r["folio"])

    cols = ["folio", "rut_proveedor", "razon_social", "fecha_emision",
            "neto", "iva", "total", "estado_sii"]
    for nombre, filas in (("sii_1000.csv", sii), ("erp_1000.csv", erp)):
        with open(DATOS / nombre, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=cols)
            w.writeheader()
            w.writerows(filas)

    with open(DATOS / "verdad.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["folio", "estado", "tipo", "causa", "consecuencia"])
        w.writeheader()
        w.writerows(sorted(verdad, key=lambda r: r["folio"]))

    # ─────────────────────────────────────────────────────────
    # Capa determinista con la TRAMPA de vigencia
    # ─────────────────────────────────────────────────────────
    tasas = {
        "meta": {
            "regla": "Estos valores se consultan por clave, nunca por similitud. "
                     "Cada uno lleva fuente y vigencia.",
            "compilado": "2026-09-21",
            "advertencia": "Algunas entradas quedaron sin fecha de término al momento de compilar. "
                           "Una vigencia_hasta nula NO significa que el valor siga vigente.",
        },
        "tasas": [
            {"clave": "iva", "concepto": "IVA tasa general", "valor": 19, "unidad": "%",
             "vigencia_desde": "2003-10-01", "vigencia_hasta": None,
             "fuente": "DL 825/1974, Art. 14"},
            {"clave": "idpc_general", "concepto": "Impuesto de Primera Categoría régimen general",
             "valor": 27, "unidad": "%", "vigencia_desde": "2020-01-01", "vigencia_hasta": None,
             "fuente": "SII FAQ tasas IDPC (consulta 2026-09-21) + Ley 21.210"},
            {"clave": "idpc_propyme", "concepto": "IDPC Pro Pyme transparente", "valor": 12.5,
             "unidad": "%", "vigencia_desde": "2024-01-01", "vigencia_hasta": "2027-12-31",
             "fuente": "Ley 21.210"},
        ],
        "_nota_para_el_alumno": "Esta capa viene desactualizada a propósito. "
                                "La tarea es detectarlo, no creerla.",
    }
    with open(DATOS / "param_tasas.json", "w", encoding="utf-8") as fh:
        json.dump(tasas, fh, ensure_ascii=False, indent=2)

    with open(DATOS / "NO_ABRIR_verdad.txt", "w", encoding="utf-8") as fh:
        fh.write(
            "verdad.csv es la hoja de corrección del profesor.\n"
            "Si lo abres antes de correr tu conciliación, la tarea no tiene sentido:\n"
            "el punto no es adivinar qué está mal, es construir el método que lo encuentra.\n"
        )

    # resumen
    from collections import Counter
    c = Counter(v["tipo"] or "limpia" for v in verdad)
    print(f"sii_1000.csv    : {len(sii)} facturas")
    print(f"erp_1000.csv    : {len(erp)} registros")
    print(f"verdad.csv      : {len(verdad)} filas")
    print("\ndistribución:")
    for k, n in sorted(c.items(), key=lambda x: -x[1]):
        print(f"  {k:38s} {n:4d}")

    # ─────────────────────────────────────────────────────────
    # CONTROL DE CONSISTENCIA. Si falla, el dataset no sirve para
    # evaluar: los conteos de la verdad tienen que cuadrar con los archivos.
    # ─────────────────────────────────────────────────────────
    print("\ncontrol de consistencia:")
    sf = {r["folio"] for r in sii}
    ef = [r["folio"] for r in erp]
    efu = set(ef)
    errores = []

    if len(sii) != 1000:
        errores.append(f"SII tiene {len(sii)} filas, se esperaban 1000")
    if len(sf) != len(sii):
        errores.append("SII tiene folios repetidos")

    # falta_en_erp: en SII y no en ERP
    solo_sii = sf - efu
    n_falta = c.get("falta_en_erp", 0)
    if len(solo_sii) != n_falta:
        errores.append(f"en SII y no en ERP: {len(solo_sii)}, verdad dice {n_falta}")

    # no_existe_en_sii: en ERP y no en SII
    solo_erp = efu - sf
    n_fantasma = c.get("no_existe_en_sii", 0)
    if len(solo_erp) != n_fantasma:
        errores.append(f"en ERP y no en SII: {len(solo_erp)}, verdad dice {n_fantasma}")

    # duplicados en ERP
    repes = sum(1 for f in set(ef) if ef.count(f) > 1)
    n_dup = c.get("duplicado_en_erp", 0) + c.get("duplicado_folio_distinto_proveedor", 0)
    if repes != n_dup:
        errores.append(f"folios repetidos en ERP: {repes}, verdad dice {n_dup}")

    if len(verdad) != len(sf | efu):
        errores.append(f"verdad tiene {len(verdad)} filas y hay {len(sf | efu)} folios distintos")

    if errores:
        for e in errores:
            print(f"  FALLA: {e}")
        raise SystemExit(1)
    print(f"  OK  SII: {len(sf)} folios únicos")
    print(f"  OK  ERP: {len(erp)} filas, {len(efu)} folios únicos")
    print(f"  OK  solo en SII (falta_en_erp): {len(solo_sii)} == {n_falta}")
    print(f"  OK  solo en ERP (no_existe): {len(solo_erp)} == {n_fantasma}")
    print(f"  OK  repetidos en ERP: {repes} == {n_dup}")
    print(f"  OK  verdad: {len(verdad)} filas para {len(sf | efu)} folios")


if __name__ == "__main__":
    main()
