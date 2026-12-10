# Proposal

## Why

Preparing for a senior technical interview focused on **Spring Boot from a Software Architect perspective** requires structured, production-grounded study material covering framework internals, architectural patterns, distributed systems trade-offs, and realistic system design scenarios. Creating a reproducible, high-polish PDF workbook modeled after the visual and navigational standards of the reference Kubernetes workbook (`k8s-exercises-workbook.pdf`) provides a portable, exam-ready study guide with both internal interactive navigation and an external PDF sidebar outline.

## What Changes

- Create a modular Python content bank containing **100 Spring Boot Software Architect interview questions and complete architectural solutions**, organized into **10 thematic modules (10 questions per module)** covering Spring Boot 3.x / Java 21+, patterns, Clean/Hexagonal/DDD architecture, concurrency, persistence, microservices, event-driven systems, resilience, security, observability, and system design use cases.
- Build an HTML5-to-PDF generation pipeline matching the visual layout and structural conventions of the reference workbook (cover page, executive methodology guide, two-column clickable internal Table of Contents, Section I Questions, Section II Solutions with bidirectional cross-links, callouts, difficulty/seniority badges, and dark code blocks) adapted to a Spring Boot accent palette.
- Inject a hierarchical **PDF Document Outline (sidebar bookmarks)** and ISO 32000-1 `/ActualText` indentation metadata using `pypdf` so readers can navigate every section, module, question, and solution from any PDF viewer's sidebar and copy code snippets cleanly.
- Add an automated verification script that validates all 100 questions/solutions, internal HTML and PDF links, sidebar outline completeness, and code indentation preservation.

## Capabilities

### New Capabilities

- `architect-interview-content`: Curated 100-question Spring Boot Software Architect interview bank (10 modules × 10 questions) with contextualized prompts, seniority badges, architectural answers, trade-off analyses, interview red flags, and concise Java 21+ / Spring Boot 3.x code snippets.
- `workbook-pdf-generation`: Reproducible HTML5 + CSS Print + Headless Chrome + `pypdf` publishing pipeline producing an A4 portrait PDF with internal clickable TOC, bidirectional question/solution cross-links, styled callouts/code blocks, `/ActualText` indentation preservation, and a full hierarchical sidebar bookmark tree.
- `workbook-verification`: Automated quality-assurance checks verifying 100/100 question-solution parity, zero broken HTML/PDF internal links, complete sidebar bookmark hierarchy, and preserved code indentation on text extraction.

### Modified Capabilities

<!-- None: this is a new workspace with no pre-existing specs. -->

## Impact

- New files to be added in the repository during implementation:
  - `scripts/content_data.py` and modular content files (`scripts/modules_*.py`) holding the 100 questions and solutions.
  - `scripts/generate_html_pdf.py` compiling the styled HTML5 document (`docs/spring-boot-architect-interview-workbook.html`) and final PDF (`spring-boot-architect-interview-workbook.pdf`).
  - `scripts/verify_workbook.py` for automated artifact verification.
  - `README.md` documenting how to regenerate and verify the workbook.
- Runtime dependencies (already present in the local environment): Python 3 with `pypdf`, Google Chrome / Chromium Headless for PDF rendering, and `pdftotext` (optional check for indentation verification).
