"""Construye el informe técnico de calidad (T35) sobre la plantilla UTCJ del reporte anterior.

Uso: python construir.py <base.docx> <reports_dir> <graficas_dir> <evidence_dir> <datos.json> <salida.docx>
Todas las cifras vienen de metrics.json/gate.json (motor ejecutado en la laptop) y de datos.json
(resultados leídos de las capturas de SonarQube Cloud y de pytest). Nada se escribe a mano aquí.
"""

import copy
import json
import sys
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

BASE, REP, GRAF, EVID, DATOS, SALIDA = (Path(a) for a in sys.argv[1:7])
m = json.loads((REP / "metrics.json").read_text(encoding="utf-8"))
gate = json.loads((REP / "gate.json").read_text(encoding="utf-8"))
D = json.loads(DATOS.read_text(encoding="utf-8"))

doc = Document(str(BASE))
body = doc.element.body
hijos = list(body)
# Conservar la portada (párrafos 0-22) y el sectPr final; quitar todo lo demás.
for h in hijos[23:]:
    if h.tag != qn("w:sectPr"):
        body.remove(h)
P = doc.paragraphs


def poner_texto(par, texto):
    runs = par.runs
    runs[0].text = texto
    for r in runs[1:]:
        r.text = ""


poner_texto(P[18], "QualityOps AI: informe técnico de calidad de software")
poner_texto(P[22], f"{D['fecha_larga']} - Grupo DSM51")

AZUL_OSC, AZUL = "1F3864", "2F5496"
n_tabla = [0]
n_figura = [0]


# ------------------------------------------------------------------ utilidades
def par(texto="", estilo="Contenido", negrita_inicial=None, cursiva_inicial=None, alin=None):
    p = doc.add_paragraph(style=estilo)
    if cursiva_inicial:
        r = p.add_run(cursiva_inicial)
        r.italic = True
    if negrita_inicial:
        r = p.add_run(negrita_inicial)
        r.bold = True
    if texto:
        p.add_run(texto)
    if alin:
        p.alignment = alin
    return p


def salto_pagina():
    p = doc.add_paragraph()
    p.add_run().add_break(WD_BREAK.PAGE)


def campo(p, instruccion, texto_cache):
    """Inserta un campo de Word (SEQ, TOC...) con un valor en caché."""
    for tipo, contenido in (("begin", None), ("instr", instruccion), ("separate", None),
                            ("texto", texto_cache), ("end", None)):
        r = OxmlElement("w:r")
        if tipo == "instr":
            t = OxmlElement("w:instrText")
            t.set(qn("xml:space"), "preserve")
            t.text = f" {contenido} "
            r.append(t)
        elif tipo == "texto":
            t = OxmlElement("w:t")
            t.set(qn("xml:space"), "preserve")
            t.text = contenido
            r.append(t)
        else:
            f = OxmlElement("w:fldChar")
            f.set(qn("w:fldCharType"), tipo)
            if tipo == "begin":
                f.set(qn("w:dirty"), "true")
            r.append(f)
        p._p.append(r)


def pie(tipo, texto):
    contador = n_tabla if tipo == "Tabla" else n_figura
    contador[0] += 1
    p = doc.add_paragraph(style="Caption")
    p.paragraph_format.keep_with_next = tipo == "Tabla"
    p.add_run(f"{tipo} ")
    campo(p, f"SEQ {tipo} \\* ARABIC", str(contador[0]))
    p.add_run(f". {texto}")
    return contador[0]


def sombrear(celda, color):
    tcPr = celda._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), color)
    tcPr.append(shd)


def bordes(tabla, color="BFBFBF"):
    tblPr = tabla._tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for lado in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{lado}")
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), "4")
        e.set(qn("w:color"), color)
        b.append(e)
    tblPr.append(b)


