# =============================================================================
# scripts/modules_cloud_cases.py
# Módulos 9 y 10: Observabilidad, Operabilidad y Cloud-Native / Kubernetes (P81-P90)
# y Testing Estratégico, Gobernanza y Casos de Uso de System Design (P91-P100).
# =============================================================================

MODULE_OBSERVABILITY_CLOUD = {
    "id": "observability-cloud",
    "num": "9",
    "name": "Observabilidad, Operabilidad y Cloud-Native / Kubernetes",
    "tag": "P81–P90 · Cloud-Native & OTel",
    "description": (
        "Domina la operabilidad en producción con Spring Boot 3: observabilidad unificada "
        "mediante Micrometer y OpenTelemetry, logging estructurado y salud en Kubernetes. "
        "Además, aborda el empaquetado Cloud-Native, tuning de JVM en contenedores, diagnóstico "
        "avanzado en caliente, cold starts y gestión de fiabilidad basada en SLOs."
    ),
    "questions": [
        {
            "id": "q-081",
            "sol_id": "sol-081",
            "num": "P81 (9.1):",
            "short_num": "P81",
            "title": "Observabilidad en Spring Boot 3: Micrometer Observation API, OTLP y métricas RED/USE",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "Tu organización migra 25 microservicios de Spring Boot 2.7 a Spring Boot 3.3 y quiere "
                "unificar métricas (Prometheus) y trazas (Tempo/Jaeger vía OpenTelemetry) sin duplicar "
                "instrumentación manual en el código de negocio. ¿Cómo diseñas la capa de observabilidad "
                "con Micrometer Observation API y qué métricas RED y USE priorizas en tus dashboards?"
            ),
            "focus_points": [
                "Diferencia entre instrumentar por separado métricas/trazas vs usar Micrometer Observation API (<code>@Observed</code>, <code>ObservationRegistry</code>).",
                "Distinción entre <code>LowCardinalityKeyValue</code> (para métricas y trazas) y <code>HighCardinalityKeyValue</code> (solo para spans/trazas).",
                "Exportación dual eficiente: scrape <code>/actuator/prometheus</code> vs push OTLP hacia un OpenTelemetry Collector.",
                "Aplicación práctica de métricas RED (servicios/APIs) y USE (recursos JVM, pools HikariCP, CPU/memoria)."
            ],
            "interviewer_signal": (
                "Evalúa si el candidato entiende el cambio paradigmático de Spring Boot 3 («instrumenta una vez, "
                "observa de múltiples formas») y si sabe evitar el acoplamiento del dominio a un vendor de APM."
            ),
        },
        {
            "id": "q-082",
            "sol_id": "sol-082",
            "num": "P82 (9.2):",
            "short_num": "P82",
            "title": "Trazabilidad distribuida con Micrometer Tracing y W3C Trace Context en HTTP y Kafka",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Una petición de usuario atraviesa un API Gateway, dos microservicios Spring MVC que usan "
                "<code>RestClient</code> con Virtual Threads, un tópico de Apache Kafka y un consumidor asíncrono "
                "<code>@KafkaListener</code>, pero las trazas llegan fragmentadas como <code>traceId</code> independientes. "
                "¿Cómo garantizas la propagación de extremo a extremo con W3C Trace Context y qué estrategia "
                "de sampling aplicarías con 15.000 req/s?"
            ),
            "focus_points": [
                "Estándar W3C Trace Context (<code>traceparent</code> / <code>tracestate</code>) frente a B3 legacy y puente OTel (<code>micrometer-tracing-bridge-otel</code>).",
                "Propagación automática en clientes HTTP gestionados (<code>RestClient.Builder</code> inyectado) y en Kafka (<code>observationEnabled = true</code>).",
                "Pérdida de contexto en <code>@Async</code>, <code>CompletableFuture</code> y pools manuales: uso de <code>ContextExecutorService</code> / Micrometer Context Propagation.",
                "Head-based sampling en el borde vs Tail-based sampling en el OpenTelemetry Collector para capturar el 100% de errores y p99 lentos."
            ],
            "interviewer_signal": (
                "Comprueba experiencia real depurando trazas rotas en arquitecturas híbridas síncronas/asíncronas "
                "y dominio del impacto económico del sampling en entornos de alto volumen."
            ),
        },
        {
            "id": "q-083",
            "sol_id": "sol-083",
            "num": "P83 (9.3):",
            "short_num": "P83",
            "title": "Logging estructurado JSON, Correlation ID / MDC y el peligro de la alta cardinalidad en métricas",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "Tras desplegar una nueva métrica personalizada con la etiqueta <code>userId</code> y <code>orderId</code>, el "
                "servidor Prometheus del clúster ha entrado en OOMKill en 20 minutos; además, los logs en "
                "texto plano multilínea rompen las búsquedas en OpenSearch/ELK. ¿Cómo rediseñas la estrategia "
                "de logging estructurado y estableces guardrails contra la explosión de cardinalidad?"
            ),
            "focus_points": [
                "Logging estructurado en formato ECS/Logstash JSON nativo (Spring Boot 3.4 <code>logging.structured.format.console=ecs</code> o <code>logstash-logback-encoder</code>).",
                "Inyección automática de <code>traceId</code>, <code>spanId</code> y <code>correlationId</code> vía MDC y saneamiento de PII antes de emitir logs.",
                "Matemática de la explosión de cardinalidad en series temporales (producto cartesiano de labels en TSDB).",
                "Controles preventivos: <code>MeterFilter.maximumAllowableTags</code>, etiquetas acotadas y mover IDs únicos a logs/spans."
            ],
            "interviewer_signal": (
                "Valora la comprensión de los internals de una TSDB (Prometheus) y la capacidad de definir "
                "estándares de plataforma que impidan que un desarrollador tumbe el stack de monitorización."
            ),
        },
        {
            "id": "q-084",
            "sol_id": "sol-084",
            "num": "P84 (9.4):",
            "short_num": "P84",
            "title": "Health Probes en Kubernetes con Actuator: Liveness vs Readiness vs Startup Probe",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Durante un microcorte de 20 segundos en la base de datos PostgreSQL, todos los pods de tus "
                "12 microservicios Spring Boot comienzan a reiniciarse simultáneamente en bucle (<code>CrashLoopBackOff</code>), "
                "convirtiendo un incidente breve en una caída de 15 minutos por tormenta de reconexiones. "
                "¿Cuál fue el error de diseño en las probes de Kubernetes y cómo lo corriges con Spring Boot Actuator?"
            ),
            "focus_points": [
                "Por qué incluir la BD o servicios externos en el Liveness Probe provoca reinicios en cascada (thundering herd).",
                "Separación explícita mediante <code>management.endpoint.health.probes.enabled=true</code> (<code>/health/liveness</code> vs <code>/health/readiness</code>).",
                "Rol de <code>startupProbe</code> para aplicaciones Spring lentas al arrancar sin inflar los tiempos de detección de <code>livenessProbe</code>.",
                "Apagado elegante (<code>server.shutdown=graceful</code>) coordinado con <code>preStop</code> hook y <code>terminationGracePeriodSeconds</code> para cero errores 502."
            ],
            "interviewer_signal": (
                "Distingue claramente entre quién simplemente configura <code>/actuator/health</code> y un arquitecto que "
                "comprende la máquina de estados de kubelet, Endpoints/Service y el comportamiento bajo fallos parciales."
            ),
        },
        {
            "id": "q-085",
            "sol_id": "sol-085",
            "num": "P85 (9.5):",
            "short_num": "P85",
            "title": "Empaquetado Cloud-Native: Buildpacks vs Dockerfile multi-stage, Layered JARs y AppCDS",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "Tu pipeline CI/CD reconstruye y sube imágenes Docker de 650 MB por cada commit de una sola línea "
                "en un microservicio Spring Boot, y el escáner de seguridad reporta 40 CVEs en paquetes del SO "
                "base. ¿Cuándo eliges Cloud Native Buildpacks (Paketo) frente a un Dockerfile multi-stage con "
                "Layered JARs y cómo añades AppCDS (Class Data Sharing) para acelerar el arranque?"
            ),
            "focus_points": [
                "Anatomía de un Layered JAR / <code>jarmode=tools</code> en Spring Boot 3.3+ y ordenación óptima de capas para maximizar caché OCI.",
                "Ventajas y trade-offs de Cloud Native Buildpacks (<code>mvn spring-boot:build-image</code>): SBOM, parches de SO sin rebuild y reproducibilidad.",
                "Imágenes minimalistas (<code>distroless</code> / <code>jlink</code> custom JRE / <code>alpine</code> vs <code>debian-slim</code> con <code>glibc</code>) y ejecución non-root.",
                "Uso de AppCDS (<code>-XX:ArchiveClassesAtExit</code> / <code>-XX:SharedArchiveFile</code>) en build-time para recortar el arranque JVM un 30–50%."
            ],
            "interviewer_signal": (
                "Busca conocimiento práctico de contenedores OCI, seguridad de la cadena de suministro (SBOM, "
                "non-root, superficie mínima) y optimización real del tiempo de despliegue y autoescalado."
            ),
        },
        {
            "id": "q-086",
            "sol_id": "sol-086",
            "num": "P86 (9.6):",
            "short_num": "P86",
            "title": "Tuning de JVM en Kubernetes: MaxRAMPercentage, memoria nativa, OOMKilled y G1GC vs ZGC",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Un servicio Spring Boot con <code>limits.memory: 1Gi</code> y <code>-XX:MaxRAMPercentage=85</code> sufre reinicios "
                "<code>OOMKilled (Exit Code 137)</code> bajo picos de tráfico aunque el heap en Grafana nunca supera el 60%. "
                "¿Qué está consumiendo el resto de la memoria del cgroup, cómo dimensionas la memoria y CPU de la "
                "JVM en Kubernetes, y cuándo cambiarías de G1GC a ZGC generacional en Java 21+?"
            ),
            "focus_points": [
                "Fórmula de memoria total JVM: Heap + Metaspace + Code Cache + Thread Stacks (~1 MB/hilo) + Direct ByteBuffers + GC overhead.",
                "Por qué fijar <code>MaxRAMPercentage=85</code> en contenedores pequeños (512Mi–1Gi) conduce a <code>OOMKilled</code> del kernel Linux antes que a <code>OutOfMemoryError</code>.",
                "Por qué <code>limits.cpu</code> agresivos causan CFS Throttling severo en pausas GC y latencias p99 erráticas (requests vs limits).",
                "Criterios de selección de GC en Java 21+: SerialGC (contenedores muy pequeños), G1GC (equilibrio por defecto) y Generational ZGC (<code>-XX:+UseZGC -XX:+ZGenerational</code>) para latencia ultrabaja."
            ],
            "interviewer_signal": (
                "Evalúa dominio profundo del runtime JVM sobre cgroups v2; es una de las preguntas filtro más "
                "efectivas para roles de Software Architect en plataformas Java sobre Kubernetes."
            ),
        },
        {
            "id": "q-087",
            "sol_id": "sol-087",
            "num": "P87 (9.7):",
            "short_num": "P87",
            "title": "Diagnóstico en producción: Memory Leaks, CPU alta y Thread Contention con JFR y async-profiler",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "Un microservicio crítico en producción muestra un crecimiento lento de memoria Old Gen durante "
                "48 horas seguido de picos de CPU al 100% y latencias p99 de 8 segundos, sin errores evidentes en "
                "los logs. Tienes prohibido reiniciar sin capturar evidencia y no puedes degradar el tráfico con "
                "profilers intrusivos. ¿Cuál es tu protocolo paso a paso de diagnóstico en caliente?"
            ),
            "focus_points": [
                "Uso de Java Flight Recorder (JFR) continuo de bajo overhead (&lt;1–2%) activable vía <code>jcmd</code> sin reiniciar.",
                "Flame Graphs de CPU, Allocation y Wall-Clock/Locks mediante <code>async-profiler</code> (sin sesgo de safepoint).",
                "Estrategia segura para capturar Heap Dumps sin congelar tráfico: sacar el pod del Service (desactivar readiness / quitar label) antes de <code>jcmd GC.heap_dump</code>.",
                "Identificación de patrones típicos en Spring Boot: <code>ThreadLocal</code> sin <code>remove()</code>, cachés sin límites, pinning en Virtual Threads y contención en <code>synchronized</code>/pools."
            ],
            "interviewer_signal": (
                "Mide madurez operativa en incidentes SEV-1: capacidad de diagnosticar con rigor científico sin "
                "provocar un daño mayor al servicio en producción."
            ),
        },
        {
            "id": "q-088",
            "sol_id": "sol-088",
            "num": "P88 (9.8):",
            "short_num": "P88",
            "title": "Metodología 12-Factor App aplicada a Spring Boot en entornos Enterprise",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "Un equipo hereda una aplicación Spring Boot que compila un artefacto distinto por entorno "
                "(<code>mvn package -Pprod</code>), guarda archivos subidos en <code>/tmp/uploads</code> del contenedor, usa sesiones "
                "HTTP en memoria y ejecuta migraciones Flyway directamente desde 6 réplicas en paralelo al "
                "arrancar. ¿Qué principios de 12-Factor está violando y cómo lo refactorizas para Cloud-Native?"
            ),
            "focus_points": [
                "Separación estricta Build–Release–Run: un único artefacto inmutable (imagen OCI) promocionado entre dev, staging y prod.",
                "Externalización de configuración (env vars, ConfigMaps, Secrets/Vault, <code>spring.config.import</code>) sin perfiles compilados.",
                "Procesos stateless y backing services intercambiables (Object Storage S3/GCS en lugar de disco local; Redis para estado compartido).",
                "Procesos administrativos (Factor XII): migraciones de esquema mediante Kubernetes Jobs / InitContainers o estrategia expand-and-contract."
            ],
            "interviewer_signal": (
                "Comprueba que el candidato no solo recita los 12 factores, sino que sabe aterrizarlos a "
                "problemas cotidianos de despliegue continuo con Spring Boot y Kubernetes."
            ),
        },
        {
            "id": "q-089",
            "sol_id": "sol-089",
            "num": "P89 (9.9):",
            "short_num": "P89",
            "title": "Aceleración de Cold Start para Scale-to-Zero: GraalVM Native vs Project CRaC vs AppCDS",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Diseñas un conjunto de servicios event-driven sobre Knative / Cloud Run con requisito de "
                "scale-to-zero y cold start inferior a 300 ms, pero algunos servicios usan reflexión dinámica "
                "(MapStruct, Jackson polimórfico, drivers JDBC, librerías legacy) y necesitan alto throughput "
                "sostenido cuando reciben tráfico. ¿Cómo decides entre Spring AOT/GraalVM Native Image, Project "
                "CRaC y AppCDS / Project Leyden?"
            ),
            "focus_points": [
                "Comparativa de tiempo de arranque, consumo de RAM, tiempo de compilación CI y throughput pico (JIT C2 vs AOT).",
                "Limitaciones reales de GraalVM Native Image: closed-world assumption, <code>RuntimeHints</code>, pérdida de optimizaciones JIT adaptativas y profilers JVM clásicos.",
                "Cómo funciona Project CRaC (Checkpoint/Restore vía CRIU) con Spring Boot 3.2+: calentamiento previo y gestión de recursos abiertos (<code>Lifecycle</code>).",
                "AppCDS y Spring AOT sobre JVM estándar como camino pragmático de bajo riesgo frente a Native."
            ],
            "interviewer_signal": (
                "Evalúa criterio arquitectónico basado en datos y trade-offs: rechaza la respuesta dogmática de "
                "«usar GraalVM para todo» y valora la adecuación al perfil de carga."
            ),
        },
        {
            "id": "q-090",
            "sol_id": "sol-090",
            "num": "P90 (9.10):",
            "short_num": "P90",
            "title": "SLIs, SLOs, Error Budgets y alertas basadas en Burn Rate en microservicios Spring Boot",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "El equipo de guardia recibe 80 alertas semanales por «CPU &gt; 80%» y «Memoria &gt; 85%» que en su "
                "mayoría son falsos positivos, mientras que una degradación de latencia p99 en el checkout pasó "
                "desapercibida durante 45 minutos. ¿Cómo rediseñas la estrategia de fiabilidad con SLIs, SLOs, "
                "Error Budgets y alertas multi-ventana de Burn Rate?"
            ),
            "focus_points": [
                "Definición de SLIs orientados al usuario (disponibilidad de requests válidos y latencia p95/p99 de negocio) frente a métricas de infraestructura.",
                "Cálculo del Error Budget (ej. SLO 99,9% en 30 días = 43,2 minutos de margen de error) y política de gobernanza al agotarlo.",
                "Alertas multi-window, multi-burn-rate (SRE Workbook): tasa rápida (14,4x en 1h/5m para page inmediato) vs tasa lenta (ticket).",
                "Instrumentación de histogramas nativos / SLO buckets en Spring Boot (<code>management.metrics.distribution.slo</code>) para cálculos precisos en Prometheus."
            ],
            "interviewer_signal": (
                "Distingue a un Staff/Principal Architect capaz de alinear la ingeniería de plataformas con el "
                "riesgo de negocio, eliminando la fatiga de alertas y gobernando la velocidad de entrega."
            ),
        },
    ],
    "solutions": [
        {
            "id": "sol-081",
            "q_id": "q-081",
            "num": "S81 (9.1):",
            "short_num": "S81",
            "title": "Observabilidad en Spring Boot 3: Micrometer Observation API, OTLP y métricas RED/USE",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> En Spring Boot 3 la abstracción central es <strong>Micrometer Observation API</strong> (<code>ObservationRegistry</code> y <code>@Observed</code>). En lugar de ensuciar la lógica de negocio llamando por separado a <code>MeterRegistry</code> (métricas), <code>Tracer</code> (spans) y loggers, declaras una única <em>Observation</em> y distintos <code>ObservationHandler</code> producen automáticamente un Timer/Counter en Prometheus, un Span OTel y eventos de log correlacionados.</p>
<table>
  <thead>
    <tr><th>Framework</th><th>Foco</th><th>Señales clave en Spring Boot 3</th></tr>
  </thead>
  <tbody>
    <tr><td><strong>RED</strong></td><td>Experiencia del servicio (APIs/consumers)</td><td><strong>R</strong>ate (<code>http.server.requests</code>), <strong>E</strong>rrors (5xx / fallos negocio), <strong>D</strong>uration (histogramas p95/p99).</td></tr>
    <tr><td><strong>USE</strong></td><td>Saturación de recursos (infra/JVM)</td><td><strong>U</strong>tilization (CPU, HikariCP active), <strong>S</strong>aturation (<code>hikaricp.connections.pending</code>, colas Tomcat), <strong>E</strong>rrors (timeouts, OOM).</td></tr>
  </tbody>
</table>
<p>Para desacoplar el microservicio del backend de observabilidad, se recomienda enviar trazas y métricas OTLP hacia un <strong>OpenTelemetry Collector</strong> (DaemonSet o Gateway) o combinar scrape de Prometheus (<code>/actuator/prometheus</code>) con push OTLP para trazas, separando estrictamente etiquetas de baja y alta cardinalidad:</p>
<pre><code>@Service
public class PaymentObservationService {

  private final ObservationRegistry registry;

  public PaymentObservationService(ObservationRegistry registry) {
    this.registry = registry;
  }

  public Receipt authorize(String provider, String orderId) {
    return Observation.createNotStarted("payment.authorize", registry)
        .lowCardinalityKeyValue("provider", provider)  // Métricas y spans
        .highCardinalityKeyValue("order.id", orderId)  // Solo spans/trazas
        .observe(() -&gt; executeGatewayCall(provider, orderId));
  }
}</code></pre>
<ul>
  <li><strong>Soporte declarativo:</strong> añadiendo <code>spring-boot-starter-aop</code> y registrando el bean <code>ObservedAspect</code>, basta anotar métodos de casos de uso con <code>@Observed(name = "checkout.confirm", lowCardinalityKeyValues = {"channel", "web"})</code>.</li>
  <li><strong>Separación de tráfico de gestión:</strong> expón Actuator en un puerto interno dedicado (<code>management.server.port=8081</code>) no enrutado por el Ingress público.</li>
</ul>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Usar OTLP push directo contra un OpenTelemetry Collector simplifica la arquitectura multi-señal (métricas + trazas + logs con un solo protocolo), pero el modelo pull de Prometheus sigue ofreciendo mejor detección de instancias caídas (<code>up == 0</code>) y menor acoplamiento ante picos de tráfico. En empresas grandes suele coexistir Prometheus scrape para alertas críticas + OTel Collector para trazas y enriquecimiento.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Responder que usarás el agente Java de OpenTelemetry junto con Micrometer Tracing sin coordinarlos provoca doble instrumentación y spans duplicados; igualmente, mezclar <code>highCardinalityKeyValue</code> como tag de métrica Prometheus es un error grave de diseño.
</div>
""",
        },
        {
            "id": "sol-082",
            "q_id": "q-082",
            "num": "S82 (9.2):",
            "short_num": "S82",
            "title": "Trazabilidad distribuida con Micrometer Tracing y W3C Trace Context en HTTP y Kafka",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Las trazas se fragmentan por tres causas recurrentes: (1) instanciar clientes HTTP con <code>RestClient.create()</code> en lugar de inyectar el <code>RestClient.Builder</code> autoconfigurado; (2) no habilitar la observación explícitamente en <code>KafkaTemplate</code> y <code>ConcurrentKafkaListenerContainerFactory</code>; y (3) perder el <code>ThreadLocal</code> del contexto de traza al saltar a hilos asíncronos (<code>@Async</code>, <code>CompletableFuture</code> o ejecutores manuales).</p>
<ul>
  <li><strong>Propagación estándar W3C:</strong> con <code>micrometer-tracing-bridge-otel</code>, Spring Boot 3 propaga por defecto la cabecera <code>traceparent</code> (versión-traceId-spanId-flags) tanto en headers HTTP como en headers de registros Kafka.</li>
  <li><strong>Context Propagation en asincronía:</strong> decora tus ejecutores con <code>ContextExecutorService.wrap(...)</code> o configura un <code>TaskDecorator</code> basado en <code>ContextSnapshotFactory</code> para que el <code>Observation</code> activo cruce fronteras de hilo (incluidos Virtual Threads).</li>
  <li><strong>Estrategia de Sampling a 15.000 req/s:</strong> aplicar 100% de muestreo dispararía costes de red y almacenamiento. La arquitectura recomendada es <strong>Tail-based Sampling</strong> en una capa de OpenTelemetry Collectors (con enrutamiento por <code>traceId</code> vía LoadBalancing Exporter): se retiene el 100% de trazas con error o latencia &gt; p99 y solo un 1–5% del tráfico sano.</li>
</ul>
<pre><code>@Configuration
public class TracingPropagationConfig {

  @Bean
  RestClient billingClient(RestClient.Builder builder) {
    // Usar el Builder inyectado garantiza inyección de header W3C traceparent
    return builder.baseUrl("http://billing-svc").build();
  }

  @Bean
  KafkaTemplate&lt;String, String&gt; kafkaTemplate(
      ProducerFactory&lt;String, String&gt; pf) {
    var template = new KafkaTemplate&lt;&gt;(pf);
    template.setObservationEnabled(true); // Propaga traceparent en Kafka
    return template;
  }

  @Bean
  ContainerCustomizer&lt;String, String,
      ConcurrentMessageListenerContainer&lt;String, String&gt;&gt; kafkaObsCustomizer(
      ConcurrentKafkaListenerContainerFactory&lt;String, String&gt; f) {
    f.getContainerProperties().setObservationEnabled(true);
    return container -&gt; {};
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  <strong>Head-based sampling</strong> (decidir en el API Gateway con <code>management.tracing.sampling.probability=0.05</code>) es barato y stateless, pero puede descartar justo la petición fallida que necesitas depurar. <strong>Tail-based sampling</strong> garantiza capturar anomalías al 100%, a cambio de mantener estado en memoria en los OTel Collectors y exigir afinidad por <code>traceId</code> entre réplicas del collector.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Afirmar que «Spring Cloud Sleuth se encarga automáticamente de esto» delata conocimiento obsoleto: Sleuth fue discontinuado en Spring Boot 3 y reemplazado por Micrometer Tracing. También es red flag olvidar habilitar <code>observationEnabled</code> en Kafka o usar <code>new RestTemplate()</code> sin instrumentar.
</div>
""",
        },
        {
            "id": "sol-083",
            "q_id": "q-083",
            "num": "S83 (9.3):",
            "short_num": "S83",
            "title": "Logging estructurado JSON, Correlation ID / MDC y el peligro de la alta cardinalidad en métricas",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Cada combinación única de nombre de métrica y valores de etiquetas genera una <strong>serie temporal (time series)</strong> independiente en memoria dentro de Prometheus. Añadir <code>userId</code> (500k valores) y <code>orderId</code> (2M valores) crea un producto cartesiano de millones de series que agota la RAM del servidor TSDB en minutos. Los identificadores únicos pertenecen exclusivamente a <strong>logs estructurados</strong> y <strong>atributos de trazas</strong>, nunca a etiquetas de métricas.</p>
<ul>
  <li><strong>Logging JSON estructurado:</strong> emite una sola línea JSON por evento a <code>stdout</code> (esquema ECS o Logstash). Desde Spring Boot 3.4 basta activar <code>logging.structured.format.console=ecs</code> (o usar <code>logstash-logback-encoder</code> en 3.1–3.3), eliminando el problema de stacktraces multilínea partidos por Fluent Bit.</li>
  <li><strong>Correlación automática vía MDC:</strong> Micrometer Tracing rellena <code>traceId</code> y <code>spanId</code> en el MDC automáticamente; añade un filtro HTTP ligero para propagar un <code>X-Correlation-Id</code> de negocio limpiándolo siempre en bloque <code>finally</code> para evitar fugas entre peticiones en hilos reutilizados.</li>
  <li><strong>Guardrails en plataforma contra alta cardinalidad:</strong> registra un <code>MeterFilter</code> global que acote el número máximo de tags permitidos y normalice rutas URI (<code>/orders/{id}</code>, nunca <code>/orders/98412</code>).</li>
</ul>
<pre><code>@Configuration
public class MetricsGuardrailConfig {

  @Bean
  MeterFilter cardinalityProtectionFilter() {
    return MeterFilter.maximumAllowableTags(
        "payment.authorize", "provider", 50,
        MeterFilter.deny() // Bloquea tags inesperados antes de saturar TSDB
    );
  }

  @Bean
  MeterFilter denyDangerousTags() {
    return MeterFilter.ignoreTags("userId", "orderId", "sessionId", "email");
  }
}</code></pre>
<p>En <code>application.yml</code> (Spring Boot 3.4+):</p>
<pre><code>logging:
  structured:
    format:
      console: ecs
    ecs:
      service:
        name: ${spring.application.name}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Usar <code>MeterFilter.maximumAllowableTags</code> con <code>MeterFilter.deny()</code> protege la estabilidad del clúster Prometheus sacrificando visibilidad parcial de la métrica mal instrumentada. Combínalo con una métrica interna o log de advertencia una sola vez cuando se alcance el tope para detectar el bug en staging.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Proponer «subir la RAM de Prometheus» o «aumentar el intervalo de scrape» ante un problema de cardinalidad: eso solo pospone el OOMKill unas horas. Otro red flag es escribir logs directamente desde la app hacia Elasticsearch/OpenSearch por HTTP bloqueando hilos en lugar de escribir a <code>stdout</code>.
</div>
""",
        },
        {
            "id": "sol-084",
            "q_id": "q-084",
            "num": "S84 (9.4):",
            "short_num": "S84",
            "title": "Health Probes en Kubernetes con Actuator: Liveness vs Readiness vs Startup Probe",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> El incidente se produjo porque el <code>livenessProbe</code> apuntaba a <code>/actuator/health</code> (que agrega el <code>DataSourceHealthIndicator</code>). Cuando PostgreSQL parpadeó, kubelet interpretó que los pods estaban «muertos» y los mató todos a la vez. Un reinicio de pod <strong>no arregla una base de datos externa caída</strong>; solo destruye cachés, dispara consumo de CPU y provoca una tormenta de reconexiones al volver.</p>
<table>
  <thead>
    <tr><th>Probe K8s</th><th>Endpoint Actuator</th><th>Pregunta que responde</th><th>¿Incluir BD/Externos?</th></tr>
  </thead>
  <tbody>
    <tr><td><strong>Startup</strong></td><td><code>/actuator/health/liveness</code></td><td>¿Terminó de arrancar Spring sin matar aún el pod?</td><td><strong>No</strong> (protege arranques lentos).</td></tr>
    <tr><td><strong>Liveness</strong></td><td><code>/actuator/health/liveness</code></td><td>¿La JVM está viva o en deadlock/estado irrecuperable?</td><td><strong>NUNCA</strong> (solo <code>livenessState</code> interno).</td></tr>
    <tr><td><strong>Readiness</strong></td><td><code>/actuator/health/readiness</code></td><td>¿Este pod puede recibir tráfico HTTP ahora?</td><td><strong>Solo</strong> si es dependencia crítica local y con cautela (evitar vaciar el 100% de endpoints).</td></tr>
  </tbody>
</table>
<pre><code># application.yml (Spring Boot 3.x)
server:
  shutdown: graceful
spring:
  lifecycle:
    timeout-per-shutdown-phase: 25s
management:
  endpoint:
    health:
      probes:
        enabled: true
      group:
        liveness:
          include: livenessState
        readiness:
          include: readinessState # Evita caída total si externo usa fallback</code></pre>
<p>En el Deployment de Kubernetes, combina <code>startupProbe</code> con un hook <code>preStop: sleep 5</code> para dar tiempo a que <code>kube-proxy</code> / Ingress retiren la IP del pod antes de que Spring cierre el listener HTTP (<code>terminationGracePeriodSeconds: 35</code>).</p>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Incluso en <strong>Readiness</strong>, incluir una dependencia externa como la BD tiene un matiz delicado: si la BD cae para todos los pods, sacar todos los pods del Service provoca errores 503 genéricos del Ingress en lugar de permitir que tu aplicación devuelva respuestas degradadas desde caché o un 503 estructurado con <code>Retry-After</code>. Úsalo en Readiness solo para dependencias locales o fallos específicos de un pod (ej. pool corrupto o fallo de carga inicial).
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Decir que «Liveness debe comprobar la conexión a base de datos y Redis para reiniciar el pod si se pierde la red» es una red flag clásica en entrevistas de Cloud-Native Architect porque garantiza caídas en cascada.
</div>
""",
        },
        {
            "id": "sol-085",
            "q_id": "q-085",
            "num": "S85 (9.5):",
            "short_num": "S85",
            "title": "Empaquetado Cloud-Native: Buildpacks vs Dockerfile multi-stage, Layered JARs y AppCDS",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Copiar un <em>fat JAR</em> único en una capa Docker invalida cientos de megabytes en cada cambio de código. Spring Boot 3.3+ introduce el extractor nativo <code>-Djarmode=tools extract</code> que separa dependencias estables, snapshot dependencies y código de aplicación en capas OCI independientes, permitiendo además generar un archivo <strong>AppCDS (Class Data Sharing)</strong> en build-time para acelerar el arranque entre un 30% y un 50%.</p>
<table>
  <thead>
    <tr><th>Criterio</th><th>Cloud Native Buildpacks (Paketo)</th><th>Dockerfile Multi-stage + Layered JAR</th></tr>
  </thead>
  <tbody>
    <tr><td><strong>Gobernanza / Seguridad</strong></td><td>Genera SBOM, usuario non-root, memoria calculadora automática y <em>rebase</em> de SO sin recompilar app.</td><td>Control total sobre imagen base (<code>distroless</code> / <code>jlink</code>), pero requiere mantener Dockerfiles y parches.</td></tr>
    <tr><td><strong>Cuándo elegirlo</strong></td><td>Plataformas con decenas de microservicios estandarizados sin necesidades exóticas de SO.</td><td>Necesidad de binarios nativos específicos, <code>jlink</code> a medida o pipelines con Docker cache estricta.</td></tr>
  </tbody>
</table>
<pre><code># Dockerfile multi-stage con Spring Boot 3.3+ extract y AppCDS
FROM eclipse-temurin:21-jre-jammy AS builder
WORKDIR /app
COPY target/orders-service.jar app.jar
RUN java -Djarmode=tools -jar app.jar extract --layers --destination extracted
RUN java -XX:ArchiveClassesAtExit=extracted/application/app.jsa \
    -Dspring.context.exit=onRefresh \
    -jar extracted/application/app.jar

FROM gcr.io/distroless/java21-debian12:nonroot
WORKDIR /app
COPY --from=builder /app/extracted/dependencies/ ./
COPY --from=builder /app/extracted/spring-boot-loader/ ./
COPY --from=builder /app/extracted/snapshot-dependencies/ ./
COPY --from=builder /app/extracted/application/ ./
ENTRYPOINT ["java", "-XX:SharedArchiveFile=app.jsa", "-jar", "app.jar"]</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  <code>distroless</code> minimiza drásticamente las CVEs y el tamaño de imagen, pero carece de shell (<code>sh</code>) y herramientas de depuración (<code>jcmd</code>). Para diagnosticar en Kubernetes, combínalo con <strong>Ephemeral Containers</strong> (<code>kubectl debug --target=app</code>) montando una imagen con JDK/async-profiler cuando ocurra un incidente.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Usar una imagen con JDK completo como runtime final, correr el proceso como <code>root</code> o meter <code>COPY target/*.jar</code> en una sola capa sin extracción. También es error común entrenar AppCDS con una versión distinta de JVM a la imagen de ejecución (el archivo <code>.jsa</code> exige exactamente el mismo binario JVM).
</div>
""",
        },
        {
            "id": "sol-086",
            "q_id": "q-086",
            "num": "S86 (9.6):",
            "short_num": "S86",
            "title": "Tuning de JVM en Kubernetes: MaxRAMPercentage, memoria nativa, OOMKilled y G1GC vs ZGC",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> El pod recibe <code>OOMKilled (Exit 137)</code> porque la memoria RSS del proceso JVM excedió el límite de <code>1Gi</code> del cgroup Linux. <code>-XX:MaxRAMPercentage=85</code> reserva ~870 MB solo para el <strong>Heap</strong>, dejando apenas ~154 MB para toda la memoria nativa (<em>off-heap</em>): Metaspace (~120–180 MB en Spring Boot), Code Cache (~64–128 MB), Thread Stacks (~1 MB por hilo de plataforma), Direct ByteBuffers (Netty/NIO) y estructuras internas del GC.</p>
<ul>
  <li><strong>Dimensionamiento saludable:</strong> en contenedores de 1–2 GiB, limita el heap al <strong>50–65%</strong> (o calcula explícitamente <code>Heap = Limit - HeadroomNativo</code>), acota <code>-XX:MaxMetaspaceSize</code> y <code>-XX:MaxDirectMemorySize</code>, y habilita Native Memory Tracking (<code>-XX:NativeMemoryTracking=summary</code>) en pruebas de carga para medir la huella real.</li>
  <li><strong>CPU Requests vs Limits:</strong> fijar <code>limits.cpu</code> bajos (ej. 500m) provoca <em>CFS Quota Throttling</em> durante ciclos paralelos del GC o arranque de Spring, disparando la latencia p99. En clústeres dedicados suele recomendarse fijar <code>requests.cpu</code> realistas y evitar <code>limits.cpu</code> artificialmente restrictivos (o asignar al menos 2 cores para que la JVM habilite G1GC en lugar de SerialGC).</li>
</ul>
<table>
  <thead>
    <tr><th>Recolector (Java 21+)</th><th>Objetivo principal</th><th>Cuándo elegirlo en Spring Boot</th></tr>
  </thead>
  <tbody>
    <tr><td><strong>SerialGC</strong></td><td>Mínima huella nativa</td><td>Contenedores pequeños (&lt;1.5 GiB, 1 vCPU) con tráfico moderado.</td></tr>
    <tr><td><strong>G1GC (default)</strong></td><td>Equilibrio throughput / pausas</td><td>Mayoría de microservicios (2–16 GiB, pausas típicas 20–100 ms).</td></tr>
    <tr><td><strong>Generational ZGC</strong></td><td>Pausas sub-milisegundo (&lt;1 ms)</td><td>Servicios latency-sensitive (trading, gateways, heaps &ge; 4 GiB) asumiendo ~10–15% más CPU/headroom.</td></tr>
  </tbody>
</table>
<pre><code># Flags recomendadas para contenedor 2Gi con Java 21 + Generational ZGC
JAVA_TOOL_OPTIONS="
  -XX:+UseContainerSupport
  -XX:InitialRAMPercentage=60.0
  -XX:MaxRAMPercentage=60.0
  -XX:MaxDirectMemorySize=128m
  -XX:+UseZGC -XX:+ZGenerational
  -XX:+ExitOnOutOfMemoryError
  -XX:+HeapDumpOnOutOfMemoryError
  -XX:HeapDumpPath=/tmp/dumps"</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Añadir <code>-XX:+ExitOnOutOfMemoryError</code> evita pods «zombi» que siguen respondiendo parcialmente tras un OOM interno, pero exige que <code>HeapDumpPath</code> apunte a un volumen efímero (<code>emptyDir</code>) con tamaño suficiente o un almacenamiento dedicado si necesitas analizar el dump tras el fallo.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Responder que «solo hay que poner <code>-Xmx1024m</code> igual al límite del contenedor» o confundir <code>java.lang.OutOfMemoryError</code> (excepción JVM) con <code>OOMKilled / Exit Code 137</code> (terminación por el kernel Linux OOM killer del cgroup).
</div>
""",
        },
        {
            "id": "sol-087",
            "q_id": "q-087",
            "num": "S87 (9.7):",
            "short_num": "S87",
            "title": "Diagnóstico en producción: Memory Leaks, CPU alta y Thread Contention con JFR y async-profiler",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Ante una fuga lenta de Old Gen acompañada de CPU al 100% (síntoma clásico de <em>GC thrashing</em> intentando liberar memoria sin éxito), el protocolo de un Staff Engineer prioriza <strong>preservar el tráfico</strong> y <strong>capturar telemetría de bajo impacto</strong> antes de cualquier acción destructiva:</p>
<ol>
  <li><strong>Evidencia sin impacto (JFR + async-profiler):</strong> lanza una grabación <strong>Java Flight Recorder</strong> de 60–120 s (overhead &lt;1–2%) para capturar tasas de asignación, pausas GC, bloqueos de monitores y <em>OldObjectSample</em> (detección de fugas sin heap dump completo). Complementa con <code>async-profiler</code> en modo <code>cpu</code>, <code>alloc</code> y <code>lock</code> para generar Flame Graphs libres del sesgo de safepoint.</li>
  <li><strong>Aislamiento seguro (Quarantine Pod):</strong> antes de tomar un Heap Dump (que ejecuta una pausa <em>Stop-The-World</em> de segundos), retira el pod del balanceador eliminando su label del <code>Service</code> (<code>kubectl label pod ... app-</code>). El Deployment levantará un reemplazo sano mientras el pod enfermo queda vivo y aislado para autopsia.</li>
  <li><strong>Captura y análisis offline:</strong> extrae 3 Thread Dumps separados por 5 segundos (detectar hilos bloqueados o pinning en Virtual Threads con <code>-Djdk.tracePinnedThreads=full</code>), realiza el Heap Dump con <code>jcmd</code> y analízalo en Eclipse MAT (<em>Dominator Tree</em> y <em>Path to GC Roots</em>).</li>
</ol>
<pre><code># 1. Grabar JFR en caliente (sin reiniciar la JVM)
jcmd 1 JFR.start name=prod-diag settings=profile duration=120s \
     filename=/tmp/diag.jfr

# 2. Flame Graph de CPU y Contención de Locks con async-profiler
asprof -d 45 -e wall -f /tmp/wall-flame.html 1
asprof -d 45 -e lock -f /tmp/lock-flame.html 1

# 3. Solo tras aislar el pod del Service: Heap Dump y Thread Dump
jcmd 1 Thread.print &gt; /tmp/threads-1.txt
jcmd 1 GC.heap_dump /tmp/heap-live.hprof</code></pre>
<p><strong>Causas frecuentes en Spring Boot:</strong> cachés locales sin política de expiración/tamaño máximo (<code>ConcurrentHashMap</code> artesanal), <code>ThreadLocal</code> sin <code>remove()</code> en filtros servlet, carga sin paginar de entidades JPA en el contexto de persistencia o hilos bloqueados esperando conexiones HikariCP.</p>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Activar <strong>JFR Continuous Profiling</strong> en producción (ej. Pyroscope / Datadog Continuous Profiler) consume ~1–2% de CPU permanente, pero elimina el dilema de «llegar tarde al incidente» cuando el pod ya se reinició por OOM antes de que un ingeniero pudiera conectarse.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Ejecutar <code>jmap -dump:live</code> directamente sobre un pod que sigue recibiendo tráfico de producción: congelará todas las peticiones durante segundos, disparará timeouts en cascada y puede hacer que el liveness probe mate el pod a mitad del volcado.
</div>
""",
        },
        {
            "id": "sol-088",
            "q_id": "q-088",
            "num": "S88 (9.8):",
            "short_num": "S88",
            "title": "Metodología 12-Factor App aplicada a Spring Boot en entornos Enterprise",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> El servicio descrito incumple al menos cinco factores críticos que impiden escalar horizontalmente y desplegar de forma reproducible. La refactorización hacia una aplicación Spring Boot Cloud-Native sigue este mapeo concreto:</p>
<table>
  <thead>
    <tr><th>Violación detectada</th><th>Factor 12-Factor</th><th>Remediación en Spring Boot 3 + K8s</th></tr>
  </thead>
  <tbody>
    <tr><td>Compilar por entorno (<code>-Pprod</code>)</td><td>III. Config &amp; V. Build-Release-Run</td><td>Construir <strong>una sola imagen OCI inmutable</strong>; inyectar config por env vars / ConfigMaps / Secrets vía <code>spring.config.import</code>.</td></tr>
    <tr><td>Archivos en <code>/tmp/uploads</code></td><td>IV. Backing Services &amp; VI. Processes</td><td>Procesos 100% stateless; almacenar ficheros en S3/GCS (vía presigned URLs) y externalizar sesiones en Redis (Spring Session) o usar JWT stateless.</td></tr>
    <tr><td>Flyway en 6 réplicas al arrancar</td><td>XII. Admin Processes</td><td>Desactivar <code>spring.flyway.enabled=false</code> en el pod app y ejecutar migraciones como <strong>Kubernetes Job / Helm pre-upgrade hook</strong> con esquema <em>expand-and-contract</em>.</td></tr>
    <tr><td>Logs en ficheros rotados en disco</td><td>XI. Logs</td><td>Escribir logs estructurados JSON a <code>stdout/stderr</code>; la infraestructura (Fluent Bit / OTel) recoge y enruta.</td></tr>
  </tbody>
</table>
<pre><code># application.yml agnóstico de entorno (sin secretos ni perfiles embebidos)
spring:
  application:
    name: catalog-service
  config:
    import:
      - optional:configtree:/etc/config/      # ConfigMaps montados en K8s
      - optional:configtree:/etc/secrets/     # Secrets montados (CSI Driver)
  datasource:
    url: ${DB_URL}
    username: ${DB_USER}
    password: ${DB_PASSWORD}
  flyway:
    enabled: ${RUN_MIGRATIONS:false}      # true solo en Job de migración</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Ejecutar Flyway dentro de la app al arrancar es cómodo en equipos pequeños (usa locks de tabla en BD para serializar réplicas), pero viola el principio de mínimo privilegio (la app necesita permisos DDL en producción) y retrasa el escalado horizontal. Separarlo a un Job con credenciales DDL independientes mejora seguridad y tiempo de arranque.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Proponer «activar Sticky Sessions en el Load Balancer» para resolver sesiones en memoria o «montar un PVC NFS compartido entre pods» para <code>/tmp/uploads</code>: ambas opciones añaden acoplamiento y puntos únicos de fallo en lugar de hacer el servicio verdaderamente stateless.
</div>
""",
        },
        {
            "id": "sol-089",
            "q_id": "q-089",
            "num": "S89 (9.9):",
            "short_num": "S89",
            "title": "Aceleración de Cold Start para Scale-to-Zero: GraalVM Native vs Project CRaC vs AppCDS",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> No existe una bala de plata para el <em>Cold Start</em> en Java; la elección arquitectónica depende del equilibrio entre latencia de arranque, compatibilidad de librerías y throughput sostenido bajo carga (donde el compilador JIT C2 de HotSpot sigue superando a la compilación AOT).</p>
<table>
  <thead>
    <tr><th>Estrategia</th><th>Arranque típico</th><th>Throughput pico</th><th>Compatibilidad / Esfuerzo</th></tr>
  </thead>
  <tbody>
    <tr><td><strong>JVM + AppCDS + Spring AOT</strong></td><td>~0.8 – 1.8 s</td><td>100% (JIT completo)</td><td>Muy alta; cambio de bajo riesgo en Dockerfile/CI.</td></tr>
    <tr><td><strong>Project CRaC (CRIU)</strong></td><td>~50 – 150 ms</td><td>100% (ya precalentado)</td><td>Media; requiere Linux con CRIU y cerrar sockets/pools en checkpoint.</td></tr>
    <tr><td><strong>GraalVM Native Image</strong></td><td>~40 – 120 ms</td><td>~75–90% (sin JIT; PGO ayuda)</td><td>Baja-Media; <em>closed-world</em>, <code>RuntimeHints</code>, builds lentos en CI.</td></tr>
  </tbody>
</table>
<ul>
  <li><strong>Decisión para tu escenario:</strong> para funciones ligeras o endpoints con tráfico intermitente real (scale-to-zero estricto &lt;300 ms y baja complejidad de librerías), usa <strong>GraalVM Native Image</strong> con Spring AOT. Para servicios con reflexión intensa y necesidad de throughput pico sostenido, evalúa <strong>Project CRaC</strong> (soportado por Spring Boot 3.2+ vía <code>org.crac</code>, cerrando automáticamente beans <code>SmartLifecycle</code> como HikariCP antes del checkpoint).</li>
</ul>
<pre><code># Activar Spring AOT + AppCDS en build Maven (camino pragmático)
./mvnw -Pnative-cds package -Dspring.aot.enabled=true

# Ejecución con CRaC en contenedor compatible (creación y restauración)
java -XX:CRaCCheckpointTo=/crac-image \
     -Dspring.context.checkpoint=onRefresh -jar app.jar

java -XX:CRaCRestoreFrom=/crac-image</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  GraalVM Native ofrece una huella de RAM muy reducida (ideal para cientos de microservicios pequeños), pero los tiempos de compilación (3–8 min y alta RAM en CI), la ausencia de agentes JFR/Java tradicionales y los fallos en runtime por reflexión no declarada pueden frenar la velocidad del equipo. Evalúa también si mantener <code>minReplicas: 1</code> con JVM + AppCDS sale más barato que migrar a Native.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Recomendar GraalVM Native asumiendo que «será más rápido en producción también en throughput» o ignorar el riesgo de seguridad en <strong>Project CRaC</strong> de congelar secretos, tokens o semillas aleatorias dentro de la imagen de snapshot si no se gestionan en hooks de restore.
</div>
""",
        },
        {
            "id": "sol-090",
            "q_id": "q-090",
            "num": "S90 (9.10):",
            "short_num": "S90",
            "title": "SLIs, SLOs, Error Budgets y alertas basadas en Burn Rate en microservicios Spring Boot",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Las alertas por CPU o memoria miden <em>causas</em>, no <em>síntomas percibidos por el usuario</em>. Un microservicio puede estar al 90% de CPU sirviendo todas las peticiones en 30 ms (sin incidente real) o al 10% de CPU devolviendo 500s por un pool bloqueado. Debes migrar a <strong>alertas orientadas a SLO y Burn Rate</strong>:</p>
<ul>
  <li><strong>SLIs de negocio (Spring Boot):</strong> (1) <em>Availability</em> = proporción de peticiones <code>POST /api/checkout</code> con status distinto de 5xx; (2) <em>Latency</em> = proporción de peticiones válidas respondidas en &le; 300 ms. Configura explícitamente buckets SLO en Micrometer para obtener percentiles exactos en Prometheus sin error de interpolación.</li>
  <li><strong>SLO y Error Budget:</strong> un SLO del 99,9% mensual concede un 0,1% de margen de error (43,2 min de indisponibilidad total o su equivalente en tasa de error parcial). Si el Error Budget se agota, se congelan despliegues de nuevas features y el equipo prioriza fiabilidad y deuda técnica.</li>
  <li><strong>Alertas Multi-Window, Multi-Burn-Rate:</strong> en lugar de avisar por un pico aislado de 1 minuto, despierta al ingeniero de guardia (<em>Page</em>) solo si la velocidad de consumo del presupuesto amenaza el SLO (ej. <strong>Burn Rate 14,4x</strong> sostenido en ventana larga de 1h y corta de 5m = consume el 2% del presupuesto mensual en 1 hora).</li>
</ul>
<pre><code># application.yml: buckets SLO exactos para histogramas Prometheus
management:
  metrics:
    distribution:
      percentiles-histogram:
        http.server.requests: true
      slo:
        http.server.requests: 100ms, 300ms, 500ms, 1s

# Regla PromQL (Fast Burn: 14.4x sobre SLO 99.9% =&gt; error &gt; 1.44%)
# (error_rate_1h &gt; 14.4 * 0.001) and (error_rate_5m &gt; 14.4 * 0.001)</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Un SLO del 99,99% («cuatro nueves») cuesta exponencialmente más que 99,9% (requiere multi-región activa, zero-downtime migrations estrictas y dependencias con igual o mayor SLO). Nunca prometas un SLO superior al producto de los SLOs de tus dependencias síncronas críticas, y acuerda siempre la <strong>Error Budget Policy</strong> con Producto antes de implantarla.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Proponer «objetivo del 100% de disponibilidad» (no existe y paraliza la innovación) o configurar alertas basadas en <em>percentiles precalculados</em> dentro de cada pod (los percentiles no son matemáticamente promediables entre réplicas; siempre deben calcularse desde buckets de histograma agregados en Prometheus).
</div>
""",
        },
    ],
}

MODULE_TESTING_SYSTEM_DESIGN = {
    "id": "testing-system-design",
    "num": "10",
    "name": "Testing Estratégico, Spring AI y Casos de Uso de System Design",
    "tag": "P91–P101 · Testing, AI & Use Cases",
    "description": (
        "Consolida la calidad y evolución sostenible mediante estrategias de testing en Spring Boot "
        "(Slices, Testcontainers, Contract Testing) y fitness functions con ArchUnit. "
        "Cierra la preparación con 7 casos prácticos end-to-end de System Design y arquitectura empresarial "
        "(incluyendo Spring AI y RAG en producción) propios de entrevistas de Software Architect y Staff Engineer."
    ),
    "questions": [
        {
            "id": "q-091",
            "sol_id": "sol-091",
            "num": "P91 (10.1):",
            "short_num": "P91",
            "title": "Pirámide vs Trofeo de Testing, Slices de Spring y prevención de rotura del TestContext Cache",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "La suite de tests de un microservicio Spring Boot tarda 18 minutos en CI y falla de forma "
                "intermitente: casi todas las clases usan <code>@SpringBootTest</code>, anotaciones <code>@MockitoBean</code> distintas "
                "en cada clase y varios <code>@DirtiesContext</code>. ¿Cómo rediseñas la estrategia de testing combinando "
                "tests unitarios puros, Slices (<code>@WebMvcTest</code>, <code>@DataJpaTest</code>) y caché de contexto?"
            ),
            "focus_points": [
                "Cuándo aplicar Pirámide de Testing (dominio rico) vs Testing Trophy / Honeycomb (microservicios I/O-heavy).",
                "Uso disciplinado de Test Slices (<code>@WebMvcTest</code>, <code>@DataJpaTest</code>, <code>@JsonTest</code>) frente a <code>@SpringBootTest</code>.",
                "Cómo funciona el Spring TestContext Cache y por qué <code>@MockitoBean</code> (antes <code>@MockBean</code>), <code>@ActiveProfiles</code> variados y <code>@DirtiesContext</code> provocan decenas de reinicios completos del contexto.",
                "Diseño de una clase base <code>@IntegrationTest</code> compartida con un único contexto reutilizable y limpieza de datos controlada."
            ],
            "interviewer_signal": (
                "Evalúa experiencia real optimizando pipelines CI lentos en Spring Boot y conocimiento de los "
                "mecanismos internos de <code>SpringExtension</code> y el cacheo de <code>ApplicationContext</code>."
            ),
        },
        {
            "id": "q-092",
            "sol_id": "sol-092",
            "num": "P92 (10.2):",
            "short_num": "P92",
            "title": "Tests de integración realistas con Testcontainers y @ServiceConnection frente a H2 en memoria",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "Un despliegue a producción rompió una consulta con <code>JSONB</code>, índices parciales y "
                "<code>SELECT ... FOR UPDATE SKIP LOCKED</code> en PostgreSQL, pese a que todos los tests con H2 en modo compatibilidad "
                "pasaron en verde. ¿Cómo migras la estrategia de persistencia a Testcontainers con <code>@ServiceConnection</code> "
                "en Spring Boot 3.1+ sin penalizar los tiempos de CI?"
            ),
            "focus_points": [
                "Limitaciones de H2 (falso verde): dialecto SQL distinto, ausencia de tipos nativos (<code>JSONB</code>, arrays), comportamiento de locks/aislamiento y migraciones Flyway divergentes.",
                "Uso de <code>@ServiceConnection</code> con contenedores estáticos/singleton (<code>@TestConfiguration</code>) eliminando boilerplate de <code>@DynamicPropertySource</code>.",
                "Optimización de velocidad en CI: Singleton Container pattern, reutilización local (<code>withReuse(true)</code>) y limpieza entre tests sin reiniciar contenedores.",
                "Uso de <code>TestApplication</code> en desarrollo local (<code>spring-boot-testcontainers</code>) para paridad total dev/CI."
            ],
            "interviewer_signal": (
                "Comprueba si el candidato conoce las mejoras modernas de Spring Boot 3.1+ para Testcontainers "
                "y sabe evitar el antipatrón de levantar un contenedor Docker por cada clase de test."
            ),
        },
        {
            "id": "q-093",
            "sol_id": "sol-093",
            "num": "P93 (10.3):",
            "short_num": "P93",
            "title": "Consumer-Driven Contract Testing (Pact / Spring Cloud Contract) para despliegues independientes",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Tu empresa tiene 18 microservicios y depende de un entorno compartido de integración E2E para "
                "aprobar releases; cada semana un equipo rompe un contrato JSON o un evento Kafka y bloquea los "
                "despliegues de los demás equipos durante días. ¿Cómo implementas Consumer-Driven Contract Testing "
                "(CDCT) para habilitar despliegues verdaderamente independientes?"
            ),
            "focus_points": [
                "Flujo completo de CDCT: el consumidor define expectativas mínimas (Pact), se publican en un Pact Broker y el productor las verifica automáticamente en su CI.",
                "Comparativa entre Pact (políglota, orientado al consumidor, <code>can-i-deploy</code>) y Spring Cloud Contract (JVM-centric, contratos en el productor).",
                "Cobertura tanto de APIs HTTP/REST como de mensajería asíncrona (Message Pact para eventos Kafka).",
                "Prevención de sobre-especificación en contratos: validar esquema y campos consumidos, nunca lógica interna ni valores exactos frágiles."
            ],
            "interviewer_signal": (
                "Busca la comprensión de que el objetivo de los microservicios es la autonomía de despliegue, "
                "y que un entorno E2E monolítico destruye esa autonomía si no se sustituye mayoritariamente por contratos."
            ),
        },
        {
            "id": "q-094",
            "sol_id": "sol-094",
            "num": "P94 (10.4):",
            "short_num": "P94",
            "title": "Fitness Functions y Gobernanza Arquitectónica automatizada con ArchUnit en CI",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Documentaste una Arquitectura Hexagonal en Confluence hace un año, pero al revisar el código "
                "encuentras entidades <code>@Entity</code> de JPA importadas dentro del dominio, ciclos entre módulos, "
                "inyección de campos con <code>@Autowired</code> y controladores accediendo directamente a repositorios. "
                "¿Cómo transformas tus decisiones arquitectónicas en Fitness Functions automatizadas con ArchUnit?"
            ),
            "focus_points": [
                "Concepto de Architectural Fitness Function (Evolutionary Architecture) integrada como test JUnit rápido en el pipeline CI.",
                "Reglas clave con ArchUnit: aislamiento estricto del paquete <code>domain</code> (cero imports de <code>org.springframework</code> / <code>jakarta.persistence</code>), arquitectura en capas/onion y detección de ciclos (<code>slices().matching(...).should().beFreeOfCycles()</code>).",
                "Prohibición de antipatrones Spring (<code>NO_CLASSES_SHOULD_USE_FIELD_INJECTION</code>, controladores sin lógica transaccional directa).",
                "Adopción gradual en código legacy mediante <code>FreezingArchRule</code> para no romper la build el primer día mientras se impiden nuevas violaciones."
            ],
            "interviewer_signal": (
                "Evalúa si el arquitecto practica gobernanza automatizada y no intrusiva frente al antipatrón "
                "del «arquitecto de torre de marfil» que solo revisa diagramas desactualizados."
            ),
        },
        {
            "id": "q-095",
            "sol_id": "sol-095",
            "num": "P95 (10.5):",
            "short_num": "P95",
            "title": "Caso de Uso de System Design 1: Checkout y Reserva de Inventario en Flash Sale (Alta Concurrencia)",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "Diseña el sistema de Checkout y Reserva de Inventario para una venta flash (Flash Sale) en un "
                "e-commerce con Spring Boot: 50.000 usuarios intentan comprar simultáneamente los últimos 200 "
                "artículos de un SKU caliente (hot key). El sistema debe garantizar cero overselling, liberar "
                "reservas abandonadas a los 10 minutos y degradarse con elegancia sin tumbar la base de datos."
            ),
            "focus_points": [
                "Control de concurrencia en hot-keys: por qué <code>@Version</code> (Optimistic Locking) colapsa por reintentos bajo contención extrema vs atomic decrement en BD / pre-reserva atómica en Redis Lua.",
                "Flujo en dos fases: Reserva temporal con TTL (expiry) &rarr; Confirmación tras pago vía Saga coreografiada/orquestada + Transactional Outbox.",
                "Protección del backend: cola virtual / rate limiting en el borde, absorción de lecturas con caché y rechazo rápido al agotarse el stock.",
                "Consistencia eventual de inventario visible vs consistencia fuerte en el momento de reservar/confirmar."
            ],
            "interviewer_signal": (
                "Evalúa pensamiento sistémico de extremo a extremo bajo contención extrema: manejo de hot keys, "
                "separación entre reserva y compra definitiva, y realismo en patrones Spring Boot + Redis + PostgreSQL."
            ),
        },
        {
            "id": "q-096",
            "sol_id": "sol-096",
            "num": "P96 (10.6):",
            "short_num": "P96",
            "title": "Caso de Uso de System Design 2: Pasarela de Pagos Idempotente y Auditable en Spring Boot",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "Diseña un Payment Service en Spring Boot que integra múltiples PSPs externos (Stripe, Adyen) para "
                "procesar pagos con tarjeta. Ante timeouts de red, reintentos del cliente móvil y webhooks duplicados "
                "o desordenados, debes garantizar exactamente un cobro al usuario, trazabilidad contable inmutable "
                "(double-entry ledger), cumplimiento PCI-DSS mínimo y reconciliación nocturna."
            ),
            "focus_points": [
                "Idempotencia estricta extremo a extremo: <code>Idempotency-Key</code> persistida con restricción UNIQUE + máquina de estados atómica antes de llamar al PSP (nunca mantener transacción BD abierta durante la llamada HTTP externa).",
                "Ledger contable inmutable de partida doble (append-only) separado del estado operativo del pago.",
                "Procesamiento seguro y asíncrono de Webhooks: verificación de firma HMAC, acuse 200 rápido encolando en Kafka/Outbox y manejo de eventos desordenados.",
                "Reducción de alcance PCI-DSS (tokenización en frontend / PSP) y job de reconciliación contra ficheros de liquidación del PSP."
            ],
            "interviewer_signal": (
                "Es el caso clásico de Staff Engineer en fintech: evalúa dominio de fallos parciales, "
                "idempotencia transaccional sin 2PC distribuido y rigor contable/seguridad."
            ),
        },
        {
            "id": "q-097",
            "sol_id": "sol-097",
            "num": "P97 (10.7):",
            "short_num": "P97",
            "title": "Caso de Uso de System Design 3: Sistema de Notificaciones Multicanal Escalable y Tolerante a Fallos",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Diseña una plataforma centralizada de notificaciones (Email, SMS, Push) construida con Spring Boot "
                "que procesa tanto códigos OTP críticos (latencia &lt; 3 s) como campañas promocionales masivas de "
                "2 millones de mensajes. Los proveedores externos (Twilio, SES, FCM) imponen rate limits estrictos "
                "y sufren caídas parciales. ¿Cómo diseñas la arquitectura?"
            ),
            "focus_points": [
                "Aislamiento por prioridad y canal: tópicos Kafka separados (<code>notif.critical.otp</code> vs <code>notif.bulk.marketing</code>) para evitar que un envío masivo bloquee los OTPs (Head-of-Line blocking).",
                "Deduplicación por <code>notificationId</code>, gestión de preferencias/opt-out de usuario y motor de plantillas versionadas.",
                "Rate limiting por proveedor/tenant, retries con backoff exponencial, Dead Letter Queues (DLQ) y failover automático a proveedor secundario (ej. Twilio &rarr; Vonage).",
                "Observabilidad de entrega (webhooks de bounce/delivered) y protección anti-spam/frecuencia."
            ],
            "interviewer_signal": (
                "Comprueba capacidad de diseñar sistemas asíncronos desacoplados usando Bulkheads, colas con "
                "prioridad, resiliencia frente a terceros y control de costes en canales pagos como SMS."
            ),
        },
        {
            "id": "q-098",
            "sol_id": "sol-098",
            "num": "P98 (10.8):",
            "short_num": "P98",
            "title": "Caso de Uso de System Design 4: Ingesta de Eventos y Telemetría de Alto Throughput (50k eventos/seg)",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "Diseña un pipeline de ingesta en Spring Boot capaz de recibir 50.000 eventos/segundo provenientes "
                "de dispositivos IoT y apps móviles, validarlos, enriquecerlos y servir tanto alertas casi en tiempo "
                "real (< 5 s) como consultas analíticas históricas de 12 meses. ¿Cómo evitas saturar hilos, GC y "
                "bases de datos?"
            ),
            "focus_points": [
                "Capa de ingesta ligera non-blocking (Spring WebFlux / Netty o Spring MVC + Virtual Threads) con payload binario/compacto (Protobuf/Avro), validación de esquema y compresión.",
                "Desacoplamiento inmediato con Kafka: particionado por <code>deviceId</code> (evitando hot partitions), tuning de productor (<code>linger.ms</code>, <code>batch.size</code>, compresión <code>lz4</code>/<code>zstd</code>, <code>acks=1</code> vs <code>all</code>).",
                "Consumidores en modo batch (<code>@KafkaListener</code> con <code>List&lt;ConsumerRecord&gt;</code>) y control de backpressure (<code>pause/resume</code>) frente a fallos downstream.",
                "Almacenamiento híbrido (arquitectura Lambda/Kappa simplificada): ventana caliente en TimescaleDB/ClickHouse/OpenSearch + capa fría en Iceberg/Parquet sobre S3."
            ],
            "interviewer_signal": (
                "Evalúa cálculos de capacidad (back-of-the-envelope), conocimiento real de tuning de Kafka/JVM "
                "para alto throughput y selección correcta de motores de almacenamiento según patrón de lectura."
            ),
        },
        {
            "id": "q-099",
            "sol_id": "sol-099",
            "num": "P99 (10.9):",
            "short_num": "P99",
            "title": "Caso de Uso de System Design 5: API Rate Limiter y Cuotas Multi-tenant Distribuido",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Tus APIs públicas SaaS sirven a miles de tenants con planes distintos (Free, Pro, Enterprise) a "
                "través de 20 réplicas de Spring Cloud Gateway en dos zonas de disponibilidad. Necesitas limitar "
                "tanto ráfagas por segundo (rate limit) como cuotas mensuales, sin añadir más de 3 ms de latencia "
                "y definiendo qué hacer si Redis falla. ¿Cómo lo diseñas?"
            ),
            "focus_points": [
                "Elección de algoritmo: Token Bucket / Sliding Window Counter vs Fixed Window (problema de doble ráfaga en frontera de ventana).",
                "Atomicidad distribuida en Redis mediante scripts Lua (evitar race conditions <code>GET</code> + <code>INCR</code> entre múltiples nodos del Gateway).",
                "Identificación de clave por <code>tenantId + plan + endpoint</code> (<code>KeyResolver</code> en Spring Cloud Gateway) y cabeceras estándar (<code>X-RateLimit-Remaining</code>, <code>429 Too Many Requests</code>, <code>Retry-After</code>).",
                "Estrategia de degradación elegante ante caída de Redis: fail-open con fallback a bucket local en memoria (Bucket4j/Caffeine) vs fail-closed para endpoints sensibles."
            ],
            "interviewer_signal": (
                "Valora precisión en algoritmos de limitación de tráfico, atomicidad en sistemas distribuidos y "
                "criterio de disponibilidad (fail-open vs fail-closed) para un componente en el camino crítico."
            ),
        },
        {
            "id": "q-100",
            "sol_id": "sol-100",
            "num": "P100 (10.10):",
            "short_num": "P100",
            "title": "Caso de Uso de System Design 6: Modernización de un Monolito Spring MVC Legacy hacia Arquitectura Evolutiva",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "Te contratan como Lead Architect para modernizar un monolito Spring MVC / Java 8 de 1,2 millones "
                "de líneas con una única base de datos Oracle de 400 tablas acopladas por foreign keys y stored "
                "procedures, despliegues trimestrales con paradas nocturnas y casi cero tests automatizados. El "
                "negocio no permite congelar nuevas funcionalidades. ¿Cuál es tu hoja de ruta a 12–18 meses?"
            ),
            "focus_points": [
                "Por qué un «Big Bang Rewrite» fracasa casi siempre y cómo alinear arquitectura con valor de negocio mediante ADRs y métricas DORA.",
                "Fase previa de estabilización: tests de caracterización/contrato en los bordes, observabilidad básica, CI/CD automatizado y actualización de plataforma (Java 21 + Spring Boot 3).",
                "Descomposición progresiva: Event Storming / DDD para delimitar Bounded Contexts &rarr; Monolito Modular (Spring Modulith + ArchUnit) antes de extraer microservicios.",
                "Extracción segura de capacidades y datos: Strangler Fig Pattern en el API Gateway, Anti-Corruption Layer (ACL) y CDC (Debezium) para desacoplar gradualmente la BD compartida."
            ],
            "interviewer_signal": (
                "Prueba definitiva de nivel Principal/Lead Architect: combina estrategia organizativa (Ley de "
                "Conway), mitigación de riesgo empresarial y tácticas técnicas pragmáticas de migración incremental."
            ),
        },
        {
            "id": "q-101",
            "sol_id": "sol-101",
            "num": "P101 (10.11):",
            "short_num": "P101",
            "title": "Caso de Uso de System Design 7: Arquitectura con Spring AI (LLMs, RAG Multi-tenant, Guardrails y Control de Costes)",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "Tu empresa SaaS B2B quiere incorporar un asistente de conocimiento corporativo y clasificación "
                "automática de tickets en su plataforma Spring Boot 3.3+ usando LLMs (Gemini, OpenAI o modelos "
                "locales). Debes evitar vendor lock-in, garantizar aislamiento estricto entre tenants en el "
                "pipeline RAG, prevenir fugas de PII y prompt injection, controlar la factura de tokens y "
                "mantener resiliencia cuando el proveedor de IA sufra latencias de 15 s o errores 429."
            ),
            "focus_points": [
                "Desacoplamiento del proveedor con <strong>Spring AI</strong> (<code>ChatClient</code>, <code>VectorStore</code>, <code>EmbeddingModel</code>) y cadena de <code>Advisor</code>s reutilizables para PII, caché semántica, RAG y guardrails.",
                "Arquitectura RAG segura en multi-tenancy: ingesta asíncrona (chunking + embeddings) y filtrado obligatorio por metadatos (<code>tenantId</code>, <code>role</code>) en la búsqueda vectorial (ej. <code>pgvector</code>) para impedir fugas entre clientes.",
                "Control de costes y latencia: <em>Model Routing</em> (modelo ligero/barato para clasificación, modelo avanzado solo para síntesis), <em>Structured Output</em> con Java <code>record</code>, streaming SSE y presupuestos de tokens por tenant.",
                "Resiliencia, observabilidad y evaluación: timeouts/Circuit Breaker con fallback de modelo, métricas Micrometer de tokens/latencia y pruebas de regresión contra alucinaciones."
            ],
            "interviewer_signal": (
                "Evalúa si tratas la IA generativa con rigor de ingeniería de producción (seguridad, aislamiento "
                "de datos, latencia, FinOps y degradación elegante) en lugar de un prototipo con llamadas directas a una API."
            ),
        },
    ],
    "solutions": [
        {
            "id": "sol-091",
            "q_id": "q-091",
            "num": "S91 (10.1):",
            "short_num": "S91",
            "title": "Pirámide vs Trofeo de Testing, Slices de Spring y prevención de rotura del TestContext Cache",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> El cuello de botella de 18 minutos se debe casi siempre a la <strong>rotura del Spring TestContext Cache</strong>. Spring reutiliza el mismo <code>ApplicationContext</code> entre clases de test solo si su clave de caché (configuración, perfiles, propiedades y beans reemplazados con <code>@MockitoBean</code>) es idéntica. Cada clase que declara un <code>@MockitoBean</code> distinto o usa <code>@DirtiesContext</code> obliga a destruir y arrancar toda la aplicación de nuevo.</p>
<ul>
  <li><strong>Estrategia equilibrada:</strong> usa <strong>tests unitarios puros (sin Spring)</strong> para lógica de dominio (milisegundos); <strong>Test Slices</strong> (<code>@WebMvcTest</code> para serialización/validación/seguridad HTTP, <code>@DataJpaTest</code> para queries reales) para adaptadores; y un número acotado de <strong><code>@SpringBootTest</code></strong> que compartan exactamente la misma configuración base.</li>
  <li><strong>Reglas de oro para el TestContext Cache:</strong> (1) elimina <code>@DirtiesContext</code> y limpia datos explícitamente (TRUNCATE / SQL script) entre tests; (2) centraliza <code>@MockitoBean</code> (disponible desde Spring Boot 3.4 reemplazando a <code>@MockBean</code>) solo en una clase/anotación base común o usa stubs HTTP como WireMock en vez de mockear beans; (3) monitorea el número de arranques de contexto en CI.</li>
</ul>
<pre><code>@SpringBootTest(webEnvironment = SpringBootTest.WebEnvironment.RANDOM_PORT)
@ActiveProfiles("integration")
@Import(SharedTestcontainersConfig.class)
public abstract class BaseIntegrationTest {
  // Misma firma de contexto =&gt; 1 solo arranque para toda la suite IT
  @Autowired
  protected JdbcTemplate jdbc;

  @BeforeEach
  void cleanDatabase() {
    jdbc.execute(
        "TRUNCATE TABLE orders, outbox_events RESTART IDENTITY CASCADE");
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  En microservicios con poca lógica algorítmica y mucho glue code (HTTP, JSON, SQL, Kafka), el <strong>Testing Trophy</strong> (más foco en tests de integración rápidos con Testcontainers y Slices que en cientos de unitarios hiper-mockeados) detecta muchos más bugs reales y resiste mejor los refactorings internos.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Anotar tests con <code>@Transactional</code> sobre <code>@SpringBootTest(RANDOM_PORT)</code> esperando rollback automático: las peticiones HTTP reales se ejecutan en otro hilo con otra transacción, por lo que no verán datos no confirmados ni se revertirán los cambios cometidos por el servidor.
</div>
""",
        },
        {
            "id": "sol-092",
            "q_id": "q-092",
            "num": "S92 (10.2):",
            "short_num": "S92",
            "title": "Tests de integración realistas con Testcontainers y @ServiceConnection frente a H2 en memoria",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> H2 crea una falsa sensación de seguridad («falso verde») porque emula solo parcialmente la sintaxis de PostgreSQL/Oracle/MySQL y difiere radicalmente en tipos nativos (<code>JSONB</code>, <code>UUID</code>, rangos), planes de bloqueo (<code>FOR UPDATE SKIP LOCKED</code>), niveles de aislamiento MVCC y validación de migraciones Flyway/Liquibase. En Spring Boot 3.1+, <strong>Testcontainers con <code>@ServiceConnection</code></strong> elimina el código repetitivo de <code>@DynamicPropertySource</code> y conecta automáticamente <code>JdbcConnectionDetails</code> al contenedor efímero.</p>
<pre><code>@TestConfiguration(proxyBeanMethods = false)
public class SharedTestcontainersConfig {

  @Bean
  @ServiceConnection
  PostgreSQLContainer&lt;?&gt; postgresContainer() {
    // Misma imagen/versión exacta que producción
    return new PostgreSQLContainer&lt;&gt;("postgres:16.4-alpine")
        .withReuse(true);
  }

  @Bean
  @ServiceConnection
  KafkaContainer kafkaContainer() {
    return new KafkaContainer(DockerImageName.parse("apache/kafka:3.8.0"))
        .withReuse(true);
  }
}</code></pre>
<ul>
  <li><strong>Velocidad en CI:</strong> declara los contenedores como beans singleton en una única <code>@TestConfiguration</code> compartida por la clase base (arranca PostgreSQL una sola vez en ~1,5 s para 100 tests). Usa imágenes <code>alpine</code> fijadas a versión exacta y habilita <code>testcontainers.reuse.enable=true</code> en máquinas locales.</li>
  <li><strong>Paridad Dev/CI:</strong> crea una clase <code>TestOrdersApplication</code> en <code>src/test/java</code> que lance <code>SpringApplication.from(OrdersApplication::main).with(SharedTestcontainersConfig.class).run(args)</code> para desarrollar localmente contra la misma topología.</li>
</ul>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Testcontainers requiere un daemon Docker/Podman/Testcontainers Cloud disponible en los runners de CI. En pipelines grandes, separa el build en dos fases: tests unitarios rápidos (&lt;30 s) en cada push y tests de integración con Testcontainers en paralelo por módulo o shard en Pull Requests.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Anunciar <code>@Container</code> sin <code>static</code> en cada clase <code>@DataJpaTest</code>: levantará y destruirá un contenedor PostgreSQL nuevo por cada método o clase, disparando el tiempo de ejecución de la suite y provocando que el equipo abandone los tests de integración.
</div>
""",
        },
        {
            "id": "sol-093",
            "q_id": "q-093",
            "num": "S93 (10.3):",
            "short_num": "S93",
            "title": "Consumer-Driven Contract Testing (Pact / Spring Cloud Contract) para despliegues independientes",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Los entornos E2E compartidos son frágiles, lentos y reintroducen un «monolito de despliegue». Con <strong>Consumer-Driven Contract Testing (CDCT)</strong>, cada consumidor expresa únicamente las expectativas que necesita del productor; esas expectativas se verifican de forma aislada y determinista en segundos durante el CI de cada servicio.</p>
<pre><code>[Consumer CI: Checkout]                  [Provider CI: Inventory]
  1. Test contra Pact Mock                 4. Descarga Pacts del Broker
  2. Genera contrato JSON  --&gt; [Pact    --&gt; 5. Ejecuta contra Provider real
  3. Publica pact (v1.4)       Broker]       (con Provider States mockeados)
                                  |        6. Publica resultado OK/FAIL
  7. Gate CD: pact-broker can-i-deploy --pacticipant=inventory --to-env=prod</code></pre>
<table>
  <thead>
    <tr><th>Herramienta</th><th>Modelo</th><th>Mejor encaje</th></tr>
  </thead>
  <tbody>
    <tr><td><strong>Pact + Pact Broker</strong></td><td>Consumidor genera contratos; Broker gestiona matriz de compatibilidad (<code>can-i-deploy</code>).</td><td>Ecosistemas políglotas (Java, Node, Go, frontend) y mensajería asíncrona (Message Pact).</td></tr>
    <tr><td><strong>Spring Cloud Contract</strong></td><td>Contratos DSL (YAML/Groovy) en el repo del productor que generan WireMock stubs y tests JUnit.</td><td>Organizaciones 100% Spring/JVM con equipos muy alineados y sin infraestructura Pact Broker.</td></tr>
  </tbody>
</table>
<ul>
  <li><strong>Evolución segura:</strong> combina CDCT con <em>Expand-and-Contract</em> en APIs/eventos (añade campos opcionales primero, verifica con el Broker que ningún consumidor en producción usa el campo antiguo, y solo entonces elimínalo).</li>
</ul>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  CDCT valida la <strong>forma y semántica del contrato</strong> (headers, status, tipos, estructura de eventos), pero no sustituye al 100% a un pequeño conjunto de <em>smoke tests</em> sintéticos en producción o staging sobre 2–3 flujos críticos de negocio (login, checkout). El objetivo es reducir el E2E de 500 casos lentos a 5 flujos vitales.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Escribir contratos que validan valores exactos de negocio o campos que el consumidor ni siquiera lee (sobre-especificación): cada cambio menor del productor romperá contratos innecesariamente. Usa <em>matchers de tipo/formato</em> (ej. <code>like("USD")</code>, <code>uuid()</code>) y aplica la Ley de Postel.
</div>
""",
        },
        {
            "id": "sol-094",
            "q_id": "q-094",
            "num": "S94 (10.4):",
            "short_num": "S94",
            "title": "Fitness Functions y Gobernanza Arquitectónica automatizada con ArchUnit en CI",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Una arquitectura que solo vive en una wiki sufre <em>architectural drift</em> (erosión) en semanas. Las <strong>Fitness Functions</strong> convierten los invariantes estructurales en pruebas automatizadas de JUnit que se ejecutan en cada Pull Request en menos de 2 segundos mediante <strong>ArchUnit</strong> (análisis de bytecode compilado).</p>
<pre><code>@AnalyzeClasses(packages = "com.acme.orders",
    importOptions = ImportOption.DoNotIncludeTests.class)
public class ArchitectureFitnessTest {

  @ArchTest
  static final ArchRule domainMustBeFrameworkFree =
      noClasses().that().resideInAPackage("..domain..")
          .should().dependOnClassesThat()
          .resideInAnyPackage(
              "org.springframework..", "jakarta.persistence..");

  @ArchTest
  static final ArchRule hexagonalBoundaries =
      onionArchitecture()
          .domainModels("..domain.model..")
          .domainServices("..domain.service..")
          .applicationServices("..application..")
          .adapter("rest", "..adapter.in.web..")
          .adapter("jpa", "..adapter.out.persistence..");

  @ArchTest
  static final ArchRule noFieldInjection =
      GeneralCodingRules.NO_CLASSES_SHOULD_USE_FIELD_INJECTION;

  @ArchTest
  static final ArchRule noPackageCycles =
      slices().matching("com.acme.orders.(*)..").should().beFreeOfCycles();
}</code></pre>
<ul>
  <li><strong>Adopción en proyectos legacy con deuda existente:</strong> envuelve las reglas estrictas en <code>FreezingArchRule.freeze(regla)</code>. ArchUnit guarda una línea base (<em>violation store</em>) con las infracciones históricas, impide introducir cualquier nueva violación y reduce automáticamente la línea base a medida que el equipo refactoriza.</li>
  <li><strong>Sinergia con Spring Modulith:</strong> si construyes un monolito modular, complementa ArchUnit con <code>ApplicationModules.of(App.class).verify()</code> para validar fronteras de módulos y eventos internos.</li>
</ul>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Reglas demasiado rígidas o mal diseñadas generan frustración y hacen que los desarrolladores añadan <code>@SuppressWarnings</code> o desactiven los tests. Empieza con 5–7 reglas de alto impacto (aislamiento de dominio, cero ciclos, no inyección en campos, naming de puertos/adaptadores) y vincula cada mensaje de error (<code>.because("ADR-004: ...")</code>) al ADR que la justifica.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Confiar únicamente en code reviews manuales o reglas estáticas de estilo (Checkstyle/Sonar) para gobernar dependencias entre capas y módulos: el revisor humano acaba aprobando atajos bajo presión de entrega, mientras que una Fitness Function en CI es objetiva y constante.
</div>
""",
        },
        {
            "id": "sol-095",
            "q_id": "q-095",
            "num": "S95 (10.5):",
            "short_num": "S95",
            "title": "Caso de Uso de System Design 1: Checkout y Reserva de Inventario en Flash Sale (Alta Concurrencia)",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> En una Flash Sale (50.000 usuarios por 200 unidades de un único SKU), el bloqueo optimista (<code>@Version</code> en JPA) provoca una tasa de fallo &gt;99% y satura CPU/conexiones en reintentos, mientras que un bloqueo pesimista prolongado (<code>SELECT FOR UPDATE</code>) colapsa el pool HikariCP. La solución combina <strong>admisión rápida en el borde</strong>, <strong>pre-reserva atómica en Redis</strong> y <strong>confirmación transaccional duradera con Outbox</strong>:</p>
<pre><code>[50k Users] -&gt; [CDN / Waiting Room + Gateway Rate Limit]
                      |
                      v (tráfico filtrado)
            [Checkout Service (Spring Boot)]
               |                        |
   1. DECR atómico (Lua)         2. Crea Order PENDING
      + TTL 10 min                  + Outbox Event (TX)
               v                        v
        [Redis Cluster]          [PostgreSQL (Orders)]
                                        | (Debezium / Poller)
                                        v
                                     [Kafka]
                                    /       \
                                   v         v
                         [Payment Svc]   [Inventory Svc]
                         (Confirma pago)  (UPDATE stock WHERE avail &gt;= qty)</code></pre>
<ul>
  <li><strong>Capa 1 — Absorción y rechazo instantáneo:</strong> precarga el stock disponible del SKU Flash en Redis. Un script <strong>Lua atómico</strong> comprueba <code>stock &gt;= qty</code>, decrementa el contador y registra un token de reserva con clave idempotente (<code>userId:skuId</code>). Si llega a 0, devuelve <code>409 Sold Out</code> en &lt;2 ms sin tocar PostgreSQL.</li>
  <li><strong>Capa 2 — Verdad duradera y cero overselling:</strong> solo las 200 peticiones ganadoras avanzan a PostgreSQL, donde <code>Inventory Service</code> aplica un decremento condicional atómico: <code>UPDATE inventory SET reserved = reserved + :q, available = available - :q WHERE sku_id = :id AND available &gt;= :q</code>.</li>
  <li><strong>Capa 3 — Expiración y compensación (10 min):</strong> una tabla de reservas con <code>expires_at</code> (procesada por un job con <code>FOR UPDATE SKIP LOCKED</code> o mensaje retrasado) libera las unidades impagadas tanto en PostgreSQL como restaurando el cupo en Redis mediante evento de compensación.</li>
</ul>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Usar Redis como escudo de pre-reserva ofrece latencia de milisegundos, pero Redis es un almacén en memoria con replicación asíncrona (puede perder el último decremento ante failover). Por eso <strong>PostgreSQL sigue siendo la fuente de verdad definitiva</strong> con el <code>UPDATE ... WHERE available &gt;= :q</code>; en el peor caso de failover de Redis, unas pocas reservas extra llegan a BD y son rechazadas limpiamente sin producir nunca overselling.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Proponer una transacción distribuida 2PC/XA entre Checkout, Inventory y Payment, o mantener un lock pesimista en la fila del SKU mientras el usuario introduce su tarjeta de crédito durante minutos.
</div>
""",
        },
        {
            "id": "sol-096",
            "q_id": "q-096",
            "num": "S96 (10.6):",
            "short_num": "S96",
            "title": "Caso de Uso de System Design 2: Pasarela de Pagos Idempotente y Auditable en Spring Boot",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> El principio rector de un sistema de pagos es que <strong>nunca se debe mantener abierta una transacción de base de datos durante una llamada HTTP a un PSP externo</strong> (causa agotamiento de HikariCP y rollbacks tras cobros reales). En su lugar se usa un patrón de <strong>máquina de estados persistida en dos transacciones + Idempotency-Key + Ledger inmutable</strong>:</p>
<pre><code>[Client App] -(token + Idempotency-Key)-&gt; [Payment Service (Spring Boot)]
                                              |
  TX1: INSERT payment(CREATED, key UNIQUE) ---+--&gt; [PostgreSQL]
       (si ya existe: devuelve estado actual)       - payments (FSM)
                                                    - ledger_entries (append)
  HTTP (fuera de TX): POST PSP (misma key) --&gt; [PSP: Stripe / Adyen]
                                                    |
  TX2: UPDATE payment(AUTHORIZED/CAPTURED)          | (Webhook HMAC)
       + INSERT ledger_entries (Debe/Haber) &lt;-------+
       + INSERT outbox_events --&gt; [Kafka] --&gt; [Order/Notification Svc]
                                                    |
  Batch diario (02:00): [Reconciliation Job] &lt;-(Settlement File)</code></pre>
<ul>
  <li><strong>Idempotencia y concurrencia:</strong> el cliente envía un UUID en <code>Idempotency-Key</code>. Un <code>UNIQUE INDEX</code> en <code>(merchant_id, idempotency_key)</code> + hash del payload impide doble ejecución concurrente; la misma clave se reenvía al PSP para proteger contra timeouts de red.</li>
  <li><strong>Ledger contable inmutable (Double-Entry):</strong> nunca actualices un saldo con <code>UPDATE balance = balance - X</code> sin rastro. Cada captura o reembolso inserta dos filas inmutables cuya suma algebraica es 0 (<code>DEBIT customer_clearing</code>, <code>CREDIT merchant_payable</code>), garantizando auditoría completa.</li>
  <li><strong>Webhooks y PCI-DSS:</strong> el frontend tokeniza la tarjeta directamente con el SDK del PSP (nuestro backend Spring Boot jamás ve el PAN/CVV, reduciendo el alcance a PCI SAQ-A). El endpoint webhook valida la firma HMAC, persiste el evento idempotentemente (por <code>psp_event_id</code>) y responde <code>200 OK</code> en &lt;200 ms, aplicando transiciones monotónicas en la máquina de estados (ignorando eventos viejos o desordenados).</li>
  <li><strong>Reconciliación:</strong> un job nocturno (Spring Batch) cruza nuestro ledger contra el fichero de liquidación (settlement) del PSP y abre alertas de discrepancia ante cobros huérfanos.</li>
</ul>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Ante un timeout al PSP en el paso intermedio, el pago queda en estado <code>UNKNOWN / PENDING_CONFIRMATION</code> en lugar de marcarlo como <code>FAILED</code> inmediatamente. Un proceso de consulta asíncrona (polling al PSP) o el webhook resuelve el estado final, priorizando <strong>cero cobros duplicados</strong> frente a una respuesta síncrona inmediata en el escenario de error de red.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Guardar el número de tarjeta en tu base de datos «cifrado con AES», usar <code>double/float</code> en lugar de <code>BigDecimal</code> o enteros en unidades mínimas (céntimos + moneda ISO 4217), o confiar solo en la respuesta síncrona del PSP sin reconciliación nocturna.
</div>
""",
        },
        {
            "id": "sol-097",
            "q_id": "q-097",
            "num": "S97 (10.7):",
            "short_num": "S97",
            "title": "Caso de Uso de System Design 3: Sistema de Notificaciones Multicanal Escalable y Tolerante a Fallos",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Para que una campaña promocional de 2 millones de envíos jamás retrase un SMS OTP crítico, la arquitectura debe aplicar <strong>aislamiento estricto por prioridad y por canal (Bulkhead Pattern)</strong> junto con desacoplamiento por colas Kafka y adaptadores resilientes por proveedor:</p>
<pre><code>[Domain Services] -(REST/Kafka)-&gt; [Notification Orchestrator]
                                    |- Deduplicación (Redis/BD)
                                    |- Preferencias, Opt-out y Templates
                                    v
        +---------------------------+---------------------------+
        v                           v                           v
 [Topic: notif.otp.high]   [Topic: notif.tx.normal]   [Topic: notif.bulk.low]
        |                           |                           |
        v                           v                           v
 [SMS/Push High Workers]   [Email/Push Workers]       [Bulk Workers]
   (Rate Limit + Circuit     (Retry Topics 1m/5m)      (Throttled/Quotas)
    Breaker + Failover)             |
       /         \                  v
  [Twilio]     [Vonage]      [DLQ + Replay Tool]</code></pre>
<ul>
  <li><strong>Separación de tráfico:</strong> tópicos independientes (<code>high</code>, <code>normal</code>, <code>bulk</code>) consumidos por grupos/deployments Kubernetes separados con políticas de HPA distintas. Así los OTP tienen recursos dedicados y latencia p99 &lt; 2 s.</li>
  <li><strong>Idempotencia y anti-fatiga:</strong> clave <code>notificationId</code> verificada en Redis/PostgreSQL para evitar reenvíos duplicados ante reintentos de Kafka; ventana de supresión por usuario para limitar notificaciones comerciales.</li>
  <li><strong>Resiliencia ante proveedores externos:</strong> cada adaptador (SES, Twilio, FCM) encapsula un <strong>Rate Limiter distribuido</strong> ajustado al TPS contratado y un <strong>Circuit Breaker</strong> (Resilience4j). Si el proveedor primario de SMS supera el umbral de fallos 5xx/timeouts, el router redirige automáticamente al proveedor secundario (ej. Twilio &rarr; Vonage) para tráfico OTP.</li>
  <li><strong>Errores transitorios vs permanentes:</strong> los errores 5xx/429 pasan a <em>Non-Blocking Retry Topics</em> con backoff exponencial (Spring Kafka <code>@RetryableTopic</code>), mientras que un <code>400 Invalid Phone / Hard Bounce</code> se marca directamente como fallido sin reintentar y actualiza el estado del contacto.</li>
</ul>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  En notificaciones SMS OTP conviene aplicar un <strong>TTL corto</strong> (ej. 2–3 minutos): entregar un código expirado 15 minutos después genera confusión y coste innecesario. Descarta mensajes expirados en el worker comprobando el timestamp antes de invocar al proveedor.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Meter notificaciones OTP y marketing en un único tópico Kafka o realizar reintentos bloqueantes (<code>Thread.sleep</code>) dentro del consumer: detendrá toda la partición y provocará rebalanceos constantes del consumer group.
</div>
""",
        },
        {
            "id": "sol-098",
            "q_id": "q-098",
            "num": "S98 (10.8):",
            "short_num": "S98",
            "title": "Caso de Uso de System Design 4: Ingesta de Eventos y Telemetría de Alto Throughput (50k eventos/seg)",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> A 50.000 eventos/s (~500 bytes/evento = ~25 MB/s continuos, ~2,1 TB/día brutos), escribir fila a fila en una base de datos relacional desde el endpoint HTTP es inviable. La clave es una <strong>ingesta stateless non-blocking</strong>, <strong>batching extremo en Kafka</strong> y un <strong>almacenamiento híbrido caliente/frío</strong>:</p>
<pre><code>[IoT/Mobile] -(HTTPS/gRPC + Protobuf/gzip batch)-&gt; [NLB / Ingress]
                                                         |
                                                         v
                                          [Ingest API: Spring WebFlux]
                                          (JWT + Schema + Kafka Async)
                                                         |
                                                         v
                                    [Kafka: telemetry.raw (64+ parts)]
                                     (Key: deviceId, zstd, batch 64KB)
                                          /                       \
                                         v                         v
                         [Stream Processor / Alerting]    [Batch Sink Workers]
                         (Kafka Streams / Flink &lt;5s)      (List&lt;Record&gt; 1k-5k)
                                      |                      /            \
                                      v                     v              v
                                [Alertas RT]    [ClickHouse/Timescale] [S3 Iceberg]
                                                 (Hot: 7-30 días)      (Cold: 12m)</code></pre>
<ul>
  <li><strong>Capa de ingesta (Spring WebFlux / Netty):</strong> acepta micro-lotes desde los clientes (ej. 50–100 eventos por POST comprimido con gzip/Protobuf), valida rápido en memoria y publica asíncronamente en Kafka sin bloquear hilos. Respuesta <code>202 Accepted</code>.</li>
  <li><strong>Tuning de Kafka para throughput:</strong> <code>compression.type=zstd</code> (o <code>lz4</code> para menor CPU), <code>linger.ms=10..20</code>, <code>batch.size=65536</code> y suficientes particiones (ej. 64–128) para paralelizar consumidores. Si hay dispositivos «ruidosos» (hot keys), añade un sufijo de sal (<code>deviceId#0..3</code>) cuando no se requiera orden estricto global.</li>
  <li><strong>Consumo en Batch y Backpressure:</strong> configura Spring Kafka con <code>factory.setBatchListener(true)</code> y <code>max.poll.records=1000</code>, insertando con <code>COPY</code> o batch inserts columnar en ClickHouse/TimescaleDB. Si el destino se satura, pausa el contenedor Kafka (<code>pause()</code>) manteniendo el heartbeat para no provocar rebalanceos en bucle.</li>
</ul>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  En telemetría de sensores donde perder 1 lectura cada millón es tolerable frente al coste, configurar <code>acks=1</code> reduce latencia y tráfico de replicación; si el evento tiene impacto regulatorio o de facturación, exige <code>acks=all</code> + <code>enable.idempotence=true</code> y deduplicación downstream por <code>eventId</code>.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Usar Spring Data JPA <code>saveAll()</code> sobre una tabla PostgreSQL tradicional sin particionado temporal a 50k escrituras/s, o parsear JSON verboso con reflexión pesada creando cientos de MB/s de basura en Eden que disparan pausas GC constantes.
</div>
""",
        },
        {
            "id": "sol-099",
            "q_id": "q-099",
            "num": "S99 (10.9):",
            "short_num": "S99",
            "title": "Caso de Uso de System Design 5: API Rate Limiter y Cuotas Multi-tenant Distribuido",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Para controlar tanto ráfagas (<em>burst</em>) como cuotas mensuales a través de 20 nodos de <strong>Spring Cloud Gateway</strong> con latencia &lt; 3 ms, separamos el problema en dos niveles: <strong>Rate Limiting de corto plazo en Redis con Token Bucket atómico (Lua)</strong> y <strong>contabilidad de cuotas mensuales asíncrona</strong> para no penalizar el hot-path.</p>
<pre><code>[Client] -&gt; [Spring Cloud Gateway (20 réplicas reactivas)]
               |-- 1. Extrae tenantId + plan (JWT/API Key en caché Caffeine)
               |-- 2. Evalúa Token Bucket vía Script Lua en Redis (~0.8 ms)
               |      |-- Permitido -&gt; Forward + headers X-RateLimit-Remaining
               |      |-- Excedido  -&gt; 429 Too Many Requests + Retry-After
               |      |- Redis Down-&gt; Fallback Bucket local (Fail-Open)
               +-- 3. Emite uso agregado (async Kafka) -&gt; [Quota Billing Svc]</code></pre>
<ul>
  <li><strong>Algoritmo Token Bucket en Lua:</strong> a diferencia de <em>Fixed Window</em> (que permite el doble de tráfico en el cambio de minuto), Token Bucket permite ráfagas controladas (<code>burstCapacity</code>) manteniendo una tasa sostenida (<code>replenishRate</code>). Ejecutarlo en un único script Lua (como hace <code>RedisRateLimiter</code> de Spring Cloud Gateway) elimina condiciones de carrera entre réplicas y ahorra round-trips de red.</li>
  <li><strong>Multi-tenancy dinámico:</strong> resuelve la clave como <code>tenant:{id}:route:{routeId}</code> leyendo las políticas de cada plan (Free/Pro/Enterprise) desde una caché local Caffeine refrescada vía Pub/Sub, evitando consultar BD en cada petición.</li>
  <li><strong>Degradación ante caída de Redis:</strong> aplicar un timeout estricto de 50–100 ms + Circuit Breaker hacia Redis. En APIs de negocio generales se aplica <strong>Fail-Open controlado</strong> con un rate limiter en memoria por nodo (dividiendo el límite del tenant entre el número estimado de réplicas); en endpoints sensibles (login, SMS pagos, IA costosa) se aplica <strong>Fail-Closed</strong>.</li>
</ul>
<pre><code>@Bean
KeyResolver tenantRouteKeyResolver() {
  return exchange -&gt; Mono.just(
      exchange.getRequest().getHeaders().getFirst("X-Tenant-Id")
      + ":" + exchange.getRequest().getPath().value());
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  A escalas muy altas (&gt;100k req/s) hacer un round-trip a Redis por cada petición puede convertirse en cuello de botella. La técnica avanzada de <em>Batch Token Reservation</em> pide a Redis lotes de N tokens locales (ej. 20 tokens) que cada nodo Gateway consume en memoria, reduciendo 20x la carga en Redis a cambio de una precisión ligeramente eventual.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Implementar el contador con <code>GET</code> seguido de <code>INCR</code> desde Java (race condition clásica bajo concurrencia), o dejar que un timeout de Redis de 5 segundos bloquee todas las peticiones del API Gateway provocando una caída total de la plataforma.
</div>
""",
        },
        {
            "id": "sol-100",
            "q_id": "q-100",
            "num": "S100 (10.10):",
            "short_num": "S100",
            "title": "Caso de Uso de System Design 6: Modernización de un Monolito Spring MVC Legacy hacia Arquitectura Evolutiva",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Reescribir desde cero un monolito de 1,2M de líneas mientras el negocio sigue pidiendo funcionalidades (<em>Big Bang Rewrite</em>) fracasa sistemáticamente porque persigues un objetivo móvil y pierdes años de reglas de negocio implícitas. La hoja de ruta ganadora aplica <strong>modernización evolutiva en 4 fases</strong> guiada por ADRs y métricas DORA (Lead Time, Deployment Frequency, Change Failure Rate):</p>
<pre><code>[Clientes] --&gt; [API Gateway / Strangler Router]
                 |                          |
     (tráfico heredado)             (capacidad extraída)
                 v                          v
   [Monolito Modular Spring Boot 3]   [Nuevo Microservicio]
   (Módulos A, B, C + ArchUnit)       (BD Propia PostgreSQL)
         |                \                 ^
         v                 \                | (CDC: Debezium + Kafka)
   [Oracle Legacy] ---------+---------------+ (Anti-Corruption Layer)</code></pre>
<ul>
  <li><strong>Fase 1 — Red de seguridad y entregas frecuentes (Meses 1–3):</strong> introduce observabilidad (OTel), CI/CD automatizado, <em>characterization tests</em> (tests de caja negra/contrato sobre los flujos de mayor ingreso) y migración de plataforma (Java 8 &rarr; 21, Spring MVC &rarr; Spring Boot 3 apoyado en OpenRewrite) para pasar de despliegues trimestrales a semanales.</li>
  <li><strong>Fase 2 — Descubrimiento de dominios y Monolito Modular (Meses 4–7):</strong> realiza sesiones de Event Storming para identificar Bounded Contexts. Reorganiza primero <em>dentro</em> del monolito en módulos con interfaces explícitas (Spring Modulith + ArchUnit con <code>FreezingArchRule</code>) y corta dependencias directas hacia tablas de otros módulos mediante vistas o servicios internos.</li>
  <li><strong>Fase 3 — Extracción incremental con Strangler Fig + ACL (Meses 8–14):</strong> elige un primer dominio de <strong>alto valor de cambio y bajo acoplamiento</strong> (no el núcleo más enredado). Despliega el nuevo servicio tras el API Gateway, usa un <strong>Anti-Corruption Layer (ACL)</strong> para traducir el modelo legacy y sincroniza datos de transición mediante <strong>CDC (Debezium sobre Oracle)</strong> hacia Kafka para eliminar lecturas directas a la BD compartida.</li>
  <li><strong>Fase 4 — Desacoplamiento de datos y autonomía de equipos (Meses 15–18):</strong> invierte el flujo de escritura hacia el nuevo servicio, valida paridad en modo sombra (<em>shadow reads / dark launch</em>), apaga gradualmente los stored procedures afectados y alinea equipos multidisciplinares a cada dominio (Inverse Conway Maneuver).</li>
</ul>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  <strong>No todo debe convertirse en microservicio.</strong> Muchos dominios estables del monolito (ej. catálogos maestros o administración interna) ofrecen mucho mejor ROI permaneciendo en un <strong>Monolito Modular</strong> bien gobernado que asumiendo la complejidad operativa de red, observabilidad y consistencia eventual de un sistema distribuido.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Proponer «extraer 15 microservicios en paralelo compartiendo la misma base de datos Oracle» (crea un <em>monolito distribuido</em> con lo peor de ambos mundos) o arrancar la modernización sin acordar métricas de negocio y sin tests de regresión en los bordes del sistema.
</div>
""",
        },
        {
            "id": "sol-101",
            "q_id": "q-101",
            "num": "S101 (10.11):",
            "short_num": "S101",
            "title": "Caso de Uso de System Design 7: Arquitectura con Spring AI (LLMs, RAG Multi-tenant, Guardrails y Control de Costes)",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> En producción, un LLM es una dependencia externa <strong>no determinista, lenta (segundos), costosa por token y con superficie de ataque propia</strong> (prompt injection y fuga de datos). Con <strong>Spring AI</strong> aplicamos Arquitectura Hexagonal sobre <code>ChatClient</code> y encapsulamos los requisitos transversales mediante el patrón <strong>Advisor</strong> (equivalente a interceptores/filtros para prompts y respuestas), separando completamente el pipeline de ingesta RAG del camino crítico de consulta:</p>
<pre><code>[Usuario] --&gt; [API Spring Boot + Virtual Threads / SSE]
                 |-- 1. PiiRedactionAdvisor (enmascara DNI/tarjetas/emails)
                 |-- 2. SemanticCacheAdvisor (Redis Vector: hit &lt; 25 ms, $0)
                 |-- 3. QuestionAnswerAdvisor (RAG pgvector WHERE tenant_id=?)
                 |-- 4. ModelRouter + Resilience4j (Primary LLM -&gt; Fallback)
                 +-- 5. OutputGuardrailAdvisor + Micrometer (tokens &amp; coste)</code></pre>
<ul>
  <li><strong>RAG Multi-tenant seguro:</strong> la ingesta de documentos corre en segundo plano (Kafka &rarr; extractor &rarr; chunking semántico con solapamiento &rarr; <code>EmbeddingModel</code> &rarr; <code>VectorStore</code> en PostgreSQL <code>pgvector</code>). Toda consulta exige un <code>FilterExpression</code> inyectado desde el <code>SecurityContext</code> (<code>tenantId == jwt.tenant</code>), jamás confiado al cliente.</li>
  <li><strong>Salidas deterministas y streaming:</strong> usa <strong>Structured Output</strong> mapeando respuestas JSON Schema directamente a un Java <code>record</code> para flujos automatizados (clasificación de tickets), y <strong>streaming SSE</strong> (<code>.stream().content()</code>) para UX conversacional reduciendo el <em>Time-To-First-Token (TTFT)</em>.</li>
  <li><strong>FinOps y Resiliencia:</strong> aplica cuotas de tokens por tenant, <em>Model Routing</em> (modelo Flash/Mini para el 80% de tareas simples), <em>Semantic Caching</em> en Redis para preguntas repetidas y <code>CircuitBreaker</code> + <code>TimeLimiter</code> con fallback a proveedor secundario o respuesta determinista sin IA.</li>
  <li><strong>Observabilidad y Evaluación:</strong> Spring AI expone métricas nativas vía Micrometer/OTel (<code>gen_ai.client.token.usage</code>, latencia por modelo y tenant) y permite ejecutar evaluadores automatizados en CI sobre un <em>golden dataset</em> para detectar regresiones de alucinación al cambiar prompts o modelos.</li>
</ul>
<pre><code>public record TicketTriage(String category, String priority,
                           boolean requiresHuman) {}

@Service
public class EnterpriseAiAssistant {
  private final ChatClient chatClient;
  private final VectorStore vectorStore;

  public TicketTriage classify(String tenantId, String ticketText) {
    var filter = new FilterExpressionBuilder().eq("tenantId", tenantId).build();
    var ragAdvisor = QuestionAnswerAdvisor.builder(vectorStore)
        .searchRequest(SearchRequest.builder()
            .topK(4).similarityThreshold(0.78)
            .filterExpression(filter).build())
        .build();

    return chatClient.prompt()
        .advisors(ragAdvisor)
        .system("Clasifica el ticket usando solo el contexto autorizado.")
        .user(ticketText)
        .call()
        .entity(TicketTriage.class);
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Reutilizar <strong>PostgreSQL con <code>pgvector</code></strong> como <code>VectorStore</code> elimina un componente extra de infraestructura y garantiza consistencia transaccional y filtros RBAC/multi-tenant con SQL estándar hasta decenas de millones de embeddings. Solo cuando superes escalas masivas con requisitos sub-10 ms de búsqueda ANN pura conviene introducir una base vectorial dedicada (Qdrant, Milvus, Pinecone).
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Concatenar input del usuario directamente en un prompt con datos de todos los clientes en el mismo índice vectorial sin filtro estricto de <code>tenantId</code> (fuga crítica de datos entre tenants vía prompt injection), o ejecutar llamadas bloqueantes de 10 s a un LLM dentro de una transacción <code>@Transactional</code> agotando el pool de conexiones HikariCP.
</div>
""",
        },
    ],
}

MODULES_CLOUD_CASES = [MODULE_OBSERVABILITY_CLOUD, MODULE_TESTING_SYSTEM_DESIGN]
