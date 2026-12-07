# Changelog

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y versiones [SemVer](https://semver.org/lang/es/).
Cada versión etiquetada (`vX.Y.Z`) se considera "producción" para las métricas de proceso.

## [1.1.0] - 2026-11-15

### Añadido
- API REST del quality gate (`qualityops/api.py`, FastAPI): /salud, /version, /gate y /metricas, con token X-API-Key, validación de entradas y encabezados de seguridad.
- Verificación de hiperconvergencia con Proxmox VE (`qualityops/hipervisor.py`): cómputo, almacenamiento, red, servicio en el contenedor LXC 200, comunicación hipervisor ↔ servicio y ciclo de vida (detener/arrancar) por API.
- Gate de seguridad en el pipeline (`qualityops/seguridad.py`): Bandit, pip-audit y detect-secrets con análisis de IA verificado.
- Centro de pruebas (`qualityops/centro_pruebas.py`), 13 tipos de prueba con marcadores de pytest y catálogo de 47 casos (`docs/pruebas/casos.toml`).
- Pestañas Centro de pruebas, Seguridad e Hipervisor en el dashboard; `QualityOps.bat` para abrirlo con doble clic.
- Infraestructura como código en `infra/` (VM de VirtualBox, configuración de Proxmox y despliegue de la API).

### Corregido
- Defecto 6: un archivo .py con BOM detenía todo el análisis.
- Defecto 7: en Windows la salida de los comandos del dashboard quedaba vacía (TypeError).
- Defecto 8: el contenedor podía quedar detenido al arrancarlo justo después de detenerlo.

### Seguridad
- XML del reporte JUnit con `defusedxml` (Bandit B314/B405), URL de Gemini solo `https://` (B310) y `git` con ruta absoluta (B607/B603).
- streamlit 1.67.0 y pillow 13.0.0: se eliminan 42 vulnerabilidades conocidas de pillow 12.3.0.

## [Sin publicar]

### T35 (2026-12-06)
- Análisis estático con SonarQube Cloud en el CI (D27) y pruebas E2E con Selenium (8 casos, D28).
- Corregido defecto 9: la API reportaba la versión 0.1.0.
- Corregido defecto 10: la severidad y la fase de los defectos se perdían con «Refs #N» (D29).
- Dashboard: `width="stretch"` en lugar de `use_container_width` (obsoleto).
- Informe técnico de calidad y presentación ejecutiva (docs/reporte).

### Añadido
- Estructura inicial del repositorio, README con convención de trabajo y `.gitignore`.
- Matriz viva de cumplimiento, registro de normas, decisiones, evidencias y bitácora de IA.
- Estimación inicial por juicio de expertos en `data/time_log.csv` (registrada antes de escribir código).
- Plantilla de Pull Request con checklist de autorrevisión.