def tabla(titulo, encabezados, filas, anchos, tam=9):
    pie("Tabla", titulo)
    t = doc.add_table(rows=1, cols=len(encabezados))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    bordes(t)
    for i, h in enumerate(encabezados):
        c = t.rows[0].cells[i]
        sombrear(c, AZUL_OSC)
        c.paragraphs[0].text = ""
        r = c.paragraphs[0].add_run(h)
        r.bold = True
        r.font.size = Pt(tam)
        r.font.color.rgb = RGBColor(255, 255, 255)
    # repetir encabezado en cada página
    trPr = t.rows[0]._tr.get_or_add_trPr()
    th = OxmlElement("w:tblHeader")
    th.set(qn("w:val"), "true")
    trPr.append(th)
    for k, fila in enumerate(filas):
        celdas = t.add_row().cells
        for i, v in enumerate(fila):
            celdas[i].paragraphs[0].text = ""
            texto = str(v)
            negrita = texto.startswith("**")
            r = celdas[i].paragraphs[0].add_run(texto.strip("*"))
            r.font.size = Pt(tam)
            r.bold = negrita
            if k % 2 == 1:
                sombrear(celdas[i], "F2F5FA")
    t.autofit = False
    tblW = t._tbl.tblPr.find(qn("w:tblW"))
    if tblW is None:
        tblW = OxmlElement("w:tblW")
        t._tbl.tblPr.append(tblW)
    tblW.set(qn("w:w"), str(int(sum(anchos) * 1440)))
    tblW.set(qn("w:type"), "dxa")
    for i, col in enumerate(t._tbl.tblGrid.findall(qn("w:gridCol"))):
        col.set(qn("w:w"), str(int(anchos[i] * 1440)))
    for fila in t.rows:
        for i, w in enumerate(anchos):
            fila.cells[i].width = Inches(w)
            for p in fila.cells[i].paragraphs:
                p.paragraph_format.space_after = Pt(1)
                p.paragraph_format.space_before = Pt(1)
                p.paragraph_format.line_spacing = 1.0
    doc.add_paragraph(style="Contenido")
    return t


def resumen(texto):
    """Recuadro «En resumen» con el mismo diseño del reporte anterior."""
    t = doc.add_table(rows=1, cols=1)
    tblPr = t._tbl.tblPr
    b = OxmlElement("w:tblBorders")
    e = OxmlElement("w:left")
    for k, v in (("val", "single"), ("sz", "36"), ("space", "0"), ("color", AZUL)):
        e.set(qn(f"w:{k}"), v)
    b.append(e)
    tblPr.append(b)
    c = t.rows[0].cells[0]
    c.width = Inches(6.1)
    sombrear(c, "EAF1FB")
    p = c.paragraphs[0]
    r = p.add_run("En resumen: ")
    r.bold = True
    r.font.color.rgb = RGBColor(0x1F, 0x38, 0x64)
    p.add_run(texto)
    doc.add_paragraph(style="Contenido")


def figura(ruta, titulo, origen, explicacion, ancho=6.1):
    ruta = Path(ruta)
    if not ruta.exists():
        par(f"[FALTA LA IMAGEN {ruta.name}]")
        return
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(str(ruta), width=Inches(ancho))
    pie("Figura", titulo)
    par(explicacion, cursiva_inicial=f"Origen: {origen}. ")


def titulo(texto, nivel):
    if nivel == 1:
        doc.add_paragraph(texto, style="Heading 1")
    elif nivel == 2:
        doc.add_paragraph(texto, style="Heading 2")
    else:
        doc.add_paragraph(texto, style="Subtitle")


def indice(titulo_txt, instruccion, aviso):
    p = doc.add_paragraph(titulo_txt, style="TOC Heading")
    q = doc.add_paragraph(style="Contenido")
    campo(q, instruccion, aviso)
    return p


CAPTURA = "captura de una ejecución real en la laptop"
CAPTURA_CI = "captura de una ejecución real en GitHub Actions"
CAPTURA_SONAR = "captura de SonarQube Cloud tras el análisis del pipeline"
GRAFICA = "gráfica elaborada para el informe con graficas.py a partir de reports/metrics.json"
pr = m["pruebas"]
prod = m["producto"]
proc = m["proceso"]
proy = m["proyecto"]
S = D["sonar"]
E2E = D["e2e"]

