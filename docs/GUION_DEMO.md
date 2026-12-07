# Guion de demostración — QualityOps AI v1.1.0

Recorrido en el mismo orden del reporte *RA_Reporte_Pruebas_Ivan_Valle* (capítulos 1 a 8). En cada punto:
**Fundamento** (la idea en una o dos frases), **Evidencia**, **Resultado esperado** y **en qué parte del reporte está**.

Duración aproximada: 20–25 minutos completo; 10 minutos si se omiten los puntos marcados como *(opcional)*.

---

## 0. Preparación (antes de presentar, unos 3 minutos)

Todo lo de esta guía se puede repetir cuantas veces se quiera: ninguna prueba deja el sistema en otro estado.

```powershell
# Encender Proxmox sin ventana (el contenedor 200 arranca solo)
& "C:\Program Files\Oracle\VirtualBox\VBoxManage.exe" startvm pve-qualityops --type headless
Start-Sleep 90

cd C:\Users\LPC\proyectos\qualityops-ai
.\.venv\Scripts\Activate.ps1

# Credenciales solo en esta sesión (no se guardan en archivos)
$env:PVE_URL = "https://192.168.56.10:8006"
$env:PVE_TOKEN_ID = "qa@pve!qualityops"
$env:PVE_CA = "infra\pve-root-ca.pem"
$env:PVE_TOKEN_SECRET = Read-Host "Secreto del token de Proxmox"
$env:QUALITYOPS_API_TOKEN = Read-Host "Token de la API del contenedor"
Clear-Host

# Comprobación: deben salir 7 líneas [OK]
python -m qualityops.hipervisor

# Abrir el dashboard DESDE ESTA MISMA VENTANA (así hereda las credenciales)
streamlit run app.py
```

Ten abiertas tres pestañas del navegador: el dashboard (`http://localhost:8501`), Proxmox
(`https://192.168.56.10:8006`) y la API del contenedor (`http://192.168.56.20:8000/docs`).

| Qué puede cambiar entre demostraciones | Qué hacer |
|---|---|
| La llave de Gemini tiene un límite diario | No ensayar el análisis con IA muchas veces el mismo día. Si sale «reglas» o error 429, el gate funciona igual |
| Se perdió el secreto del token de Proxmox | En SSH: `pveum user token remove qa@pve qualityops` y `pveum user token add qa@pve qualityops --privsep 0` |
| Se perdió el token de la API | En SSH: `pct exec 200 -- cat /etc/qualityops/api.env` |
| La verificación falla justo después de encender | La VM sigue arrancando: esperar un minuto y repetir |

---

## 1. El programa bajo prueba y teoría aplicada (capítulo 1)

**Fundamento:** «QualityOps AI es un quality gate para pipelines de CI/CD. En esta etapa le agregué una API REST, un cliente
de la API de Proxmox, un escáner de seguridad, 13 tipos de prueba y un Centro de pruebas gráfico. El programa se prueba a sí
mismo con todo lo que se ve en la clase.»

**Evidencia:** el árbol del repositorio en VS Code: `qualityops/api.py`, `hipervisor.py`, `seguridad.py`,
`centro_pruebas.py`, `tests/`, `docs/pruebas/casos.toml` e `infra/`. En el reporte, la tabla de archivos nuevos y la figura de
niveles de prueba.

---

## 2. La aplicación: Centro de pruebas sin comandos (capítulo 2)

**Fundamento:** «Todo se ejecuta desde una interfaz. Cada botón corre exactamente el mismo comando de la terminal, por eso lo que
se ve en la interfaz es reproducible.»

**Evidencia:** el dashboard con sus 9 pestañas; las tres nuevas: 🧪 Centro de pruebas, 🛡️ Seguridad y 🖥️ Hipervisor.

**Justificación:** el usuario no necesita recordar comandos (heurística de Nielsen «reconocer antes que recordar»).

---

## 3. Documentación de pruebas de software (capítulo 3)

**Fundamento:** «Cada caso tiene identificador, descripción, datos de entrada, pasos de ejecución, resultado esperado y
resultado obtenido. Son 47 casos. Los automáticos llenan solos su resultado obtenido al ejecutarse; los manuales los escribo yo
después de ejecutarlos.»

