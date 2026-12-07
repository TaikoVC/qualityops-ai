// Presentación ejecutiva del informe técnico de calidad (T35). Uso: node deck.js datos_deck.json salida.pptx
const pptxgen = require("pptxgenjs");
const fs = require("fs");
const D = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.33 x 7.5
pres.title = "QualityOps AI - Informe técnico de calidad";
const NAVY = "1F3864", GREEN = "2E8B57", ICE = "A9DDE6", INK = "1A1A1A", MUTED = "5A6270", RED = "C0392B", AMBER = "B9770E";
const BG = "262626", BEIGE = "E8E0CC", PINK = "EBA9A9", MINT = "A8E6C3", SKY = "A9DDE6", SAND = "D9CFB6", LIGHT = "D6D6D6";
const PAST = { [GREEN]: MINT, [RED]: PINK, [AMBER]: SAND, [NAVY]: SKY };
const HF = "Arial", BF = "Arial";
const W = 13.33;

function title(s, t, sub) {
  s.addText(t, { x: 0.6, y: 0.4, w: W - 1.2, h: 0.8, fontFace: HF, fontSize: 34, bold: true, color: BEIGE, margin: 0, isTextBox: true });
  if (sub) s.addText(sub, { x: 0.6, y: 1.15, w: W - 1.2, h: 0.45, fontFace: BF, fontSize: 15, color: LIGHT, margin: 0, isTextBox: true });
}
function foot(s, n) {
  s.addText(`QualityOps AI · Informe técnico de calidad · ${n}`, { x: 0.6, y: 7.0, w: 8, h: 0.3, fontFace: BF, fontSize: 10, color: "8A8A8A", margin: 0, isTextBox: true });
}
function tile(s, x, y, w, big, label, color) {
  const f = PAST[color || NAVY] || SKY;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h: 1.7, fill: { color: f }, line: { color: f }, rectRadius: 0.15 });
  s.addText(big, { x: x + 0.2, y: y + 0.15, w: w - 0.4, h: 0.85, fontFace: HF, fontSize: 36, bold: true, color: INK, margin: 0, isTextBox: true });
  s.addText(label, { x: x + 0.2, y: y + 1.0, w: w - 0.4, h: 0.6, fontFace: BF, fontSize: 13, color: INK, margin: 0, valign: "top", isTextBox: true });
}
function badge(s, x, y, txt, color) {
  const f = PAST[color] || color;
  s.addShape(pres.shapes.OVAL, { x, y, w: 0.5, h: 0.5, fill: { color: f } , line: { color: f } });
  s.addText(txt, { x, y, w: 0.5, h: 0.5, fontFace: BF, fontSize: 14, bold: true, color: INK, align: "center", valign: "middle", margin: 0, isTextBox: true });
}
function rows(s, x, y, w, items, size) {
  items.forEach((it, i) => {
    badge(s, x, y + i * 0.95, String(i + 1), it[2] || NAVY);
    s.addText([{ text: it[0], options: { bold: true, breakLine: true } }, { text: it[1], options: { color: LIGHT } }],
      { x: x + 0.7, y: y + i * 0.95 - 0.05, w: w - 0.7, h: 0.85, fontFace: BF, fontSize: size || 14, color: "FFFFFF", margin: 0, valign: "top", isTextBox: true });
  });
}
function img(s, file, x, y, w, h) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: x - 0.1, y: y - 0.1, w: w + 0.2, h: h + 0.2, fill: { color: "F4EFE3" }, line: { color: "F4EFE3" }, rectRadius: 0.15 });
  if (fs.existsSync(file)) s.addImage({ path: file, x, y, w, h, sizing: { type: "contain", w, h } });
}