# ------------------------------------------------------------------ índices
indice("Índice", 'TOC \\o "1-3" \\h \\z \\u',
       "Haz clic derecho y elige «Actualizar campo» (o F9) para generar el índice.")
indice("Índice de figuras", 'TOC \\h \\z \\c "Figura"', "Actualiza el campo para generar el índice de figuras.")
indice("Índice de tablas", 'TOC \\h \\z \\c "Tabla"', "Actualiza el campo para generar el índice de tablas.")
salto_pagina()

# ------------------------------------------------------------------ introducción
titulo("Introducción", 1)
par("Este informe documenta, con datos de ejecuciones reales, el estado de calidad de QualityOps AI, la herramienta "
    "DevOps que desarrollé para medir la calidad de un repositorio en cada Pull Request y bloquear la integración "
    "cuando no se cumplen los umbrales. El objetivo es emitir un dictamen de liberación verificable: qué se evaluó, "
    "contra qué criterios, qué resultados se obtuvieron, qué riesgos quedan y qué acciones siguen.")
par("En esta etapa se sumaron dos herramientas que faltaban en la evaluación. SonarQube Cloud hace el análisis estático "
    "del código en el pipeline (fallas, vulnerabilidades, puntos sensibles de seguridad, code smells, duplicación y "
    "deuda técnica) y Selenium automatiza pruebas de punta a punta en un navegador real sobre el dashboard y la API. "
    "Las dos se ejecutan en cada Pull Request junto con el quality gate propio de QualityOps AI.")
par("El proceso de evaluación sigue ISO/IEC 25040 (establecer requisitos, especificar, diseñar, ejecutar y concluir la "
    "evaluación), el modelo de calidad de ISO/IEC 25010 y el formato de informe de finalización de pruebas de "
    "ISO/IEC/IEEE 29119-3. Cada cifra del documento sale de un archivo del repositorio o de una ejecución que se puede "
    "repetir con los comandos indicados; cada figura declara su origen.")
salto_pagina()

# ------------------------------------------------------------------ 1. datos generales
titulo("Datos generales y alcance de la evaluación", 2)
resumen(f"Se evaluó QualityOps AI {D['version']} (commit {m['commit']}) del {D['fecha_inicio']} al {D['fecha_fin']}, "
        f"en la laptop de desarrollo y en GitHub Actions. El alcance cubre los {len(D['modulos'])} módulos de producto "
        f"({prod['lineas']['kloc']} KLOC) y sus interfaces: CLI, API REST, dashboard web y pipeline de CI/CD.")
titulo("Identificación del sistema", 3)
tabla("Datos generales del sistema evaluado", ["Dato", "Valor"], [
    ["Sistema", "QualityOps AI: quality gate con IA para pipelines de CI/CD"],
    ["Versión evaluada", f"{D['version']} (rama {D['rama']}, commit {m['commit']})"],
    ["Repositorio", "https://github.com/TaikoVC/qualityops-ai"],
    ["Responsable", "Ivan Valle Cortes (desarrollo, pruebas y evaluación)"],
    ["Fechas de evaluación", f"{D['fecha_inicio']} a {D['fecha_fin']}"],
    ["Tamaño", (f"{prod['lineas']['n_archivos']} archivos de producto, {prod['lineas']['sloc']} SLOC "
               f"({prod['lineas']['kloc']} KLOC)")],
    ["Pruebas automatizadas", f"{pr['total']} pruebas pytest con 14 marcadores de tipo (incluye 8 E2E con Selenium)"],
    ["Tipo de evaluación", "Estática (SonarQube Cloud, ruff, Bandit, radon) y dinámica (pytest, Selenium, API)"],
], [1.7, 4.4])
titulo("Entorno de pruebas", 3)
tabla("Entornos donde se ejecutó la evaluación", ["Entorno", "Configuración", "Uso"], [
    ["Laptop de desarrollo", ("Windows 11 Pro, Python 3.14.3, Microsoft Edge; Chrome de pruebas descargado por "
                             "Selenium Manager"), "Ejecución del motor, suite completa y pruebas E2E"],
    ["GitHub Actions", "ubuntu-latest, Python 3.14, Google Chrome preinstalado", "Pipeline de cada push y Pull Request"],
    ["SonarQube Cloud", "Organización taikovc, perfil de calidad «Sonar way» para Python", ("Análisis estático y "
                        "Quality Gate de Sonar")],
    ["Hiperconvergencia", "VirtualBox → Proxmox VE 9.2.2 → contenedor LXC 200 con la API (192.168.56.20:8000)",
     "Pruebas de API y servicios (etapa 2, se reutilizan sus resultados)"],
], [1.4, 2.9, 1.8])
titulo("Módulos cubiertos", 3)
tabla("Módulos de producto y su cobertura de pruebas", ["Módulo", "Función", "Cobertura (%)"],
      [[mod, func, next((f"{a['pct']:.1f}" for a in prod["cobertura"]["por_archivo"]
                         if a["archivo"].endswith(mod)), "sin datos")] for mod, func in D["modulos"]],
      [1.7, 3.4, 1.0], tam=8.5)