**Evidencia:**
1. `docs/pruebas/casos.toml` abierto en un caso, por ejemplo `CP-API-04`, para ver los seis componentes.
2. En el Centro de pruebas, elegir **todas** y presionar **▶ Ejecutar pruebas**.

**Resultado esperado:** **130 ejecutadas, 130 aprobadas, 0 fallidas, 0 omitidas** si el dashboard se abrió desde la ventana con
las credenciales. Si se abrió con doble clic en `QualityOps.bat`, son 125 aprobadas y 5 omitidas, que son las del hipervisor
sin credenciales. Abajo aparece la tabla de casos con la columna «obtenido» llena.

**Justificación:** el nombre de cada prueba es el identificador del caso (`CP-API-04` → `test_cp_api_04_...`), y una prueba
automática verifica que todo caso del catálogo apunte a una prueba que existe: la documentación no puede quedar
desactualizada.

---

## 4. Pruebas manuales por nivel de ejecución (capítulo 4)

**Idea general:** «Una prueba manual la ejecuta una persona siguiendo los pasos del caso y comparando con el resultado
esperado. Es más lenta, pero ve cosas que una automática no ve: de hecho, encontró dos defectos reales.»

### 4.1 Unitaria manual — CP-MAN-01

**Fundamento:** «Pruebo la unidad más pequeña, una función, aislada del resto: `evaluar()` del gate con complejidad 11.»

```powershell
python -c "from qualityops.quality_gate import evaluar, UMBRALES_POR_DEFECTO as U; m={'pruebas':{'total':58,'aprobadas':58,'fallidas':0,'errores':0},'producto':{'cobertura':{'global_pct':88.79},'complejidad':{'maximo':11}}}; r=evaluar(m,U); print('aprobado =', r['aprobado']); [print(c['cumple'], c['criterio']) for c in r['criterios']]"
```

**Resultado esperado:** `aprobado = False`; pruebas y cobertura en `True` y solo la complejidad en `False` (Figura E33a).

### 4.2 Integración manual — CP-MAN-02

**Fundamento:** «Integro dos partes que viven en máquinas distintas: la CLI de mi laptop y la API que corre en el contenedor de
Proxmox. Les doy las mismas métricas y los dictámenes deben coincidir.»

```powershell
$m = Get-Content reports\metrics.json -Raw | ConvertFrom-Json
$cuerpo = @{ pruebas = @{ total=$m.pruebas.total; aprobadas=$m.pruebas.aprobadas; fallidas=$m.pruebas.fallidas; errores=$m.pruebas.errores }; cobertura=$m.producto.cobertura.global_pct; complejidad_maxima=$m.producto.complejidad.maximo } | ConvertTo-Json
(Invoke-RestMethod -Method Post -Uri http://192.168.56.20:8000/gate -Body $cuerpo -ContentType "application/json" -Headers @{"X-API-Key"=$env:QUALITYOPS_API_TOKEN}).dictamen
python -m qualityops.quality_gate --metricas reports/metrics.json
```

**Resultado esperado:** `APROBADO` en los dos (Figura E33b).

### 4.3 Sistema manual — CP-MAN-03

**Fundamento:** «Uso el producto completo como un usuario: abrir la aplicación y ejecutar todo desde la interfaz.»

**Evidencia:** el paso 3 de esta guía (Centro de pruebas → todas). Contar que esta prueba encontró el **defecto 7**: en
Windows el dashboard mostraba un `TypeError` porque la salida del comando venía en cp1252 y no en UTF-8 (Figura E33f). Las
pruebas automáticas no lo vieron porque en Linux la salida ya es UTF-8.

### 4.4 Aceptación manual — CP-MAN-04

**Fundamento:** «El usuario comprueba sus criterios: la infraestructura y la seguridad deben quedar en verde.»

**Evidencia:** pestaña 🖥️ Hipervisor → **Verificar comunicación** (punto 7.3) y pestaña 🛡️ Seguridad → **Escanear** (punto
8.3). **Resultado esperado:** 9/9 ✅ y el gate de seguridad APROBADO. En su primera ejecución esta prueba encontró el **defecto 8**: el
contenedor no volvía tras detenerlo (Figura E33g).