// 1. Portada
let s = pres.addSlide(); s.background = { color: BG };
s.addText("QualityOps AI", { x: 0.8, y: 1.6, w: 11, h: 1.0, fontFace: HF, fontSize: 54, bold: true, color: BEIGE, margin: 0, isTextBox: true });
s.addText("Informe técnico de calidad de software", { x: 0.8, y: 2.6, w: 11, h: 0.7, fontFace: HF, fontSize: 28, color: PINK, margin: 0, isTextBox: true });
s.addText([{ text: "Estándares y Métricas para el Desarrollo de Software", options: { breakLine: true } },
  { text: "Prof. Francisco Javier Elizondo Luna", options: { breakLine: true } },
  { text: "Ivan Valle Cortes · 24110751 · DSM51 · 6 de diciembre de 2026" }],
  { x: 0.8, y: 4.3, w: 11, h: 1.3, fontFace: BF, fontSize: 16, color: "FFFFFF", margin: 0, isTextBox: true, paraSpaceAfter: 4 });
// logo provisional: escudo con check y barras de métricas
s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 9.3, y: 1.4, w: 3.2, h: 3.2, fill: { color: PINK }, line: { color: PINK }, rectRadius: 0.4 });
[[1.0, MINT], [1.6, SKY], [2.2, SAND]].forEach(([h, c], i) => s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 9.75 + i * 0.75, y: 4.1 - h, w: 0.55, h, fill: { color: c }, line: { color: BG, width: 2 }, rectRadius: 0.08 }));
s.addShape(pres.shapes.OVAL, { x: 11.35, y: 1.65, w: 0.95, h: 0.95, fill: { color: BG }, line: { color: BG } });
s.addText("✓", { x: 11.35, y: 1.65, w: 0.95, h: 0.95, fontFace: BF, fontSize: 32, bold: true, color: MINT, align: "center", valign: "middle", margin: 0, isTextBox: true });
s.addText("QO", { x: 9.6, y: 1.6, w: 1.8, h: 0.9, fontFace: HF, fontSize: 34, bold: true, color: BG, margin: 0, isTextBox: true });
s.addNotes("Presento el informe técnico de calidad de QualityOps AI: qué se evaluó, cómo, qué resultó y si se puede liberar.");

// Índice
s = pres.addSlide(); s.background = { color: BG }; title(s, "Contenido", "Lo que verán en 10 minutos");
[["01", "Dictamen", PINK], ["02", "Alcance y estándares", SKY], ["03", "Pipeline: bloquea y aprueba", MINT], ["04", "SonarQube: antes y después", SAND],
 ["05", "Selenium E2E", SKY], ["06", "Métricas clave", MINT], ["07", "Defectos y riesgos", PINK], ["08", "Conclusiones", SAND]].forEach((it, i) => {
  const x = 0.6 + (i % 4) * 3.1, y = 2.0 + Math.floor(i / 4) * 2.3;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 2.8, h: 1.9, fill: { color: it[2] }, line: { color: it[2] }, rectRadius: 0.15 });
  s.addText([{ text: it[0], options: { fontSize: 30, bold: true, breakLine: true } }, { text: it[1], options: { fontSize: 16, bold: true } }],
    { x: x + 0.2, y: y + 0.15, w: 2.4, h: 1.6, fontFace: BF, color: INK, margin: 0, valign: "top", isTextBox: true });
});

// 2. Dictamen
s = pres.addSlide(); s.background = { color: BG }; title(s, D.dictamen_titulo, D.dictamen_sub);
tile(s, 0.6, 1.9, 2.9, "135/140", "pruebas aprobadas, 0 fallidas", GREEN);
tile(s, 3.7, 1.9, 2.9, "82.61 %", "cobertura (umbral 75 %)", GREEN);
tile(s, 6.8, 1.9, 2.9, "8/8", "casos E2E con Selenium", GREEN);
tile(s, 9.9, 1.9, 2.8, D.sonar_tile, "Sonar: cobertura nueva (54.5 % antes)", D.sonar_ok ? GREEN : RED);
rows(s, 0.6, 4.2, 12.1, [
  ["Gates propios en verde", "Quality gate APROBADO y gate de seguridad sin hallazgos que bloqueen", GREEN],
  ["La revisión encontró 2 defectos reales y se corrigieron", "Versión falsa en la API (9) y severidades perdidas en la minería de defectos (10)", NAVY],
  [D.cond_titulo, D.cond_texto, D.sonar_ok ? GREEN : RED]], 15);
