"""Pruebas E2E de la API con Selenium sobre Swagger UI (T35).

Un usuario técnico explora la API desde el navegador: la documentación debe listar los cuatro
endpoints y «Try it out» debe devolver 200 en /salud.
"""

import json

from paginas import PaginaSwagger
from selenium.webdriver.common.by import By


def test_cp_e2e_06_swagger_lista_los_endpoints(navegador, url_api, carpeta_capturas):
    pagina = PaginaSwagger(navegador, url_api, carpeta_capturas).abrir()
    endpoints = pagina.endpoints()
    for esperado in ("GET /salud", "GET /version", "POST /gate", "GET /metricas"):
        assert esperado in endpoints, endpoints
    pagina.capturar("CP-E2E-06_swagger_endpoints")


def test_cp_e2e_07_swagger_try_it_out_salud(navegador, url_api, carpeta_capturas):
    pagina = PaginaSwagger(navegador, url_api, carpeta_capturas).abrir()
    assert pagina.probar_endpoint("/salud") == "200"
    pagina.capturar("CP-E2E-07_swagger_salud_200")


def test_cp_e2e_08_salud_responde_json_en_el_navegador(navegador, url_api, carpeta_capturas):
    navegador.get(url_api + "/salud")
    cuerpo = json.loads(navegador.find_element(By.TAG_NAME, "body").text)
    assert cuerpo["estado"] == "ok" and cuerpo["servicio"] == "qualityops-api"
    PaginaSwagger(navegador, url_api, carpeta_capturas).capturar("CP-E2E-08_salud_json")