par("Fuera del alcance quedan la infraestructura de Proxmox (se probó en la etapa 2 y no cambió), el rendimiento bajo "
    "carga concurrente y la compatibilidad con navegadores distintos de Chromium.")
salto_pagina()

# ------------------------------------------------------------------ 2. objetivos y estándares
titulo("Objetivos y estándares de referencia", 2)
resumen("La liberación se decide con criterios medibles definidos antes de ejecutar: los umbrales del quality gate "
        "(pyproject.toml), el gate de seguridad y el Quality Gate de SonarQube. Los requisitos funcionales y no "
        "funcionales se verifican contra ISO/IEC 25010 y el proceso contra ISO/IEC 25040 y CMMI.")
titulo("Objetivos de la evaluación", 3)
for i, o in enumerate([
    "Determinar si la versión cumple los criterios de aceptación para integrarse a main y publicarse.",
    "Medir la calidad interna (estática) con SonarQube Cloud y la externa (dinámica) con pytest y Selenium.",
    "Cuantificar cobertura, complejidad, densidad de defectos, MTTD y MTTR, y compararlos con sus umbrales.",
    "Identificar riesgos residuales y priorizar las acciones correctivas.",
], 1):
    par(o, negrita_inicial=f"O{i}. ")
titulo("Criterios de aceptación", 3)
tabla("Criterios de aceptación (umbrales de aprobación)", ["Criterio", "Umbral", "Fuente del umbral", "Dónde se aplica"], [
    ["Pruebas automatizadas", "0 fallidas y 0 errores", "Práctica de integración continua", "quality_gate.py"],
    ["Cobertura de líneas", "≥ 75 %", "Arguelles et al. (2020), Google Testing Blog", "quality_gate.py"],
    ["Complejidad ciclomática máxima", "≤ 10 por función", "McCabe (1976)", "quality_gate.py"],
    ["Seguridad del código", "0 hallazgos medios o altos (Bandit)", "D25, OWASP", "seguridad.py"],
    ["Dependencias", "0 vulnerabilidades conocidas (pip-audit)", "D25", "seguridad.py"],
    ["Secretos", "0 secretos en el código (detect-secrets)", "D25", "seguridad.py"],
    ["Código nuevo (Sonar)", "Cobertura ≥ 80 %, duplicación ≤ 3 %, calificaciones A, hotspots revisados",
     "Quality Gate «Sonar way»", "SonarQube Cloud"],
    ["Pruebas E2E", "8/8 casos CP-E2E aprobados", "Catálogo docs/pruebas/casos.toml", "tests/e2e"],
], [1.5, 1.7, 1.6, 1.3], tam=8.5)
titulo("Requisitos funcionales y no funcionales", 3)
par("Los 15 requisitos funcionales y 10 no funcionales se definieron en la etapa 1 y siguen vigentes. La Tabla siguiente "
    "resume su verificación en esta versión; el detalle de cada criterio está en el reporte de la etapa 1.")
tabla("Verificación de requisitos en esta versión", ["Requisitos", "Qué exigen", "Cómo se verificó", "Estado"], D["requisitos"],
      [1.0, 2.2, 2.1, 0.8], tam=8.5)
