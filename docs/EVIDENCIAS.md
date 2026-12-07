# Registro de evidencias

Nombre de archivo: `evidence/E##_descripcion_AAAA-MM-DD_HHMM.png`. Una fila por captura o log. Nunca se borra una evidencia.

| ID | Evidencia | Archivo | Fecha y hora | Commit / ejecución | Requisitos |
|---|---|---|---|---|---|
| E00 | Entorno inicial: versiones de Python y Git, `git init`, venv | `evidence/E00_entorno_2026-10-04_2139.png` | 2026-10-04 21:39 | — | PRG-05 |
| E00b | Instalación de dependencias con Python 3.14.3 y versiones resultantes | `evidence/E00b_pip_install_1_2026-10-04_2310.png`, `evidence/E00b_pip_install_2_2026-10-04_2310.png` | 2026-10-04 ~23:10 | — | PRG-06 |
| E00c | Primer push y `git log` | `evidence/E00c_primer_push_2026-10-04_2302.png` | 2026-10-04 23:02 | 76f14fb | PRG-05, PRO-02 |
| E01 | Repositorio GitHub con estructura, README y 1 contribuidor | `evidence/E01_repo_github_1_2026-10-05.png`, `evidence/E01_repo_github_2_readme_2026-10-05.png` | 2026-10-05 ~00:00 | 9823160 | PRG-05, DOC-08 |
| E02 | Tablero Kanban con 25 issues (T01–T25), columnas y WIP = 2; tomado durante T02 | `evidence/E02_kanban_durante_T02_2026-10-05_0050.png` | 2026-10-05 ~00:50 | — | PRO-01, CAL-08 |
| E02c | Tablero Kanban público, columnas ordenadas, T01–T03 en Done (cierre de S0); #2 cerrado 2026-10-05T06:55:23Z | `evidence/E02c_kanban_final_S0_2026-10-05_0110.png` | 2026-10-05 ~01:10 | 3a8a2d5 | PRO-01, CAL-08 |
| E02b | Primer PR (#26) integrado con merge commit | `evidence/E02b_primer_pr_merge_2026-10-05_0057.png` | 2026-10-05 00:57 | 2c456f0 → 3a8a2d5 | PRO-02, CAL-08 |
| E02d | Tablero Kanban final: 18 tareas en Done con su PR enlazado; T16, T20–T26 aún en Backlog al momento de la captura | `evidence/E02d_kanban_final_2026-10-08.png` | 2026-10-08 ~10:00 | 9d93529 | PRO-01, CAL-08 |
| E03 | Diagramas generados con Graphviz desde código versionado: arquitectura, pipeline CI y ciclo de vida del defecto | `docs/diagramas/arquitectura.png`, `pipeline.png`, `ciclo_defecto.png` (fuentes `.dot`) | 2026-10-08 | T20 | DOC-04, CAL-08 |
| E04 | pytest (17/17) y ruff limpio — T08 | `evidence/E04_pytest_ruff_T08_2026-10-06_1222.png` | 2026-10-06 12:22 | 1b1c11e + cambios de T08 | PRG-04, PRG-06 |
| E04b | Ejecución de la CLI `python -m qualityops` y primeras líneas de `reports/metrics.json` (17/17 pruebas, cobertura 81.88 %, CC máx. 9, 0.449 KLOC, 0 defectos) | `evidence/E04b_cli_metrics_json_T08_2026-10-06_1222.png` | 2026-10-06 12:22 | 1b1c11e + cambios de T08 (sin commit aún) | PRG-06, PRG-07 |
| E05 | Salida de pytest (5/5) y ruff limpio — T04 | `evidence/E05_pytest_ruff_T04_2026-10-05.png` | 2026-10-05 ~10:20 | 19d18b6 | PRG-04, CAL-05 |
| E05b | Salida de pytest (8/8) y ruff limpio — T05 | `evidence/E05b_pytest_ruff_T05_2026-10-05.png` | 2026-10-05 ~10:40 | 6ad52ac | PRG-04, CAL-05 |
| E06 | Cobertura de QualityOps vs. `coverage report` (coinciden por archivo; global 80.62 %) | `evidence/E06_cobertura_vs_coverage_T05_2026-10-05.png` | 2026-10-05 ~10:40 | 6ad52ac | MET-P2 |
| E07 | Complejidad por función de QualityOps vs. `radon cc -s` (7/7 coinciden) | `evidence/E07_complejidad_vs_radon_T04_2026-10-05.png` | 2026-10-05 ~10:20 | 19d18b6 | MET-P1 |
| E08a | Quality gate local: con umbral de DEMOSTRACIÓN (cobertura ≥ 95 %) → BLOQUEADO, código 1; con umbral real (≥ 75 %) → APROBADO, código 0. CLI: 24/24 pruebas, cobertura 83.52 %, CC máx. 9, 0.5 KLOC | `evidence/E08a_cli_T09T10_2026-10-06_1240.png`, `evidence/E08a_gate_demo_y_real_2026-10-06_1240.png` | 2026-10-06 ~12:40 | 8d4f922 + cambios de T09/T10 | CAL-07, PRG-04 |
| E08 | GitHub Actions, PR #35: job `calidad` en verde (34 s) y resumen del quality gate APROBADO (25/25 pruebas, cobertura 83.88 %, CC máx. 9) | `evidence/E08_actions_summary_gate_T11_2026-10-08_0010.png` | 2026-10-08 ~00:10 | 6f91847 | PRG-01, PRG-03, CAL-05 |
| E08b | Ruleset `proteger-main` activo (4 reglas: PR obligatorio, check `calidad` obligatorio, sin force push) | `evidence/E08b_ruleset_proteger_main_2026-10-08_0020.png` | 2026-10-08 ~00:20 | — | CAL-07 |
| E08c | Artefacto `reportes-calidad` publicado por el pipeline | `evidence/E08c_actions_artefacto_T11_2026-10-08_0010.png` | 2026-10-08 ~00:10 | 6f91847 | PRG-03 |
| E08d | Log del pipeline paso a paso (ruff, métricas: 0.518 KLOC en 8 archivos, 0 defectos; gate; artefacto) | `evidence/E08d_actions_pasos_log_T11_2026-10-08_0010.png` | 2026-10-08 ~00:10 | 6f91847 | PRG-03, PRG-06 |
| E08e | `gh pr checks --watch`: 1 check exitoso | `evidence/E08e_gh_pr_checks_T11_2026-10-08_0010.png` | 2026-10-08 ~00:10 | 6f91847 | PRG-01 |
| E11 | Minería de defectos sobre el propio repo: 8 commits, 3 merges, 0 tags, 0 defectos (aún no hay commits `fix:`); 13/13 pruebas | `evidence/E11_mineria_defectos_T06_2026-10-05_2115.png` | 2026-10-05 21:15 | a7f8d76 | MET-P3, MET-R1..R3, MET-J1 |
| E11b | Densidad de defectos por archivo y global (0 defectos / 0.387 KLOC = 0.0) | `evidence/E11b_densidad_T07_2026-10-05_2132.png` | 2026-10-05 21:32 | fe34430 | MET-P3 |
| E11c | `radon raw -s`: SLOC por archivo coincide con la densidad (91, 163, 37, 95) | `evidence/E11c_radon_raw_sloc_T07_2026-10-05_2132.png` | 2026-10-05 21:32 | fe34430 | MET-P3 |
| E11d | CLI con métricas de proceso y proyecto: 32/32 pruebas, cobertura 85.68 %, 0.615 KLOC, MTTD/MTTR sin datos (n = 0), desviación −52.8 % (11 tareas), plazos 54.55 % | `evidence/E11d_cli_proceso_proyecto_T13T14_2026-10-08_0035.png` | 2026-10-08 ~00:35 | 415d819 + cambios de T13/T14 | MET-R1..R3, MET-J1..J3 |
| E08f | CI verde en PR #36 antes del merge (primera vez con `main` protegida) | `evidence/E08f_gh_pr_checks_T13T14_2026-10-08_0037.png` | 2026-10-08 00:37 | 1b871e5 | PRG-01, CAL-07 |
| E12 | Estimaciones (4 técnicas) | | | | EST-1..4 |
| E10 | Resumen de Actions del PR #38: gate APROBADO + informe de calidad completo (12 secciones, fuente: reglas, verificaciones de coherencia OK) | `evidence/E10_actions_PR38_summary_1..4_2026-10-08_0120.png` | 2026-10-08 ~01:20 | cf916cb | CAL-02, PRG-02, MET-00 |
| E10b | Checks verdes del PR #38 y primer intento de merge fallido por 502 de GitHub | `evidence/E10b_checks_y_merge_502_PR38_2026-10-08_0122.png` | 2026-10-08 01:22 | cf916cb | PRG-01 |
| E10c | Informe generado localmente (lectura en PowerShell sin `-Encoding UTF8`, por eso los acentos se ven mal; el archivo es UTF-8) | `evidence/E10c_informe_local_powershell_2026-10-08_0115.png` | 2026-10-08 01:15 | 6de8c75 + cambios | CAL-02 |
| E12 | CLI con las 4 técnicas: juicio 22.5 h · PERT 24.79 h · PF 4.24 h · análoga 4.79 h; 44/44 pruebas; gate APROBADO | `evidence/E12_cli_estimacion_4_tecnicas_2026-10-08_0114.png` | 2026-10-08 01:14 | 6de8c75 + cambios | EST-1..4 |
| E15 | **Defecto real 1** detectado en revisión del PR #38: `qualityops/__main__.py` se mostraba como **main.py** | `evidence/E15_defecto1_markdown_main_py_PR38_2026-10-08_0120.png` | 2026-10-08 01:20 | cf916cb (inductor) | MET-J1, MET-R1 |
| E15b | Informe corregido en Actions: `qualityops/__main__.py` y defecto 1 en la tabla (menor, revisión) | `evidence/E15b_informe_corregido_PR38_2026-10-08_0135.png` | 2026-10-08 ~01:35 | a6139f9 | MET-J1 |
| E15c | Commit de corrección con trailers `Severidad`, `Detectado-en`, `Evidencia`, `Refs` | `evidence/E15c_commit_fix_con_trailers_2026-10-08_0131.png` | 2026-10-08 01:31 | a6139f9 | PRO-02, CAL-08 |
| E11e | Minería sobre main: 1 defecto real (menor, revisión por trailer), MTTD 0.22 h, MTTR 0.13 h, inductor cf916cb | `evidence/E11e_mineria_1_defecto_real_2026-10-08_0140.png` | 2026-10-08 ~01:40 | 054a942 | MET-P3, MET-R1, MET-R2, MET-J1 |
| E09a–h | Dashboard Streamlit, 6 pestañas: resumen con quality gate, matriz de cumplimiento calculada, producto, funciones más complejas, proceso, proyecto, estimación y AI Advisor | `evidence/E09a…E09h_dashboard_*_2026-10-08_0215.png` | 2026-10-08 ~02:15 | c8b2162 | PRG-06, CAL-01 |
| E10d | Actions del PR #39: el informe declara fuente `reglas` (GitHub Models no respondió) | `evidence/E10d_actions_PR39_fuente_reglas_2026-10-08_0225.png` | 2026-10-08 ~02:25 | c8b2162 | PRG-02, MET-00 |
| E10e | Actions del PR #39: interpretación por reglas en el informe | `evidence/E10e_actions_PR39_interpretacion_2026-10-08_0225.png` | 2026-10-08 ~02:25 | c8b2162 | MET-00 |
| E10f | Actions del PR #39: artefacto `reportes-calidad` y avisos del run | `evidence/E10f_actions_PR39_artefacto_avisos_2026-10-08_0225.png` | 2026-10-08 ~02:25 | c8b2162 | PRG-03 |
| E10g | **Defecto real 3** corregido: el informe muestra la fila *Intento de LLM* con el motivo del fallo | `evidence/E10g_informe_intento_llm_PR39_2026-10-08_0240.png` | 2026-10-08 ~02:40 | a02edd4 | MET-J1, CAL-02 |
| E10m | Gemini `gemini-3.8-flash` agota 90 s de espera con el prompt del informe → ruta por reglas (tolerancia a fallos) | `evidence/E10m_timeout_gemini_3.8_flash_2026-10-08_0325.png` | 2026-10-08 ~03:25 | 71f84cb (antes del commit) | CAL-06, PRG-02 |
| E10j | **Defecto real 4**: pytest tarda 105 s porque una prueba llamaba a la API real de Gemini | `evidence/E10j_pytest_105s_2026-10-08.png` | 2026-10-08 ~03:20 | antes de 71f84cb | CAL-05, MET-R1 |
| E10l | Defecto 4 corregido (56 pruebas en 30 s), commit `fix(tests)` con trailers y error 404 detallado de un modelo inexistente | `evidence/E10l_commit_fix_defecto4_y_404_modelo_2026-10-08_0335.png` | 2026-10-08 ~03:35 | 71f84cb | PRO-02, CAL-08 |
| E10h | CLI + quality gate + informe con **fuente `llm`, proveedor `gemini`** (56/56 pruebas, cobertura 88.73 %, CC máx. 9, 1.066 KLOC, 3 defectos, densidad 2.81 def/KLOC, MTTD 0.23 h, MTTR 0.07 h) | `evidence/E10h_cli_gate_report_llm_gemini_2026-10-08_0350.png` | 2026-10-08 ~03:50 | 71f84cb + cambios | PRG-02, MET-00, PRG-06 |
| E10i | Sección 10 del informe: interpretación por reglas + interpretación del modelo de lenguaje | `evidence/E10i_informe_seccion10_llm_2026-10-08_0350.png` | 2026-10-08 ~03:50 | 71f84cb + cambios | MET-00, CAL-02 |
| E10k | Summary de Actions del PR #40: job `calidad` verde, *Intento de LLM: usado*, dictamen LIBERAR CON CONDICIONES | `evidence/E10k_actions_PR40_intento_llm_usado_2026-10-08_0353.png` | 2026-10-08 03:52 (UTC 09:52) | 436e614 | PRG-01, PRG-02, PRG-03, CAL-02 |
| E11f | Minería sobre main: 3 defectos reales de producto (1 menor/revisión, 1 mayor/pruebas, 1 menor/revisión) con inductor, MTTD y MTTR | `evidence/E11f_mineria_3_defectos_reales_2026-10-08_0300.png` | 2026-10-08 ~03:00 | 78be41c | MET-P3, MET-R1, MET-R2, MET-J1 |
| E08g | El ruleset impide el merge del PR #41 mientras el check obligatorio «calidad» no termina («the base branch policy prohibits the merge») | `evidence/E08g_ruleset_bloquea_merge_sin_check_PR41_2026-10-08.png` | 2026-10-08 ~07:25 | c4232f6 | CAL-07, PRG-01 |
| E17a | **Bloqueo real en CI**: `gh pr checks --watch` del PR #42 con el check «calidad» fallido (49 s) | `evidence/E17a_gh_pr_checks_rojo_PR42_2026-10-08.png` | 2026-10-08 | 5576e4f | CAL-07 |
| E17b | Summary del PR #42: Quality gate BLOQUEADO; pruebas 56/56 y cobertura 86.3 % aprueban, complejidad máxima 11 > 10 falla | `evidence/E17b_actions_gate_bloqueado_cc11_PR42_2026-10-08.png` | 2026-10-08 | 5576e4f | CAL-07, PRG-03 |
| E17c | PR #42: «All checks have failed», check «calidad» *Required* y botón de merge deshabilitado | `evidence/E17c_pr42_merge_deshabilitado_2026-10-08.png` | 2026-10-08 | 5576e4f | CAL-07 |
| E17d | Informe del PR #42 con dictamen NO LIBERAR y la recomendación de corregir los criterios que fallan | `evidence/E17d_actions_dictamen_no_liberar_PR42_2026-10-08.png` | 2026-10-08 | 5576e4f | CAL-02, CAL-07 |
| E16a | **Ejecución final** sobre main (9d93529): 56/56 pruebas, cobertura 88.73 %, CC 3.72/9, 1.066 KLOC, 3 defectos (2.81 def/KLOC), MTTD 0.23 h, MTTR 0.07 h, desviación −61.97 % (18 tareas), plazos 33.33 %; gate APROBADO; informe con LLM | `evidence/E16a_ejecucion_final_cli_gate_report_9d93529_2026-10-08.png` | 2026-10-08 | 9d93529 | PRG-06, PRG-07 |
| E16b | `gh run list`: historial de ejecuciones del pipeline (fuente de `data/ci_runs.json`, 18 de 19 exitosas; la falla es el PR #42 de demostración) | `evidence/E16b_gh_run_list_2026-10-08.png` | 2026-10-08 | 9d93529 | CAL-06, CAL-05 |
| E18a | **Defecto 5** reproducido con v1.0.0 sobre python-slugify: «Estimación: juicio 0 h · PERT 0.0 h» sin time_log | `evidence/E18a_otro_repo_estimacion_0h_v1.0.0_2026-10-08.png` | 2026-10-08 | 8daa56c (v1.0.0) | RNF-06, MET-R1 |
| E18b | Con la corrección: 58 pruebas, ruff limpio; python-slugify 269/274, cobertura 98.12 %, CC máx. 34 → gate BLOQUEADO, informe NO LIBERAR | `evidence/E18b_otro_repo_gate_bloqueado_2026-10-08.png` | 2026-10-08 | rama T26 | RNF-06, PRG-08 |
| E18c | Dashboard apuntando a los reportes de python-slugify (pestaña Producto) | `evidence/E18c_otro_repo_dashboard_2026-10-08.png` | 2026-10-08 | rama T26 | RNF-06 |
| E20a | Ejecución final: pytest y ruff | `evidence/E20a_pytest_ruff_2026-10-08.png` | 2026-10-08 | 748d818 | PRG-04 |
| E20b | Ejecución final: CLI, gate e informe | `evidence/E20b_cli_gate_report_2026-10-08.png` | 2026-10-08 | 748d818 | PRG-06, PRG-07 |
| E20c | Ejecución final: defectos minados (4) | `evidence/E20c_defectos_2026-10-08.png` | 2026-10-08 | 748d818 | MET-P3, MET-R1..R3, MET-J1 |
| E20d | Actions (main, 748d818): gate APROBADO y secciones 1–2 del informe con LLM | `evidence/E20d_gate_seccion_1_y_2_2026-10-08.png` | 2026-10-08 | 748d818 | PRG-01, PRG-02, CAL-02, CAL-05 |
| E20e | Actions: secciones 3–8 del informe | `evidence/E20e_informe_secciones_3_a_8_2026-10-08.png` | 2026-10-08 | 748d818 | CAL-02 |
| E20f | Actions: secciones 9–11 del informe (defectos, interpretación LLM, coherencia) | `evidence/E20f_informe_secciones_9_a_11_2026-10-08.png` | 2026-10-08 | 748d818 | MET-00, CAL-02 |
| E20g | Dashboard final: resumen y cumplimiento (40/44 al momento de la captura); sirve como E14 | `evidence/E20g_resumen_y_cumplimiento_2026-10-08.png` | 2026-10-08 | 748d818 | CAL-01, PRO-03 |
| E20h | Dashboard final: Producto | `evidence/E20h_producto_2026-10-08.png` | 2026-10-08 | 748d818 | MET-P1..P3 |
| E20i | Dashboard final: Proceso | `evidence/E20i_proceso_2026-10-08.png` | 2026-10-08 | 748d818 | MET-R1..R3 |
| E20j | Dashboard final: Proyecto | `evidence/E20j_proyecto_2026-10-08.png` | 2026-10-08 | 748d818 | MET-J1..J3 |
| E20k | Dashboard final: Estimación | `evidence/E20k_estimacion_2026-10-08.png` | 2026-10-08 | 748d818 | EST-1..4 |
| E20l | Dashboard final: AI Advisor con interpretación del LLM (fuente: llm) | `evidence/E20l_ai_advisor_2026-10-08.png` | 2026-10-08 | 748d818 | MET-00 |
| E20m | Dashboard final: AI Advisor, riesgos y acciones del LLM + verificaciones | `evidence/E20m_ai_advisor_riesgos_acciones_2026-10-08.png` | 2026-10-08 | 748d818 | MET-00 |
| E19 | **Plantilla en el CI de otro repositorio**: fork de python-slugify, job «calidad» BLOQUEADO por CC 34, informe NO LIBERAR, IA no configurada | `evidence/E19_fork_slugify_ci_bloqueado_2026-10-08.png`, `evidence/E19b_fork_slugify_actions_2026-10-08.png` | 2026-10-08 | 622d426 (fork) | RNF-06, PRG-08 |
| E13 | Reporte final en la plantilla UTCJ (PDF y DOCX) | `docs/reporte/Reporte_QualityOps_AI_Ivan_Valle.docx` y `.pdf` | 2026-10-08 | T21 | DOC-01..09, CAL-03, CAL-04, CAL-06, CAL-08 |
| E14 | Matriz de cumplimiento final | | | | CAL-01 |
| E30a | Requisitos de la laptop: Windows 11 Pro, WSL2 activo, 436 GB libres, VirtualBox instalado | `evidence/E30a_requisitos_laptop_2026-11-14.png` | 2026-11-14 | T30 | Hipervisor e hiperconvergencia |
| E30b2 | Configuración de la VM verificada y arranque | `evidence/E30b2_vm_configuracion_y_arranque_2026-11-14.png` | 2026-11-14 | T30 | Hipervisor e hiperconvergencia |
| E30b | Creación de la VM pve-qualityops con VBoxManage (infraestructura como código) | `evidence/E30b_vm_creada_vboxmanage_2026-11-14.png` | 2026-11-14 | T30 | Hipervisor e hiperconvergencia |
| E30c | Instalador de Proxmox: sin aceleración KVM (consecuencia de WSL2, D22) | `evidence/E30c_aviso_sin_aceleracion_kvm_2026-11-14.png` | 2026-11-14 | T30 | Hipervisor e hiperconvergencia |
| E30d | Red solo anfitrión con IP 192.168.56.1 y modo promiscuo allow-all | `evidence/E30d_red_solo_anfitrion_promisc_2026-11-14.png` | 2026-11-14 | T30 | Hipervisor e hiperconvergencia |
| E30e | Instalador: tarjetas fijadas nic0 (solo anfitrión) y nic1 (NAT) | `evidence/E30e_instalador_tarjetas_nic0_nic1_2026-11-14.png` | 2026-11-14 | T30 | Hipervisor e hiperconvergencia |
| E30f | Instalador: resumen (192.168.56.10/24, ext4) | `evidence/E30f_instalador_resumen_2026-11-14.png` | 2026-11-14 | T30 | Hipervisor e hiperconvergencia |
| E30g | Panel de Proxmox: nodo, almacenamientos local/local-lvm y zona de red | `evidence/E30g_panel_proxmox_2026-11-14.png` | 2026-11-14 | T30 | Hipervisor e hiperconvergencia |
| E30h | SSH a Proxmox: pveversion 9.2.2 y vmbr0 | `evidence/E30h_ssh_pveversion_2026-11-14.png` | 2026-11-14 | T30 | Hipervisor e hiperconvergencia |
| E30i2 | Repositorio sin suscripción y búsqueda de la plantilla Debian 13 | `evidence/E30i2_repositorio_gratuito_y_plantilla_2026-11-14.png` | 2026-11-14 | T30 | Hipervisor e hiperconvergencia |
| E30i | Red con NAT: ruta por defecto 10.0.3.2 y ping a internet | `evidence/E30i_red_nat_ruta_y_ping_2026-11-14.png` | 2026-11-14 | T30 | Hipervisor e hiperconvergencia |
| E30j2 | Contenedor con red, Python 3.13 y git | `evidence/E30j2_contenedor_red_python_git_2026-11-14.png` | 2026-11-14 | T30 | Hipervisor e hiperconvergencia |
| E30j | Contenedor 200 amd64 creado y en ejecución | `evidence/E30j_contenedor_amd64_creado_2026-11-14.png` | 2026-11-14 | T30 | Hipervisor e hiperconvergencia |
| E30k | Panel de Proxmox con el CT 200 qualityops-api | `evidence/E30k_panel_proxmox_ct200_2026-11-14.png` | 2026-11-14 | T30 | Hipervisor e hiperconvergencia |
| E30l | Error real: plantilla arm64, el contenedor no arrancó | `evidence/E30l_error_plantilla_arm64_2026-11-14.png` | 2026-11-14 | T30 | Hipervisor e hiperconvergencia |
| E31a | Usuario qa@pve con token y permisos mínimos (sin mostrar el secreto) | `evidence/E31a_usuario_qa_minimo_privilegio_2026-11-14.png` | 2026-11-14 | T30 | Hipervisor, seguridad (mínimo privilegio) |
| E31b2 | Certificado raíz de Proxmox copiado a infra/ | `evidence/E31b2_certificado_ca_copiado_2026-11-14.png` | 2026-11-14 | T30 | Hipervisor, seguridad (mínimo privilegio) |
| E31b | API de QualityOps desplegada como servicio systemd en el contenedor | `evidence/E31b_api_desplegada_en_contenedor_2026-11-14.png` | 2026-11-14 | T30 | Hipervisor, seguridad (mínimo privilegio) |
| E31c | Verificación de hiperconvergencia: 7/7 OK, COMUNICACIÓN VERIFICADA | `evidence/E31c_verificacion_hiperconvergencia_cli_2026-11-14.png` | 2026-11-14 | T30 | Hipervisor, seguridad (mínimo privilegio) |
| E31d | Pruebas de API y servicios contra el Proxmox real: 5 passed | `evidence/E31d_pytest_hipervisor_vivo_2026-11-14.png` | 2026-11-14 | T30 | Hipervisor, seguridad (mínimo privilegio) |
| E31e | Ciclo de vida por API: detener y arrancar el contenedor | `evidence/E31e_ciclo_de_vida_detener_iniciar_2026-11-14.png` | 2026-11-14 | T30 | Hipervisor, seguridad (mínimo privilegio) |
| E31f | Swagger UI de la API dentro del contenedor | `evidence/E31f_swagger_api_en_contenedor_2026-11-14.png` | 2026-11-14 | T30 | Hipervisor, seguridad (mínimo privilegio) |
| E31g2 | Dashboard, pestaña Hipervisor: 9/9 verificaciones en OK | `evidence/E31g2_dashboard_hipervisor_verificado_2026-11-14.png` | 2026-11-14 | T30 | Hipervisor, seguridad (mínimo privilegio) |
| E31g | Dashboard, pestaña Hipervisor: salida del comando con recuperación en 16.7 s | `evidence/E31g_dashboard_hipervisor_salida_2026-11-14.png` | 2026-11-14 | T30 | Hipervisor, seguridad (mínimo privilegio) |
| E32a2 | Pestaña Seguridad con el gate BLOQUEADO | `evidence/E32a2_seguridad_v101_bloqueado_dashboard_2026-11-14.png` | 2026-11-14 | T30 | Pruebas de seguridad |
| E32a | Seguridad de v1.0.1: Bandit 2 medios y 9 bajos, pillow 12.3.0 con 42 vulnerabilidades, gate BLOQUEADO | `evidence/E32a_seguridad_v101_bloqueado_cli_2026-11-14.png` | 2026-11-14 | T30 | Pruebas de seguridad |
| E32b2 | IA: hallazgos bajos aceptables y su justificación | `evidence/E32b2_analisis_ia_bajos_aceptables_2026-11-14.png` | 2026-11-14 | T30 | Pruebas de seguridad |
| E32b | Análisis de los hallazgos con IA (Gemini) | `evidence/E32b_analisis_ia_seguridad_2026-11-14.png` | 2026-11-14 | T30 | Pruebas de seguridad |
| E32c | Seguridad después de corregir: gate APROBADO (y 6 pruebas que dependían del entorno) | `evidence/E32c_seguridad_aprobado_y_pruebas_dependientes_del_entorno_2026-11-14.png` | 2026-11-14 | T30 | Pruebas de seguridad |
| E32d2 | Lista de Actions con el PR #49 en rojo | `evidence/E32d2_actions_pr49_rojo_2026-11-14.png` | 2026-11-14 | PR #49 | Pruebas de seguridad |
| E32d | PR #49: quality gate aprobado y gate de seguridad BLOQUEADO | `evidence/E32d_summary_pr49_gate_seguridad_bloqueado_2026-11-14.png` | 2026-11-14 | PR #49 | Pruebas de seguridad |
| E32e2 | Ejecución del PR #49 en verde | `evidence/E32e2_actions_pr49_verde_2026-11-15.png` | 2026-11-15 | PR #49 | Pruebas de seguridad |
| E32e | PR #49 con los dos gates APROBADOS (125/130, 82.49 %, CC 10) | `evidence/E32e_summary_pr49_ambos_gates_aprobados_2026-11-15.png` | 2026-11-15 | PR #49 | Pruebas de seguridad |
| E33a | Prueba manual unitaria CP-MAN-01: evaluar() con CC 11 da aprobado = False | `evidence/E33a_manual_unitaria_gate_cc11_2026-11-14.png` | 2026-11-14 | T30 | Pruebas manuales |
| E33b | Prueba manual de integración CP-MAN-02: API del contenedor y gate local dan APROBADO | `evidence/E33b_manual_integracion_api_contenedor_2026-11-14.png` | 2026-11-14 | T30 | Pruebas manuales |
| E33e | Prueba exploratoria CP-MAN-05: 4 entradas inválidas responden 422 | `evidence/E33e_manual_exploratoria_entradas_invalidas_2026-11-14.png` | 2026-11-14 | T30 | Pruebas manuales |
| E33f | Defecto 7 encontrado en prueba manual de sistema: TypeError en el dashboard | `evidence/E33f_defecto7_typeerror_dashboard_hipervisor_2026-11-14.png` | 2026-11-14 | T30 | Pruebas manuales |
| E33g | Defecto 8 encontrado en prueba manual: el servicio no volvió tras arrancar el contenedor | `evidence/E33g_defecto8_arranque_no_recupera_2026-11-14.png` | 2026-11-14 | T30 | Pruebas manuales |
| E34d | Suite automatizada completa en la laptop: 122 passed, 5 skipped; ruff limpio | `evidence/E34d_pytest_suite_completa_ruff_2026-11-14.png` | 2026-11-14 | T30 | Pruebas automatizadas |
| E35 | Reporte de pruebas, hipervisor y seguridad (versión final del autor) | `docs/reporte/RA_Reporte_Pruebas_Ivan_Valle.docx` | 2026-11-14 | T30 | Pruebas, hipervisor y seguridad |
| E36a | Primera ejecución E2E: 7/8, CP-E2E-07 falla (leía «Code») | `evidence/E36a_pytest_e2e_7_de_8_cp07_falla_2026-12-06.png` | 2026-12-06 | T35 / PR #53 | SonarQube, Selenium, informe técnico |
| E36a2 | Resumen de la primera ejecución E2E | `evidence/E36a2_pytest_e2e_resumen_cp07_falla_2026-12-06.png` | 2026-12-06 | T35 / PR #53 | SonarQube, Selenium, informe técnico |
| E36b | Suite completa antes de la corrección: 132 passed, 1 failed | `evidence/E36b_pytest_suite_132_passed_1_failed_2026-12-06.png` | 2026-12-06 | T35 / PR #53 | SonarQube, Selenium, informe técnico |
| E36c | Pruebas E2E con Selenium: 8 passed en 42.92 s | `evidence/E36c_pytest_e2e_8_passed_2026-12-06.png` | 2026-12-06 | T35 / PR #53 | SonarQube, Selenium, informe técnico |
| E36d | Defecto 9: __version__ 0.1.0 → 1.1.0 (git diff) | `evidence/E36d_defecto9_version_0.1.0_2026-12-06.png` | 2026-12-06 | T35 / PR #53 | SonarQube, Selenium, informe técnico |
| E36e | Capturas tomadas por Selenium en cada caso CP-E2E-01 a 08 | `evidence/E36e_CP-E2E-0*_2026-12-06.png` | 2026-12-06 | T35 / PR #53 | SonarQube, Selenium, informe técnico |
| E36f | Suite completa: 135 passed, 5 skipped; ruff limpio | `evidence/E36f_pytest_135_passed_ruff_2026-12-06.png` | 2026-12-06 | T35 / PR #53 | SonarQube, Selenium, informe técnico |
| E36g | Defecto 10: %(trailers) vacío en e76f43c por «Refs #30» | `evidence/E36g_defecto10_trailers_vacios_2026-12-06.png` | 2026-12-06 | T35 / PR #53 | SonarQube, Selenium, informe técnico |
| E36h | Motor, quality gate APROBADO e informe en 8c5f00f | `evidence/E36h_motor_gate_informe_2026-12-06.png` | 2026-12-06 | T35 / PR #53 | SonarQube, Selenium, informe técnico |
| E37a | PR #53 en rojo por el Quality Gate de SonarQube | `evidence/E37a_actions_pr53_sonar_rojo_2026-12-06.png` | 2026-12-06 | T35 / PR #53 | SonarQube, Selenium, informe técnico |
| E37a2 | Log: QUALITY GATE STATUS: FAILED (cobertura nueva 54.5 %) | `evidence/E37a2_actions_sonar_quality_gate_failed_2026-12-06.png` | 2026-12-06 | T35 / PR #53 | SonarQube, Selenium, informe técnico |
| E37b | Log: QUALITY GATE STATUS: PASSED (93.8 % cobertura nueva, 0 issues, 0 hotspots) | `evidence/E37b_sonar_quality_gate_pr53_2026-12-06.png` | 2026-12-06 | T35 / PR #53 | SonarQube, Selenium, informe técnico |
| E37c | PR #53 en verde: quality gate APROBADO (136/141, 85.02 %) | `evidence/E37c_actions_pr53_verde_gate_aprobado_2026-12-06.png` | 2026-12-06 | T35 / PR #53 | SonarQube, Selenium, informe técnico |
| E38 | Informe técnico de calidad y presentación ejecutiva | `docs/reporte/Informe_Tecnico_Calidad_QualityOps_Ivan_Valle.docx, .pptx` | 2026-12-06 | T35 / PR #53 | SonarQube, Selenium, informe técnico |
