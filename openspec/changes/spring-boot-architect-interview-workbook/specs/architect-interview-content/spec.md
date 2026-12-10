# Spec Delta

## Purpose

Provides a structured, production-grounded bank of 100 technical interview questions and comprehensive architectural solutions tailored to a Software Architect role specializing in Spring Boot.

## ADDED Requirements

### Requirement: Complete 100-question coverage across 10 architectural modules
The content bank SHALL contain exactly 100 distinct technical interview questions paired 1-to-1 with 100 architectural solutions, organized into 10 thematic modules of 10 questions each covering Spring Core/IoC, Clean/Hexagonal/DDD/Modulith, MVC/WebFlux/Virtual Threads, Persistence/Transactions, Microservices, Event-Driven Messaging, Resilience/Caching, Spring Security/OAuth2, Observability/Cloud-Native, and Testing/System Design Use Cases.

#### Scenario: Module and question count validation
- **WHEN** the content bank is inspected across all modules
- **THEN** there are exactly 10 modules
- **AND** each module contains exactly 10 questions and 10 corresponding solutions
- **AND** every question has a unique sequential identifier from 1 to 100 mapped to a matching solution identifier

### Requirement: Architect-level question framing and seniority tagging
Each interview question SHALL be written in Spanish, framed around a realistic architectural scenario, trade-off, or production problem (rather than trivia), and tagged with an explicit seniority level (`Senior`, `Architect`, or `Staff / Principal`) plus key focus areas expected by the interviewer.

#### Scenario: Inspecting a question entry
- **WHEN** a reader views any question in the workbook
- **THEN** the entry displays its sequential number, descriptive title, seniority badge, realistic architectural context/prompt, and concrete discussion points expected in a technical interview

### Requirement: Structured architectural solutions with concise code examples
Each solution SHALL provide a direct executive answer, architectural rationale with explicit trade-offs or pattern comparisons, and an interview pitfall/red-flag callout; whenever a technical mechanism or pattern benefits from concrete illustration, the solution SHALL include a concise, idiomatic Spring Boot 3.x / Java 21+ code snippet (or configuration/diagram) kept intentionally focused and readable.

#### Scenario: Inspecting a solution entry
- **WHEN** a reader navigates to the solution for any question
- **THEN** the solution presents the core architectural answer, trade-offs/alternatives, and a highlighted interview tip or red flag
- **AND** any included code example uses modern Spring Boot 3.x / Java 21+ idioms and remains concise enough to fit cleanly without horizontal truncation
