# uso: bash final.sh <cobertura_despues> <Cumple|No cumple>
set -e
COB="$1"; EST="$2"
python3 - "$COB" "$EST" <<'PY'
import json,sys
cob,est=sys.argv[1],sys.argv[2]
ok = est=="Cumple"
S=json.load(open('sonar.json',encoding='utf-8'))
dict_go = ("GO: se recomienda liberar la versión 1.2.0. Los cuatro gates (QualityOps, seguridad, Selenium y SonarQube) están en verde después de las correcciones; los riesgos residuales son medios o bajos y tienen acción asignada." if ok else
           "NO-GO condicionado: los gates propios y Selenium están en verde, pero el Quality Gate de SonarQube sigue sin cumplirse. La versión no se libera hasta que la cobertura del código nuevo llegue al 80 %.")
txt = json.dumps(S,ensure_ascii=False)
txt = txt.replace("DESPUES_COB",cob).replace("DESPUES_EST",est).replace("DICTAMEN_TEXTO",dict_go)
txt = txt.replace("DESPUES_TEXTO", f"Segundo análisis del PR #53 con la prueba CP-USA-04: el escáner reporta QUALITY GATE STATUS: PASSED y EXECUTION SUCCESS. Según el comentario de SonarQube en el PR: cobertura del código nuevo {cob}, 0 issues nuevos, 0 security hotspots y 0.0 % de duplicación. Es el «después» de la corrección.")
txt = txt.replace("DICTAMEN_CONCLUSION", ("Por eso el dictamen es GO: la versión 1.2.0 puede integrarse y etiquetarse. Se libera con condiciones de seguimiento, no de bloqueo." if ok else "Por eso el dictamen es NO-GO condicionado: falta que el Quality Gate de SonarQube quede en verde."))
S=json.loads(txt)
S["dictamen_tabla"][3]=["Quality Gate SonarQube",f"54.5 % → {cob} de cobertura en código nuevo", est]
json.dump(S,open('sonar_final.json','w',encoding='utf-8'),ensure_ascii=False)
PY
python3 datos.py sonar_final.json >/dev/null
python3 construir.py /mnt/user-data/uploads/qualityops-ai/docs/reporte/RA_Reporte_Pruebas_Ivan_Valle.docx /tmp/repL /tmp/grafL /tmp/ev datos.json /tmp/out/Informe_Tecnico_Calidad_QualityOps_Ivan_Valle.docx