### 4.5 Exploratoria manual — CP-MAN-05

**Fundamento:** «En una prueba exploratoria diseño y ejecuto a la vez, con un objetivo: buscar entradas raras que la API acepte
indebidamente.»

```powershell
$h = @{"X-API-Key" = $env:QUALITYOPS_API_TOKEN}
$p = '"pruebas":{"total":58,"aprobadas":58,"fallidas":0,"errores":0}'
foreach ($b in "{$p,`"cobertura`":-5}", "{$p,`"cobertura`":`"abc`"}", '{"cobertura":80}', "{$p,`"cobertura`":80,`"complejidad_maxima`":5,`"umbrales`":{`"complejidad_maxima`":0}}") {
  try { Invoke-RestMethod -Method Post -Uri http://192.168.56.20:8000/gate -Body $b -ContentType "application/json" -Headers $h | Out-Null; "200 INESPERADO -> $b" }
  catch { "$($_.Exception.Response.StatusCode.value__) -> $b" }
}
```

**Resultado esperado:** cuatro líneas `422` (Figura E33e). También se puede explorar a mano en `http://192.168.56.20:8000/docs`.

---

## 5. Pruebas automatizadas (capítulo 5)

**Idea general:** «Son código que ejecuta el programa y compara con lo esperado. Corren en segundos y en cada Pull Request.
Cada una está etiquetada con su tipo, así que puedo ejecutar un tipo a la vez.»

**Cómo mostrar cada tipo:** en el Centro de pruebas, elegir el tipo y ejecutar, o en la terminal `python -m pytest -m <tipo> -v`.

| Tipo | Pruebas | Fundamento (una frase) | Ejemplo a señalar |
|---|---|---|---|
| `unitaria` | 39 | Una función aislada con entradas conocidas | CP-UNI-01: el gate bloquea con CC alta |
| `componente` | 24 | Un módulo completo por su interfaz, con sus dependencias simuladas | CP-HV-02: el cliente de Proxmox contra un Proxmox **simulado** |
| `sistema` | 3 | El producto completo de punta a punta | CP-SIS-01: métricas → gate → informe sobre un proyecto real |
| `aceptacion` | 4 | Criterios del usuario en formato Dado / Cuando / Entonces | CP-ACE-01: un cambio con CC 11 se bloquea |
| `exploratoria` | 2 | Hypothesis genera cientos de entradas al azar buscando un contraejemplo | CP-EXP-01: 300 combinaciones, el dictamen siempre es la regla |
| `usabilidad` | 5 | Heurísticas de Nielsen comprobables con el banco de pruebas de Streamlit | CP-USA-03: el dashboard carga en menos de 5 s |

**Justificación del simulado:** «Para probar el componente sin depender de la VM, uso un Proxmox simulado que responde con las
mismas rutas y formato. Las pruebas contra el Proxmox real son las de tipo `hipervisor`, en el capítulo 7.»

---

## 6. Técnicas de prueba (capítulo 6)

| Técnica | Pruebas | Fundamento | Evidencia (`python -m pytest -m <tipo> -v`) |
|---|---|---|---|
| `funcional` | 18 | Qué hace el sistema contra su especificación (caja negra). **Particiones de equivalencia** y **valores límite** | CP-FUN-01: 74.99 bloquea, 75 y 75.01 aprueban |
| `no_funcional` | 2 | Cómo se comporta: rendimiento | CP-NF-01: el gate evalúa en < 1 ms; CP-NF-02: la API responde en < 100 ms |
| `humo` | 9 | Lo esencial arranca antes de probar a fondo | Importa los 7 módulos, la CLI responde a `--help`, la API a /salud |
| `interfaz` | 8 | El contrato entre componentes | CP-API-02: campos de la respuesta de /gate; CP-API-06: 404 que orienta |

**Tip:** `python -m pytest -m humo -v` termina en 1–2 s; es buen arranque de la demostración.

---

## 7. Pruebas de API y servicios con hipervisor e hiperconvergencia (capítulo 7)

### 7.1 Conceptos (Fundamento)