foot(s, 2);
s.addNotes("La respuesta corta primero. Todo lo que mide QualityOps está en verde; la condición pendiente es el Quality Gate de SonarQube.");

// 3. Alcance y estándares
s = pres.addSlide(); s.background = { color: BG }; title(s, "Qué se evaluó y contra qué", "Versión 1.1.0 + T35 · commit 8c5f00f · laptop Windows 11 y GitHub Actions");
s.addTable([
  [{ text: "Alcance", options: { bold: true, color: "FFFFFF", fill: { color: SAND } } }, { text: "", options: { fill: { color: SAND } } }],
  ["Código de producto", "20 archivos · 1.699 KLOC"], ["Interfaces", "CLI, API REST, dashboard, pipeline CI/CD"],
  ["Pruebas", "140 automatizadas · 14 tipos · 8 E2E"], ["Herramientas", "SonarQube Cloud, Selenium, pytest, Bandit, radon"]],
  { x: 0.6, y: 1.9, w: 5.8, colW: [2.2, 3.6], fontFace: BF, fontSize: 14, color: INK, border: { type: "solid", pt: 0.5, color: "3A3A3A" }, fill: { color: "F4EFE3" }, rowH: 0.55 });
const std = [["ISO/IEC 25010", "modelo de calidad"], ["ISO/IEC 25040", "proceso de evaluación (sucesor de 14598)"], ["ISO/IEC/IEEE 29119-3", "documentación de pruebas"], ["CMMI-DEV v3.0", "VV, PR, PQA y MPM"]];
std.forEach((t, i) => {
  const y = 1.9 + i * 1.1;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 7.0, y, w: 5.7, h: 0.9, fill: { color: [SKY, MINT, SAND, PINK][i] }, line: { color: [SKY, MINT, SAND, PINK][i] }, rectRadius: 0.15 });
  s.addText([{ text: t[0], options: { bold: true, color: INK, breakLine: true } }, { text: t[1], options: { color: "333333" } }],
    { x: 7.25, y: y + 0.05, w: 5.3, h: 0.8, fontFace: BF, fontSize: 15, margin: 0, isTextBox: true });
});
foot(s, 3);

// 4. Pipeline
s = pres.addSlide(); s.background = { color: BG }; title(s, "Cada Pull Request pasa por 8 controles", "Rosa = control que bloquea el merge si falla");
const pasos = [["ruff", "estilo y errores", true], ["pytest + métricas", "cobertura, CC, defectos", false], ["Quality gate", "fallas, 75 %, CC 10", true], ["Seguridad", "Bandit, pip-audit, secretos", true],
  ["Informe IA", "ISO 29119-3 + Gemini", false], ["Cobertura XML", "para Sonar", false], ["SonarQube Cloud", "Quality Gate de Sonar", true], ["Artefacto", "reportes-calidad", false]];
pasos.forEach((p, i) => {
  const x = 0.6 + (i % 4) * 3.1, y = 2.0 + Math.floor(i / 4) * 2.3;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 2.8, h: 1.8, fill: { color: p[2] ? PINK : SKY }, line: { color: p[2] ? PINK : SKY }, rectRadius: 0.12 });
  s.addText([{ text: `${i + 1}. ${p[0]}`, options: { bold: true, breakLine: true, fontSize: 17 } }, { text: p[1] + (p[2] ? "\n🔒 bloquea el merge" : ""), options: { fontSize: 13 } }],
    { x: x + 0.2, y: y + 0.15, w: 2.4, h: 1.5, fontFace: BF, color: INK, margin: 0, valign: "top", isTextBox: true });
});
foot(s, 4);

