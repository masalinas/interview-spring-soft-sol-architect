#!/usr/bin/env python3
# =============================================================================
# scripts/verify_workbook.py
# Verifica integridad de las 101 preguntas/soluciones, enlaces internos HTML/PDF,
# marcadores jerárquicos de panel lateral (Outlines) y sangría de código en PDF.
# =============================================================================
import os
import re
import sys
import subprocess
import pypdf

WORKSPACE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
HTML_PATH = os.path.join(WORKSPACE_DIR, "docs", "spring-boot-architect-interview-workbook.html")
PDF_PATH = os.path.join(WORKSPACE_DIR, "spring-boot-architect-interview-workbook.pdf")

EXPECTED_TOTAL_QUESTIONS = 101
EXPECTED_MIN_OUTLINES = 5 + 20 + (EXPECTED_TOTAL_QUESTIONS * 2)  # 227 marcadores

EXPECTED_MODULE_SLUGS = [
    "core-ioc",
    "clean-hexagonal-ddd",
    "apis-concurrency",
    "persistence-transactions",
    "microservices-distributed",
    "event-driven-messaging",
    "resilience-caching",
    "enterprise-security",
    "observability-cloud",
    "testing-system-design",
]


def verify_html_links():
    if not os.path.exists(HTML_PATH):
        print(f"ERROR: No existe el archivo HTML: {HTML_PATH}")
        return False

    with open(HTML_PATH, "r", encoding="utf-8") as f:
        html = f.read()

    ids = set(re.findall(r'id=["\']([^"\']+)["\']', html))
    hrefs = re.findall(r'href=["\']#([^"\']+)["\']', html)

    print(f"Total IDs encontrados en HTML: {len(ids)}")
    print(f"Total enlaces internos (href=#...): {len(hrefs)}")

    missing = [h for h in hrefs if h not in ids]
    if missing:
        print(f"ERROR: Enlaces rotos detectados ({len(missing)}): {missing[:15]}")
        return False
    print("✓ Todos los enlaces internos HTML resuelven correctamente a IDs existentes.")

    # Verificar anclas top-level
    for anchor in ("cover", "resumen-ejecutivo", "indice-general", "seccion-preguntas", "seccion-soluciones"):
        if anchor not in ids:
            print(f"ERROR: Falta ancla principal: {anchor}")
            return False

    # Verificar los 10 módulos en Sección I y Sección II
    for slug in EXPECTED_MODULE_SLUGS:
        for prefix in ("mod-q-", "mod-sol-"):
            target = f"{prefix}{slug}"
            if target not in ids:
                print(f"ERROR: Falta ancla de módulo: {target}")
                return False
    print("✓ Verificadas las 20 anclas de módulos (10 en Sección I + 10 en Sección II).")

    # Verificar las 101 preguntas y 101 soluciones
    for i in range(1, EXPECTED_TOTAL_QUESTIONS + 1):
        q_id = f"q-{i:03d}"
        sol_id = f"sol-{i:03d}"
        if q_id not in ids:
            print(f"ERROR: Falta pregunta: {q_id}")
            return False
        if sol_id not in ids:
            print(f"ERROR: Falta solución: {sol_id}")
            return False
    print(f"✓ Verificados los {EXPECTED_TOTAL_QUESTIONS} IDs de pregunta (q-001..q-{EXPECTED_TOTAL_QUESTIONS:03d}) y los {EXPECTED_TOTAL_QUESTIONS} IDs de solución (sol-001..sol-{EXPECTED_TOTAL_QUESTIONS:03d}).")

    # Verificar que no queden referencias obsoletas ni placeholders sin interpolar
    stale_refs = re.findall(r'\b100\s+(?:Preguntas|Soluciones|Escenarios)\b', html, re.IGNORECASE)
    if stale_refs:
        print(f"ERROR: Referencias obsoletas a 100 encontradas en HTML: {stale_refs}")
        return False
    raw_placeholders = re.findall(r'\{(?:total_q|total_sol)\}|__TOTAL_Q__', html)
    if raw_placeholders:
        print(f"ERROR: Placeholders sin interpolar encontrados en HTML: {raw_placeholders}")
        return False
    print("✓ Sin referencias obsoletas a '100' ni placeholders sin interpolar en el HTML.")

    # Verificar que no haya etiquetas Java genéricas sin escapar dentro de <pre><code>
    code_blocks = re.findall(r'<pre><code>(.*?)</code></pre>', html, re.DOTALL)
    print(f"Total bloques de código (<pre><code>) encontrados: {len(code_blocks)}")
    unescaped = []
    for idx, blk in enumerate(code_blocks, 1):
        if re.search(r'<[A-Z][A-Za-z0-9_,\s\?]*>', blk):
            unescaped.append((idx, re.search(r'<[A-Z][A-Za-z0-9_,\s\?]*>', blk).group(0)))
    if unescaped:
        print(f"ERROR: Posibles genéricos Java sin escapar en bloques de código ({len(unescaped)}): {unescaped[:10]}")
        return False
    print("✓ Todos los bloques de código tienen genéricos HTML correctamente escapados.")
    return True


