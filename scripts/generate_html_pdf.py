#!/usr/bin/env python3
# =============================================================================
# scripts/generate_html_pdf.py
# Generador de la Guía de Entrevista Técnica Spring Boot para Software Architect
# Compila HTML5 profesional a PDF A4 con índice interno clicable, marcadores
# jerárquicos de panel lateral (Document Outlines) y sangría preservada vía pypdf.
# =============================================================================
import os
import re
import sys
import shutil
import subprocess

WORKSPACE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DOCS_DIR = os.path.join(WORKSPACE_DIR, "docs")
HTML_PATH = os.path.join(DOCS_DIR, "spring-boot-architect-interview-workbook.html")
PDF_PATH = os.path.join(WORKSPACE_DIR, "spring-boot-architect-interview-workbook.pdf")


CSS_STYLES = r"""
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;700&display=swap');

@page {
  size: A4 portrait;
  margin: 18mm 14mm 18mm 14mm;
  @bottom-right {
    content: "Página " counter(page);
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    font-size: 8pt;
    color: #64748b;
  }
  @bottom-left {
    content: "Spring Boot Software Architect — __TOTAL_Q__ Preguntas de Entrevista y Solucionario";
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    font-size: 8pt;
    color: #64748b;
  }
}

@page :first {
  @bottom-left { content: none; }
  @bottom-right { content: none; }
}

* {
  box-sizing: border-box;
}

body {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  font-size: 9.2pt;
  line-height: 1.52;
  color: #1e293b;
  background-color: #ffffff;
  margin: 0;
  padding: 0;
}

/* Portada */
.cover {
  page-break-after: always;
  break-after: page;
  display: flex;
  flex-direction: column;
  justify-content: center;
  min-height: 88vh;
  padding: 36px 20px;
}

.badge-spring {
  display: inline-block;
  align-self: flex-start;
  background-color: #dcfce7;
  color: #15803d;
  font-weight: 700;
  font-size: 8.5pt;
  padding: 6px 14px;
  border-radius: 9999px;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  margin-bottom: 24px;
  border: 1px solid #bbf7d0;
}

.cover h1 {
  font-size: 26pt;
  font-weight: 800;
  line-height: 1.15;
  color: #0f172a;
  margin: 0 0 16px 0;
}

.cover h1 span {
  color: #15803d; /* Spring Emerald */
}

.cover .subtitle {
  font-size: 13pt;
  font-weight: 400;
  color: #475569;
  margin-bottom: 28px;
  line-height: 1.45;
}

.cover-accent-bar {
  width: 72px;
  height: 4px;
  background: linear-gradient(90deg, #15803d 0%, #6db33f 100%);
  border-radius: 2px;
  margin-bottom: 24px;
}

.cover-meta {
  border-top: 2px solid #e2e8f0;
  padding-top: 20px;
  margin-top: 28px;
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 16px;
}

.meta-item {
  font-size: 9pt;
}

.meta-label {
  color: #64748b;
  font-weight: 600;
  text-transform: uppercase;
  font-size: 7.5pt;
  letter-spacing: 0.05em;
}

.meta-val {
  color: #0f172a;
  font-weight: 600;
  margin-top: 3px;
}

/* Encabezados y Banners */
.section-banner {
  background: linear-gradient(135deg, #0f172a 0%, #14532d 100%);
  color: #ffffff;
  padding: 16px 20px;
  border-radius: 8px;
  margin-top: 20px;
  margin-bottom: 18px;
  page-break-before: always;
  break-before: page;
  page-break-inside: avoid !important;
  break-inside: avoid !important;
  page-break-after: avoid !important;
  break-after: avoid !important;
}

.section-banner-first {
  page-break-before: auto !important;
  break-before: auto !important;
  margin-top: 6px;
}

.section-banner h2 {
  color: #ffffff;
  border: none;
  padding: 0;
  margin: 0;
  font-size: 15.5pt;
  font-weight: 700;
  page-break-inside: avoid;
  break-inside: avoid;
}

.section-banner p {
  color: #bbf7d0;
  margin: 5px 0 0 0;
  font-size: 8.5pt;
  page-break-inside: avoid;
  break-inside: avoid;
}

.module-header {
  border-bottom: 2px solid #15803d;
  padding-bottom: 6px;
  margin-top: 22px;
  margin-bottom: 14px;
  page-break-after: avoid;
  break-after: avoid;
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 12px;
}

.module-header h3 {
  font-size: 12.5pt;
  font-weight: 700;
  color: #0f172a;
  margin: 0;
}

.module-tag {
  font-family: 'JetBrains Mono', 'DejaVu Sans Mono', monospace;
  font-size: 7.5pt;
  background-color: #f0fdf4;
  color: #15803d;
  padding: 3px 8px;
  border-radius: 4px;
  border: 1px solid #bbf7d0;
  white-space: nowrap;
}

/* Tarjetas de Preguntas */
.card-question {
  background-color: #f8fafc;
  border: 1px solid #e2e8f0;
  border-left: 3px solid #15803d;
  border-radius: 8px;
  padding: 14px 16px;
  margin-bottom: 16px;
  page-break-inside: avoid;
  break-inside: avoid;
}

/* Tarjetas de Soluciones (permiten flujo natural si superan 1 página) */
.card-solution {
  background-color: #f8fafc;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
  padding: 14px 16px;
  margin-bottom: 18px;
  page-break-inside: auto;
  break-inside: auto;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 10px;
  margin-bottom: 10px;
  border-bottom: 1px solid #e2e8f0;
  padding-bottom: 8px;
  page-break-inside: avoid;
  break-inside: avoid;
  page-break-after: avoid;
  break-after: avoid;
}

.card-title {
  font-size: 10.2pt;
  font-weight: 700;
  color: #0f172a;
  margin: 0;
}

.header-actions {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-shrink: 0;
}

.level-badge {
  font-size: 7.2pt;
  font-weight: 700;
  text-transform: uppercase;
  padding: 3px 8px;
  border-radius: 9999px;
  letter-spacing: 0.04em;
  white-space: nowrap;
}

.level-senior {
  background-color: #dbeafe;
  color: #1d4ed8;
}

.level-architect {
  background-color: #fef3c7;
  color: #b45309;
}

.level-staff {
  background-color: #fee2e2;
  color: #b91c1c;
}

/* Enlaces y Navegación Cruzada */
.btn-nav {
  display: inline-block;
  background-color: #15803d;
  color: #ffffff !important;
  text-decoration: none;
  font-weight: 600;
  font-size: 7.8pt;
  padding: 5px 11px;
  border-radius: 4px;
  margin-top: 8px;
}

.btn-nav-return {
  background-color: #475569;
  margin-top: 0;
}

.btn-nav-toc {
  background-color: #0f172a;
  margin-top: 0;
  margin-left: 6px;
}

/* Listas y párrafos dentro de tarjetas */
.card-question p,
.card-solution p {
  margin: 0 0 7px 0;
}

.card-question ul,
.card-solution ul,
.card-solution ol {
  margin: 4px 0 9px 0;
  padding-left: 18px;
}

.card-question li,
.card-solution li {
  margin-bottom: 3px;
}

/* Bloques de Código */
pre {
  background-color: #0f172a;
  color: #f8fafc;
  font-family: 'JetBrains Mono', 'DejaVu Sans Mono', Consolas, Monaco, monospace;
  font-size: 7.6pt;
  line-height: 1.42;
  padding: 10px 12px;
  border-radius: 6px;
  border-left: 4px solid #6db33f;
  margin-top: 6px;
  margin-bottom: 10px;
  white-space: pre-wrap !important;
  word-break: break-word !important;
  overflow-wrap: anywhere !important;
  overflow: visible !important;
  overflow-x: visible !important;
  font-variant-ligatures: none !important;
  font-feature-settings: "liga" 0, "calt" 0 !important;
  page-break-inside: avoid;
  break-inside: avoid;
  tab-size: 2;
  -moz-tab-size: 2;
}

code {
  font-family: 'JetBrains Mono', 'DejaVu Sans Mono', Consolas, Monaco, monospace;
  font-size: 8.2pt;
  background-color: #f1f5f9;
  color: #0f172a;
  padding: 1.5px 4px;
  border-radius: 3px;
  font-variant-ligatures: none !important;
  font-feature-settings: "liga" 0, "calt" 0 !important;
}

pre code {
  background-color: transparent;
  color: inherit;
  padding: 0;
  font-size: inherit;
}

/* Callouts / Cajas destacadas */
.callout {
  padding: 9px 13px;
  border-radius: 6px;
  margin-top: 8px;
  margin-bottom: 10px;
  font-size: 8.4pt;
  page-break-inside: avoid;
  break-inside: avoid;
}

.callout-title {
  font-weight: 700;
  margin-bottom: 3px;
  text-transform: uppercase;
  font-size: 7.3pt;
  letter-spacing: 0.05em;
}

.callout-tip {
  background-color: #ecfdf5;
  border-left: 4px solid #10b981;
  color: #065f46;
}

.callout-tip .callout-title {
  color: #047857;
}

.callout-warning {
  background-color: #fffbeb;
  border-left: 4px solid #f59e0b;
  color: #92400e;
}

.callout-warning .callout-title {
  color: #b45309;
}

.callout-info {
  background-color: #eff6ff;
  border-left: 4px solid #3b82f6;
  color: #1e40af;
}

.callout-info .callout-title {
  color: #1d4ed8;
}

/* Tablas */
table {
  width: 100%;
  border-collapse: collapse;
  margin-top: 6px;
  margin-bottom: 10px;
  font-size: 8.2pt;
  page-break-inside: avoid;
  break-inside: avoid;
}

th, td {
  border: 1px solid #cbd5e1;
  padding: 5px 8px;
  text-align: left;
  vertical-align: top;
}

th {
  background-color: #f1f5f9;
  color: #0f172a;
  font-weight: 600;
}

/* Índice General (TOC) */
.toc-section {
  page-break-before: always;
  break-before: page;
}

.toc-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 14px;
  margin-top: 12px;
}

.toc-card {
  background-color: #f8fafc;
  border: 1px solid #e2e8f0;
  border-radius: 6px;
  padding: 12px 14px;
  page-break-inside: avoid;
  break-inside: avoid;
}

.toc-card h4 {
  margin: 0 0 8px 0;
  font-size: 9.5pt;
  color: #0f172a;
  border-bottom: 2px solid #15803d;
  padding-bottom: 4px;
}

.toc-list {
  list-style-type: none;
  padding-left: 0;
  margin: 0;
  font-size: 8.3pt;
}

.toc-list li {
  margin-bottom: 5px;
  line-height: 1.38;
}

.toc-list a {
  color: #15803d;
  font-weight: 600;
  text-decoration: none;
}

.toc-list .toc-range {
  color: #64748b;
  font-family: 'JetBrains Mono', monospace;
  font-size: 7.4pt;
}

.toc-quick-grid {
  margin-top: 14px;
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 10px;
}

.toc-quick-box {
  background-color: #f0fdf4;
  border: 1px solid #bbf7d0;
  border-radius: 6px;
  padding: 10px 12px;
  font-size: 8.2pt;
}

.toc-quick-box a {
  color: #14532d;
  font-weight: 700;
  text-decoration: none;
}

.module-section-break {
  page-break-before: always;
  break-before: page;
}
"""


