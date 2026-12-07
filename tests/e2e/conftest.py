"""Infraestructura de las pruebas E2E con Selenium (T35).

Levanta los servicios REALES en puertos libres y abre Google Chrome en modo headless:
  - el dashboard de Streamlit (app.py) con reportes de prueba conocidos;
  - la API de FastAPI (uvicorn qualityops.api:app).
Cada prueba usa el navegador a través de los objetos de página de `paginas.py`.

Cuándo se omiten (no fallan): si no hay Chrome/driver disponible, o si se está ejecutando
DENTRO del Centro de pruebas que lanzó una prueba E2E (evita abrir navegadores en cadena).
Las capturas quedan en reports/e2e/ (o en QUALITYOPS_E2E_CAPTURAS) y el CI las publica.
"""

from __future__ import annotations

import json
import os
import socket
import subprocess  # nosec B404: se lanzan comandos fijos (streamlit y uvicorn) sin shell
import sys
import time
import urllib.request
from pathlib import Path

import pytest
from test_dashboard import MATRIZ, METRICAS

RAIZ = Path(__file__).resolve().parents[2]
CAPTURAS = Path(os.environ.get("QUALITYOPS_E2E_CAPTURAS", RAIZ / "reports" / "e2e"))
ANIDADO = "QUALITYOPS_E2E_ANIDADO"

# Dictamen de prueba que lee la pestaña «Resumen y cumplimiento».
GATE = {"aprobado": True, "criterios": [
    {"criterio": "Pruebas sin fallas", "valor": "2/2", "umbral": "0 fallas", "cumple": True},
    {"criterio": "Cobertura", "valor": 90.0, "umbral": ">= 75.0", "cumple": True},
    {"criterio": "Complejidad máxima", "valor": 3, "umbral": "<= 10", "cumple": True}]}


def pytest_collection_modifyitems(items):
    """Todas las pruebas de esta carpeta son E2E, de sistema y de interfaz."""
    for item in items:
        if "e2e" in item.path.parts:
            for marca in ("e2e", "sistema", "interfaz"):
                item.add_marker(getattr(pytest.mark, marca))


def _puerto_libre() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def _esperar_http(url: str, espera_s: float = 60) -> None:
    limite = time.monotonic() + espera_s
    while time.monotonic() < limite:
        try:
            with urllib.request.urlopen(url, timeout=2):  # nosec B310: URL local http://127.0.0.1 fija
                return
        except OSError:
            time.sleep(0.5)
    raise RuntimeError(f"El servicio no respondió en {espera_s} s: {url}")


def _lanzar(comando: list[str], url_salud: str, entorno: dict):
    proceso = subprocess.Popen(comando, cwd=RAIZ, env=entorno,  # nosec B603: argumentos fijos
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        _esperar_http(url_salud)
    except RuntimeError:
        proceso.kill()
        raise
    return proceso


def _detener(proceso) -> None:
    proceso.terminate()
    try:
        proceso.wait(timeout=10)
    except subprocess.TimeoutExpired:
        proceso.kill()


@pytest.fixture(scope="session")
def carpeta_capturas() -> Path:
    CAPTURAS.mkdir(parents=True, exist_ok=True)
    return CAPTURAS


@pytest.fixture(scope="session")
def navegador():
    if os.environ.get(ANIDADO):
        pytest.skip("Ejecución anidada desde el Centro de pruebas: no se abre otro navegador")
    webdriver = pytest.importorskip("selenium.webdriver")
    opciones = webdriver.ChromeOptions()
    opciones.add_argument("--headless=new")
    opciones.add_argument("--window-size=1440,1000")
    opciones.add_argument("--no-sandbox")              # necesario en contenedores Linux del CI
    opciones.add_argument("--disable-dev-shm-usage")
    opciones.add_argument("--lang=es-MX")
    if os.environ.get("QUALITYOPS_CHROME"):            # Chrome en una ruta no estándar
        opciones.binary_location = os.environ["QUALITYOPS_CHROME"]
    servicio = webdriver.ChromeService(executable_path=os.environ.get("QUALITYOPS_CHROMEDRIVER"))
    try:
        # Selenium Manager descarga el driver correcto si no se indica uno.
        nav = webdriver.Chrome(options=opciones, service=servicio)
    except Exception as error:  # noqa: BLE001 - cualquier falla del navegador = entorno sin Chrome
        pytest.skip(f"No hay Chrome disponible para Selenium: {type(error).__name__}")
    yield nav
    nav.quit()


@pytest.fixture(scope="session")
def url_dashboard(tmp_path_factory):
    """Dashboard real con reportes conocidos, para que las cifras esperadas sean fijas."""
    if os.environ.get(ANIDADO):
        pytest.skip("Ejecución anidada")
    carpeta = tmp_path_factory.mktemp("reportes_e2e")
    (carpeta / "metrics.json").write_text(json.dumps(METRICAS), encoding="utf-8")
    (carpeta / "gate.json").write_text(json.dumps(GATE), encoding="utf-8")
    (carpeta / "matriz.md").write_text(MATRIZ, encoding="utf-8")
    puerto = _puerto_libre()
    entorno = {**os.environ, "QUALITYOPS_REPORTS": str(carpeta), "QUALITYOPS_MATRIZ": str(carpeta / "matriz.md"),
               ANIDADO: "1", "PYTHONUTF8": "1"}
    for variable in ("QUALITYOPS_API_TOKEN", "PVE_TOKEN_SECRET", "PVE_URL", "PVE_TOKEN_ID", "PVE_CA"):
        entorno.pop(variable, None)
    url = f"http://127.0.0.1:{puerto}"
    proceso = _lanzar([sys.executable, "-m", "streamlit", "run", "app.py", "--server.headless", "true",
                       "--server.port", str(puerto), "--server.address", "127.0.0.1",
                       "--browser.gatherUsageStats", "false"], url + "/_stcore/health", entorno)
    yield url
    _detener(proceso)


@pytest.fixture(scope="session")
def url_api():
    if os.environ.get(ANIDADO):
        pytest.skip("Ejecución anidada")
    puerto = _puerto_libre()
    entorno = {k: v for k, v in os.environ.items() if k != "QUALITYOPS_API_TOKEN"}
    url = f"http://127.0.0.1:{puerto}"
    proceso = _lanzar([sys.executable, "-m", "uvicorn", "qualityops.api:app", "--host", "127.0.0.1",
                       "--port", str(puerto)], url + "/salud", entorno)
    yield url
    _detener(proceso)
