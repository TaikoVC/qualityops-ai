# ruff: noqa: SIM115  (script de documentación: lee y escribe un JSON)
import json
import sys

cob,est=sys.argv[1],sys.argv[2]; ok=est=="Cumple"
D={"dictamen_titulo": "Dictamen: GO para liberar la versión 1.2.0" if ok else "Dictamen: NO-GO condicionado",
"dictamen_sub":"Todo lo que mide QualityOps AI está en verde; SonarQube bloqueó primero y se corrigió" if ok else "Gates propios en verde; falta el Quality Gate de SonarQube",
"sonar_tile": f"54.5→{cob.replace(' %','%')}", "sonar_ok": ok,
"cond_titulo":"SonarQube: bloqueó y luego aprobó" if ok else "SonarQube: Quality Gate pendiente",
"cond_texto":f"Cobertura del código nuevo 54.5 % → {cob} con la prueba CP-USA-04 (mínimo 80 %)",
"sonar_titulo":"SonarQube Cloud bloqueó el primer Pull Request",
"sonar_sub":"Una sola condición falló: cobertura del código nuevo 54.5 % (mínimo 80 %)",
"sonar_img":"/tmp/ev/E37a2_actions_sonar_quality_gate_failed_2026-12-06.png",
"sonar_puntos":[["Análisis en cada PR","sonarqube-scan-action@v8 con token como secreto","1F3864"],["Fiabilidad, seguridad, duplicación","sin fallas en el código nuevo","2E8B57"],["Cobertura nueva 54.5 %","vistas.py sin prueba con resultados guardados","C0392B"],[f"Después: {cob}",f"prueba CP-USA-04; Quality Gate {'aprobado' if ok else 'pendiente'}","2E8B57" if ok else "C0392B"]],
"sel_img":"/tmp/ev/E36e_CP-E2E-05_centro_pruebas_humo_2026-12-06.png",
"acciones":[["Alta","Ejecutar las pruebas del hipervisor antes de etiquetar v1.2.0","Proxmox fuera del CI"],["Alta","Mantener el Quality Gate de Sonar en verde en cada PR","Regresiones en código nuevo"],["Media","Casos E2E para las pestañas Seguridad e Hipervisor","Cobertura baja de las vistas"],["Media","Servir Swagger UI sin CDN","Falla de CP-E2E-06/07 si cae el CDN"],["Baja","Revisar avisos de obsolescencia de FastAPI","Dependencias"]],
"cierre_titulo":"GO · versión 1.2.0 lista para integrarse" if ok else "NO-GO condicionado",
"cierre_texto":"Cuatro gates en verde (QualityOps, seguridad, Selenium y SonarQube). Dos defectos reales encontrados y corregidos con prueba de regresión. Los riesgos que quedan son medios o bajos y tienen acción asignada." if ok else "Los gates propios y Selenium están en verde. La liberación espera a que el Quality Gate de SonarQube cumpla el 80 % de cobertura en código nuevo."}
json.dump(D,open("deck_data.json","w",encoding="utf-8"),ensure_ascii=False)
