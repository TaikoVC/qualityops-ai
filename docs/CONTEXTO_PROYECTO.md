# Contexto del proyecto para retomar el trabajo (QualityOps AI)

Documento de traspaso: resume el estado del proyecto y las reglas de trabajo para continuar en una conversación nueva sin
perder contexto. Actualizarlo al cerrar cada etapa.

Última actualización: 2026-12-06 (etapa 3, T35).

---

## 1. Qué es

**QualityOps AI**: proyecto individual de Ivan Valle Cortes (matrícula 24110751, grupo DSM51, UTCJ) para la materia
*Estándares y Métricas para el Desarrollo de Software*, Prof. Francisco Javier Elizondo Luna.

Es una herramienta DevOps con IA y un *quality gate* para pipelines de CI/CD. En cada push o Pull Request:

1. ejecuta las pruebas y mide cobertura, complejidad ciclomática, tamaño y defectos;
2. aplica el quality gate y bloquea el merge si no se cumplen los umbrales;
3. aplica el gate de seguridad;
4. genera un informe ISO/IEC/IEEE 29119-3 interpretado por un LLM (Gemini).

La herramienta se analiza a sí misma y también se puede aplicar a otros repositorios Python (ver `docs/GUIA_DE_USO.md`).

- Repositorio: https://github.com/TaikoVC/qualityops-ai (cuenta de GitHub: TaikoVC)
- Carpeta local: `C:\Users\LPC\proyectos\qualityops-ai` (Windows 11 Pro, Python 3.14.3, entorno `.venv`)
- Kanban: GitHub Projects, «QualityOps AI - Kanban» (https://github.com/users/TaikoVC/projects/1)
- Versión actual: **v1.1.0** (merge del PR #49, commit `ad0a9f8`). Versiones anteriores: v1.0.0 y v1.0.1.

## 2. Etapas entregadas

| Etapa | Entrega | Reporte |
|---|---|---|
| 1 (oct 2026) | Métricas de producto, proceso y proyecto; 4 técnicas de estimación; quality gate en CI; AI Advisor; dashboard; demostración en python-slugify | `docs/reporte/Reporte_QualityOps_AI_Ivan_Valle.docx` / `.pdf` |
| 2 (nov 2026) | Pruebas manuales y automatizadas por tipo, técnicas, documentación de casos, API y servicios con hipervisor e hiperconvergencia (Proxmox VE) y pruebas de seguridad | `docs/reporte/RA_Reporte_Pruebas_Ivan_Valle.docx` (versión final editada por Ivan) |
| 3 (dic 2026) | Informe técnico de calidad: SonarQube Cloud en el CI, 8 pruebas E2E con Selenium, defectos 9 y 10, dictamen GO para 1.2.0; presentación ejecutiva | `docs/reporte/Informe_Tecnico_Calidad_QualityOps_Ivan_Valle.docx` y `Presentacion_Ejecutiva_QualityOps_Ivan_Valle.pptx` (generadores en `docs/reporte/t35/`) |

## 3. Estructura y módulos

| Ruta | Función |
|---|---|
| `qualityops/cli.py` (`python -m qualityops`) | Recolecta todas las métricas → `reports/metrics.json` |
| `qualityops/quality_gate.py` | Gate: pruebas sin fallas, cobertura ≥ 75 %, CC máx. ≤ 10 (umbrales en `pyproject.toml`) |
| `qualityops/report.py` y `ai_advisor.py` | Informe de 12 secciones e interpretación (Gemini o reglas) |
| `qualityops/defects.py` y `density.py` | Minería SZZ de defectos desde Git (commits `fix:` con *trailers*) |
| `qualityops/estimation.py` y `project_metrics.py` | Juicio de expertos, PERT, puntos de función y análoga; desviación y plazos (`data/time_log.csv`) |
| `qualityops/api.py` | API REST (FastAPI): /salud, /version, /gate y /metricas; token X-API-Key |
| `qualityops/hipervisor.py` | Cliente de la API de Proxmox; 7 verificaciones de hiperconvergencia; ciclo de vida del contenedor |
| `qualityops/seguridad.py` | Bandit, pip-audit y detect-secrets, política del gate de seguridad y análisis con IA verificado |
| `qualityops/centro_pruebas.py` y `vistas.py`, `app.py` | Centro de pruebas y dashboard de Streamlit con 9 pestañas |
| `tests/` | 130 pruebas; 13 marcadores (`unitaria`, `componente`, `integracion`, `sistema`, `aceptacion`, `humo`, `interfaz`, `funcional`, `no_funcional`, `exploratoria`, `usabilidad`, `seguridad`, `hipervisor`) |
| `docs/pruebas/casos.toml` | Catálogo de 47 casos de prueba (ID, descripción, entrada, pasos, esperado, obtenido) |
| `infra/` | Infraestructura como código: VM, configuración de Proxmox y despliegue de la API |
| `.github/workflows/ci.yml` | ruff → métricas → quality gate → gate de seguridad → informe → artefacto `reportes-calidad` |
| `docs/` | Matriz de cumplimiento, decisiones (D01–D26), evidencias (E00–E35), bitácora de IA, normas, guía de uso y guion de demo |

Últimos resultados en CI (PR #49):

- pruebas: 125/130 aprobadas en el CI, porque las 5 del hipervisor se omiten; en la laptop con las credenciales cargadas pasan las 130;
- cobertura: 82.49 %;
- complejidad máxima: 10;
- quality gate y gate de seguridad: APROBADOS.

Para cifras actuales, ejecutar el programa; no copiarlas de aquí.

## 4. Infraestructura de hiperconvergencia (etapa 2)

- **Capas:** laptop `192.168.56.1` → VirtualBox, VM `pve-qualityops` → **Proxmox VE 9.2.2** en `192.168.56.10`, API en
  `https://192.168.56.10:8006` → contenedor LXC **200 `qualityops-api`** (Debian 13 amd64) en `192.168.56.20` → API de
  QualityOps en `:8000`, como servicio systemd.
- **Red:** tarjeta `nic0`, solo anfitrión, en el puente `vmbr0`; tarjeta `nic1`, NAT con DHCP `10.0.3.15` y ruta por defecto
  `10.0.3.2`. Proxmox enmascara la red `192.168.56.0/24`.
- **Acceso:** usuario `qa@pve` con mínimo privilegio (PVEAuditor en `/`, PVEVMUser en `/vms/200`) y token `qa@pve!qualityops`.
  El TLS se valida con `infra/pve-root-ca.pem`.
- **Limitación:** WSL2 está activo en la laptop, así que no hay virtualización anidada. Por eso la carga es un contenedor LXC
  y no una VM (D22).
- **Encender:**

  ```powershell
  & "C:\Program Files\Oracle\VirtualBox\VBoxManage.exe" startvm pve-qualityops --type headless
  ```

- **Apagar:** el mismo comando con `controlvm pve-qualityops acpipowerbutton`.
- **Credenciales por sesión:** ver la sección 0 de `docs/GUION_DEMO.md`. El secreto de Proxmox y el token de la API se cargan
  con `Read-Host`.

## 5. Reglas de trabajo (obligatorias)

1. **Nunca inventar datos ni evidencia.** Toda cifra sale de una ejecución real del programa o de los archivos del repositorio.
   Si falta un dato, se pregunta o se deja como «sin datos».
2. **Nada se da por funcionando hasta que Ivan lo ejecuta** y manda la captura o la salida.
3. **Cada cambio pasa por Git con rama y Pull Request.** Commits con Conventional Commits. Las correcciones de defectos usan
   `fix(...)` con *trailers* en el último párrafo: `Severidad: critica|mayor|menor`, `Detectado-en: revision|pruebas|produccion`,
   `Evidencia: evidence/...` y `Refs: #N` (con dos puntos; sin ellos git ignora los trailers, defecto 10).
4. **Mantener al día** la matriz (`docs/MATRIZ_CUMPLIMIENTO.md`), el Kanban (una tarjeta o issue por tarea), `docs/DECISIONES.md`,
   `docs/EVIDENCIAS.md`, `docs/AI_LOG.md`, `data/time_log.csv` y `CHANGELOG.md`.
5. **Código comentado:** cabecera de cada módulo, docstrings y el motivo de cada regla no obvia.
6. **Seguridad de secretos:**
   - La llave de Gemini y los tokens **nunca** van al chat ni a archivos.
   - En el CI solo como secreto (`gh secret set GEMINI_API_KEY`).
   - En local, con `$env:VAR = Read-Host "..."` seguido de `Clear-Host` antes de cualquier captura.
   - No tomar captura de salidas que muestren secretos.
7. **La IA no ejecuta comandos de Git que escriban** en la carpeta de Ivan. Solo lectura, con `GIT_OPTIONAL_LOCKS=0` y
   `-c core.autocrlf=true`. Los commits, push y merge los hace Ivan.
8. **No versionar** `docs/reporte/PlantillaInvestigacion.docx`.
9. **Evidencias:** `evidence/E##x_descripcion_AAAA-MM-DD.png`, una fila en `docs/EVIDENCIAS.md` y nunca se borran.
10. **Archivos .py creados desde PowerShell:** sin BOM. Usar `[IO.File]::WriteAllText(...)`, no `Set-Content -Encoding utf8`;
    ver el defecto 6.

## 6. Formato de los reportes

- Plantilla UTCJ en Word (`docs/reporte/PlantillaInvestigacion.docx`), interlineado 1.5.
- Estructura: portada (título, materia, profesor, nombre, matrícula y grupo, fecha), índice, introducción, desarrollo,
  conclusión y referencias en APA.
- Cada figura lleva pie y su origen explícito: captura de una ejecución real, captura intermedia, gráfica elaborada para el
  reporte o diagrama de elaboración propia. Todo debe poder verificarse ejecutando el programa.
- Redacción propia del proyecto: nada de «como lo pidió el profesor» o «la asignación», ni frases que suenen a texto generado.
  Cada sección va primero al grano y luego desarrolla.
- Una línea en blanco entre temas; evitar páginas más de 50 % vacías; los capítulos empiezan en página nueva cuando se pueda.

## 7. Pendientes al 2026-12-06 (después de T35)

- [x] T30 cerrado (PR #51).
- [ ] Merge del PR #53 (T35) y tag v1.2.0: subir `__version__` y `CHANGELOG.md` juntos (la prueba los compara).
- [ ] Ejecutar las pruebas del hipervisor antes del tag (no corren en el CI).
- [ ] Registrar las horas reales de T35 en `data/time_log.csv` y mover el issue #52 en el Kanban.
- [ ] Acciones del informe: E2E para Seguridad e Hipervisor; Swagger UI sin CDN; avisos de obsolescencia de FastAPI.
- [ ] Demostración pendiente (guion en `docs/GUION_DEMO.md`).

## 8. Herramientas de calidad (etapa 3)

- SonarQube Cloud: organización `taikovc`, proyecto `TaikoVC_qualityops-ai`, credencial de GitHub Actions con nombre SONAR_TOKEN; Quality Gate «Sonar way» (código nuevo: cobertura ≥ 80 %, duplicación ≤ 3 %).
- Selenium: `python -m pytest -m e2e -v`; capturas en `reports/e2e/`. En Windows (Edge) Selenium Manager descarga Chrome de pruebas.
- Ivan usa **cmd** y el Python global: `python -m ruff`, `python -m pytest`. Mensajes de commit preparados en `reports\msg*.txt` con `git commit -F`.
