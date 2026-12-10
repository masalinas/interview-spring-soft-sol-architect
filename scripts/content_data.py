# =============================================================================
# scripts/content_data.py
# Metadatos, Guía Metodológica de Entrevista y unificación de los 10 Módulos
# (101 Preguntas + 101 Soluciones para Software Architect en Spring Boot)
# =============================================================================
from modules_core_arch import MODULES_CORE_ARCH
from modules_web_data import MODULES_WEB_DATA
from modules_distributed import MODULES_DISTRIBUTED
from modules_resilience_sec import MODULES_RESILIENCE_SEC
from modules_cloud_cases import MODULES_CLOUD_CASES

METADATA = {
    "badge": "Spring Boot · Software Architect Interview Prep",
    "title": "Guía de Entrevista Técnica: Spring Boot para Software Architect",
    "title_part1": "101 Preguntas de Entrevista Técnica:",
    "title_part2": "Spring Boot Architect",
    "subtitle": "Banco de 101 Escenarios Reales, Patrones de Diseño, Arquitectura Distribuida, Spring AI y Solucionario con Spring Boot 3.x & Java 21+",
    "description": (
        "Manual intensivo de preparación para entrevistas técnicas de perfil Software Architect "
        "en el ecosistema Spring Boot. Combina fundamentos internos del framework, arquitectura "
        "Hexagonal/DDD/Modulith, concurrencia moderna con Virtual Threads, persistencia avanzada, "
        "microservicios, Event-Driven Architecture, resiliencia, seguridad enterprise, cloud-native, "
        "integración empresarial con Spring AI/RAG y casos de uso completos de System Design, "
        "con navegación cruzada bidireccional y marcadores jerárquicos para panel lateral."
    ),
    "stack": "Spring Boot 3.3+ · Spring Framework 6 · Spring AI · Java 21 LTS",
    "author": "Software Architecture Interview Workbook",
    "date": "2026"
}

