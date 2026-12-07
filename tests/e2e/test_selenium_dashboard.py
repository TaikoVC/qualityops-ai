"""Pruebas E2E del dashboard con Selenium (T35): un navegador real hace lo que haría el usuario.

Complementan a test_dashboard.py (AppTest de Streamlit, sin navegador): aquí se comprueba lo que
se VE en Chrome, incluyendo el JavaScript de Streamlit, las pestañas y los botones.
Cada prueba corresponde a un caso CP-E2E-xx de docs/pruebas/casos.toml y deja su captura.
"""

from paginas import PaginaDashboard

PESTANAS = ["Resumen y cumplimiento", "Producto", "Proceso", "Proyecto", "Estimación", "AI Advisor",
            "Centro de pruebas", "Seguridad", "Hipervisor"]


def test_cp_e2e_01_dashboard_carga_en_el_navegador(navegador, url_dashboard, carpeta_capturas):
    pagina = PaginaDashboard(navegador, url_dashboard, carpeta_capturas).abrir()
    texto = pagina.texto_visible()
    assert "commit abc1234" in texto              # leyó el metrics.json indicado
    assert "Traceback" not in texto                # sin excepciones de Python en pantalla
    pagina.capturar("CP-E2E-01_dashboard_carga")


def test_cp_e2e_02_nueve_pestanas_navegables(navegador, url_dashboard, carpeta_capturas):
    pagina = PaginaDashboard(navegador, url_dashboard, carpeta_capturas).abrir()
    nombres = pagina.nombres_de_pestanas()
    for esperada in PESTANAS:
        assert any(esperada in n for n in nombres), f"Falta la pestaña {esperada}: {nombres}"
    for nombre in PESTANAS:
        pagina.abrir_pestana(nombre)                  # cada pestaña se puede seleccionar
    assert "Traceback" not in pagina.texto_visible()
    pagina.capturar("CP-E2E-02_pestanas")


def test_cp_e2e_03_resumen_muestra_el_dictamen_del_gate(navegador, url_dashboard, carpeta_capturas):
    pagina = PaginaDashboard(navegador, url_dashboard, carpeta_capturas).abrir()
    pagina.abrir_pestana("Resumen y cumplimiento")
    pagina.esperar_texto("Quality gate: APROBADO")
    pagina.esperar_texto("Requisitos que cumplen")
    pagina.capturar("CP-E2E-03_resumen_gate")


def test_cp_e2e_04_producto_muestra_las_metricas(navegador, url_dashboard, carpeta_capturas):
    pagina = PaginaDashboard(navegador, url_dashboard, carpeta_capturas).abrir()
    pagina.abrir_pestana("Producto")
    pagina.esperar_texto("90.0 %")                  # cobertura del metrics.json de prueba
    pagina.esperar_texto("10.0 def/KLOC")           # densidad de defectos
    pagina.capturar("CP-E2E-04_producto_metricas")


def test_cp_e2e_05_centro_de_pruebas_ejecuta_humo(navegador, url_dashboard, carpeta_capturas):
    """Flujo completo de usuario: elegir el tipo «humo», presionar el botón y ver resultados."""
    pagina = PaginaDashboard(navegador, url_dashboard, carpeta_capturas).abrir()
    pagina.abrir_pestana("Centro de pruebas")
    pagina.elegir_tipo_de_prueba("humo")
    pagina.presionar_boton("Ejecutar pruebas")
    pagina.esperar_texto("Última ejecución: humo", espera_s=180)
    texto = pagina.texto_visible()
    assert "Aprobadas" in texto and "Fallidas + errores" in texto
    pagina.capturar("CP-E2E-05_centro_pruebas_humo")