titulo("Marcos aplicables", 3)
tabla("Marcos de referencia y cómo se aplicaron", ["Marco", "Qué establece", "Aplicación en el proyecto"], [
    ["ISO/IEC 25010:2023", "Modelo de calidad del producto (9 características)", ("Mantenibilidad (Sonar, radon), "
     "fiabilidad (pruebas, MTTR), seguridad (gate de seguridad), adecuación funcional (RF verificados)")],
    ["ISO/IEC 25040:2024", "Proceso de evaluación de la calidad; reemplaza a la serie ISO/IEC 14598", ("Estructura de este "
     "informe: requisitos → especificación de medidas → diseño → ejecución → conclusión")],
    ["ISO/IEC 25023", "Medidas de calidad del producto", "Cobertura, densidad de defectos y tasa de pruebas aprobadas"],
    ["ISO/IEC/IEEE 29119-3", "Documentación de pruebas", ("Catálogo de casos (casos.toml) e informe de 12 secciones de "
     "report.py")],
    ["CMMI-DEV v3.0", ("Áreas de práctica de verificación y validación (VV), revisión por pares (PR), aseguramiento de "
     "la calidad (PQA) y medición (MPM)"), ("Pipeline con gates (VV), revisión de cada PR (PR), auditoría automática "
     "(PQA) y métricas versionadas en cada ejecución (MPM)")],
], [1.4, 2.0, 2.7], tam=8.5)
salto_pagina()

# ------------------------------------------------------------------ 3. metodología
titulo("Metodología y pipeline de evaluación", 2)
resumen("Cada Pull Request recorre el mismo pipeline: revisión estática con ruff, pruebas y métricas, quality gate, gate "
        "de seguridad, informe con IA, cobertura en XML y análisis de SonarQube Cloud. Si alguno falla, el ruleset "
        "proteger-main impide el merge.")
tabla("Pasos del pipeline .github/workflows/ci.yml", ["#", "Paso", "Herramienta", "Bloquea si…"], [
    ["1", "Revisión automática de estilo y errores", "ruff", "hay cualquier hallazgo"],
    ["2", "Pruebas, cobertura, complejidad y defectos", "pytest, pytest-cov, radon, minería SZZ", "—"],
    ["3", "Quality gate", "quality_gate.py", "falla una prueba, cobertura < 75 % o CC > 10"],
    ["4", "Gate de seguridad", "Bandit, pip-audit, detect-secrets", "hallazgo medio/alto, vulnerabilidad o secreto"],
    ["5", "Informe ISO/IEC/IEEE 29119-3 con IA", "report.py, Gemini", "—"],
    ["6", "Cobertura y resultados en XML", "pytest-cov, JUnit", "—"],
    ["7", "Análisis estático", "SonarQube Cloud", "falla el Quality Gate de Sonar"],
    ["8", "Artefacto reportes-calidad", "actions/upload-artifact", "—"],
], [0.3, 2.2, 1.8, 1.8], tam=8.5)
par("Las pruebas E2E con Selenium corren dentro del paso 2 como parte de la suite (marcador e2e). La cobertura para "
    "Sonar se genera en el paso 6 sin las E2E, porque estas ejecutan el dashboard en otro proceso y no suman cobertura "
    "en el proceso de pytest.")
figura(EVID / D["fig"]["actions"], "Pasos del job «calidad» en GitHub Actions con SonarQube Cloud", CAPTURA_CI,
       D["texto"]["actions"])
salto_pagina()

# ------------------------------------------------------------------ 4. SonarQube
titulo("Análisis estático con SonarQube Cloud", 2)
resumen(D["texto"]["sonar_resumen"])
titulo("Configuración", 3)
par("El archivo sonar-project.properties declara qué es producto (qualityops y app.py), qué es prueba (tests), las "
    "exclusiones (docs, infra, evidence, reports y data, con el mismo criterio de la decisión D20) y las rutas de los "
    "reportes de cobertura y JUnit. Con sonar.qualitygate.wait=true el job espera el dictamen de Sonar y termina en "
    "rojo si no se cumple. El token vive como secreto SONAR_TOKEN del repositorio y nunca aparece en el código.")