SUMMARY_TEXT = """
<div style="background-color: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 12px 15px; margin-top: 8px; font-size: 8.5pt; line-height: 1.42;">
  <h3 style="color: #0f172a; margin: 0 0 6px 0; font-size: 10.5pt;">Cómo sacar el máximo partido a este cuaderno</h3>
  <p style="margin: 0 0 6px 0;">
    En una entrevista técnica de <strong>Software Architect</strong> centrada en Spring Boot, el entrevistador raramente busca definiciones memorizadas de anotaciones. Lo que evalúa es tu <strong>criterio de diseño</strong>: cómo manejas trade-offs, qué riesgos anticipas en producción, por qué eliges un patrón frente a otro y cómo evitas que las decisiones tácticas degraden la escalabilidad o mantenibilidad del sistema.
  </p>
  <p style="margin: 0 0 5px 0;">
    Este documento separa las <strong>101 Preguntas (Sección I)</strong> de las <strong>101 Soluciones (Sección II)</strong> con botones clicables bidireccionales para entrenar en <em>modo simulacro</em>:
  </p>
  <ol style="margin: 0 0 8px 0; padding-left: 18px;">
    <li style="margin-bottom: 2px;"><strong>Formula tu respuesta en voz alta (2–3 min):</strong> Empieza por la recomendación directa, aclara supuestos, detalla trade-offs (latencia, consistencia, coste operativo) y menciona observabilidad/testing.</li>
    <li style="margin-bottom: 2px;"><strong>Contrasta con la Sección II:</strong> Pulsa <em>Ver Solución Arquitectónica &rarr;</em> para revisar la respuesta, el ejemplo sencillo en Spring Boot 3.x / Java 21+, el <strong>Trade-off de Arquitecto</strong> y la <strong>Trampa de Entrevista</strong>.</li>
    <li style="margin-bottom: 0;"><strong>Prioriza tus áreas críticas:</strong> Usa el índice interno (página siguiente) o el <strong>panel lateral de marcadores del visor PDF</strong> para saltar a cualquier módulo, pregunta o solución.</li>
  </ol>

  <h4 style="color: #14532d; margin: 8px 0 4px 0; font-size: 9.2pt;">Mapa Curricular de los 10 Módulos (101 Preguntas)</h4>
  <table style="margin: 4px 0 8px 0; font-size: 7.7pt; line-height: 1.32;">
    <thead>
      <tr>
        <th style="width: 7%; padding: 4px 6px;">Mód.</th>
        <th style="width: 33%; padding: 4px 6px;">Área Temática</th>
        <th style="width: 12%; padding: 4px 6px;">Rango</th>
        <th style="width: 48%; padding: 4px 6px;">Foco Principal de Entrevista</th>
      </tr>
    </thead>
    <tbody>
      <tr><td style="padding: 3.5px 6px;"><strong>01</strong></td><td style="padding: 3.5px 6px;">Spring Core, IoC y Patrones Internos</td><td style="padding: 3.5px 6px;"><code>P01–P10</code></td><td style="padding: 3.5px 6px;">Ciclo de vida de Beans, Proxies JDK/CGLIB, AutoConfig, Scopes, GoF, AOP, AOT/GraalVM</td></tr>
      <tr><td style="padding: 3.5px 6px;"><strong>02</strong></td><td style="padding: 3.5px 6px;">Clean, Hexagonal, DDD y Modulith</td><td style="padding: 3.5px 6px;"><code>P11–P20</code></td><td style="padding: 3.5px 6px;">Puertos y Adaptadores, Monolito Modular, Spring Modulith, Agregados, ACL, Strangler Fig</td></tr>
      <tr><td style="padding: 3.5px 6px;"><strong>03</strong></td><td style="padding: 3.5px 6px;">APIs, MVC vs. WebFlux y Concurrencia</td><td style="padding: 3.5px 6px;"><code>P21–P30</code></td><td style="padding: 3.5px 6px;">Tomcat vs Netty, Virtual Threads (Java 21+), RFC 7807, Idempotencia, RestClient, Backpressure</td></tr>
      <tr><td style="padding: 3.5px 6px;"><strong>04</strong></td><td style="padding: 3.5px 6px;">Persistencia, Transacciones y Datos</td><td style="padding: 3.5px 6px;"><code>P31–P40</code></td><td style="padding: 3.5px 6px;">Trampas <code>@Transactional</code>, N+1, OSIV, HikariCP, Locking, Read Replicas, Flyway Zero-Downtime</td></tr>
      <tr><td style="padding: 3.5px 6px;"><strong>05</strong></td><td style="padding: 3.5px 6px;">Microservicios y Patrones Distribuidos</td><td style="padding: 3.5px 6px;"><code>P41–P50</code></td><td style="padding: 3.5px 6px;">Database-per-Service, Saga, Transactional Outbox + CDC, Gateway/BFF, ShedLock, CAP/PACELC</td></tr>
      <tr><td style="padding: 3.5px 6px;"><strong>06</strong></td><td style="padding: 3.5px 6px;">Event-Driven Architecture (Kafka / RabbitMQ)</td><td style="padding: 3.5px 6px;"><code>P51–P60</code></td><td style="padding: 3.5px 6px;">Kafka vs RabbitMQ, Semánticas de entrega, Ordering, DLT/Non-Blocking Retries, Schema Registry</td></tr>
      <tr><td style="padding: 3.5px 6px;"><strong>07</strong></td><td style="padding: 3.5px 6px;">Resiliencia, Escalabilidad y Caching</td><td style="padding: 3.5px 6px;"><code>P61–P70</code></td><td style="padding: 3.5px 6px;">Resilience4j (Circuit Breaker, Bulkhead, Retry+Jitter), Timeouts, Redis/Caffeine L1+L2, Stampede</td></tr>
      <tr><td style="padding: 3.5px 6px;"><strong>08</strong></td><td style="padding: 3.5px 6px;">Seguridad Enterprise (Spring Security 6)</td><td style="padding: 3.5px 6px;"><code>P71–P80</code></td><td style="padding: 3.5px 6px;">SecurityFilterChain, OAuth2/JWT vs Opaque, BFF para SPAs, mTLS/M2M, RBAC/ABAC, OWASP API</td></tr>
      <tr><td style="padding: 3.5px 6px;"><strong>09</strong></td><td style="padding: 3.5px 6px;">Observabilidad, Cloud-Native y K8s</td><td style="padding: 3.5px 6px;"><code>P81–P90</code></td><td style="padding: 3.5px 6px;">Micrometer/OpenTelemetry, Tracing, Alta cardinalidad, K8s Probes, JVM en contenedores, SLOs</td></tr>
      <tr><td style="padding: 3.5px 6px;"><strong>10</strong></td><td style="padding: 3.5px 6px;">Testing Estratégico, Spring AI y System Design</td><td style="padding: 3.5px 6px;"><code>P91–P101</code></td><td style="padding: 3.5px 6px;">Testcontainers, Contract Testing, ArchUnit, Spring AI/RAG + 6 Casos de System Design</td></tr>
    </tbody>
  </table>

  <h4 style="color: #14532d; margin: 8px 0 4px 0; font-size: 9.2pt;">Niveles de Exigencia (Badges)</h4>
  <ul style="margin: 0; padding-left: 18px; font-size: 8.1pt;">
    <li style="margin-bottom: 2px;"><span class="level-badge level-senior">Senior</span> Dominio sólido de fundamentos de Spring Boot, trampas comunes en producción y buenas prácticas de diseño.</li>
    <li style="margin-bottom: 2px;"><span class="level-badge level-architect">Architect</span> Selección de patrones, justificación de trade-offs sistémicos y diseño de soluciones resilientes y seguras.</li>
    <li style="margin-bottom: 0;"><span class="level-badge level-staff">Staff / Principal</span> Decisiones de alto impacto distribuido y organizativo (consistencia a escala, migraciones zero-downtime y System Design).</li>
  </ul>
</div>
"""

MODULES = (
    MODULES_CORE_ARCH
    + MODULES_WEB_DATA
    + MODULES_DISTRIBUTED
    + MODULES_RESILIENCE_SEC
    + MODULES_CLOUD_CASES
)