// 5. SonarQube: bloquea y luego aprueba
s = pres.addSlide(); s.background = { color: BG }; title(s, "SonarQube: bloquea, se corrige y aprueba", "Mismo Pull Request #53, dos ejecuciones del pipeline");
[[0.6, PINK, "✗ ANTES · Quality Gate FAILED", "Cobertura nueva 54.5 % (mín. 80 %) → merge bloqueado", "/tmp/ev/E37a2_actions_sonar_quality_gate_failed_2026-12-06.png"],
 [6.85, MINT, "✓ DESPUÉS · Quality Gate PASSED", "93.8 % cobertura nueva · 0 issues · 0 hotspots → merge permitido", "/tmp/ev/E37b_sonar_quality_gate_pr53_2026-12-06.png"]].forEach(([x, c, t1, t2, f]) => {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.75, w: 5.9, h: 1.05, fill: { color: c }, line: { color: c }, rectRadius: 0.12 });
  s.addText([{ text: t1, options: { bold: true, fontSize: 18, breakLine: true } }, { text: t2, options: { fontSize: 13 } }], { x: x + 0.2, y: 1.8, w: 5.5, h: 0.95, fontFace: BF, color: INK, margin: 0, valign: "middle", isTextBox: true });
  img(s, f, x + 0.1, 3.05, 5.7, 3.6);
});
foot(s, 5);

// 6. Selenium
s = pres.addSlide(); s.background = { color: BG }; title(s, "Selenium usa el producto como una persona", "8 casos E2E en Chrome headless · patrón Page Object · 8/8 aprobados en 42.9 s");
img(s, D.sel_img, 0.6, 1.8, 7.4, 4.9);
rows(s, 8.4, 2.0, 4.4, [["Dashboard y API reales", "streamlit y uvicorn en puertos libres", NAVY], ["Flujo completo", "elegir «humo», ejecutar y ver resultados", NAVY],
  ["Encontró un defecto", "CP-E2E-07 leía «Code» en vez de 200; se corrigió", AMBER], ["Evidencia automática", "cada caso guarda su captura", GREEN]], 13);
foot(s, 6);

// 7. Métricas
s = pres.addSlide(); s.background = { color: BG }; title(s, "Métricas clave contra su umbral", "Valores del motor en la laptop (commit 8c5f00f)");
const hdr = (t) => ({ text: t, options: { bold: true, color: "FFFFFF", fill: { color: SAND } } });
const ok = (t, c) => ({ text: t, options: { bold: true, color: c } });
s.addTable([[hdr("Métrica"), hdr("Valor"), hdr("Umbral"), hdr("Estado")],
  ["Cobertura de código", "82.61 %", "≥ 75 %", ok("Cumple", GREEN)],
  ["Complejidad ciclomática máx.", "10 (prom. 3.59)", "≤ 10", ok("Cumple", GREEN)],
  ["Pruebas sin fallas", "135/135 ejecutadas", "0 fallas", ok("Cumple", GREEN)],
  ["MTTR (mediana)", "0.11 h (n = 8)", "≤ 24 h", ok("Cumple", GREEN)],
  ["Densidad de defectos", "5.89 def/KLOC (10 / 1.699)", "informativa", "—"],
  ["MTTD (mediana / promedio)", "10.05 h / 489.34 h", "informativa", "—"],
  ["Eficacia de pruebas", "80 % antes de producción", "informativa", "—"],
  ["Quality Gate SonarQube", D.sonar_tile, "aprobado", ok(D.sonar_ok ? "Cumple" : "No cumple", D.sonar_ok ? GREEN : RED)]],
  { x: 0.6, y: 1.8, w: 12.1, colW: [3.6, 3.7, 2.4, 2.4], fontFace: BF, fontSize: 15, color: INK, border: { type: "solid", pt: 0.5, color: "3A3A3A" }, fill: { color: "F4EFE3" }, rowH: 0.55 });
foot(s, 7);