def load_content():
    """Importa dinámicamente el contenido estructurado de content_data.py."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    if script_dir not in sys.path:
        sys.path.insert(0, script_dir)
    from content_data import MODULES, SUMMARY_TEXT, METADATA
    return MODULES, SUMMARY_TEXT, METADATA


def generate_html():
    """Genera el documento HTML5 completo combinando portada, resumen, TOC, preguntas y soluciones."""
    modules, summary_text, metadata = load_content()
    total_q = sum(len(mod["questions"]) for mod in modules)
    total_sol = sum(len(mod["solutions"]) for mod in modules)
    css_rendered = CSS_STYLES.replace("__TOTAL_Q__", str(total_q))
    html_parts = []
    html_parts.append(f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>{metadata['title']} - {metadata['subtitle']}</title>
  <style>
{css_rendered}
  </style>
</head>
<body>
""")

    # 1. Portada
    html_parts.append(f"""
  <!-- PORTADA -->
  <div class="cover" id="cover">
    <div class="badge-spring">{metadata['badge']}</div>
    <h1>{metadata['title_part1']} <span>{metadata['title_part2']}</span></h1>
    <div class="cover-accent-bar"></div>
    <div class="subtitle">{metadata['subtitle']}</div>
    <p style="color: #64748b; font-size: 9.8pt; max-width: 650px; line-height: 1.55;">
      {metadata['description']}
    </p>
    <div class="cover-meta">
      <div class="meta-item">
        <div class="meta-label">Volumen de Entrenamiento</div>
        <div class="meta-val">{total_q} Preguntas + {total_sol} Soluciones Arquitectónicas</div>
      </div>
      <div class="meta-item">
        <div class="meta-label">Niveles Evaluados</div>
        <div class="meta-val">Senior, Architect y Staff / Principal</div>
      </div>
      <div class="meta-item">
        <div class="meta-label">Cobertura Temática</div>
        <div class="meta-val">10 Módulos (Core, Patrones, Cloud, Seguridad, System Design)</div>
      </div>
      <div class="meta-item">
        <div class="meta-label">Stack de Referencia</div>
        <div class="meta-val">{metadata['stack']}</div>
      </div>
    </div>
  </div>
""")

    # 2. Resumen Ejecutivo y Metodología
    html_parts.append(f"""
  <!-- RESUMEN EJECUTIVO -->
  <div class="section-container">
    <div class="section-banner section-banner-first" id="resumen-ejecutivo">
      <h2>1. Resumen Ejecutivo y Guía de Entrevista</h2>
      <p>Cómo entrenar eficazmente, cómo estructurar respuestas de Software Architect y mapa de módulos</p>
    </div>
    {summary_text}
  </div>
""")

    # 3. Índice Interno Interactivo (TOC)
    html_parts.append(f"""
  <!-- ÍNDICE INTERNO (TOC) -->
  <div class="section-container toc-section">
    <div class="section-banner section-banner-first" id="indice-general">
      <h2>2. Índice General de Contenidos (TOC)</h2>
      <p>Navegación interna interactiva — también disponible en el panel lateral de marcadores del visor PDF</p>
    </div>
    <div class="toc-quick-grid">
      <div class="toc-quick-box">
        <strong>Acceso Directo:</strong> <a href="#resumen-ejecutivo">&larr; Resumen Ejecutivo</a> &nbsp;|&nbsp; <a href="#seccion-preguntas">Sección I: Preguntas &rarr;</a>
      </div>
      <div class="toc-quick-box">
        <strong>Acceso Directo:</strong> <a href="#seccion-soluciones">Sección II: Solucionario &rarr;</a>
      </div>
    </div>
    <div class="toc-grid">
      <div class="toc-card">
        <h4>Sección I: {total_q} Preguntas de Entrevista</h4>
        <ul class="toc-list">
""")
    for mod in modules:
        q_start = mod["questions"][0]["short_num"]
        q_end = mod["questions"][-1]["short_num"]
        html_parts.append(
            f'          <li><a href="#mod-q-{mod["id"]}">{mod["num"]}. {mod["name"]}</a> '
            f'<span class="toc-range">({q_start}–{q_end})</span></li>\n'
        )
    html_parts.append("""        </ul>
      </div>
      <div class="toc-card">
        <h4>Sección II: Solucionario Arquitectónico</h4>
        <ul class="toc-list">
""")
    for mod in modules:
        s_start = mod["solutions"][0]["short_num"]
        s_end = mod["solutions"][-1]["short_num"]
        html_parts.append(
            f'          <li><a href="#mod-sol-{mod["id"]}">{mod["num"]}. Soluciones: {mod["name"]}</a> '
            f'<span class="toc-range">({s_start}–{s_end})</span></li>\n'
        )
    html_parts.append(f"""        </ul>
      </div>
    </div>
    <div class="callout callout-info" style="margin-top: 14px;">
      <div class="callout-title">Navegación Dual (Índice Interno + Panel Lateral PDF)</div>
      Cada tarjeta de pregunta incluye un botón directo hacia su solución y cada solución permite volver a la pregunta original o a este índice. Adicionalmente, al abrir el <strong>panel de marcadores / índice lateral</strong> en tu lector PDF (Adobe Acrobat, Chrome, Evince, Preview, Okular, Edge), podrás desplegar el árbol completo de los 10 módulos y saltar directamente a cualquiera de las {total_q} preguntas o {total_sol} soluciones.
    </div>
  </div>
""")

    # 4. Sección I: Preguntas de Entrevista
    html_parts.append(f"""
  <!-- SECCIÓN I: PREGUNTAS -->
  <div class="section-container">
    <div class="section-banner" id="seccion-preguntas">
      <h2>3. Sección I: {total_q} Preguntas de Entrevista Técnica</h2>
      <p>Escenarios reales, dilemas de diseño y preguntas de profundidad para Software Architect en Spring Boot</p>
    </div>
""")
    for idx, mod in enumerate(modules):
        break_class = "module-section-break" if idx > 0 else ""
        html_parts.append(f"""
    <div class="{break_class}">
      <div class="module-header" id="mod-q-{mod['id']}">
        <h3>Módulo {mod['num']}. {mod['name']}</h3>
        <div class="header-actions">
          <span class="module-tag">{mod['tag']}</span>
          <a class="btn-nav btn-nav-toc" href="#indice-general">&uarr; Índice</a>
        </div>
      </div>
      <p style="font-size: 8.5pt; color: #475569; margin: 0 0 12px 0;">{mod['description']}</p>
""")
        for q in mod["questions"]:
            lvl_class = f"level-{q['level_class']}"
            html_parts.append(f"""
      <div class="card-question" id="{q['id']}">
        <div class="card-header">
          <h4 class="card-title">{q['num']} {q['title']}</h4>
          <span class="level-badge {lvl_class}">{q['level_label']}</span>
        </div>
        <p><strong>Escenario / Pregunta:</strong> {q['scenario']}</p>
        <p><strong>Puntos clave a abordar:</strong></p>
        <ul>
""")
            for pt in q["focus_points"]:
                html_parts.append(f"          <li>{pt}</li>\n")
            html_parts.append(f"""        </ul>
        <div class="callout callout-info">
          <div class="callout-title">Qué evalúa el entrevistador</div>
          {q['interviewer_signal']}
        </div>
        <a class="btn-nav" href="#{q['sol_id']}">Ver Solución Arquitectónica &rarr;</a>
      </div>
""")
        html_parts.append("    </div>\n")
    html_parts.append("  </div>\n")

    # 5. Sección II: Solucionario Arquitectónico
    html_parts.append("""
  <!-- SECCIÓN II: SOLUCIONARIO -->
  <div class="section-container">
    <div class="section-banner" id="seccion-soluciones">
      <h2>4. Sección II: Solucionario Arquitectónico y Ejemplos</h2>
      <p>Respuestas estructuradas, patrones, trade-offs, ejemplos sencillos en Spring Boot 3.x / Java 21+ y red flags</p>
    </div>
""")
    for idx, mod in enumerate(modules):
        break_class = "module-section-break" if idx > 0 else ""
        html_parts.append(f"""
    <div class="{break_class}">
      <div class="module-header" id="mod-sol-{mod['id']}">
        <h3>Módulo {mod['num']}. Soluciones: {mod['name']}</h3>
        <div class="header-actions">
          <span class="module-tag">{mod['tag']}</span>
          <a class="btn-nav btn-nav-toc" href="#indice-general">&uarr; Índice</a>
        </div>
      </div>
""")
        for sol in mod["solutions"]:
            lvl_class = f"level-{sol['level_class']}"
            html_parts.append(f"""
      <div class="card-solution" id="{sol['id']}">
        <div class="card-header">
          <h4 class="card-title">{sol['num']} Solución: {sol['title']}</h4>
          <div class="header-actions">
            <span class="level-badge {lvl_class}">{sol['level_label']}</span>
            <a class="btn-nav btn-nav-return" href="#{sol['q_id']}">&larr; Pregunta</a>
          </div>
        </div>
        {sol['content_html']}
      </div>
""")
        html_parts.append("    </div>\n")
    html_parts.append("""
  </div>
</body>
</html>
""")
    return "".join(html_parts)