titulo("Resultados", 3)
tabla("Condiciones del Quality Gate de SonarQube (código nuevo del PR #53)", ["Condición del Quality Gate", "Valor", "Umbral", "Resultado"], S["tabla"], [1.6, 1.0, 1.0, 2.5],
      tam=8.5)
figura(EVID / D["fig"]["sonar_overview"], "Quality Gate de SonarQube FALLIDO en el log del pipeline (PR #53)", CAPTURA_CI, D["texto"]["sonar_overview"])
figura(EVID / D["fig"]["sonar_issues"], "Quality Gate de SonarQube APROBADO después de la corrección (PR #53)", CAPTURA_CI,
       D["texto"]["sonar_issues"])
if D["fig"].get("sonar_hotspots"):
    figura(EVID / D["fig"]["sonar_hotspots"], "Puntos sensibles de seguridad (Security Hotspots)", CAPTURA_SONAR,
           D["texto"]["sonar_hotspots"])
titulo("Tratamiento de los hallazgos", 3)
tabla("Hallazgos de SonarQube y decisión tomada", ["Hallazgo", "Tipo / severidad", "Decisión", "Estado"], S["hallazgos"],
      [2.2, 1.2, 1.9, 0.8], tam=8.5)
salto_pagina()

# ------------------------------------------------------------------ 5. Selenium
titulo("Automatización de pruebas con Selenium", 2)
resumen(f"Ocho casos de punta a punta (CP-E2E-01 a 08) abren Chrome en modo headless y usan el dashboard y la API como "
        f"lo haría una persona. Resultado final en la laptop: {E2E['final']}. La primera ejecución encontró una falla en "
        f"la propia prueba CP-E2E-07, que se corrigió.")
titulo("Diseño de la automatización", 3)
par("Las pruebas están en tests/e2e y siguen el patrón Page Object Model: paginas.py representa cada pantalla "
    "(PaginaDashboard y PaginaSwagger) con acciones de usuario, y las pruebas solo llaman a esas acciones. Si cambia el "
    "HTML de Streamlit o de Swagger, se corrige un solo archivo. Los selectores usan atributos estables (role, "
    "data-testid) en lugar de clases CSS, que cambian entre versiones.")
par("conftest.py levanta los servicios reales en puertos libres: el dashboard con streamlit run y la API con uvicorn. "
    "Las esperas son explícitas (WebDriverWait), sin pausas fijas. Si no hay navegador, las pruebas se omiten en lugar "
    "de fallar; y si el Centro de pruebas lanza la suite desde una prueba E2E, las E2E anidadas se omiten para no abrir "
    "navegadores en cadena. Cada prueba guarda su captura en reports/e2e, que el CI publica como artefacto.")
tabla("Casos de prueba E2E con Selenium", ["ID", "Qué verifica", "Resultado esperado", "Obtenido"], E2E["casos"],
      [0.9, 2.3, 2.0, 0.9], tam=8.5)
figura(EVID / D["fig"]["e2e_falla"], "Primera ejecución: 7 de 8 casos E2E aprobados", CAPTURA, D["texto"]["e2e_falla"])
figura(EVID / D["fig"]["e2e_ok"], "Ejecución después de la corrección: casos E2E aprobados", CAPTURA, D["texto"]["e2e_ok"])
for clave, titulo_fig, texto in D["e2e_capturas"]:
    figura(EVID / clave, titulo_fig, "captura tomada por Selenium durante la prueba (reports/e2e)", texto, ancho=5.2)
salto_pagina()

# ------------------------------------------------------------------ 6. resultados
titulo("Resultados de pruebas y revisiones", 2)
resumen(f"La ejecución del motor en la laptop corrió {pr['total']} pruebas: {pr['aprobadas']} aprobadas, "
        f"{pr['fallidas'] + pr['errores']} fallidas y {pr['omitidas']} omitidas. Las omitidas se cuentan como "
        f"bloqueadas: requieren un entorno que no estaba activo en esa ejecución ({D['texto']['omitidas']}).")