// 8. Defectos
s = pres.addSlide(); s.background = { color: BG }; title(s, "La evaluación encontró defectos reales", "10 defectos en el historial; 2 nuevos en esta evaluación, ya corregidos");
s.addChart(pres.charts.BAR, [{ name: "Defectos", labels: ["Revisión", "Pruebas", "Producción"], values: [4, 4, 2] }],
  { x: 0.6, y: 1.9, w: 5.6, h: 4.6, barDir: "bar", chartColors: [PINK], dataLabelColor: "FFFFFF", catAxisLabelColor: "FFFFFF", titleColor: BEIGE, showValue: true, dataLabelPosition: "outEnd", dataLabelFontSize: 14,
    showTitle: true, title: "Defectos por fase de detección (n = 10)", titleFontSize: 14, titleFontFace: "+mn-lt", catAxisLabelFontFace: "+mn-lt", valAxisHidden: true,
    valGridLine: { style: "none" }, catGridLine: { style: "none" }, catAxisLabelFontSize: 14, showLegend: false, catAxisOrientation: "maxMin" });
rows(s, 6.7, 2.0, 6.0, [["Defecto 9 · menor", "La API reportaba la versión 0.1.0 en lugar de 1.1.0", AMBER],
  ["Defecto 10 · mayor", "«Refs #30» sin dos puntos anulaba los trailers: 4 defectos sin severidad", RED],
  ["Corrección con regresión", "cada defecto tiene su prueba y su commit fix(...)", GREEN]], 15);
foot(s, 8);

// 9. Riesgos y acciones
s = pres.addSlide(); s.background = { color: BG }; title(s, "Riesgos residuales y acciones priorizadas", "Probabilidad × impacto · responsable: Ivan Valle");
s.addTable([[hdr("Prioridad"), hdr("Acción"), hdr("Riesgo que reduce")],
  ...D.acciones.map(a => [ok(a[0], a[0] === "Alta" ? RED : a[0] === "Media" ? AMBER : MUTED), a[1], a[2]])],
  { x: 0.6, y: 1.8, w: 12.1, colW: [1.6, 6.0, 4.5], fontFace: BF, fontSize: 14, color: INK, border: { type: "solid", pt: 0.5, color: "3A3A3A" }, fill: { color: "F4EFE3" }, rowH: 0.6 });
foot(s, 9);

// Conclusiones
s = pres.addSlide(); s.background = { color: BG }; title(s, "Conclusiones", "Lo que hay que llevarse");
rows(s, 0.6, 1.9, 12.1, [["Calidad comprobada con datos reales", "135/140 pruebas sin fallas, 82.61 % de cobertura, complejidad ≤ 10", GREEN],
  ["Los gates sí previenen", "SonarQube bloqueó el PR con 54.5 % y aprobó con 93.8 % tras agregar la prueba", NAVY],
  ["Selenium valida lo que ve el usuario", "8/8 flujos en navegador real, con captura automática", NAVY],
  ["La revisión encontró y corrigió 2 defectos", "versión falsa en la API y trailers perdidos en la minería", AMBER],
  ["Siguiente paso", "probar el hipervisor antes del tag v1.2.0 y ampliar E2E", RED]], 17);
foot(s, 10);

// 10. Cierre
s = pres.addSlide(); s.background = { color: BG };
s.addText("Dictamen", { x: 0.8, y: 1.0, w: 11, h: 0.6, fontFace: BF, fontSize: 18, color: PINK, margin: 0, isTextBox: true });
s.addText(D.cierre_titulo, { x: 0.8, y: 1.6, w: 11.7, h: 1.3, fontFace: HF, fontSize: 40, bold: true, color: MINT, margin: 0, isTextBox: true });
s.addText(D.cierre_texto, { x: 0.8, y: 3.2, w: 11.5, h: 2.5, fontFace: BF, fontSize: 18, color: "FFFFFF", margin: 0, valign: "top", isTextBox: true });
s.addText("github.com/TaikoVC/qualityops-ai", { x: 0.8, y: 6.4, w: 8, h: 0.4, fontFace: BF, fontSize: 14, color: PINK, margin: 0, isTextBox: true });

pres.writeFile({ fileName: process.argv[3] }).then(() => console.log("ok"));