def build_outline_structure(modules):
    """Construye el árbol jerárquico de marcadores para el panel lateral del PDF."""
    total_q = sum(len(mod["questions"]) for mod in modules)
    outlines = [
        {"title": "1. Portada y Metadatos", "id": "cover"},
        {"title": "2. Resumen Ejecutivo y Guía de Entrevista", "id": "resumen-ejecutivo"},
        {"title": "3. Índice General (TOC)", "id": "indice-general"},
        {
            "title": f"4. Sección I: {total_q} Preguntas de Entrevista",
            "id": "seccion-preguntas",
            "children": []
        },
        {
            "title": "5. Sección II: Solucionario Arquitectónico",
            "id": "seccion-soluciones",
            "children": []
        }
    ]

    for mod in modules:
        mod_q_node = {
            "title": f"Módulo {mod['num']}. {mod['name']}",
            "id": f"mod-q-{mod['id']}",
            "children": []
        }
        for q in mod["questions"]:
            mod_q_node["children"].append({
                "title": f"{q['short_num']}. {q['title']} [{q['level_label']}]",
                "id": q["id"]
            })
        outlines[3]["children"].append(mod_q_node)

        mod_sol_node = {
            "title": f"Módulo {mod['num']}. Soluciones: {mod['name']}",
            "id": f"mod-sol-{mod['id']}",
            "children": []
        }
        for sol in mod["solutions"]:
            mod_sol_node["children"].append({
                "title": f"{sol['short_num']}. {sol['title']}",
                "id": sol["id"]
            })
        outlines[4]["children"].append(mod_sol_node)

    return outlines


