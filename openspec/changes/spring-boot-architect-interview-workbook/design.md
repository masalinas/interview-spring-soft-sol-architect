# Design

## Context

See [proposal.md](proposal.md) for motivation and scope. The workspace currently contains only the OpenSpec scaffolding and no source code. We inspected the reference workbook at `/home/miguel/git/poc-training-k8s-workbook/` (`scripts/generate_html_pdf.py`, `scripts/content_data.py`, `scripts/verify_workbook.py`, and `k8s-exercises-workbook.pdf`) and verified that the local Linux environment already provides:
- `python3` with `pypdf` installed
- `google-chrome-stable` (`/opt/google/chrome/google-chrome`, accessible outside the restricted sandbox when compiling the PDF)
- `pdfinfo` / `pdftotext` (poppler-utils) for PDF metadata and text extraction checks

## Goals / Non-Goals

**Goals:**
- Replicate the proven HTML5 + CSS Print + Headless Chrome + `pypdf` architecture from the reference Kubernetes workbook so the visual aesthetic, pagination discipline, clickable internal links, and external PDF sidebar bookmarks match seamlessly.
- Structure the 100 questions and 100 solutions into clean, modular Python data files (grouped by 2 modules per file across 5 files, or 1 module per file across 10 files) so authoring, reviewing, and maintaining 100 rich architectural Q&A items remains manageable.
- Keep Java/Spring Boot code snippets concise (typically 8–20 lines), idiomatic to **Spring Boot 3.3+ / Java 21+**, and safe from horizontal overflow or collapsed indentation in the compiled PDF.

**Non-Goals:**
- Compiling or running a live multi-service Spring Boot Maven/Gradle project (snippets are illustrative architectural references, not an executable demo repo).
- Supporting interactive web hosting or dynamic search UI (the HTML artifact is an intermediate build input and offline readable mirror; the PDF is the primary deliverable).
- Installing heavyweight LaTeX/WeasyPrint toolchains when Headless Chrome + `pypdf` already produces pixel-accurate output on this machine.

## Decisions

### 1. Publishing Pipeline: HTML5 + CSS Print -> Headless Chrome -> `pypdf`
- **Choice**: Mirror the reference workbook's exact pipeline (`scripts/generate_html_pdf.py`): build a self-contained HTML5 document (`docs/spring-boot-architect-interview-workbook.html`), render to A4 PDF via `google-chrome-stable --headless --print-to-pdf`, then post-process with `pypdf` to inject both the hierarchical Document Outline (sidebar bookmarks) and ISO 32000-1 `/ActualText` wrappers on monospaced code lines.
- **Rationale**: Headless Chrome preserves HTML `id` attributes as PDF `/Names -> /Dests` named destinations and `<a href="#...">` links as working PDF `/Link` annotations, while giving full Flexbox/Grid CSS layout control. Post-processing with `pypdf` (`writer.append(reader)` after mutating page content streams in place) preserves all named destinations and clickable links while adding the collapsible sidebar bookmark tree.
- **Alternatives considered**:
  - *Pandoc + XeLaTeX*: Native bookmarks, but significantly harder to reproduce the exact modern card/badge/gradient-banner CSS styling of the reference workbook.
  - *ReportLab*: Programmatic layout is brittle for 100 rich mixed-content cards with tables, callouts, and styled code blocks.
  - *WeasyPrint*: Not installed in the current environment.

### 2. Visual Theme Adaptation: Reference Grammar + Spring Boot Palette
- **Choice**: Retain the exact typography (`Inter` + `JetBrains Mono` with system fallbacks), A4 portrait geometry (`margin: 18mm 14mm`), dark slate code blocks (`#0f172a`), card borders (`#e2e8f0`), and callout system (`callout-tip`, `callout-warning`, `callout-info`), while adapting the primary brand accent from Kubernetes Blue (`#326ce5` / `#1e3a8a`) to **Spring Green (`#15803d` / `#6DB33F`) paired with Deep Slate/Emerald Navy (`#0f172a` -> `#14532d`)** on banners and accents.
- **Seniority Badges** (replacing K8s difficulty badges):
  - `diff-senior` (`Senior` — blue tint `#dbeafe` / `#1d4ed8`)
  - `diff-architect` (`Architect` — amber tint `#fef3c7` / `#b45309`)
  - `diff-staff` (`Staff / Principal` — red/rose tint `#fee2e2` / `#b91c1c`)
- **Pagination Guardrail for Long Solutions**: Because some architectural solutions (explanation + trade-off table + code snippet + red-flag callout) may exceed half a page, `.card-exercise` for questions keeps `page-break-inside: avoid`, whereas `.card-solution` allows graceful page breaks between internal blocks (`page-break-inside: auto`) while keeping `.card-solution-header`, `<pre>`, `<table>`, and `.callout` individually protected with `page-break-inside: avoid` / `page-break-after: avoid`. This prevents giant blank gaps at page bottoms across a ~150+ page PDF.

