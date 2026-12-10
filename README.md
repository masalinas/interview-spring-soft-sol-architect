# Guía de Entrevista Técnica: Spring Boot para Software Architect (101 Preguntas y Solucionario)

Cuaderno técnico en formato PDF A4 diseñado para preparar entrevistas técnicas de perfil **Software Architect** centradas en **Spring Boot 3.x y Java 21+**.

## Artefactos Generados

- **PDF principal (con índice interno clicable y 227 marcadores en panel lateral)**: `spring-boot-architect-interview-workbook.pdf`
- **HTML5 fuente compilado**: `docs/spring-boot-architect-interview-workbook.html`

## Estructura del Documento (10 Módulos · 101 Preguntas + 101 Soluciones)

| Módulo | Área Temática | Rango | Archivo fuente |
| :---: | :--- | :---: | :--- |
| **01** | Spring Core, IoC y Patrones Internos | `P01–P10` | `scripts/modules_core_arch.py` |
| **02** | Arquitectura Limpia, Hexagonal, DDD y Modulith | `P11–P20` | `scripts/modules_core_arch.py` |
| **03** | APIs, Spring MVC vs. WebFlux y Concurrencia Moderna | `P21–P30` | `scripts/modules_web_data.py` |
| **04** | Persistencia, Transacciones y Consistencia de Datos | `P31–P40` | `scripts/modules_web_data.py` |
| **05** | Microservicios y Patrones de Sistemas Distribuidos | `P41–P50` | `scripts/modules_distributed.py` |
| **06** | Event-Driven Architecture y Mensajería (Kafka / RabbitMQ) | `P51–P60` | `scripts/modules_distributed.py` |
| **07** | Resiliencia, Escalabilidad y Estrategias de Caching | `P61–P70` | `scripts/modules_resilience_sec.py` |
| **08** | Seguridad Enterprise (Spring Security 6, OAuth2/OIDC) | `P71–P80` | `scripts/modules_resilience_sec.py` |
| **09** | Observabilidad, Operabilidad y Cloud-Native / Kubernetes | `P81–P90` | `scripts/modules_cloud_cases.py` |
| **10** | Testing Estratégico, Gobernanza, Spring AI y Casos de Uso de System Design | `P91–P101` | `scripts/modules_cloud_cases.py` |

## Características Clave del PDF

- **Índice interno interactivo (TOC)**: tabla en 2 columnas con enlaces clicables hacia todos los módulos de la Sección I (Preguntas) y Sección II (Solucionario), más botón `↑ Índice` en cada cabecera de módulo.
- **Índice externo en panel lateral (Document Outlines)**: 227 marcadores jerárquicos inyectados vía `pypdf` (`Sección -> Módulo -> Pregunta/Solución`) con apertura configurada en `/UseOutlines`.
- **Navegación cruzada bidireccional**: cada pregunta incluye un enlace directo a su solución (`Ver Solución Arquitectónica →`) y cada solución incluye botón de retorno (`← Pregunta`).
- **Sangría preservada al copiar código**: marcado semántico ISO 32000-1 (`/ActualText`) inyectado en los bloques de código para mantener indentación de Java/YAML/ASCII al copiar o extraer texto.

## Cómo Regenerar y Verificar el PDF

### Requisitos
- Python 3 con `pypdf` instalado
- Google Chrome o Chromium (para renderizado headless `--print-to-pdf`)
- `pdftotext` (`poppler-utils`, opcional para verificar la extracción de sangría)

### Comandos

```bash
# 1. Generar el HTML y compilar el PDF con índice interno y marcadores laterales
python3 scripts/generate_html_pdf.py

# 2. Verificar integridad (101/101 Q&A, enlaces HTML/PDF, 227 marcadores y sangría)
python3 scripts/verify_workbook.py
```