figura(GRAF / "G2_resultados_suite.png", "Resultado de la suite automatizada", GRAFICA,
       "Aprobadas, omitidas (bloqueadas por entorno) y fallidas sobre el total de la suite. Una barra sin segmento "
       "rojo significa que no hubo fallas en la ejecución del motor.", ancho=6.1)
tabla("Casos ejecutados por tipo de prueba", ["Tipo", "Ejecutados", "Aprobados", "Fallidos", "Bloqueados (omitidos)"],
      D["por_tipo"], [1.8, 1.0, 1.0, 1.0, 1.3], tam=8.5)
titulo("Revisiones estáticas", 3)
tabla("Revisiones estáticas y su resultado", ["Revisión", "Herramienta", "Resultado"], D["estaticas"], [1.8, 1.5, 2.8],
      tam=8.5)
titulo("Revisiones dinámicas", 3)
tabla("Revisiones dinámicas y su resultado", ["Revisión", "Herramienta", "Resultado"], D["dinamicas"], [1.8, 1.5, 2.8],
      tam=8.5)
titulo("Defectos encontrados en esta evaluación", 3)
tabla("Defectos detectados y corregidos en T35", ["#", "Defecto", "Severidad", "Detectado en", "Corrección"],
      D["defectos_t35"], [0.3, 2.4, 0.8, 1.0, 1.6], tam=8.5)
figura(EVID / D["fig"]["motor"], "Ejecución del motor, quality gate e informe en la laptop", CAPTURA, D["texto"]["motor"])
salto_pagina()

# ------------------------------------------------------------------ 7. métricas
titulo("Métricas clave", 2)
mttr = proc["mttr"]
mttd = proc["mttd"]
dens = prod["densidad"]
resumen(f"Cobertura {prod['cobertura']['global_pct']} % (umbral 75 %), complejidad máxima "
        f"{prod['complejidad']['maximo']} (umbral 10), densidad de defectos {dens['densidad_global']} def/KLOC y MTTR "
        f"mediano de {mttr['mediana_h']} h. Todos los umbrales de bloqueo se cumplen.")
ef_rev = proy["eficacia_revision"]
ef_pr = proc["eficacia_pruebas"]["todas_las_severidades"]
tabla("Métricas clave contra su umbral", ["Métrica", "Fórmula", "Valor", "Umbral", "Estado"], [
    ["Cobertura de código", "líneas ejecutadas / líneas ejecutables", f"{prod['cobertura']['global_pct']} %", "≥ 75 %",
     "Cumple" if prod["cobertura"]["global_pct"] >= 75 else "No cumple"],
    ["Cobertura en Sonar", "medida por SonarQube sobre el mismo código", S["cobertura"], "≥ 80 % (código nuevo)",
     S["cobertura_estado"]],
    ["Complejidad ciclomática", "máx. por función (radon)", (f"{prod['complejidad']['maximo']} (prom. "
     f"{prod['complejidad']['promedio']})"), "≤ 10", "Cumple" if prod["complejidad"]["maximo"] <= 10 else "No cumple"],
    ["Pruebas aprobadas", "aprobadas / ejecutadas sin omitir",
     f"{pr['aprobadas']}/{pr['total'] - pr['omitidas']}", "100 %",
     "Cumple" if pr["fallidas"] + pr["errores"] == 0 else "No cumple"],
    ["Densidad de defectos", "defectos de producto / KLOC", (f"{dens['densidad_global']} def/KLOC "
     f"({dens['n_defectos']} / {dens['kloc']})"), "Informativa", "—"],
    ["MTTD", "fecha del fix − fecha del commit inductor", (f"mediana {mttd['mediana_h']} h, prom. {mttd['promedio_h']} h "
     f"(n = {mttd['n']})"), "Informativa", "—"],
    ["MTTR", "fecha del merge − fecha del fix", (f"mediana {mttr['mediana_h']} h, prom. {mttr['promedio_h']} h "
     f"(n = {mttr['n']})"), "≤ 24 h", "Cumple" if (mttr["promedio_h"] or 0) <= 24 else "No cumple"],
    ["Eficacia de pruebas", "defectos antes de producción / con fase conocida",
     f"{ef_pr['pct']} % ({ef_pr['antes_de_produccion']}/{ef_pr['con_fase_conocida']})", "Informativa", "—"],
    ["Eficacia de revisión", "defectos en revisión / con fase conocida",
     f"{ef_rev['pct']} % ({ef_rev['en_revision']}/{ef_rev['con_fase_conocida']})", "Informativa", "—"],
    ["Duplicación (Sonar)", "líneas duplicadas / líneas", S["duplicacion"], "≤ 3 %", S["duplicacion_estado"]],
], [1.3, 1.9, 1.4, 0.9, 0.6], tam=8)
par("El MTTR mide el tiempo desde que se corrige un defecto hasta que la corrección llega a main. Es bajo porque cada "
    "corrección se integra en el mismo Pull Request que la detecta. El MTTD promedio es alto y la mediana es baja: dos "
    "defectos de la etapa 1 se detectaron hasta las pruebas de seguridad de la etapa 2, semanas después. Por eso se "
    "reportan los dos valores con su n.")