- **Hipervisor:** software que crea y ejecuta máquinas virtuales repartiendo el CPU, la memoria, el disco y la red del equipo
  físico.
- **Tipo 2 (alojado):** corre sobre un sistema operativo → **VirtualBox** sobre Windows.
- **Tipo 1 (nativo):** corre directo sobre el hardware → **Proxmox VE** (Linux + KVM). Aquí está dentro de una VM de VirtualBox.
- **Contenedor LXC:** comparte el kernel del host, arranca en segundos y usa menos recursos que una VM.
- **Hiperconvergencia (HCI):** **cómputo, almacenamiento y red** virtualizados en los mismos nodos y administrados desde **un
  solo plano de control**. En Proxmox ese plano de control es su **API REST** (`https://192.168.56.10:8006/api2/json`).
- **Prueba de API:** llamar a los endpoints y verificar códigos, contrato y datos. **Prueba de servicio:** verificar un
  servicio desplegado en su entorno real, a través de la red.

**Limitación real y su solución:** «Mi laptop tiene WSL2, que ocupa la virtualización por hardware. Por eso Proxmox avisa que
no puede acelerar máquinas KVM (Figura E30c), y la carga la puse en un contenedor LXC, que no la necesita. Además es la carga
más común en una HCI.»

### 7.2 Evidencia de la infraestructura

1. **Diagrama de arquitectura** del reporte: laptop (.1) → VirtualBox → Proxmox (.10) → contenedor 200 (.20) → API (:8000).
2. **Proxmox web** (`https://192.168.56.10:8006`): bajo el nodo `pve`, el contenedor **200 (qualityops-api)**, los
   almacenamientos **local** y **local-lvm** y la zona **localnetwork**. Decir: «Estos son los tres pilares: cómputo (nodo y
   contenedor), almacenamiento (local, local-lvm) y red (vmbr0)».
3. **Infraestructura como código:** `infra/crear_vm.ps1`, `infra/configurar_proxmox.sh` e `infra/desplegar_api.sh`. «Toda la
   infraestructura se puede recrear con estos scripts.»
4. **Seguridad del acceso:** usuario `qa@pve` con mínimo privilegio (solo lectura en todo y encender/apagar solo el CT 200),
   token de API en lugar de contraseña y TLS validado con el certificado raíz de Proxmox.

### 7.3 Verificar la comunicación hipervisor ↔ servicio

```powershell
python -m qualityops.hipervisor
```

**Fundamento mientras corre (las 7 verificaciones):**

1. API de Proxmox accesible con TLS validado.
2. **Cómputo:** el nodo está en línea, con su CPU y memoria.
3. **Almacenamiento:** los pools están activos, con su espacio usado.
4. El contenedor 200 está `running`.
5. **Red:** la IP que el hipervisor le asignó (`192.168.56.20`).
6. **Servicio:** la API de QualityOps responde en **esa** IP.
7. **Comunicación:** el nombre del equipo que respondió (`qualityops-api`) es el mismo que Proxmox tiene registrado. «Así
   compruebo que el servicio que me contesta es exactamente el contenedor que el hipervisor administra.»

**Resultado esperado:** `COMUNICACIÓN VERIFICADA` (Figura E31c).

```powershell
python -m pytest -m hipervisor -v          # 5 passed: CP-HV-10 a CP-HV-14 (Figura E31d)
python -m qualityops.hipervisor --detener  # ciclo de vida, 20-40 s (Figura E31e)
```

**Fundamento del ciclo de vida:** «Por la API, Proxmox detiene el contenedor y el servicio deja de responder; luego lo arranca y
el servicio vuelve. Se reporta el tiempo de recuperación, unos 17 s.» Lo mismo con un clic en la pestaña 🖥️ Hipervisor, con la
casilla marcada (Figura E31g2).

**Si preguntan por qué no corre en GitHub Actions:** «El pipeline no tiene acceso a mi red privada 192.168.56.0/24; por eso esas
5 pruebas se omiten en el CI y se ejecutan en la laptop, y los componentes se prueban en el CI con el Proxmox simulado.»

---

## 8. Pruebas de seguridad (capítulo 8)

### 8.1 Fundamento