### 3. Modular Content Schema & File Layout
- **Choice**: Split the 10 modules across 5 clean Python modules under `scripts/` (2 modules = 20 Q&A per file) unified by `scripts/content_data.py`:
  - `scripts/modules_core_arch.py`: Module 1 (Spring Core, IoC & Internal Patterns) + Module 2 (Clean/Hexagonal/DDD & Spring Modulith)
  - `scripts/modules_web_data.py`: Module 3 (APIs, MVC vs WebFlux & Virtual Threads) + Module 4 (Persistence, Transactions & Data Consistency)
  - `scripts/modules_distributed.py`: Module 5 (Microservices & Distributed Patterns) + Module 6 (Event-Driven Architecture: Kafka / RabbitMQ)
  - `scripts/modules_resilience_sec.py`: Module 7 (Resilience, Scalability & Caching) + Module 8 (Enterprise Security: Spring Security 6 & OAuth2/OIDC)
  - `scripts/modules_cloud_cases.py`: Module 9 (Observability, Cloud-Native & Kubernetes) + Module 10 (Strategic Testing, Governance & System Design Use Cases)
- **Anchor & Bookmark ID Convention**:
  - Module headers: `mod-q-<slug>` (Section I) and `mod-sol-<slug>` (Section II)
  - Questions: `q-001` through `q-100` (with sequential display `P01`..`P100` and module-relative `1.1`..`10.10`)
  - Solutions: `sol-001` through `sol-100`
  - Top-level anchors: `cover`, `resumen-ejecutivo`, `indice-general`, `seccion-preguntas`, `seccion-soluciones`
- **External PDF Sidebar Outline Hierarchy**:
  ```text
  1. Portada y Metadatos
  2. Resumen Ejecutivo y Guía de Entrevista
  3. Índice General (TOC)
  4. Sección I: 100 Preguntas de Entrevista
     +-- Módulo 1: Spring Core, IoC y Patrones Internos
     |     +-- P01. ... [Architect]
     |     +-- ... (P01..P10)
     +-- ... (Módulos 2..10)
  5. Sección II: Solucionario de Arquitectura
     +-- Módulo 1: Soluciones - Spring Core, IoC y Patrones Internos
     |     +-- S01. Solución: ...
     |     +-- ... (S01..S10)
     +-- ... (Módulos 2..10)
  ```
  Total outline nodes: 5 top-level + 20 module nodes + 100 question nodes + 100 solution nodes = **225 bookmarks**.

### 4. Verification Strategy
- **Choice**: Implement `scripts/verify_workbook.py` modeled directly on the reference workbook's verifier, checking:
  1. HTML integrity: every `href="#..."` resolves to an existing `id="..."`, and all `q-001..q-100` + `sol-001..sol-100` + 20 module anchors exist.
  2. PDF outline tree: total outline nodes >= 224 and all 5 root branches present.
  3. PDF interactive links: 100% of `/Subtype /Link` annotations resolve cleanly to `reader.named_destinations` (at least 220 links: 20 TOC + 100 question-to-solution + 100 solution-to-question).
  4. Code indentation preservation: `pdftotext` output retains both 2-space and 4-space indented code lines (verified via `inject_actualtext_indentation`).

## Risks / Trade-offs

- **Chrome Headless sandbox access**: `/opt/google/chrome/google-chrome` resides outside the workspace sandbox and Google Fonts (`@import url(...)`) requires network access if not cached locally. → Mitigation: Run the Chrome PDF compilation step with network/host access when needed, and specify clean local fallback font stacks (`'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif` and `'JetBrains Mono', 'DejaVu Sans Mono', Consolas, monospace`) so rendering remains sharp even fully offline.
- **Large document page-break balance (100 Q&A)**: Strict `page-break-inside: avoid` on very tall solution cards can leave half-empty pages. → Mitigation: Apply `page-break-inside: avoid` on question cards, headers, tables, callouts, and code blocks, while letting tall solution containers flow naturally across page boundaries.
- **Code snippet horizontal clipping in PDF**: Long Java package names or chained method calls can overflow narrow A4 columns. → Mitigation: Enforce `white-space: pre-wrap; overflow-wrap: anywhere` on `<pre>` and keep Java code lines under ~82 characters during authoring.
- **Content depth vs. maintainability across 100 items**: Writing 100 Architect-grade Q&As in a single monolithic script risks syntax errors or shallow filler. → Mitigation: Split content across 5 focused Python modules, enforce a uniform schema per entry (scenario, focus points, architectural answer, trade-offs, code/diagram where helpful, red flag), and run automated verification on every build.