def parse_cmap(cmap_str):
    mapping = {}
    for line in cmap_str.split('\n'):
        line = line.strip()
        m = re.match(r'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', line)
        if m:
            src = int(m.group(1), 16)
            dst_hex = m.group(2)
            chars = []
            for j in range(0, len(dst_hex), 4):
                chunk = dst_hex[j:j+4]
                if chunk:
                    chars.append(chr(int(chunk, 16)))
            mapping[src] = ''.join(chars)
        m2 = re.match(r'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', line)
        if m2:
            s, e, d = int(m2.group(1), 16), int(m2.group(2), 16), int(m2.group(3), 16)
            for code in range(s, e + 1):
                mapping[code] = chr(d + (code - s))
    return mapping


def decode_bt_block(block, cmaps, default_font=None):
    cur_font = default_font
    chars = []
    tokens = re.split(r'(\s+)', block)
    i = 0
    while i < len(tokens):
        tok = tokens[i].strip()
        if re.match(r'^/F\d+$', tok):
            if i + 4 < len(tokens) and tokens[i+4].strip() == 'Tf':
                cur_font = tok
        m = re.match(r'^<([0-9A-Fa-f]+)>$', tok)
        if m and i + 2 < len(tokens) and tokens[i+2].strip() == 'Tj':
            cmap = cmaps.get(cur_font, {})
            chars.append(cmap.get(int(m.group(1), 16), ''))
        i += 1
    return ''.join(chars)