- **SAST** con Bandit: patrones inseguros en el código.
- **SCA** con pip-audit: dependencias con vulnerabilidades publicadas (CVE).
- **Secretos** con detect-secrets: llaves o tokens escritos en archivos.
- **Pruebas de seguridad de la API:** validación de entradas, token, encabezados y métodos (`python -m pytest -m seguridad -v`,
  14 pruebas).
- **Política del gate:** bloquea por hallazgo medio o alto, por dependencia vulnerable o por secreto. «La IA prioriza y propone
  correcciones, pero no decide; además verifico que no cite identificadores que los escáneres no encontraron.»

### 8.2 Mostrar la detección, repetible sin romper nada

Se escanea la versión liberada **v1.0.1** en una carpeta aparte (un *worktree* de Git):

```powershell
git worktree add ..\qo-v101 v1.0.1
python -m qualityops.seguridad --repo ..\qo-v101 --sin-ia
```

**Resultado esperado:** Bandit **2 MEDIUM** (B310, B314) y bajos; pip-audit **pillow 12.3.0** con vulnerabilidades; **BLOQUEADO**
(Figura E32a).

### 8.3 Mostrar la resolución

```powershell
python -m qualityops.seguridad --repo .
```

O en la pestaña 🛡️ Seguridad, con la casilla de IA marcada. **Resultado esperado:** sin hallazgos, sin vulnerabilidades, 0 secretos,
**APROBADO** (Figura E32c). Explicar con la tabla del reporte qué se corrigió:

- `defusedxml` contra XXE (B314);
- solo `https://` para la llave de Gemini (B310). La IA sugería permitir `http://` y se rechazó, porque la llave viajaría sin
  cifrar;
- `git` con ruta absoluta (B607);
- pillow 13.0.0.

Al terminar, borrar la carpeta temporal:

```powershell
git worktree remove ..\qo-v101
```

### 8.4 En el pipeline (DevSecOps)

**Evidencia:** el PR #49 en GitHub (`gh pr view 49 --web`) → pestaña *Checks*:

- primera ejecución en **rojo** solo por el gate de seguridad (Figura E32d);
- última en **verde**, con los dos gates aprobados (Figura E32e).

**Fundamento:** «La vulnerabilidad se detiene antes de llegar a main. Las correcciones se subieron en commits separados para que
la minería de defectos registre cada una.»

*(Opcional) Demostración en vivo del bloqueo:* el bloc de comandos del PR de demostración (rama `demo-bloqueado` con una función
de CC 11), cerrando el PR al final sin integrarlo.

---

## 9. Cierre (30 segundos)

«Las pruebas confirmaron que el programa funciona y además encontraron tres defectos reales (BOM, codificación en Windows y el
arranque del contenedor) y una debilidad en las propias pruebas: dependían de las variables de la sesión. Todo quedó corregido
con una prueba de regresión, versión v1.1.0, y documentado en el tablero, el changelog y la bitácora.»

---

## Preguntas probables

| Pregunta | Respuesta corta |
|---|---|
| ¿Por qué Proxmox y no solo VirtualBox? | VirtualBox es solo un hipervisor. Proxmox además une cómputo, almacenamiento y red con una sola API: es una plataforma de hiperconvergencia |
| ¿Es hiperconvergencia con un solo nodo? | Sí en su forma mínima: los tres recursos están en el mismo nodo y se administran desde un plano de control. Escalar sería agregar nodos al clúster (y Ceph para el almacenamiento distribuido) con la misma API |
| ¿Por qué contenedor y no VM? | WSL2 impide la virtualización anidada; LXC no la necesita y es más ligero |
| ¿Cómo sabes que el servicio está en el contenedor y no en tu laptop? | La verificación 7: el hostname del servicio es el que Proxmox registra; y al detener el contenedor por API, el servicio deja de responder |
| ¿Por qué no `verify=False` con el certificado de Proxmox? | Expondría el token a un intermediario; se valida con la CA del nodo |
| ¿La IA decide algo? | No. Los dictámenes los dan reglas fijas; la IA interpreta y propone, y se verifica que no invente datos |
| ¿Qué tan repetible es? | Totalmente: ninguna prueba deja el sistema en otro estado; el ciclo de vida vuelve a arrancar el contenedor |
