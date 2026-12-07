"""Objetos de página (Page Object Model) para las pruebas E2E con Selenium (T35).

Cada clase representa una pantalla real y expone acciones de usuario ("abrir la pestaña X",
"ejecutar pruebas"). Las pruebas solo hablan con estas clases: si cambia el HTML de Streamlit
o de Swagger, se corrige aquí una vez y no en cada prueba.
"""

from __future__ import annotations

from pathlib import Path

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Streamlit tarda en compilar la página la primera vez; 60 s cubre una laptop lenta.
ESPERA_S = 60


class PaginaBase:
    def __init__(self, navegador: WebDriver, url: str, carpeta_capturas: Path):
        self.nav = navegador
        self.url = url
        self.capturas = carpeta_capturas
        self.espera = WebDriverWait(navegador, ESPERA_S)

    def capturar(self, nombre: str) -> Path:
        """Guarda una captura del navegador: es la evidencia de la prueba."""
        self.capturas.mkdir(parents=True, exist_ok=True)
        ruta = self.capturas / f"{nombre}.png"
        self.nav.save_screenshot(str(ruta))
        return ruta

    def texto_visible(self) -> str:
        return self.nav.find_element(By.TAG_NAME, "body").text

    def esperar_texto(self, texto: str, espera_s: int = ESPERA_S) -> None:
        WebDriverWait(self.nav, espera_s).until(
            EC.text_to_be_present_in_element((By.TAG_NAME, "body"), texto))


class PaginaDashboard(PaginaBase):
    """Dashboard de Streamlit (app.py)."""

    def abrir(self) -> PaginaDashboard:
        self.nav.get(self.url)
        self.esperar_texto("QualityOps AI — Dashboard de calidad")
        # Las pestañas aparecen cuando Streamlit terminó de ejecutar el script.
        self.espera.until(EC.presence_of_element_located((By.CSS_SELECTOR, "[role='tab']")))
        return self

    def nombres_de_pestanas(self) -> list[str]:
        return [p.text.strip() for p in self.nav.find_elements(By.CSS_SELECTOR, "[role='tab']")]

    def abrir_pestana(self, nombre: str) -> None:
        pestana = next(p for p in self.nav.find_elements(By.CSS_SELECTOR, "[role='tab']")
                       if nombre in p.text)
        pestana.click()
        self.espera.until(lambda _: pestana.get_attribute("aria-selected") == "true")

    def elegir_tipo_de_prueba(self, tipo: str) -> None:
        """Abre el selector «Tipo de prueba» y elige la opción que empieza con `tipo`."""
        # data-testid y role son atributos estables de Streamlit; las clases CSS cambian por versión.
        selector = self.espera.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "[data-testid='stSelectbox'] [role='combobox']")))
        selector.click()
        opcion = self.espera.until(EC.element_to_be_clickable(
            (By.XPATH, f"//*[@role='option'][starts-with(normalize-space(.), '{tipo} —')]")))
        opcion.click()

    def presionar_boton(self, texto: str) -> None:
        boton = self.espera.until(EC.element_to_be_clickable(
            (By.XPATH, f"//button[contains(normalize-space(.), '{texto}')]")))
        boton.click()


class PaginaSwagger(PaginaBase):
    """Documentación interactiva de la API (FastAPI / Swagger UI)."""

    def abrir(self) -> PaginaSwagger:
        self.nav.get(self.url + "/docs")
        self.espera.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".opblock")))
        return self

    def endpoints(self) -> list[str]:
        """Lista «MÉTODO /ruta» de cada operación que muestra Swagger."""
        salida = []
        for bloque in self.nav.find_elements(By.CSS_SELECTOR, ".opblock"):
            metodo = bloque.find_element(By.CSS_SELECTOR, ".opblock-summary-method").text.strip()
            ruta = bloque.find_element(By.CSS_SELECTOR, ".opblock-summary-path").text.strip()
            salida.append(f"{metodo} {ruta.replace(chr(8203), '')}")
        return salida

    def probar_endpoint(self, ruta: str) -> str:
        """Expande la operación, presiona «Try it out» y «Execute»; devuelve el código HTTP."""
        bloque = next(b for b in self.nav.find_elements(By.CSS_SELECTOR, ".opblock")
                      if b.find_element(By.CSS_SELECTOR, ".opblock-summary-path").text
                      .replace(chr(8203), "").strip() == ruta)
        bloque.find_element(By.CSS_SELECTOR, ".opblock-summary").click()
        self.espera.until(lambda _: bloque.find_elements(By.CSS_SELECTOR, ".try-out__btn"))
        bloque.find_element(By.CSS_SELECTOR, ".try-out__btn").click()
        self.espera.until(EC.element_to_be_clickable((By.CSS_SELECTOR, ".opblock .execute"))).click()
        # La tabla de respuestas tiene un encabezado «Code»: se espera la celda de la FILA con el código.
        celda = self.espera.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, ".live-responses-table tbody tr.response .response-col_status")))
        return celda.text.strip().split()[0]
