# ruff: noqa: SIM115  (script de documentación: lee y escribe un JSON)
"""Datos del informe que no salen de metrics.json: lecturas de capturas (Sonar, pytest) y texto.
Genera datos.json. Las cifras de Sonar se copian de las capturas E37 de Ivan; si falta una, queda «pendiente»."""

import json
import sys

SONAR = json.load(open(sys.argv[1], encoding="utf-8")) if len(sys.argv) > 1 else {}
PEND = "pendiente"
s = lambda k: SONAR.get(k, PEND)

datos = {
    "fecha_larga": "6 de diciembre de 2026",
    "fecha_inicio": "6 de diciembre de 2026",
    "fecha_fin": "6 de diciembre de 2026",
    "version": "1.1.0 + T35 (candidata a 1.2.0)",
    "rama": "T35-sonarqube-selenium",
    "modulos": [
        ["cli.py", "Recolecta todas las métricas y genera metrics.json"],
        ["quality_gate.py", "Aplica los umbrales y emite el dictamen"],
        ["seguridad.py", "Gate de seguridad: Bandit, pip-audit, detect-secrets"],
        ["report.py", "Informe ISO/IEC/IEEE 29119-3 de 12 secciones"],
        ["ai_advisor.py", "Verificaciones de coherencia e interpretación con Gemini"],
        ["product_metrics.py", "Complejidad ciclomática y tamaño (radon)"],
        ["coverage_metrics.py", "Pruebas y cobertura (pytest-cov, JUnit)"],
        ["defects.py", "Minería SZZ de defectos desde Git"],
        ["density.py", "Densidad de defectos por KLOC"],
        ["process_metrics.py", "MTTD, MTTR y eficacia de pruebas"],
        ["project_metrics.py", "Eficacia de revisión, desviación y plazos"],
        ["estimation.py", "Cuatro técnicas de estimación"],
        ["api.py", "API REST: /salud, /version, /gate, /metricas"],
        ["hipervisor.py", "Cliente de Proxmox VE y verificaciones de hiperconvergencia"],
        ["centro_pruebas.py", "Ejecuta pruebas por tipo y documenta los casos"],
        ["dashboard.py", "Carga de reportes y matriz de cumplimiento"],
        ["vistas.py", "Pestañas Centro de pruebas, Seguridad e Hipervisor"],
        ["app.py", "Dashboard de Streamlit (9 pestañas)"],
    ],
    "requisitos": [
        ["RF-01 a RF-03", "Complejidad, tamaño, pruebas y cobertura", ("Pruebas unitarias y de componentes; métricas del "
         "motor"), "Cumple"],
        ["RF-04 a RF-07", "Defectos, densidad, MTTD, MTTR y eficacias", ("test_defects.py (incluye la regresión del "
         "defecto 10), métricas del motor"), "Cumple"],
        ["RF-08", "Cuatro técnicas de estimación", "test_estimation.py", "Cumple"],
        ["RF-09 a RF-11", "CLI, quality gate y CI en cada PR", "Ejecución del motor y del pipeline", "Cumple"],
        ["RF-12, RF-13", "Informe de 12 secciones e IA", "test_ai_advisor_report.py; informe generado", "Cumple"],
        ["RF-14, RF-15", "Dashboard y cumplimiento", "AppTest y 5 casos E2E con Selenium", "Cumple"],
        ["RNF-01, RNF-06", "Reproducibilidad y portabilidad", "requirements.txt con versiones fijas; --repo", "Cumple"],
        ["RNF-02, RNF-03", "Mantenibilidad y verificabilidad", "Quality gate: CC ≤ 10, cobertura ≥ 75 %", "Cumple"],
        ["RNF-05", "Seguridad", "Gate de seguridad y SonarQube (vulnerabilidades y hotspots)", "Cumple"],
        ["RNF-07", "Eficiencia (pipeline < 1 min)", "Duración del job en Actions", s("rnf07")],
        ["RNF-08", "Trazabilidad", "Trailers de cada fix; el defecto 10 mostró que «Refs #N» los anulaba", ("Cumple "
         "(corregido)")],
        ["RNF-09, RNF-10", "Usabilidad e integridad de datos", ("Pruebas de usabilidad y E2E; 5 verificaciones de "
         "coherencia"), "Cumple"],
    ],
    "sonar": {
        "tabla": SONAR.get("tabla") or [
            ["Quality Gate", s("qg"), "—", s("qg_lectura")],
            ["Bugs (fiabilidad)", s("bugs"), s("rel_rating"), s("bugs_lectura")],
            ["Vulnerabilidades", s("vulns"), s("sec_rating"), s("vulns_lectura")],
            ["Security Hotspots", s("hotspots"), s("hot_rating"), s("hotspots_lectura")],
            ["Code smells (mantenibilidad)", s("smells"), s("maint_rating"), s("smells_lectura")],
            ["Deuda técnica", s("deuda"), "—", s("deuda_lectura")],
            ["Cobertura", s("cobertura"), "—", s("cobertura_lectura")],
            ["Duplicación", s("duplicacion"), "—", s("duplicacion_lectura")],
            ["Líneas de código", s("ncloc"), "—", "Líneas analizadas por Sonar (sin comentarios ni blancos)"],
        ],
        "hallazgos": SONAR.get("hallazgos", [["pendiente", "—", "—", "—"]]),
        "cobertura": s("cobertura"),
        "cobertura_estado": s("cobertura_estado"),
        "duplicacion": s("duplicacion"),
        "duplicacion_estado": s("duplicacion_estado"),
    },
    "e2e": {
        "final": SONAR.get("e2e_final", "8 de 8 aprobados"),
        "casos": [
            ["CP-E2E-01", "El dashboard abre y lee el metrics.json indicado", "Título, «commit abc1234», sin Traceback", "Pasa"],
            ["CP-E2E-02", "Las 9 pestañas existen y se seleccionan", "9 pestañas con aria-selected = true", "Pasa"],
            ["CP-E2E-03", "Resumen muestra el dictamen del gate", "«Quality gate: APROBADO»", "Pasa"],
            ["CP-E2E-04", "Producto muestra cobertura y densidad", "«90.0 %» y «10.0 def/KLOC»", "Pasa"],
            ["CP-E2E-05", "Flujo completo: elegir «humo» y ejecutar", "«Última ejecución: humo» con resultados", "Pasa"],
            ["CP-E2E-06", "Swagger lista los 4 endpoints", "GET /salud, /version, /metricas y POST /gate", "Pasa"],
            ["CP-E2E-07", "«Try it out» de /salud", "Código HTTP 200", "Falla → Pasa"],
            ["CP-E2E-08", "/salud en el navegador devuelve JSON", "estado = ok", "Pasa"],
        ],
    },
    "fig": {
        "actions": SONAR.get("fig_actions", "E37a_actions_pasos_sonar_2026-12-06.png"),
        "sonar_overview": SONAR.get("fig_overview", "E37b_sonar_overview_2026-12-06.png"),
        "sonar_issues": SONAR.get("fig_issues", "E37c_sonar_issues_2026-12-06.png"),
        "sonar_hotspots": SONAR.get("fig_hotspots", "E37d_sonar_hotspots_2026-12-06.png"),
        "e2e_falla": "E36a_pytest_e2e_7_de_8_cp07_falla_2026-12-06.png",
        "e2e_ok": SONAR.get("fig_e2e_ok", "E36c_pytest_e2e_8_passed_2026-12-06.png"),
        "motor": SONAR.get("fig_motor", "E36h_motor_gate_informe_2026-12-06.png"),
    },
    "e2e_capturas": [
        ["E36e_CP-E2E-03_resumen_gate_2026-12-06.png", "CP-E2E-03: pestaña Resumen vista por Selenium",
         ("Chrome headless muestra el dictamen «Quality gate: APROBADO» y el cumplimiento leídos de los reportes de "
         "prueba. La captura la guarda la propia prueba al terminar sus verificaciones.")],
        ["E36e_CP-E2E-05_centro_pruebas_humo_2026-12-06.png", "CP-E2E-05: Centro de pruebas después de ejecutar «humo»",
         ("Selenium eligió «humo» en el selector, presionó «Ejecutar pruebas» y esperó el resultado. Es el flujo completo "
         "de un usuario que no conoce los comandos: la interfaz lanzó pytest y mostró ejecutadas, aprobadas, fallidas "
         "y omitidas.")],
        ["E36e_CP-E2E-07_swagger_salud_200_2026-12-06.png", "CP-E2E-07: «Try it out» de Swagger sobre /salud",
         ("Después de la corrección la prueba lee la fila de respuesta y obtiene el código 200 de la API levantada con "
         "uvicorn.")],
    ],
    "texto": {
        "actions": SONAR.get("t_actions", "Pasos del job en el Pull Request de T35. pendiente"),
        "sonar_resumen": SONAR.get("t_sonar_resumen", "pendiente"),
        "sonar_overview": SONAR.get("t_overview", "pendiente"),
        "sonar_issues": SONAR.get("t_issues", "pendiente"),
        "sonar_hotspots": SONAR.get("t_hotspots", "pendiente"),
        "e2e_falla": "Primera ejecución de python -m pytest -m e2e -v: siete casos pasan y CP-E2E-07 falla con "
                     "assert 'Code' == '200'. La prueba leía la primera celda de la tabla de respuestas de Swagger, que "
                     "es el encabezado «Code», y no la fila con el código. Era un defecto de la prueba, no de la API: "
                     "CP-E2E-08 confirmó en la misma corrida que /salud responde. Se corrigió el selector en paginas.py.",
        "e2e_ok": SONAR.get("t_e2e_ok", "pendiente"),
        "omitidas": "las 5 pruebas en vivo del hipervisor necesitan la VM de Proxmox encendida y sus credenciales; "
                    "en el CI se omiten siempre",
        "motor": SONAR.get("t_motor", "pendiente"),
        "defecto10_metricas": "Las eficacias de pruebas y de revisión cambiaron respecto al reporte de la etapa 2 por el "
                              "defecto 10: antes, cuatro defectos de T30 aparecían sin severidad y con una fase "
                              "deducida automáticamente; con la corrección se usan la severidad y la fase registradas "
                              "en cada commit. Las cifras de esta tabla ya están corregidas.",
        "g1": "Cada barra es un archivo de producto; la línea punteada marca el umbral global de 75 %. El umbral se "
              "aplica al total, no a cada archivo: los archivos por debajo (las vistas y el Centro de pruebas, que "
              "lanzan procesos y dependen de la interfaz) son las prioridades para nuevas pruebas.",
        "g3": "Complejidad ciclomática de McCabe por función calculada con radon. Ninguna función supera el máximo "
              "permitido de 10, que el quality gate bloquea desde el PR #42.",
        "g4": "Fase en la que se detectó cada defecto según los trailers Detectado-en de los commits de corrección. "
              "Un defecto en producción significa que llegó a una versión etiquetada antes de detectarse.",
        "cumplimiento_resumen": SONAR.get("t_cumpl", "pendiente"),
        "dictamen": SONAR.get("t_dictamen", "pendiente"),
    },
    "por_tipo": SONAR.get("por_tipo", []),
    "estaticas": [
        ["Estilo y errores de programación", "ruff", SONAR.get("ruff", "pendiente")],
        ["Análisis estático integral", "SonarQube Cloud", SONAR.get("sonar_linea", "pendiente")],
        ["Seguridad del código", "Bandit", SONAR.get("bandit", "pendiente")],
        ["Dependencias vulnerables", "pip-audit", SONAR.get("pipaudit", "pendiente")],
        ["Secretos en el código", "detect-secrets", SONAR.get("escaner_llaves", "pendiente")],
        ["Complejidad", "radon", SONAR.get("radon", "pendiente")],
        ["Revisión de código del autor", "Pull Request en GitHub", ("Defectos 9 y 10 detectados al revisar el código y "
         "las métricas antes del commit")],
    ],
    "dinamicas": [
        ["Suite automatizada", "pytest", SONAR.get("suite", "pendiente")],
        ["Pruebas E2E en navegador", "Selenium 4.54 + Chrome headless", SONAR.get("e2e_linea", "pendiente")],
        ["Pruebas de API", "TestClient de FastAPI", "Contrato, validación (422) y encabezados de seguridad"],
        ["Pruebas basadas en propiedades", "Hypothesis", "Cientos de entradas generadas contra el gate y la API"],
    ],
    "defectos_t35": [
        ["9", "/salud y /version reportaban la versión 0.1.0 en lugar de 1.1.0", "Menor", "Revisión",
         "__version__ = 1.1.0 y prueba que la compara con CHANGELOG.md"],
        ["10", ("La severidad y la fase de 4 defectos de T30 se perdían: la línea «Refs #30» sin dos puntos anulaba el "
         "bloque de trailers para git"), "Mayor", "Revisión", ("defects.py lee los campos del cuerpo del commit; prueba de "
         "regresión; la regla de trabajo usa «Refs: #N»")],
        ["—", "CP-E2E-07 leía el encabezado «Code» de Swagger (defecto de la prueba, no del producto)", "Menor",
         "Pruebas", "Selector de la fila de respuesta en paginas.py"],
        ["—", "use_container_width obsoleto en Streamlit (aviso en cada carga del dashboard)", "Menor",
         "Pruebas", "width=\"stretch\" en app.py y vistas.py"],
    ],
    "cumplimiento": SONAR.get("cumplimiento", []),
    "riesgos": [
        ["R1", "Las pruebas de Swagger dependen del CDN jsDelivr para cargar la interfaz", "Media", "Bajo", "Bajo",
         "Servir los archivos de Swagger UI desde la API (static files)"],
        ["R2", "Las 5 pruebas del hipervisor no corren en el CI", "Alta", "Medio", "Medio",
         "Ejecutarlas antes de cada versión con la VM encendida (guion de demo)"],
        ["R3", "Cobertura baja en vistas.py y centro_pruebas.py", "Media", "Medio", "Medio",
         "Más pruebas E2E sobre Seguridad e Hipervisor"],
        ["R4", "Avisos de obsolescencia en dependencias (opentelemetry de FastAPI, httpx en TestClient)", "Media", "Bajo",
         "Bajo", "Revisar al actualizar FastAPI/Starlette; versiones fijas mientras tanto"],
        ["R5", "MTTD alto para defectos de lógica no cubiertos por pruebas", "Media", "Medio", "Medio",
         "SonarQube en cada PR y pruebas de regresión por cada defecto"],
        ["R6", "Dependencia de servicios externos gratuitos (SonarQube Cloud, Gemini)", "Baja", "Medio", "Bajo",
         "El gate propio no depende de ellos; la IA tiene respaldo por reglas"],
    ],
    "dictamen_tabla": SONAR.get("dictamen_tabla", []),
    "residuales": [
        ["R2 – Hipervisor fuera del CI", ("Las pruebas en vivo de Proxmox se ejecutan solo en la laptop; un cambio en "
         "hipervisor.py puede integrarse sin probarse contra Proxmox real.")],
        ["R3 – Cobertura desigual", ("Las vistas que lanzan procesos tienen menos de 60 % de cobertura; los errores de "
         "esa capa se detectarían tarde.")],
        ["R1 – CDN de Swagger", "Si el CDN no responde, CP-E2E-06 y 07 fallan aunque la API funcione."],
    ],
    "acciones": [
        ["Alta", "Corregir los hallazgos de SonarQube que no se resolvieron en T35", ("Mantener el Quality Gate de Sonar "
         "en verde en cada PR"), "Ivan, siguiente PR"],
        ["Alta", "Ejecutar las pruebas del hipervisor antes de etiquetar v1.2.0", "Riesgo residual R2", "Ivan, antes del tag"],
        ["Media", "Agregar casos E2E para las pestañas Seguridad e Hipervisor", "Subir la cobertura de vistas.py (R3)",
         "Ivan, siguiente etapa"],
        ["Media", "Servir Swagger UI sin CDN", "Eliminar la dependencia externa de CP-E2E-06/07 (R1)", "Ivan, siguiente etapa"],
        ["Baja", "Revisar avisos de obsolescencia al actualizar FastAPI", "R4", "Ivan, mantenimiento"],
    ],
    "conclusion": SONAR.get("conclusion", ["pendiente"]),
    "referencias": [
        ("Arguelles, C., Ivanković, M., & Bender, A. (2020, 7 de agosto). Code coverage best practices. Google Testing "
        "Blog. https://testing.googleblog.com/2020/08/code-coverage-best-practices.html"),
        "CMMI Institute. (2023). CMMI Model V3.0. ISACA.",
        ("International Organization for Standardization. (2023). ISO/IEC 25010:2023 Systems and software engineering — "
        "Systems and software Quality Requirements and Evaluation (SQuaRE) — Product quality model. ISO."),
        ("International Organization for Standardization. (2024). ISO/IEC 25040:2024 Systems and software engineering — "
        "Systems and software Quality Requirements and Evaluation (SQuaRE) — Quality evaluation framework. ISO."),
        ("International Organization for Standardization. (2016). ISO/IEC 25023:2016 Systems and software engineering — "
        "Measurement of system and software product quality. ISO."),
        ("International Organization for Standardization. (2021). ISO/IEC/IEEE 29119-3:2021 Software and systems "
        "engineering — Software testing — Part 3: Test documentation. ISO."),
        ("McCabe, T. J. (1976). A complexity measure. IEEE Transactions on Software Engineering, SE-2(4), 308–320. "
        "https://doi.org/10.1109/TSE.1976.233837"),
        ("Selenium Project. (2026). Selenium documentation: Page object models. https://www.selenium.dev/documentation/"
        "test_practices/encouraged/page_object_models/"),
        ("SonarSource. (2026). GitHub Actions for SonarQube Cloud. https://docs.sonarsource.com/sonarqube-cloud/"
        "analyzing-source-code/ci-based-analysis/github-actions-for-sonarcloud"),
        ("SonarSource. (2026). Python test coverage. https://docs.sonarsource.com/sonarqube-cloud/analyzing-source-code/"
        "test-coverage/python-test-coverage/"),
        ("Śliwerski, J., Zimmermann, T., & Zeller, A. (2005). When do changes induce fixes? ACM SIGSOFT Software "
        "Engineering Notes, 30(4), 1–5. https://doi.org/10.1145/1082983.1083147"),
        "Valle Cortes, I. (2026). QualityOps AI [Software]. GitHub. https://github.com/TaikoVC/qualityops-ai",
    ],
}
json.dump(datos, open("datos.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("datos.json listo")
