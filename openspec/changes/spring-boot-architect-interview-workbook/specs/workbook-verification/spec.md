# Spec Delta

## Purpose

Ensures automated, repeatable verification of the generated HTML and PDF workbook artifacts so broken links, missing questions/solutions, incomplete sidebar bookmarks, or corrupted code indentation are caught immediately.

## ADDED Requirements

### Requirement: Automated verification of content completeness and internal links
The verification suite SHALL inspect the generated HTML and PDF artifacts and fail with a non-zero exit status if any of the 100 questions or 100 solutions is missing, if any internal HTML anchor link targets a non-existent ID, or if any PDF `/Link` annotation fails to resolve to a valid named destination.

#### Scenario: All 100 questions, solutions, and links are valid
- **WHEN** the verification suite runs against a freshly generated workbook
- **THEN** it confirms 100 question anchors, 100 solution anchors, and 100% resolved internal HTML and PDF links
- **AND** it exits with status code `0`

#### Scenario: Broken link or missing question detected
- **WHEN** an internal anchor target is missing or fewer than 100 question/solution pairs exist
- **THEN** the verification suite reports the exact missing IDs or unresolved links
- **AND** it exits with a non-zero status code

### Requirement: Automated verification of PDF sidebar outline and code indentation
The verification suite SHALL verify that the generated PDF contains a populated hierarchical Document Outline covering all sections, modules, and 100 question + 100 solution bookmarks (at least 220 total outline entries), and SHALL verify that extracted code lines preserve multi-space indentation.

#### Scenario: Sidebar outline and indentation pass verification
- **WHEN** the verification suite inspects the generated PDF outline and extracted text
- **THEN** it confirms the root and nested outline node counts meet or exceed the expected 100-question/100-solution hierarchy
- **AND** it confirms indented code lines (2-space and 4-space prefixes) are present in the extracted text