def inject_actualtext_indentation(reader):
    """
    Inyecta marcado semántico ISO 32000-1 (/ActualText) en bloques de código monoespaciados
    directamente sobre los objetos de página del reader antes de writer.append(reader),
    preservando destinos nombrados (/Names -> /Dests) y enlaces internos.
    """
    modified_pages = 0
    total_wrapped = 0

    for page in reader.pages:
        try:
            contents = page.get('/Contents')
            if not contents:
                continue
            contents_obj = contents.get_object()
            data = contents_obj.get_data().decode('latin1')
        except Exception:
            continue

        fonts = page.get('/Resources', {}).get('/Font', {})
        cmaps = {}
        mono_fonts = set()

        for fname, fobj in fonts.items():
            if '/ToUnicode' in fobj:
                cmaps[fname] = parse_cmap(fobj['/ToUnicode'].get_data().decode('latin1'))
            widths = fobj.get('/Widths')
            if widths:
                non_zero = set([round(float(w), 1) for w in widths if float(w) > 0])
                if len(non_zero) == 1:
                    mono_fonts.add(fname)
            base_font = str(fobj.get('/BaseFont', ''))
            if 'Mono' in base_font or 'Courier' in base_font:
                mono_fonts.add(fname)

        if not mono_fonts:
            continue

        bt_blocks = list(re.finditer(r'BT\s*(.*?)\s*ET', data, re.DOTALL))
        code_xs = []
        for m in bt_blocks:
            b = m.group(0)
            fm = re.search(r'(/F\d+)\s+[\d\.]+\s+Tf', b)
            if fm and fm.group(1) in mono_fonts:
                tm_match = re.search(r'1\s+0\s+0\s+-1\s+([\d\.]+)\s+([\d\.]+)\s+Tm', b)
                if tm_match:
                    code_xs.append(float(tm_match.group(1)))

        if not code_xs:
            continue

        pre_xs = [x for x in code_xs if x >= 30.0]
        base_x = min(pre_xs) if pre_xs else min(code_xs)
        char_w = 6.2
        for fname in mono_fonts:
            fobj = fonts[fname]
            widths = fobj.get('/Widths')
            if widths:
                for w in widths:
                    if float(w) > 0:
                        char_w = (float(w) * 10.13) / 1000.0
                        break
                break

        new_data = data
        page_wrapped = 0
        for m in reversed(bt_blocks):
            block = m.group(0)
            f_match = re.search(r'(/F\d+)\s+[\d\.]+\s+Tf', block)
            if not f_match or f_match.group(1) not in mono_fonts:
                continue
            tm_match = re.search(r'1\s+0\s+0\s+-1\s+([\d\.]+)\s+([\d\.]+)\s+Tm', block)
            if not tm_match:
                continue
            x = float(tm_match.group(1))
            txt = decode_bt_block(block, cmaps, default_font=f_match.group(1))
            if not txt.strip():
                continue
            leading_from_txt = len(txt) - len(txt.lstrip(' '))
            leading_from_x = int(round((x - base_x) / char_w)) if x > base_x else 0
            num_spaces = max(leading_from_txt, leading_from_x)
            if num_spaces > 0:
                actual_line = (' ' * num_spaces) + txt.lstrip(' ')
            else:
                actual_line = txt
            hex_content = 'FEFF' + actual_line.encode('utf-16-be').hex().upper()
            wrapped = f'/Span <</ActualText <{hex_content}>>> BDC\n{block}\nEMC'
            new_data = new_data[:m.start()] + wrapped + new_data[m.end():]
            page_wrapped += 1

        if page_wrapped > 0:
            contents_obj.set_data(new_data.encode('latin1'))
            modified_pages += 1
            total_wrapped += page_wrapped

    print(f"Marcado semántico /ActualText inyectado en {modified_pages} páginas ({total_wrapped} líneas con sangría preservadas).")