par(D["texto"]["defecto10_metricas"])
figura(GRAF / "G1_cobertura_por_archivo.png", "Cobertura por archivo frente al umbral de 75 %", GRAFICA,
       D["texto"]["g1"], ancho=5.6)
figura(GRAF / "G3_complejidad.png", "Funciones con mayor complejidad ciclomática", GRAFICA, D["texto"]["g3"], ancho=5.6)
figura(GRAF / "G4_defectos_por_fase.png", "Defectos por fase de detección", GRAFICA, D["texto"]["g4"], ancho=5.6)
salto_pagina()

# ------------------------------------------------------------------ 8. cumplimiento y riesgos
titulo("Estado de cumplimiento y riesgos", 2)
resumen(D["texto"]["cumplimiento_resumen"])
tabla("Cumplimiento por grupo de requisitos (MATRIZ_CUMPLIMIENTO.md)", ["Grupo", "Requisitos", "Cumplen", "Pendientes"],
      D["cumplimiento"], [2.6, 1.1, 1.1, 1.3], tam=8.5)
titulo("Registro de riesgos", 3)
tabla("Riesgos identificados (probabilidad × impacto)", ["ID", "Riesgo", "Prob.", "Impacto", "Nivel", "Mitigación"],
      D["riesgos"], [0.4, 2.0, 0.6, 0.6, 0.6, 1.9], tam=8)
salto_pagina()

# ------------------------------------------------------------------ 9. dictamen
titulo("Conclusiones técnicas y recomendaciones", 2)
titulo("Dictamen de liberación", 3)
resumen(D["texto"]["dictamen"])
tabla("Dictamen por criterio", ["Criterio", "Resultado", "Decisión"], D["dictamen_tabla"], [2.2, 2.4, 1.5], tam=8.5)
titulo("Riesgos residuales", 3)
for r in D["residuales"]:
    par(r[1], negrita_inicial=r[0] + ". ")
titulo("Acciones correctivas priorizadas", 3)
tabla("Acciones correctivas", ["Prioridad", "Acción", "Motivo", "Responsable / plazo"], D["acciones"],
      [0.8, 2.3, 2.0, 1.0], tam=8.5)
salto_pagina()

# ------------------------------------------------------------------ conclusión y referencias
titulo("Conclusión", 1)
for t_ in D["conclusion"]:
    par(t_)
salto_pagina()
titulo("Referencias", 1)
for ref in D["referencias"]:
    p = par(ref, alin=WD_ALIGN_PARAGRAPH.LEFT)
    p.paragraph_format.left_indent = Inches(0.5)
    p.paragraph_format.first_line_indent = Inches(-0.5)

# Word actualiza índices y numeración al abrir el documento.
settings = doc.settings.element
uf = OxmlElement("w:updateFields")
uf.set(qn("w:val"), "true")
settings.append(uf)
doc.save(str(SALIDA))
print("guardado", SALIDA, "tablas", n_tabla[0], "figuras", n_figura[0])
_ = copy
