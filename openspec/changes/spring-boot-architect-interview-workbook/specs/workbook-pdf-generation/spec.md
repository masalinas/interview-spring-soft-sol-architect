# Spec Delta

## Purpose

Defines the visual formatting, structural layout, internal interactive navigation, external PDF sidebar outline, and code-copy fidelity required for the generated Spring Boot Software Architect interview workbook PDF.

## ADDED Requirements

### Requirement: Reference-aligned A4 visual design with Spring Boot branding
The publishing pipeline SHALL generate an A4 portrait PDF replicating the layout grammar of the reference Kubernetes workbook—cover page with badge and metadata grid, executive study guide, section banners, bordered question/solution cards, difficulty/seniority badges, dark-themed monospaced code blocks, semantic callout boxes, and running page footers—adapted to a Spring Boot accent palette while maintaining print-safe pagination.

#### Scenario: Rendering workbook visual structure
- **WHEN** the PDF workbook is generated
- **THEN** page 1 renders a dedicated cover page with title, subtitle, description, and a 4-item metadata grid
- **AND** every page beyond the cover displays consistent margins and a running footer with the workbook title and page number
- **AND** cards, banners, and code blocks avoid awkward mid-element splits or horizontal text overflow

### Requirement: Separated Question and Solution sections with bidirectional cross-links
The workbook SHALL organize the 100 items into two main sections—Section I (100 Interview Questions) and Section II (100 Architectural Solutions)—so candidates can practice without seeing answers prematurely, and SHALL provide clickable bidirectional navigation buttons linking each question directly to its solution and each solution back to its original question.

#### Scenario: Navigating between a question and its solution in the PDF
- **WHEN** a reader clicks the "Ver Solución" link on Question `N` in Section I
- **THEN** the PDF viewer jumps directly to the page containing Solution `N` in Section II
- **AND** clicking the "Volver a la Pregunta" link on Solution `N` jumps back to Question `N` in Section I

### Requirement: Internal clickable Table of Contents (TOC)
The workbook SHALL include an internal Table of Contents following the executive summary, presented in a clean two-column layout mirroring Section I (Modules 1–10 Questions) and Section II (Modules 1–10 Solutions), where every entry is a clickable internal PDF link resolving to the corresponding module heading.

#### Scenario: Navigating from the internal Table of Contents
- **WHEN** a reader clicks any module entry in the internal Table of Contents
- **THEN** the PDF viewer navigates directly to that module's start page in Section I or Section II

### Requirement: External PDF Sidebar Outline (Document Bookmarks)
The generated PDF SHALL embed a complete hierarchical PDF Document Outline (bookmarks) accessible from any standard PDF viewer's sidebar panel, containing top-level entries for Cover/Summary, Section I, and Section II, nested module entries (1–10 under both sections), and leaf entries for all 100 questions and all 100 solutions resolving to their exact pages.

#### Scenario: Opening the PDF viewer sidebar outline
- **WHEN** a reader opens the generated PDF in a PDF viewer and expands the sidebar outline panel
- **THEN** the sidebar displays the hierarchical tree of sections, 10 modules per section, and individual questions/solutions
- **AND** clicking any bookmark navigates directly to the exact page of that section, module, question, or solution

### Requirement: Code block indentation preservation on text extraction
Code blocks rendered in the PDF SHALL preserve leading whitespace and indentation semantics when copied from a PDF viewer or extracted via standard text-extraction utilities.

#### Scenario: Extracting or copying multi-line Java or YAML snippets
- **WHEN** text is extracted from code blocks in the generated PDF
- **THEN** multi-level indentation (2-space and 4-space indented lines) is preserved intact without collapsing leading whitespace