def add_pdf_bookmarks(pdf_path, modules):
    """Inyecta el árbol de marcadores (Document Outlines) y /ActualText en el PDF usando pypdf."""
    try:
        import pypdf
    except ImportError:
        print("Error: 'pypdf' no está disponible. No se pueden inyectar los marcadores.")
        return False

    print("Procesando PDF con pypdf (Inyección de /ActualText y marcadores de panel lateral)...")
    reader = pypdf.PdfReader(pdf_path)
    inject_actualtext_indentation(reader)

    writer = pypdf.PdfWriter()
    writer.append(reader)
    writer.page_mode = "/UseOutlines"

    def get_page(target_id):
        if not target_id:
            return None
        for key in (target_id, "/" + target_id):
            if key in reader.named_destinations:
                return reader.get_destination_page_number(reader.named_destinations[key])
        return None

    outlines = build_outline_structure(modules)
    outlines[0]["page"] = 0
    outlines[1]["page"] = get_page("resumen-ejecutivo") or 1
    outlines[2]["page"] = get_page("indice-general") or 2
    outlines[3]["page"] = get_page("seccion-preguntas") or get_page(f"mod-q-{modules[0]['id']}") or 3
    outlines[4]["page"] = get_page("seccion-soluciones") or get_page(f"mod-sol-{modules[0]['id']}") or 30

    added_count = 0

    def add_items(items, parent=None):
        nonlocal added_count
        for item in items:
            p_num = item.get("page")
            if p_num is None and "id" in item:
                p_num = get_page(item["id"])
            if p_num is not None:
                node = writer.add_outline_item(item["title"], p_num, parent=parent)
                added_count += 1
                if "children" in item:
                    add_items(item["children"], parent=node)

    add_items(outlines)
    print(f"Total marcadores añadidos al panel lateral: {added_count}")

    temp_path = pdf_path + ".tmp"
    with open(temp_path, "wb") as f:
        writer.write(f)
    os.replace(temp_path, pdf_path)
    return True