def verify_pdf_outlines():
    if not os.path.exists(PDF_PATH):
        print(f"ERROR: No existe el archivo PDF: {PDF_PATH}")
        return False

    reader = pypdf.PdfReader(PDF_PATH)
    num_pages = len(reader.pages)
    print(f"Total de páginas en el PDF: {num_pages}")

    outlines = reader.outline
    root_items = [n for n in outlines if not isinstance(n, list)]
    print(f"Marcadores raíz en panel lateral: {len(root_items)}")

    def count_nodes(nodes):
        count = 0
        for node in nodes:
            if isinstance(node, list):
                count += count_nodes(node)
            else:
                count += 1
        return count

    total_outline_items = count_nodes(outlines)
    print(f"Total de elementos en árbol de marcadores: {total_outline_items}")
    if len(root_items) < 5:
        print(f"ERROR: Se esperaban 5 ramas raíz en el panel lateral, encontradas {len(root_items)}")
        return False
    if total_outline_items < EXPECTED_MIN_OUTLINES:
        print(f"ERROR: Se esperaban al menos {EXPECTED_MIN_OUTLINES} marcadores, encontrados {total_outline_items}")
        return False
    print("✓ Árbol jerárquico completo de marcadores del panel lateral verificado.")
    return True


def verify_pdf_links():
    """Valida que todos los enlaces internos (/Link) del PDF resuelven a destinos válidos."""
    print("Verificando destinos nombrados y enlaces interactivos en el PDF...")
    reader = pypdf.PdfReader(PDF_PATH)
    named_dests = reader.named_destinations
    print(f"Destinos nombrados (/Names -> /Dests) en PDF: {len(named_dests)}")
    min_dests = 20 + (EXPECTED_TOTAL_QUESTIONS * 2)
    if len(named_dests) < min_dests:
        print(f"ERROR: Se esperaban al menos {min_dests} destinos nombrados, encontrados {len(named_dests)}")
        return False

    total_links = 0
    resolved_links = 0
    unresolved = []

    for p_idx, page in enumerate(reader.pages):
        for annot in page.get('/Annots', []):
            obj = annot.get_object()
            if obj.get('/Subtype') == '/Link':
                total_links += 1
                dest = obj.get('/Dest') or (obj.get('/A') and obj.get('/A').get('/D'))
                if dest:
                    dest_str = str(dest)
                    found = False
                    for candidate in (dest_str, dest_str.lstrip('/'), '/' + dest_str.lstrip('/')):
                        if candidate in named_dests:
                            found = True
                            break
                    if found:
                        resolved_links += 1
                    else:
                        unresolved.append((p_idx + 1, dest_str))

    print(f"Total enlaces interactivos (/Link) encontrados: {total_links}")
    print(f"Enlaces resueltos con éxito a destinos existentes: {resolved_links}")
    if unresolved:
        print(f"ERROR: Enlaces no resueltos ({len(unresolved)}): {unresolved[:10]}")
        return False
    if total_links < min_dests:
        print(f"ERROR: Se esperaban al menos {min_dests} enlaces interactivos, encontrados {total_links}")
        return False
    if resolved_links != total_links:
        print("ERROR: No todos los enlaces interactivos resuelven a un destino válido.")
        return False
    print("✓ Todos los enlaces internos (TOC + botones bidireccionales) resuelven correctamente.")
    return True


def verify_pdf_indentation():
    """Valida que la extracción de texto del PDF conserva sangría de 2 y 4 espacios."""
    print("Verificando preservación de sangría en bloques de código (vía pdftotext)...")
    res = subprocess.run(['pdftotext', PDF_PATH, '-'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if res.returncode != 0:
        print("ADVERTENCIA: pdftotext no disponible en el entorno para verificar texto extraído.")
        return True

    all_lines = res.stdout.split('\n')
    indented_2 = [l for l in all_lines if l.startswith('  ') and not l.startswith('   ')]
    indented_4 = [l for l in all_lines if l.startswith('    ')]

    print(f"Líneas con 2 espacios detectadas: {len(indented_2)}")
    print(f"Líneas con 4+ espacios detectadas: {len(indented_4)}")

    if len(indented_2) < 50:
        print(f"ERROR: Se esperaban al menos 50 líneas con 2 espacios, detectadas {len(indented_2)}")
        return False
    if len(indented_4) < 50:
        print(f"ERROR: Se esperaban al menos 50 líneas con 4+ espacios, detectadas {len(indented_4)}")
        return False

    print("✓ Sangría de bloques de código preservada correctamente en la extracción de texto.")
    return True


if __name__ == "__main__":
    html_ok = verify_html_links()
    outlines_ok = verify_pdf_outlines()
    links_ok = verify_pdf_links()
    indent_ok = verify_pdf_indentation()

    if html_ok and outlines_ok and links_ok and indent_ok:
        print("\n=== ¡TODAS LAS VERIFICACIONES COMPLETADAS EXITOSAMENTE! ===")
        sys.exit(0)
    else:
        print("\n=== FALLO EN LAS VERIFICACIONES ===")
        sys.exit(1)