def compile_pdf():
    """Genera el HTML y compila a PDF con Chrome Headless + pypdf."""
    modules, _, _ = load_content()
    os.makedirs(DOCS_DIR, exist_ok=True)
    html_content = generate_html()
    with open(HTML_PATH, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"HTML generado exitosamente en: {HTML_PATH} ({len(html_content):,} caracteres)")

    chrome_candidates = [
        "/opt/google/chrome/google-chrome",
        "/usr/bin/google-chrome-stable",
        "/usr/bin/google-chrome",
        "/usr/bin/chromium",
        "/usr/bin/chromium-browser"
    ]
    chrome_bin = None
    for cand in chrome_candidates:
        if os.path.exists(cand):
            chrome_bin = cand
            break
        found = shutil.which(cand)
        if found:
            chrome_bin = found
            break

    if not chrome_bin:
        chrome_bin = "google-chrome-stable"

    cmd = [
        chrome_bin,
        "--headless",
        "--no-sandbox",
        "--disable-gpu",
        "--allow-file-access-from-files",
        "--enable-local-file-accesses",
        "--user-data-dir=/tmp/chrome-user-data-spring-architect",
        "--no-pdf-header-footer",
        f"--print-to-pdf={PDF_PATH}",
        f"file://{HTML_PATH}"
    ]
    print(f"Compilando PDF con {chrome_bin} hacia: {PDF_PATH}...")
    if os.path.exists(PDF_PATH):
        os.remove(PDF_PATH)

    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if res.returncode == 0 and os.path.exists(PDF_PATH):
        ok = add_pdf_bookmarks(PDF_PATH, modules)
        if not ok:
            return False
        size_kb = os.path.getsize(PDF_PATH) / 1024
        print(f"¡Éxito! PDF generado con índice interno y marcadores laterales: {PDF_PATH} ({size_kb:.1f} KB)")
        return True
    else:
        print("Error generando PDF:")
        print(res.stderr)
        return False


if __name__ == "__main__":
    success = compile_pdf()
    sys.exit(0 if success else 1)
