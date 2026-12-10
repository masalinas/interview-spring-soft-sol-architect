# =============================================================================
# scripts/modules_web_data.py
# Módulos 3 y 4: APIs, Concurrencia Moderna (P21-P30) y Persistencia,
# Transacciones y Consistencia de Datos (P31-P40) para Spring Boot Architect.
# =============================================================================

MODULE_APIS_CONCURRENCY = {
    "id": "apis-concurrency",
    "num": "3",
    "name": "APIs, Spring MVC vs. WebFlux y Concurrencia Moderna",
    "tag": "P21–P30 · APIs & Virtual Threads",
    "description": (
        "Diseño de contratos HTTP/REST resilientes, evolución segura de APIs y selección del modelo "
        "de ejecución en Spring Boot 3.3+. Se contrastan Spring MVC, WebFlux reactivo y Virtual Threads "
        "de Java 21+ junto a patrones de idempotencia, streaming, paginación y asincronía controlada."
    ),
    "questions": [
        {
            "id": "q-021",
            "sol_id": "sol-021",
            "num": "P21 (3.1):",
            "short_num": "P21",
            "title": "Spring MVC (Tomcat) vs. Spring WebFlux (Netty Event Loop)",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Un equipo propone migrar todos los microservicios de un banco digital de Spring MVC a "
                "Spring WebFlux para soportar picos de 15.000 peticiones/segundo, aunque el 80% de ellos "
                "consumen Oracle mediante JPA/JDBC y librerías legadas bloqueantes. Como Software Architect, "
                "¿cómo evalúas esta propuesta, qué riesgos arquitectónicos identificas y en qué casos reales "
                "sí justificarías WebFlux?"
            ),
            "focus_points": [
                "Diferencia estructural entre el modelo thread-per-request de Tomcat y el Event Loop no bloqueante de Netty.",
                "Impacto de llamadas bloqueantes (JDBC, SDKs síncronos) dentro de hilos del Event Loop y uso de Schedulers.boundedElastic().",
                "Criterios objetivos para adoptar WebFlux (API Gateways, BFFs con fan-out masivo, SSE/WebSockets) frente a MVC."
            ],
            "interviewer_signal": (
                "Evalúa si desmontas el mito de 'reactivo siempre es más rápido', comprendes la Ley de Little "
                "y proteges al equipo de complejidad accidental en debugging y stacks bloqueantes."
            ),
        },
        {
            "id": "q-022",
            "sol_id": "sol-022",
            "num": "P22 (3.2):",
            "short_num": "P22",
            "title": "Virtual Threads (Java 21+) en Spring Boot 3.2+: Pinning y Dimensionamiento",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "Activaste spring.threads.virtual.enabled=true en un microservicio Spring Boot 3.3 con "
                "Java 21 que atiende alta concurrencia I/O-bound. Tras el despliegue en carga, observas "
                "picos de latencia P99, hilos portadores (carrier threads) saturados y colapso en el pool "
                "de conexiones de PostgreSQL. ¿Cómo diagnosticas y resuelves estos problemas?"
            ),
            "focus_points": [
                "Cuándo los Virtual Threads sustituyen a WebFlux en cargas I/O-bound manteniendo código imperativo.",
                "Causas del pinning de carrier threads (synchronized con I/O interno, JNI) y mitigación con ReentrantLock y -Djdk.tracePinnedThreads.",
                "Por qué la alta concurrencia en la entrada requiere control de concurrencia explícito (Semaphore / Bulkhead) hacia recursos limitados downstream."
            ],
            "interviewer_signal": (
                "Busca dominio real de Project Loom en producción: entender que Virtual Threads aumentan "
                "throughput de I/O, no capacidad de CPU ni de base de datos, y saber cazar pinning."
            ),
        },
        {
            "id": "q-023",
            "sol_id": "sol-023",
            "num": "P23 (3.3):",
            "short_num": "P23",
            "title": "Gestión Global de Errores Enterprise con @RestControllerAdvice y RFC 7807",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "Tus 25 microservicios devuelven formatos de error inconsistentes: algunos exponen stack traces "
                "de Hibernate, otros devuelven HTTP 200 con un campo error=true y otros pierden el traceId. "
                "Diseña un estándar corporativo de manejo de errores usando @RestControllerAdvice y "
                "ProblemDetail (RFC 7807 / RFC 9457) en Spring Boot 3."
            ),
            "focus_points": [
                "Estructura de ProblemDetail (type, title, status, detail, instance) y propiedades de extensión (errorCode, traceId, fieldErrors).",
                "Activación de spring.mvc.problemdetails.enabled=true y herencia de ResponseEntityExceptionHandler.",
                "Mapeo limpio de excepciones de dominio a códigos HTTP semánticos (400, 409, 422, 503) sin filtrar detalles internos."
            ],
            "interviewer_signal": (
                "Valora la gobernanza de contratos API, la seguridad por defecto (no exponer internals) y "
                "el uso idiomático de las capacidades nativas de Spring Framework 6."
            ),
        },
        {
            "id": "q-024",
            "sol_id": "sol-024",
            "num": "P24 (3.4):",
            "short_num": "P24",
            "title": "Versionado de APIs REST, Deprecación y Evolución Expand & Contract",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Una API pública de facturación consumida por apps móviles (que tardan meses en actualizarse) "
                "y socios B2B necesita cambiar la estructura del objeto de dirección y dividir un campo "
                "monetario en importe y divisa. ¿Qué estrategia de versionado y política de deprecación "
                "diseñarías para evitar rupturas?"
            ),
            "focus_points": [
                "Comparativa arquitectónica: URI versioning (/v1/), Custom Header y Media Type / Content Negotiation (Accept).",
                "Aplicación del patrón Expand & Contract para cambios aditivos sin proliferar versiones mayores.",
                "Gobernanza de ciclo de vida: cabeceras Deprecation y Sunset (RFC 8594), telemetría por consumidor y ventanas de retiro."
            ],
            "interviewer_signal": (
                "Mide criterio pragmático: un buen arquitecto evita el versionado innecesario mediante "
                "cambios retrocompatibles y solo sube versión mayor ante rupturas inevitables."
            ),
        },
        {
            "id": "q-025",
            "sol_id": "sol-025",
            "num": "P25 (3.5):",
            "short_num": "P25",
            "title": "Diseño de Endpoints Idempotentes con Idempotency-Key en Operaciones Críticas",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "En un servicio de pagos sobre Spring Boot, los timeouts de red en clientes móviles provocan "
                "reintentos automáticos del endpoint POST /v1/payments, generando cobros duplicados. "
                "Diseña un mecanismo robusto de idempotencia basado en Idempotency-Key que resista "
                "peticiones concurrentes simultáneas y fallos parciales."
            ),
            "focus_points": [
                "Almacenamiento atómico de la clave (PK/Unique constraint en BD o lock distribuido) vinculado a tenant/usuario y hash del payload.",
                "Gestión de estados (IN_PROGRESS, COMPLETED, FAILED): respuesta 409/425 ante concurrencia y 422 si cambia el payload con la misma clave.",
                "Persistencia transaccional de la respuesta serializada, política de TTL y atomicidad junto al efecto de negocio."
            ],
            "interviewer_signal": (
                "Evalúa pensamiento en sistemas distribuidos: distinguir una caché ingenua de una máquina "
                "de estados atómica resistente a race conditions y reintentos con distinto cuerpo."
            ),
        },
        {
            "id": "q-026",
            "sol_id": "sol-026",
            "num": "P26 (3.6):",
            "short_num": "P26",
            "title": "Clientes HTTP Modernos: RestClient vs. WebClient vs. @HttpExchange",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "Estás definiendo el arquetipo base de microservicios en Spring Boot 3.3 con Java 21. "
                "Varios equipos siguen usando RestTemplate sin timeouts configurados, otros traen WebClient "
                "con .block() en servicios MVC y algunos piden OpenFeign. ¿Qué cliente HTTP estandarizas "
                "y qué configuración obligatoria de red impones?"
            ),
            "focus_points": [
                "Comparativa técnica entre RestClient (síncrono fluido), WebClient (reactivo) e interfaces declarativas @HttpExchange.",
                "Sustitución de RestTemplate y OpenFeign por HTTP Interfaces respaldadas por RestClient o WebClient.",
                "Configuración obligatoria de connectTimeout, readTimeout, pooling HTTP (Apache HttpClient 5 / Jetty / Reactor Netty) y propagación de observabilidad."
            ],
            "interviewer_signal": (
                "Comprueba actualización en Spring Boot 3.2+ y disciplina operativa: ningún cliente HTTP "
                "debe salir a producción con timeouts infinitos o sin control de conexiones."
            ),
        },
        {
            "id": "q-027",
            "sol_id": "sol-027",
            "num": "P27 (3.7):",
            "short_num": "P27",
            "title": "Backpressure en WebFlux y Streaming de Grandes Volúmenes sin OOM",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Un servicio de reportes debe exportar hasta 2 millones de movimientos financieros en formato "
                "NDJSON/CSV hacia clientes con conexiones lentas. La implementación actual carga una List en "
                "memoria y provoca OutOfMemoryError bajo concurrencia. ¿Cómo diseñas el streaming seguro "
                "tanto en WebFlux como en Spring MVC?"
            ),
            "focus_points": [
                "Mecánica de backpressure en Reactive Streams (request(n) desde el suscriptor) y operadores seguros (limitRate, onBackpressureBuffer/Drop).",
                "Streaming end-to-end desde la BD (R2DBC o cursor JDBC con fetchSize) hasta Flux/SSE o StreamingResponseBody en MVC.",
                "Control de timeouts de escritura, detección de desconexión del cliente y prevención de fugas de cursores."
            ],
            "interviewer_signal": (
                "Verifica si entiendes que el streaming requiere toda la tubería (BD &rarr; servicio &rarr; red) "
                "en modo flujo y no solo cambiar el tipo de retorno del controlador."
            ),
        },
        {
            "id": "q-028",
            "sol_id": "sol-028",
            "num": "P28 (3.8):",
            "short_num": "P28",
            "title": "Paginación a Gran Escala: Offset Pagination vs. Keyset/Cursor Pagination",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Un endpoint GET /v1/orders usa Spring Data Pageable (OFFSET/LIMIT) sobre una tabla con "
                "80 millones de registros. Los consumidores que recorren páginas profundas sufren latencias "
                "de 12 segundos y registros duplicados u omitidos cuando entran nuevos pedidos. ¿Cómo "
                "rediseñas la paginación y qué trade-offs negocias con producto?"
            ),
            "focus_points": [
                "Por qué OFFSET N escanea y descarta N filas (O(N)) y por qué COUNT(*) total penaliza el rendimiento en tablas masivas.",
                "Diseño de Keyset/Cursor Pagination con ordenación determinista (created_at, id), índice compuesto y cursor opaco Base64.",
                "Uso de Slice&lt;T&gt; vs Page&lt;T&gt; en Spring Data y trade-off de perder el salto directo a páginas arbitrarias."
            ],
            "interviewer_signal": (
                "Evalúa conexión entre diseño de API y rendimiento de motor SQL, además de saber acordar "
                "cambios de UX (scroll infinito / siguiente página) con stakeholders."
            ),
        },
        {
            "id": "q-029",
            "sol_id": "sol-029",
            "num": "P29 (3.9):",
            "short_num": "P29",
            "title": "Selección de Protocolo: REST/JSON vs. gRPC vs. GraphQL en Spring Boot",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Estás arquitectando una plataforma e-commerce compuesta por apps móviles, un portal web "
                "rico en vistas agregadas, integraciones externas B2B y una malla interna de 18 microservicios "
                "Spring Boot sensibles a latencia. ¿Cómo asignarías REST, gRPC y GraphQL a cada frontera "
                "y qué riesgos operativos mitigarías?"
            ),
            "focus_points": [
                "Criterios de selección: latencia/serialización binaria (Protobuf sobre HTTP/2), contratos estrictos, caching HTTP y flexibilidad de consultas.",
                "Arquitectura híbrida: REST para APIs públicas, GraphQL (Spring for GraphQL) en BFF con DataLoader contra N+1, y gRPC para tráfico interno East-West.",
                "Retos operativos: balanceo L7 en gRPC/HTTP2, control de profundidad/complejidad de queries en GraphQL y gobernanza de esquemas."
            ],
            "interviewer_signal": (
                "Busca criterio contextual y madurez arquitectónica: evitar elegir un único protocolo por "
                "moda y anticipar sus implicaciones en infraestructura y observabilidad."
            ),
        },
        {
            "id": "q-030",
            "sol_id": "sol-030",
            "num": "P30 (3.10):",
            "short_num": "P30",
            "title": "Asincronía en Producción con @Async: Executors, Contexto y Excepciones",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "Un microservicio usa @EnableAsync y @Async para enviar notificaciones y auditorías en "
                "segundo plano. En producción detectas creación descontrolada de hilos, pérdida del traceId "
                "y del usuario autenticado en logs, y fallos silenciosos que nadie monitoriza. ¿Cómo "
                "endureces esta arquitectura asíncrona?"
            ),
            "focus_points": [
                "Por qué SimpleAsyncTaskExecutor es peligroso y cómo configurar un ThreadPoolTaskExecutor acotado (o Virtual Threads) con política de rechazo explícita.",
                "Propagación de contexto (MDC, SecurityContext, Micrometer Observation) mediante TaskDecorator.",
                "Manejo de errores en métodos void con AsyncUncaughtExceptionHandler vs CompletableFuture, y límites de @Async frente a colas persistentes."
            ],
            "interviewer_signal": (
                "Diferencia entre saber anotar @Async y operar ejecución asíncrona en producción con "
                "trazabilidad, backpressure y garantías reales de entrega."
            ),
        },
    ],
    "solutions": [
        {
            "id": "sol-021",
            "q_id": "q-021",
            "num": "S21 (3.1):",
            "short_num": "S21",
            "title": "Spring MVC (Tomcat) vs. Spring WebFlux (Netty Event Loop)",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Rechazaría una migración masiva a Spring WebFlux mientras el 80% de las dependencias sean bloqueantes (Oracle/JPA/JDBC). WebFlux no hace más rápida una petición individual; optimiza el uso de memoria y concurrencia mediante E/S no bloqueante sobre un número reducido de hilos del <strong>Event Loop</strong> (típicamente 1 por núcleo de CPU). Si un hilo de Netty se bloquea esperando una consulta JDBC, congela cientos de peticiones concurrentes y provoca una caída catastrófica de throughput.</p>
<table>
  <thead>
    <tr><th>Dimensión</th><th>Spring MVC (Tomcat)</th><th>Spring WebFlux (Netty)</th></tr>
  </thead>
  <tbody>
    <tr><td>Modelo de hilos</td><td>Thread-per-request (pool ~200 hilos SO o Virtual Threads)</td><td>Event Loop no bloqueante (~N hilos = cores CPU)</td></tr>
    <tr><td>Stack de datos</td><td>JPA/Hibernate, JDBC, clientes síncronos</td><td>Requiere stack 100% reactivo (R2DBC, Mongo Reactive, WebClient)</td></tr>
    <tr><td>Complejidad operativa</td><td>Baja; stack traces claros, debugging estándar</td><td>Alta; curva Project Reactor, contexto reactivo y tracing complejo</td></tr>
    <tr><td>Caso óptimo</td><td>Microservicios CRUD/DDD con BD relacional</td><td>API Gateways (Spring Cloud Gateway), BFF fan-out, SSE/streaming</td></tr>
  </tbody>
</table>
<p>Si una pieza reactiva inevitablemente invoca código bloqueante, debe aislarse explícitamente en <code>Schedulers.boundedElastic()</code> y activar <strong>BlockHound</strong> en tests de integración para detectar bloqueos accidentales en hilos <code>non-blocking</code>.</p>
<pre><code>// Aislamiento defensivo si WebFlux debe invocar una librería bloqueante
public Mono&lt;AccountBalance&gt; fetchLegacyBalance(String accountId) {
  return Mono.fromCallable(() -&gt; legacyOracleDao.findBalance(accountId))
      .subscribeOn(Schedulers.boundedElastic())
      .timeout(Duration.ofSeconds(2))
      .onErrorResume(TimeoutException.class,
          ex -&gt; Mono.error(new UpstreamTimeoutException(accountId, ex)));
}</code></pre>
<div class="callout callout-tip"><div class="callout-title">Trade-off de Arquitecto</div>Con Java 21+ y Virtual Threads, Spring MVC cubre la inmensa mayoría de cargas I/O-bound con una fracción de la complejidad cognitiva de WebFlux. Reserva WebFlux para infraestructura de borde (Gateways), agregadores de alta dispersión (fan-out) o streaming con backpressure nativo.</div>
<div class="callout callout-warning"><div class="callout-title">Trampa de Entrevista / Red Flag</div>Afirmar que "WebFlux reduce la latencia de la base de datos" o envolver repositorios JPA con <code>Mono.just(repo.findAll())</code> — eso ejecuta la consulta bloqueante de forma eager en el hilo llamador del Event Loop.</div>
""",
        },
        {
            "id": "sol-022",
            "q_id": "q-022",
            "num": "S22 (3.2):",
            "short_num": "S22",
            "title": "Virtual Threads (Java 21+) en Spring Boot 3.2+: Pinning y Dimensionamiento",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Los Virtual Threads (Project Loom) permiten escalar aplicaciones Spring MVC altamente I/O-bound manteniendo programación imperativa, sustituyendo a WebFlux en escenarios donde no se requiere composición reactiva avanzada ni backpressure de streams. Sin embargo, al eliminar el límite del pool de hilos de Tomcat, el cuello de botella se desplaza inmediatamente hacia dos frentes: <strong>carrier thread pinning</strong> y <strong>saturación de recursos downstream</strong> (HikariCP, APIs externas).</p>
<ul>
  <li><strong>Diagnóstico de Pinning (Java 21–23):</strong> Cuando un Virtual Thread ejecuta I/O bloqueante dentro de un bloque <code>synchronized</code> o una llamada JNI, queda anclado (<em>pinned</em>) a su <em>carrier thread</em> del ForkJoinPool. Se detecta en staging con <code>-Djdk.tracePinnedThreads=short</code> y eventos JFR <code>jdk.VirtualThreadPinned</code>. La mitigación consiste en reemplazar <code>synchronized</code> por <code>ReentrantLock</code> y actualizar drivers JDBC/librerías antiguas (en Java 24, JEP 491 resuelve gran parte del pinning en monitores).</li>
  <li><strong>Protección de PostgreSQL y downstream:</strong> Nunca se debe "hacer pool" de Virtual Threads, sino limitar la concurrencia hacia recursos finitos mediante <code>Semaphore</code> (o Resilience4j Bulkhead) para evitar miles de hilos esperando conexiones en HikariCP.</li>
  <li><strong>Cuidado con <code>ThreadLocal</code>:</strong> Objetos pesados en <code>ThreadLocal</code> se multiplican por miles de hilos virtuales; migrar hacia <code>ScopedValue</code> donde sea posible.</li>
</ul>
<pre><code>// Reemplazo de synchronized por ReentrantLock + Semaphore como bulkhead
public class PaymentGatewayClient {
  private final ReentrantLock lock = new ReentrantLock();
  private final Semaphore concurrencyLimit = new Semaphore(64);

  public Receipt charge(ChargeCmd cmd) throws InterruptedException {
    concurrencyLimit.acquire();
    try {
      lock.lock();
      try {
        return restClient.post().uri("/charges").body(cmd)
            .retrieve().body(Receipt.class);
      } finally {
        lock.unlock();
      }
    } finally {
      concurrencyLimit.release();
    }
  }
}</code></pre>
<div class="callout callout-tip"><div class="callout-title">Trade-off de Arquitecto</div>Habilitar <code>spring.threads.virtual.enabled=true</code> aporta gran ROI en servicios I/O-bound con código imperativo, pero exige pruebas de carga con JFR para auditar pinning, uso de memoria de <code>ThreadLocal</code> y límites de conexiones hacia BD y APIs externas.</div>
<div class="callout callout-warning"><div class="callout-title">Trampa de Entrevista / Red Flag</div>Responder que los Virtual Threads aceleran tareas CPU-bound (cálculo criptográfico, compresión) o intentar crear un <code>FixedThreadPool</code> de Virtual Threads: los hilos virtuales no deben reutilizarse en pools y para CPU-bound el límite siguen siendo los núcleos físicos.</div>
""",
        },
        {
            "id": "sol-023",
            "q_id": "q-023",
            "num": "S23 (3.3):",
            "short_num": "S23",
            "title": "Gestión Global de Errores Enterprise con @RestControllerAdvice y RFC 7807",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> En Spring Boot 3 / Spring Framework 6 el contrato estándar de errores debe basarse en <strong>RFC 7807 (actualizado por RFC 9457)</strong> mediante la clase nativa <code>ProblemDetail</code> con tipo MIME <code>application/problem+json</code>. Esto homogeniza la experiencia de clientes, elimina formatos ad-hoc y centraliza la observabilidad a través de una librería starter corporativa con un <code>@RestControllerAdvice</code> base.</p>
<ul>
  <li><strong>Configuración base:</strong> Activar <code>spring.mvc.problemdetails.enabled=true</code> (o <code>spring.webflux.problemdetails.enabled=true</code>) y extender <code>ResponseEntityExceptionHandler</code> para cubrir automáticamente errores de framework (JSON malformado, métodos HTTP no soportados, validación Bean Validation).</li>
  <li><strong>Taxonomía de dominio:</strong> Definir una jerarquía de excepciones de dominio con código de error estable (<code>errorCode</code>) mapeada a códigos HTTP semánticos (<code>400</code> sintaxis, <code>422</code> regla de negocio/validación, <code>409</code> conflicto de estado/concurrencia, <code>503</code> dependencia caída).</li>
  <li><strong>Seguridad y trazabilidad:</strong> En excepciones no controladas (<code>500</code>), registrar el stack trace en logs con <code>traceId</code>, pero devolver un mensaje genérico al cliente sin exponer SQL, nombres de tablas ni clases Java.</li>
</ul>
<pre><code>@RestControllerAdvice
public class GlobalExceptionHandler extends ResponseEntityExceptionHandler {

  @ExceptionHandler(InsufficientFundsException.class)
  ProblemDetail handleBusiness(InsufficientFundsException ex,
                               HttpServletRequest req) {
    ProblemDetail pd = ProblemDetail.forStatusAndDetail(
        HttpStatus.UNPROCESSABLE_ENTITY, ex.getPublicMessage());
    pd.setType(URI.create("https://api.bank.io/errors/insufficient-funds"));
    pd.setTitle("Fondos insuficientes");
    pd.setInstance(URI.create(req.getRequestURI()));
    pd.setProperty("errorCode", "PAY-422-01");
    pd.setProperty("traceId", MDC.get("traceId"));
    pd.setProperty("timestamp", Instant.now());
    return pd;
  }
}</code></pre>
<div class="callout callout-tip"><div class="callout-title">Trade-off de Arquitecto</div>Incluir <code>errorCode</code> estable y <code>fieldErrors</code> estructurados dentro de las extensiones de <code>ProblemDetail</code> permite que los clientes frontend localicen mensajes sin acoplarse al texto libre de <code>detail</code>, manteniendo compatibilidad estricta con RFC 9457.</div>
<div class="callout callout-warning"><div class="callout-title">Trampa de Entrevista / Red Flag</div>Devolver <code>ex.getMessage()</code> directamente en un handler genérico de <code>Exception.class</code> o retornar HTTP 200 con payloads de error: rompe caches, métricas HTTP de API Gateways, circuit breakers y abre brechas de fuga de información (OWASP API3/API8).</div>
""",
        },
        {
            "id": "sol-024",
            "q_id": "q-024",
            "num": "S24 (3.4):",
            "short_num": "S24",
            "title": "Versionado de APIs REST, Deprecación y Evolución Expand & Contract",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> La mejor estrategia de versionado es <strong>minimizar las versiones mayores</strong> mediante evolución retrocompatible (<strong>Expand &amp; Contract</strong>). Para la estructura de dirección y el campo monetario, primero se añaden los nuevos campos opcionales (<code>money: {amount, currency}</code> y <code>structuredAddress</code>) manteniendo el campo legado calculado en paralelo; solo cuando existe una ruptura semántica inevitable se promueve una nueva versión mayor (<code>v2</code>).</p>
<table>
  <thead>
    <tr><th>Estrategia</th><th>Ventajas</th><th>Desventajas</th></tr>
  </thead>
  <tbody>
    <tr><td>URI (<code>/v1/invoices</code>)</td><td>Explícita, cacheable en CDN, fácil de enrutar y depurar</td><td>Cambia la URI del recurso; tentación de duplicar controladores</td></tr>
    <tr><td>Header (<code>API-Version: 2</code>)</td><td>URIs limpias, versionado granular por endpoint</td><td>Requiere configurar <code>Vary</code> en caches; menos visible en navegador</td></tr>
    <tr><td>Media Type (<code>Accept: application/vnd.acme.v2+json</code>)</td><td>Fiel a REST (negociación de representación)</td><td>Mayor fricción para clientes B2B, gateways y herramientas OpenAPI</td></tr>
  </tbody>
</table>
<p>Para APIs públicas con apps móviles y B2B, <strong>URI versioning por versión mayor</strong> (<code>/v1/</code>) combinado con evolución aditiva sin versión es el estándar más pragmático. El retiro de <code>v1</code> se gobierna con cabeceras estándar <strong>RFC 8594</strong> (<code>Deprecation</code>, <code>Sunset</code>, <code>Link</code>) y métricas por <code>client_id</code>.</p>
<pre><code>@GetMapping("/v1/invoices/{id}")
public ResponseEntity&lt;InvoiceV1Dto&gt; getInvoiceV1(@PathVariable String id) {
  InvoiceV1Dto body = invoiceFacade.findAsV1(id);
  return ResponseEntity.ok()
      .header("Deprecation", "true")
      .header("Sunset", "Wed, 31 Dec 2026 23:59:59 GMT")
      .header("Link",
          "&lt;https://api.acme.io/v2/invoices&gt;; rel=\"successor-version\"")
      .body(body);
}</code></pre>
<div class="callout callout-tip"><div class="callout-title">Trade-off de Arquitecto</div>Mantén un único modelo de dominio y una única capa de aplicación; confina el versionado a adaptadores/DTOs de entrada-salida (Anti-Corruption Layer) y limita a máximo dos versiones activas simultáneas (N y N-1) mediante política de soporte contractual.</div>
<div class="callout callout-warning"><div class="callout-title">Trampa de Entrevista / Red Flag</div>Versionar incluyendo minor/patch en la URL (<code>/v1.3.2/</code>) o clonar toda la capa de servicios y repositorios por cada versión: dispara la deuda técnica y provoca divergencia silenciosa de reglas de negocio entre versiones.</div>
""",
        },
        {
            "id": "sol-025",
            "q_id": "q-025",
            "num": "S25 (3.5):",
            "short_num": "S25",
            "title": "Diseño de Endpoints Idempotentes con Idempotency-Key en Operaciones Críticas",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Para garantizar idempotencia estricta en <code>POST /v1/payments</code> ante reintentos y concurrencia, se requiere un <strong>registro transaccional de idempotencia</strong> respaldado por una restricción única en base de datos (<code>UNIQUE(tenant_id, idempotency_key)</code>) y una máquina de estados explícita: <code>IN_PROGRESS</code>, <code>COMPLETED</code> y <code>FAILED</code>.</p>
<ul>
  <li><strong>Paso 1 (Reserva atómica):</strong> Al recibir la cabecera <code>Idempotency-Key</code> (UUIDv4/v7 generado por el cliente), se calcula el hash SHA-256 canónico del payload y se ejecuta un <code>INSERT</code> en la tabla <code>idempotency_keys</code> en estado <code>IN_PROGRESS</code>. Si falla por clave duplicada, se lee el registro existente.</li>
  <li><strong>Paso 2 (Manejo de colisiones):</strong> Si el <code>request_hash</code> difiere del original, se rechaza con <code>422 Unprocessable Entity</code> (reutilización indebida de clave). Si está <code>IN_PROGRESS</code>, se devuelve <code>409 Conflict</code> con <code>Retry-After</code>. Si está <code>COMPLETED</code>, se retorna exactamente el <code>http_status</code> y <code>response_body</code> guardados.</li>
  <li><strong>Paso 3 (Cierre atómico y recuperación):</strong> El pago y la transición a <code>COMPLETED</code> se confirman en la misma transacción local (o mediante patrón Outbox si hay pasarela externa). Un <code>locked_until</code> permite recuperar claves huérfanas si un pod muere a mitad del proceso, y un TTL (ej. 24–72h) purga registros expirados.</li>
</ul>
<pre><code>@Transactional
public PaymentResponse executeIdempotent(String tenantId, String key,
    PaymentRequest req) {
  String hash = hashService.sha256(req);
  Optional&lt;IdempotencyRecord&gt; existing =
      idempotencyRepo.findByTenantAndKeyForUpdate(tenantId, key);
  if (existing.isPresent()) {
    IdempotencyRecord rec = existing.get();
    if (!rec.requestHash().equals(hash)) {
      throw new IdempotencyPayloadMismatchException(key);
    }
    if (rec.isInProgress()) throw new ConcurrentRequestException(key);
    return rec.deserializeResponse(PaymentResponse.class);
  }
  idempotencyRepo.insertInProgress(tenantId, key, hash);
  PaymentResponse res = paymentCore.process(req);
  idempotencyRepo.markCompleted(tenantId, key, 201, res);
  return res;
}</code></pre>
<div class="callout callout-tip"><div class="callout-title">Trade-off de Arquitecto</div>Usar PostgreSQL con <code>UNIQUE</code> constraint dentro de la misma transacción que el movimiento financiero elimina la ventana de inconsistencia de usar Redis aislado como caché, a cambio de una escritura adicional ligera en la BD primaria.</div>
<div class="callout callout-warning"><div class="callout-title">Trampa de Entrevista / Red Flag</div>Implementar idempotencia solo con un <code>GET</code> seguido de <code>SET</code> en Redis sin atomicidad ni validación de hash del payload: bajo dos peticiones simultáneas ambas pasan la comprobación y producen doble cobro.</div>
""",
        },
        {
            "id": "sol-026",
            "q_id": "q-026",
            "num": "S26 (3.6):",
            "short_num": "S26",
            "title": "Clientes HTTP Modernos: RestClient vs. WebClient vs. @HttpExchange",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> En Spring Boot 3.2+ con Java 21 y Spring MVC (especialmente con Virtual Threads), el estándar recomendado es <strong><code>RestClient</code></strong> como motor síncrono fluido combinado con <strong>HTTP Interfaces (<code>@HttpExchange</code>)</strong> para declarar contratos tipados sin boilerplate ni dependencias externas como OpenFeign. <code>WebClient</code> se reserva para servicios WebFlux reactivos o flujos streaming asíncronos, evitando siempre <code>WebClient.block()</code> innecesario en MVC.</p>
<ul>
  <li><strong>Configuración obligatoria de red:</strong> Nunca usar el <code>SimpleClientHttpRequestFactory</code> por defecto en producción sin pool ni timeouts. Inyectar <strong>Apache HttpClient 5</strong> o <strong>JDK HttpClient</strong> con <code>connectTimeout</code> (ej. 1–2s), <code>readTimeout</code> (ej. 3–5s), límites de conexiones máximas por ruta y política de keep-alive.</li>
  <li><strong>Observabilidad automática:</strong> Construir siempre desde el bean auto-configurado <code>RestClient.Builder</code> para heredar automáticamente propagación de trazas W3C (Micrometer Tracing) y métricas <code>http.client.requests</code>.</li>
</ul>
<pre><code>@HttpExchange("/v1/customers")
public interface CustomerApi {
  @GetExchange("/{id}")
  CustomerDto findById(@PathVariable String id);
}

@Bean
CustomerApi customerApi(RestClient.Builder builder) {
  var factory = new JdkClientHttpRequestFactory(
      HttpClient.newBuilder().connectTimeout(Duration.ofSeconds(2)).build());
  factory.setReadTimeout(Duration.ofSeconds(4));
  RestClient client = builder.baseUrl("https://customers.internal")
      .requestFactory(factory).build();
  var proxy = HttpServiceProxyFactory.builderFor(
      RestClientAdapter.create(client)).build();
  return proxy.createClient(CustomerApi.class);
}</code></pre>
<div class="callout callout-tip"><div class="callout-title">Trade-off de Arquitecto</div>Las <code>@HttpExchange</code> interfaces ofrecen la limpieza declarativa de OpenFeign pero son nativas de Spring Framework 6, compatibles con AOT/GraalVM y desacoplan el contrato del transporte subyacente (puedes cambiar entre <code>RestClient</code> y <code>WebClient</code> sin alterar la interfaz).</div>
<div class="callout callout-warning"><div class="callout-title">Trampa de Entrevista / Red Flag</div>Instanciar <code>RestClient.create()</code> manualmente dentro de un servicio en lugar de inyectar <code>RestClient.Builder</code>: pierdes instrumentación Micrometer, métricas de cliente, trazas distribuidas y timeouts corporativos centralizados.</div>
""",
        },
        {
            "id": "sol-027",
            "q_id": "q-027",
            "num": "S27 (3.7):",
            "short_num": "S27",
            "title": "Backpressure en WebFlux y Streaming de Grandes Volúmenes sin OOM",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Evitar <code>OutOfMemoryError</code> al exportar 2 millones de registros exige <strong>streaming end-to-end</strong> con memoria constante O(1), desde el cursor de base de datos hasta el socket HTTP, aplicando control de flujo (<em>backpressure</em>) para que un cliente lento nunca desborde el heap del servidor.</p>
<ul>
  <li><strong>En Spring WebFlux:</strong> Utilizar R2DBC devolviendo un <code>Flux&lt;MovementDto&gt;</code> serializado como <code>application/x-ndjson</code> o <code>text/event-stream</code> (SSE). Reactor aplica <em>backpressure</em> nativo mediante la señal <code>request(n)</code> propagada desde el buffer de escritura de Netty hasta el driver R2DBC; se acota el prefetch con <code>limitRate(256)</code> y se evita acumular con <code>collectList()</code>.</li>
  <li><strong>En Spring MVC (con JDBC):</strong> Usar <code>StreamingResponseBody</code> junto a <code>JdbcClient</code> / <code>JdbcTemplate</code> en modo streaming (en PostgreSQL requiere <code>autocommit=false</code> y <code>setFetchSize(500)</code> para activar cursor server-side en lugar de cargar todo el <code>ResultSet</code> en memoria) haciendo <code>flush()</code> periódico y manejando <code>ClientAbortException</code>.</li>
</ul>
<pre><code>// Enfoque WebFlux: streaming NDJSON con backpressure y prefetch acotado
@GetMapping(value = "/v1/movements/export",
    produces = MediaType.APPLICATION_NDJSON_VALUE)
public Flux&lt;MovementDto&gt; exportMovements(@RequestParam String accountId) {
  return movementR2dbcRepo.findByAccountId(accountId)
      .limitRate(256)
      .map(MovementDto::from)
      .doOnCancel(() -&gt; log.info("Exportación cancelada por el cliente"));
}</code></pre>
<div class="callout callout-tip"><div class="callout-title">Trade-off de Arquitecto</div>Para exportaciones de varios minutos con millones de filas, el streaming HTTP síncrono mantiene conexiones abiertas y sufre cortes de red; a partir de cierto volumen conviene ofrecer una <strong>exportación asíncrona</strong> (job que escribe en S3/GCS en streaming y entrega una URL prefirmada con soporte de reanudación).</div>
<div class="callout callout-warning"><div class="callout-title">Trampa de Entrevista / Red Flag</div>Usar <code>Stream&lt;Entity&gt;</code> de Spring Data JPA sin <code>@Transactional(readOnly = true)</code> ni <code>entityManager.detach()</code>/<code>clear()</code> periódico: el <em>Persistence Context</em> retiene las 2 millones de entidades en el caché de primer nivel y provoca igualmente un <code>OutOfMemoryError</code>.</div>
""",
        },
        {
            "id": "sol-028",
            "q_id": "q-028",
            "num": "S28 (3.8):",
            "short_num": "S28",
            "title": "Paginación a Gran Escala: Offset Pagination vs. Keyset/Cursor Pagination",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r'''
<p><strong>Respuesta Arquitectónica:</strong> En tablas de 80 millones de filas, <code>OFFSET N LIMIT M</code> obliga al motor SQL a recorrer y descartar las primeras <code>N</code> filas en cada petición (complejidad O(N)), degradando páginas profundas a segundos. Además, <code>Page&lt;T&gt;</code> ejecuta una segunda consulta <code>COUNT(*)</code> costosa, y las inserciones concurrentes desplazan la ventana provocando duplicados u omisiones. La solución arquitectónica es <strong>Keyset (Cursor) Pagination</strong>.</p>
<ul>
  <li><strong>Diseño SQL e índice:</strong> Ordenar por una clave determinista única como <code>(created_at DESC, id DESC)</code> respaldada por un índice compuesto idéntico. Se consulta con comparación de tuplas <code>(created_at, id) &lt; (:lastCreatedAt, :lastId)</code> pidiendo <code>limit + 1</code> filas para saber si existe <code>hasNext</code> sin ejecutar <code>COUNT(*)</code>.</li>
  <li><strong>Contrato API limpio:</strong> Encapsular <code>(createdAt, id)</code> en un <code>nextCursor</code> opaco codificado en Base64URL (y opcionalmente firmado con HMAC) para no exponer columnas internas ni permitir manipulación del cliente.</li>
  <li><strong>Spring Data 3.1+:</strong> Se puede usar <code>ScrollPosition.keyset()</code> con <code>Window&lt;T&gt;</code> o consultas nativas/JPQL explícitas; si producto aún exige offset acotado, usar <code>Slice&lt;T&gt;</code> (evita <code>COUNT(*)</code>) y limitar el offset máximo (ej. 10.000).</li>
</ul>
<pre><code>@Query("""
    SELECT o FROM Order o
    WHERE (o.createdAt &lt; :createdAt)
       OR (o.createdAt = :createdAt AND o.id &lt; :id)
    ORDER BY o.createdAt DESC, o.id DESC
    """)
List&lt;Order&gt; findNextPage(@Param("createdAt") Instant createdAt,
                         @Param("id") UUID id,
                         Pageable limitPlusOne);</code></pre>
<div class="callout callout-tip"><div class="callout-title">Trade-off de Arquitecto</div>Keyset Pagination garantiza latencia constante O(log N) y estabilidad ante inserciones, pero impide saltar directamente a la "página 47" y no devuelve el total exacto. Negocia con producto sustituir el paginador numérico por "Siguiente / Anterior" o scroll infinito con totales aproximados si hacen falta.</div>
<div class="callout callout-warning"><div class="callout-title">Trampa de Entrevista / Red Flag</div>Ordenar únicamente por <code>created_at</code> sin un desempate único (<code>id</code>): dos pedidos con el mismo timestamp quedarán permanentemente omitidos o repetidos al cruzar el límite de página.</div>
''',
        },
        {
            "id": "sol-029",
            "q_id": "q-029",
            "num": "S29 (3.9):",
            "short_num": "S29",
            "title": "Selección de Protocolo: REST/JSON vs. gRPC vs. GraphQL en Spring Boot",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> En una arquitectura madura no existe un protocolo único ganador; cada frontera adopta el protocolo alineado con sus restricciones de latencia, contrato, caching y variabilidad de clientes:</p>
<table>
  <thead>
    <tr><th>Frontera</th><th>Protocolo</th><th>Justificación Arquitectónica</th></tr>
  </thead>
  <tbody>
    <tr><td>APIs públicas / B2B</td><td><strong>REST / JSON</strong></td><td>Universalidad, OpenAPI, caching HTTP/CDN nativo y baja barrera de integración.</td></tr>
    <tr><td>BFF para Web / Mobile</td><td><strong>GraphQL</strong></td><td>Elimina over-fetching/under-fetching en vistas agregadas con múltiples dominios.</td></tr>
    <tr><td>Tráfico interno East-West</td><td><strong>gRPC (Protobuf/HTTP2)</strong></td><td>Serialización binaria compacta, baja latencia, contratos estrictos y streaming bidireccional.</td></tr>
  </tbody>
</table>
<ul>
  <li><strong>Riesgos y mitigación en GraphQL (Spring for GraphQL):</strong> Resolver el problema N+1 con <code>@BatchMapping</code> / <code>DataLoader</code>, y proteger el servidor contra ataques de denegación de servicio imponiendo límites de profundidad (<code>MaxQueryDepthInstrumentation</code>), complejidad y <em>persisted queries</em>.</li>
  <li><strong>Riesgos y mitigación en gRPC:</strong> Como HTTP/2 multiplexa llamadas sobre una sola conexión TCP, los balanceadores L4 no distribuyen carga correctamente; requiere balanceo <strong>L7</strong> (Envoy/Istio o cliente gRPC con resolución DNS/xDS) y gobernanza de compatibilidad Protobuf (nunca reutilizar números de campo).</li>
</ul>
<pre><code>// Spring for GraphQL: mitigación de N+1 en BFF con @BatchMapping
@Controller
public class OrderGraphQlController {
  @BatchMapping(typeName = "Order", field = "customer")
  public Map&lt;Order, CustomerDto&gt; customers(List&lt;Order&gt; orders) {
    Set&lt;UUID&gt; ids = orders.stream().map(Order::customerId).collect(toSet());
    Map&lt;UUID, CustomerDto&gt; byId = customerGrpcClient.findBatch(ids);
    return orders.stream().collect(
        toMap(o -&gt; o, o -&gt; byId.get(o.customerId())));
  }
}</code></pre>
<div class="callout callout-tip"><div class="callout-title">Trade-off de Arquitecto</div>Introducir los tres protocolos incrementa el coste operativo (herramientas, mocks, gateways, observabilidad). Empieza con REST en toda la plataforma e introduce gRPC solo donde el profiling demuestre latencia de serialización/streaming crítica, y GraphQL únicamente en el BFF de clientes heterogéneos.</div>
<div class="callout callout-warning"><div class="callout-title">Trampa de Entrevista / Red Flag</div>Exponer gRPC directamente a partners externos o usar GraphQL para comunicación síncrona entre microservicios backend: rompe el desacoplamiento de bounded contexts y dificulta el cacheo y rate limiting estándar.</div>
""",
        },
        {
            "id": "sol-030",
            "q_id": "q-030",
            "num": "S30 (3.10):",
            "short_num": "S30",
            "title": "Asincronía en Producción con @Async: Executors, Contexto y Excepciones",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Por defecto, cuando no se define un <code>TaskExecutor</code> personalizado (o hay varios sin declarar el principal vía <code>AsyncConfigurer</code>), Spring puede recurrir a <code>SimpleAsyncTaskExecutor</code>, que crea un hilo nuevo por tarea sin límite, agotando memoria y CPU. Para operar <code>@Async</code> de forma segura en producción se requieren cuatro pilares:</p>
<ul>
  <li><strong>Pool acotado y nombrado:</strong> Definir un <code>ThreadPoolTaskExecutor</code> dedicado (o Virtual Threads acotados con semáforo) con <code>corePoolSize</code>, <code>maxPoolSize</code>, <code>queueCapacity</code> acotada, <code>waitForTasksToCompleteOnShutdown(true)</code> y una <code>RejectedExecutionHandler</code> explícita (<code>AbortPolicy</code> + alerta, o <code>CallerRunsPolicy</code> para backpressure).</li>
  <li><strong>Propagación de contexto:</strong> Configurar un <code>TaskDecorator</code> (o <code>ContextPropagatingTaskDecorator</code> de Spring 6.1+ con Micrometer Context Propagation) que capture y restaure <code>MDC</code>, <code>SecurityContext</code> y el <em>Trace Context</em>, limpiándolos siempre en el bloque <code>finally</code>.</li>
  <li><strong>Manejo de errores:</strong> Preferir retorno <code>CompletableFuture&lt;T&gt;</code> cuando el llamador necesita observar fallos; para métodos <code>void</code>, implementar <code>AsyncUncaughtExceptionHandler</code> conectado a métricas y alertas.</li>
</ul>
<pre><code>@Configuration @EnableAsync
public class AsyncConfig implements AsyncConfigurer {
  @Bean(name = "auditExecutor")
  public ThreadPoolTaskExecutor auditExecutor() {
    ThreadPoolTaskExecutor ex = new ThreadPoolTaskExecutor();
    ex.setCorePoolSize(4);
    ex.setMaxPoolSize(16);
    ex.setQueueCapacity(200);
    ex.setThreadNamePrefix("audit-async-");
    ex.setTaskDecorator(new ContextPropagatingTaskDecorator());
    ex.setRejectedExecutionHandler(new ThreadPoolExecutor.AbortPolicy());
    ex.setWaitForTasksToCompleteOnShutdown(true);
    ex.initialize();
    return ex;
  }

  @Override
  public AsyncUncaughtExceptionHandler getAsyncUncaughtExceptionHandler() {
    return (err, method, params) -&gt;
        log.error("Fallo @Async en {}", method.getName(), err);
  }
}</code></pre>
<div class="callout callout-tip"><div class="callout-title">Trade-off de Arquitecto</div><code>@Async</code> es volátil en memoria: si el pod muere o sufre OOM, las tareas en cola se pierden. Úsalo solo para trabajo auxiliar tolerable a pérdida; para notificaciones o auditorías con garantía <em>at-least-once</em>, persiste el evento mediante <strong>Transactional Outbox</strong> y un broker (Kafka/RabbitMQ).</div>
<div class="callout callout-warning"><div class="callout-title">Trampa de Entrevista / Red Flag</div>Invocar un método <code>@Async</code> desde otro método de la misma clase (<em>self-invocation</em>): al igual que <code>@Transactional</code>, el proxy AOP de Spring queda puenteado y la ejecución ocurre de forma totalmente síncrona en el hilo llamador.</div>
""",
        },
    ],
}

MODULE_PERSISTENCE_TRANSACTIONS = {
    "id": "persistence-transactions",
    "num": "4",
    "name": "Persistencia, Transacciones y Consistencia de Datos",
    "tag": "P31–P40 · JPA, SQL & Transactions",
    "description": (
        "Dominio profundo de Spring Data JPA, límites transaccionales, dimensionamiento de HikariCP "
        "y control de concurrencia en bases de datos relacionales. Incluye patrones avanzados de "
        "separación lectura/escritura, SQL explícito con JdbcClient/jOOQ, migraciones zero-downtime y multi-tenancy."
    ),
    "questions": [
        {
            "id": "q-031",
            "sol_id": "sol-031",
            "num": "P31 (4.1):",
            "short_num": "P31",
            "title": "Trampas Críticas de @Transactional en Spring Boot",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "En un servicio de facturación detectas tres incidentes en producción: (1) una excepción "
                "checked deja datos a medias sin rollback, (2) un método anotado con @Transactional invocado "
                "desde la misma clase ignora la transacción, y (3) un pico de latencia en una API externa "
                "de impuestos agota todas las conexiones de base de datos. ¿Cómo explicas y corriges cada caso?"
            ),
            "focus_points": [
                "Regla por defecto de rollback (solo RuntimeException y Error) y configuración de rollbackFor.",
                "Mecanismo de proxies AOP (JDK/CGLIB): por qué fallan self-invocation y métodos privados.",
                "Peligro de realizar llamadas HTTP/I/O externo dentro de una transacción abierta y refactorización con TransactionTemplate."
            ],
            "interviewer_signal": (
                "Comprueba dominio real del proxy transaccional de Spring y disciplina arquitectónica para "
                "mantener las transacciones lo más cortas y aisladas de la red posible."
            ),
        },
        {
            "id": "q-032",
            "sol_id": "sol-032",
            "num": "P32 (4.2):",
            "short_num": "P32",
            "title": "Propagación, Aislamiento Transaccional y Pool Exhaustion con REQUIRES_NEW",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Un flujo de transferencia bancaria ejecuta una transacción principal y llama a un servicio "
                "de auditoría anotado con @Transactional(propagation = REQUIRES_NEW) para garantizar que el "
                "registro de intento persista incluso si la transferencia hace rollback. Bajo carga alta, "
                "la aplicación entra en deadlock de pool de conexiones. ¿Por qué ocurre y cómo diseñas "
                "propagación y aislamiento correctamente?"
            ),
            "focus_points": [
                "Semántica y casos de uso de REQUIRED, REQUIRES_NEW, NESTED (savepoints) y MANDATORY.",
                "Por qué REQUIRES_NEW abre una segunda conexión física simultánea por hilo y puede provocar pool starvation/deadlock.",
                "Elección de nivel de aislamiento (READ_COMMITTED, REPEATABLE_READ, SERIALIZABLE) frente a anomalías (non-repeatable read, phantom, write skew)."
            ],
            "interviewer_signal": (
                "Evalúa si comprendes la interacción entre transacciones lógicas de Spring y conexiones "
                "físicas de HikariCP, además de diferenciar anomalías reales de aislamiento SQL."
            ),
        },
        {
            "id": "q-033",
            "sol_id": "sol-033",
            "num": "P33 (4.3):",
            "short_num": "P33",
            "title": "Detección y Eliminación Arquitectónica del Problema N+1 en JPA/Hibernate",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "Un endpoint que lista 100 pedidos con sus líneas y datos de cliente tarda 4,5 segundos y "
                "dispara más de 200 sentencias SELECT en PostgreSQL. ¿Cómo detectas automáticamente "
                "regresiones N+1 en CI/CD y qué técnica eliges entre JOIN FETCH, @EntityGraph, "
                "DTO Projections y @BatchSize según el escenario?"
            ),
            "focus_points": [
                "Detección proactiva: datasource-proxy / QuickPerf / contador de queries en tests y Hibernate Statistics.",
                "Limitaciones de JOIN FETCH con múltiples colecciones (MultipleBagFetchException) y con paginación en memoria (HHH90003004).",
                "Selección entre proyecciones DTO, consulta en dos pasos (IDs paginados + fetch) y @BatchSize."
            ],
            "interviewer_signal": (
                "Busca conocimiento práctico de trampas de Hibernate (paginación con JOIN FETCH, "
                "producto cartesiano) y cultura de prevenir N+1 en pipelines de testing."
            ),
        },
        {
            "id": "q-034",
            "sol_id": "sol-034",
            "num": "P34 (4.4):",
            "short_num": "P34",
            "title": "Antipatrón Open Session in View (OSIV) y Gestión Limpia de Lazy Loading",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Al revisar la configuración de varios microservicios en producción, notas el warning de "
                "arranque 'spring.jpa.open-in-view is enabled by default'. Los desarrolladores temen "
                "desactivarlo porque aparecen LazyInitializationException al serializar respuestas JSON. "
                "¿Por qué un arquitecto exige desactivarlo y cuál es el plan de refactorización limpio?"
            ),
            "focus_points": [
                "Qué hace OpenEntityManagerInViewInterceptor y cómo retiene conexiones de BD durante renderizado JSON o llamadas posteriores.",
                "Riesgos de rendimiento: consultas SQL ocultas en la capa web, auto-commit implícito y agotamiento de HikariCP.",
                "Patrón arquitectónico de solución: DTOs desacoplados, fetch plans explícitos dentro de la transacción de servicio y fronteras limpias."
            ],
            "interviewer_signal": (
                "Mide criterio arquitectónico clásico de Spring Boot: separar el modelo de persistencia "
                "del contrato API y controlar explícitamente el ciclo de vida de las conexiones."
            ),
        },
        {
            "id": "q-035",
            "sol_id": "sol-035",
            "num": "P35 (4.5):",
            "short_num": "P35",
            "title": "Dimensionamiento de HikariCP y Métricas Críticas de Pool en Microservicios",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "Para resolver errores de 'Connection is not available', un equipo subió maximum-pool-size "
                "de HikariCP a 150 conexiones por pod en un despliegue de 12 réplicas contra una instancia "
                "PostgreSQL de 16 vCPUs. El resultado fue una caída total de la base de datos. Explica "
                "por qué ocurrió, cómo dimensionas el pool correctamente y qué métricas monitorizas."
            ),
            "focus_points": [
                "Principio de dimensionamiento basado en núcleos físicos de la BD y I/O (fórmula orientativa de HikariCP: (cores * 2) + effective_spindle_count) repartido entre todas las réplicas.",
                "Efecto de thrashing por cambio de contexto, contención de locks y consumo de RAM por conexión en PostgreSQL (y rol de PgBouncer/RDS Proxy).",
                "Métricas Micrometer clave: hikaricp.connections.pending, hikaricp.connections.acquire, active vs max, y ajustes de connectionTimeout y maxLifetime."
            ],
            "interviewer_signal": (
                "Evalúa capacidad de capacity planning distribuido: entender que el presupuesto de "
                "conexiones es global en la BD, no local al microservicio."
            ),
        },
        {
            "id": "q-036",
            "sol_id": "sol-036",
            "num": "P36 (4.6):",
            "short_num": "P36",
            "title": "Control de Concurrencia: Optimistic vs. Pessimistic Locking y SKIP LOCKED",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Tienes dos flujos críticos sobre PostgreSQL: (A) edición concurrente de fichas de catálogo "
                "por operadores humanos, y (B) reserva de stock en una venta flash donde 500 usuarios "
                "compiten por las últimas 20 unidades, además de workers que consumen una tabla de trabajos "
                "pendientes. ¿Qué estrategia de bloqueo aplicas en cada caso?"
            ),
            "focus_points": [
                "Optimistic Locking con @Version: bajo coste en baja contención, manejo de OptimisticLockingFailureException y reintento controlado.",
                "Pessimistic Locking (@Lock(PESSIMISTIC_WRITE) / SELECT FOR UPDATE) y actualizaciones atómicas condicionales (UPDATE ... WHERE stock &gt;= :qty) en alta contención.",
                "Patrón de cola SQL concurrente con SELECT FOR UPDATE SKIP LOCKED para evitar bloqueos entre workers."
            ],
            "interviewer_signal": (
                "Valora la precisión para elegir entre optimista, pesimista y update atómico según la tasa "
                "de contención, evitando deadlocks y cascadas de reintentos."
            ),
        },
        {
            "id": "q-037",
            "sol_id": "sol-037",
            "num": "P37 (4.7):",
            "short_num": "P37",
            "title": "Separación Lectura/Escritura (Read Replicas) y CQRS Ligero en Spring Boot",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Una plataforma SaaS tiene una proporción 90% lecturas / 10% escrituras y la instancia "
                "primaria de PostgreSQL está al 85% de CPU. Quieres enrutar lecturas a Read Replicas "
                "mediante AbstractRoutingDataSource y @Transactional(readOnly = true), pero los usuarios "
                "se quejan de no ver inmediatamente sus propios cambios (replication lag). ¿Cómo lo diseñas?"
            ),
            "focus_points": [
                "Trampa clásica de Spring: necesidad de LazyConnectionDataSourceProxy para posponer la obtención de conexión hasta que el contexto readOnly esté establecido.",
                "Estrategias frente al replication lag: Read-Your-Own-Writes (enrutar al primario tras escritura o token LSN), y lecturas críticas siempre en primario.",
                "Evolución hacia CQRS ligero (modelos de lectura dedicados) cuando el enrutamiento físico deja de bastar."
            ],
            "interviewer_signal": (
                "Comprueba experiencia real con AbstractRoutingDataSource (el detalle crítico de "
                "LazyConnectionDataSourceProxy) y conciencia sobre consistencia eventual en réplicas."
            ),
        },
        {
            "id": "q-038",
            "sol_id": "sol-038",
            "num": "P38 (4.8):",
            "short_num": "P38",
            "title": "Spring Data JPA vs. JdbcClient / jOOQ: Criterios de Selección de Persistencia",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Un servicio de liquidación financiera necesita ejecutar tres tipos de operaciones: "
                "CRUD transaccional de agregados complejos, inserción masiva (batch) de 500.000 registros "
                "por hora y consultas analíticas con Window Functions y CTEs en PostgreSQL. ¿Usarías solo "
                "JPA o combinarías JdbcClient / jOOQ? Justifica los criterios arquitectónicos."
            ),
            "focus_points": [
                "Fortalezas de JPA/Hibernate: gestión de agregados DDD, dirty checking, grafos transaccionales pequeños y productividad CRUD.",
                "Debilidades de JPA en batching masivo (overhead del Persistence Context, estrategia IDENTITY que desactiva JDBC batching) y SQL analítico complejo.",
                "Ventajas de JdbcClient (Spring 6.1+) para SQL directo ligero y jOOQ para consultas dinámicas type-safe compiladas contra el esquema real."
            ],
            "interviewer_signal": (
                "Busca pragmatismo de arquitecto: rechazar dogmas ('todo JPA' o 'JPA es malo') y diseñar "
                "persistencia políglota controlada dentro del mismo microservicio."
            ),
        },
        {
            "id": "q-039",
            "sol_id": "sol-039",
            "num": "P39 (4.9):",
            "short_num": "P39",
            "title": "Migraciones Zero-Downtime con Flyway/Liquibase: Patrón Expand-Migrate-Contract",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "Necesitas renombrar una columna, dividir un campo y añadir una restricción NOT NULL en "
                "una tabla de 100 millones de filas en producción sin detener el servicio durante un "
                "despliegue Rolling Update en Kubernetes (donde conviven pods v1 y v2). ¿Cómo diseñas "
                "las migraciones Flyway/Liquibase y la secuencia de despliegues?"
            ),
            "focus_points": [
                "Las tres fases del patrón Expand-Migrate-Contract (dual-write, backfill en lotes acotados, switch de lectura y borrado diferido).",
                "Prevención de bloqueos DDL destructivos en PostgreSQL: CREATE INDEX CONCURRENTLY, lock_timeout, y CHECK (...) NOT VALID + VALIDATE CONSTRAINT.",
                "Por qué las migraciones no deben ejecutarse concurrentemente desde el arranque de múltiples pods sino en un init/release job controlado."
            ],
            "interviewer_signal": (
                "Evalúa mentalidad de producción 24/7: compatibilidad N/N-1 entre código y esquema, "
                "conocimiento de locks DDL reales y separación de deploy vs migración."
            ),
        },
        {
            "id": "q-040",
            "sol_id": "sol-040",
            "num": "P40 (4.10):",
            "short_num": "P40",
            "title": "Multi-tenancy en Spring Boot: Estrategias de Aislamiento y TenantContext",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "Diseñas una plataforma B2B SaaS en Spring Boot que alojará 3.000 pymes y 15 grandes "
                "cuentas bancarias con requisitos estrictos de aislamiento regulatorio. ¿Qué arquitectura "
                "de multi-tenancy (Database-per-tenant, Schema-per-tenant, Discriminator/RLS) propones y "
                "cómo garantizas cero fugas de datos entre tenants en hilos, caches y tareas asíncronas?"
            ),
            "focus_points": [
                "Comparativa de modelos (Database-per-tenant, Schema-per-tenant, Shared Schema + @TenantId / PostgreSQL Row-Level Security) y modelo híbrido (pool + silo).",
                "Propagación segura del TenantContext desde JWT/Header hacia Hibernate CurrentTenantIdentifierResolver, MDC, caches y @Async/Kafka.",
                "Defensa en profundidad: limpieza obligatoria del ThreadLocal en filtro finally y PostgreSQL RLS para blindar incluso consultas nativas."
            ],
            "interviewer_signal": (
                "Evalúa diseño SaaS a escala real (coste operativo, migraciones en N esquemas, noisy "
                "neighbor) y seguridad por capas para prevenir cross-tenant data leaks."
            ),
        },
    ],
    "solutions": [
        {
            "id": "sol-031",
            "q_id": "q-031",
            "num": "S31 (4.1):",
            "short_num": "S31",
            "title": "Trampas Críticas de @Transactional en Spring Boot",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Los tres incidentes se deben a cómo funciona el interceptor AOP de <code>@Transactional</code> y a un mal diseño de los límites transaccionales:</p>
<ul>
  <li><strong>1. Excepciones checked sin rollback:</strong> Por diseño histórico de EJB/Spring, <code>@Transactional</code> solo revierte ante <code>RuntimeException</code> y <code>Error</code>. Si el código lanza una <code>Exception</code> checked (ej. <code>TaxValidationException</code>), Spring hace <em>commit</em> de los cambios previos. Se corrige usando excepciones de dominio unchecked o declarando explícitamente <code>rollbackFor = Exception.class</code>.</li>
  <li><strong>2. Self-invocation y visibilidad:</strong> Spring aplica transacciones mediante proxies (CGLIB por defecto en Boot). Llamar a <code>this.internalTxMethod()</code> o anotar métodos <code>private</code> evita el proxy y la anotación se ignora silenciosamente. La solución limpia es extraer el colaborador a otro bean de servicio o usar <code>TransactionTemplate</code>.</li>
  <li><strong>3. Llamadas HTTP dentro de la transacción:</strong> Mantener una transacción abierta mientras se llama a una API externa retiene la conexión JDBC de HikariCP (y posibles locks de fila) durante toda la latencia de red. Se corrige sacando la llamada HTTP fuera de la transacción y acotando la escritura en BD con <code>TransactionTemplate</code> (o patrón Outbox si se exige consistencia).</li>
</ul>
<pre><code>@Service
public class InvoiceService {
  private final TaxApiClient taxClient;
  private final TransactionTemplate txTemplate;
  private final InvoiceRepository invoiceRepo;

  public Invoice issue(InvoiceCommand cmd) {
    // 1. Llamada externa FUERA de cualquier transacción de BD
    TaxQuote quote = taxClient.calculate(cmd.items());
    // 2. Transacción corta exclusivamente para persistencia
    return txTemplate.execute(status -&gt; {
      Invoice inv = Invoice.create(cmd, quote);
      return invoiceRepo.save(inv);
    });
  }
}</code></pre>
<div class="callout callout-tip"><div class="callout-title">Trade-off de Arquitecto</div>Usar <code>TransactionTemplate</code> programático en orquestadores complejos elimina la magia de proxies AOP, evita errores de self-invocation y hace explícito el inicio y fin exacto de la retención de la conexión JDBC.</div>
<div class="callout callout-warning"><div class="callout-title">Trampa de Entrevista / Red Flag</div>Capturar una <code>RuntimeException</code> dentro de un método <code>@Transactional</code> sin relanzarla (o sin llamar a <code>setRollbackOnly()</code>) creyendo que hubo rollback, o intentar resolver self-invocation inyectando el propio bean con <code>@Lazy</code> en lugar de corregir el diseño.</div>
""",
        },
        {
            "id": "sol-032",
            "q_id": "q-032",
            "num": "S32 (4.2):",
            "short_num": "S32",
            "title": "Propagación, Aislamiento Transaccional y Pool Exhaustion con REQUIRES_NEW",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> El deadlock del pool ocurre porque <code>Propagation.REQUIRES_NEW</code> <strong>suspende la transacción actual manteniendo su conexión JDBC retenida</strong> y solicita una segunda conexión física de HikariCP en el mismo hilo. Si el pool tiene tamaño 20 y llegan 20 peticiones concurrentes que adquieren su primera conexión antes de invocar el servicio de auditoría, las 20 quedan bloqueadas esperando una 21ª conexión que nunca se liberará (<em>pool starvation deadlock</em>).</p>
<table>
  <thead>
    <tr><th>Propagación</th><th>Comportamiento</th><th>Caso de Uso Real</th></tr>
  </thead>
  <tbody>
    <tr><td><code>REQUIRED</code></td><td>Se une a la transacción activa o crea una nueva</td><td>Estándar en el 95% de operaciones de negocio</td></tr>
    <tr><td><code>REQUIRES_NEW</code></td><td>Suspende la actual y abre nueva conexión/tx física</td><td>Auditoría independiente (solo con pool dedicado o fuera de tx)</td></tr>
    <tr><td><code>NESTED</code></td><td>Crea un <code>SAVEPOINT</code> sobre la misma conexión</td><td>Rollback parcial de un paso opcional sin abrir otra conexión</td></tr>
    <tr><td><code>MANDATORY</code></td><td>Exige tx activa; lanza excepción si no existe</td><td>Componentes internos que nunca deben correr en auto-commit</td></tr>
  </tbody>
</table>
<ul>
  <li><strong>Solución al deadlock de auditoría:</strong> Extraer la llamada de auditoría fuera de la transacción principal (o usar un <code>DataSource</code>/pool independiente para auditoría, o publicar un evento con <code>@TransactionalEventListener(phase = AFTER_COMPLETION)</code>).</li>
  <li><strong>Aislamiento:</strong> <code>READ_COMMITTED</code> (defecto en PostgreSQL) evita lecturas sucias con máxima concurrencia; <code>REPEATABLE_READ</code> garantiza snapshot consistente en reportes/cálculos (y evita phantom reads en PostgreSQL MVCC); <code>SERIALIZABLE</code> elimina <em>write skew</em> a costa de errores de serialización (<code>40001</code>) que requieren reintento.</li>
</ul>
<pre><code>// Alternativa segura a REQUIRES_NEW sin duplicar conexiones por hilo
public TransferReceipt transfer(TransferCmd cmd) {
  try {
    return transferTxService.executeDebitCredit(cmd); // REQUIRED
  } finally {
    // Se ejecuta ya liberada la conexión de la tx principal
    auditService.recordAttempt(cmd); // REQUIRED independiente
  }
}</code></pre>
<div class="callout callout-tip"><div class="callout-title">Trade-off de Arquitecto</div>Si realmente necesitas <code>REQUIRES_NEW</code> anidado, asegúrate matemáticamente de que <code>maxPoolSize &gt; maxConcurrentThreads</code> o utiliza un pool de conexiones separado; de lo contrario, el deadlock bajo picos de carga está garantizado.</div>
<div class="callout callout-warning"><div class="callout-title">Trampa de Entrevista / Red Flag</div>Asumir que <code>Propagation.NESTED</code> funciona igual con JPA/Hibernate estándar: <code>JpaTransactionManager</code> no soporta savepoints anidados por defecto (es propio de <code>DataSourceTransactionManager</code> / JDBC).</div>
""",
        },
        {
            "id": "sol-033",
            "q_id": "q-033",
            "num": "S33 (4.3):",
            "short_num": "S33",
            "title": "Detección y Eliminación Arquitectónica del Problema N+1 en JPA/Hibernate",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> El problema N+1 aparece cuando una consulta trae <code>N</code> entidades raíz y el acceso a asociaciones <code>LAZY</code> (o relaciones <code>@ManyToOne</code> <code>EAGER</code> por defecto en JPA) dispara una consulta adicional por cada registro. Un arquitecto ataca el problema en dos frentes: <strong>detección automatizada en CI</strong> y <strong>diseño correcto de lectura</strong>.</p>
<ul>
  <li><strong>Detección automática:</strong> Instrumentar el <code>DataSource</code> en tests de integración con <code>datasource-proxy</code> (ej. <code>db-util</code> / <code>SQLStatementCountValidator</code>) para asertar el número exacto de <code>SELECT</code> por caso de uso y activar alertas en staging ante <code>hibernate.generate_statistics=true</code>.</li>
  <li><strong>Estrategias de resolución:</strong>
    <ul>
      <li><strong>DTO Projections (preferido para lecturas):</strong> Traer solo las columnas requeridas mediante records Java o interfaces, sin poblar el <em>Persistence Context</em> ni activar <em>dirty checking</em>.</li>
      <li><strong><code>@EntityGraph</code> / <code>JOIN FETCH</code>:</strong> Útil cuando necesitas modificar entidades con una sola relación hija. <strong>Cuidado:</strong> nunca combinar <code>JOIN FETCH</code> de colecciones (<code>@OneToMany</code>) con <code>Pageable</code>, porque Hibernate carga toda la tabla y pagina en memoria (warning <code>HHH90003004</code>); ni hacer fetch simultáneo de dos <code>List</code> (<code>MultipleBagFetchException</code>).</li>
      <li><strong>Consulta en dos pasos o <code>@BatchSize(size = 50)</code>:</strong> Para colecciones paginadas, primero paginar solo los IDs y luego hacer <code>JOIN FETCH</code> con <code>WHERE o.id IN (:ids)</code>; o usar <code>hibernate.default_batch_fetch_size=50</code> como red de seguridad.</li>
    </ul>
  </li>
</ul>
<pre><code>public interface OrderRepository extends JpaRepository&lt;Order, UUID&gt; {
  // Paso 1: paginación real en SQL solo sobre IDs
  @Query("SELECT o.id FROM Order o WHERE o.status = :status")
  Page&lt;UUID&gt; findIdsByStatus(@Param("status") Status status, Pageable page);

  // Paso 2: carga completa en 1 consulta evitando paginación en memoria
  @EntityGraph(attributePaths = {"customer", "items"})
  List&lt;Order&gt; findWithDetailsByIdIn(Collection&lt;UUID&gt; ids);
}</code></pre>
<div class="callout callout-tip"><div class="callout-title">Trade-off de Arquitecto</div>Cambia siempre todas las asociaciones <code>@ManyToOne</code> y <code>@OneToOne</code> a <code>FetchType.LAZY</code> por defecto (en JPA son <code>EAGER</code>) y define el grafo de carga explícitamente por caso de uso; evitarás joins ocultos y lecturas innecesarias.</div>
<div class="callout callout-warning"><div class="callout-title">Trampa de Entrevista / Red Flag</div>Proponer cambiar relaciones a <code>FetchType.EAGER</code> para "resolver N+1": empeora el problema en consultas JPQL (Hibernate sigue emitiendo selects adicionales) y provoca explosión de datos cargados en flujos que no los necesitan.</div>
""",
        },
        {
            "id": "sol-034",
            "q_id": "q-034",
            "num": "S34 (4.4):",
            "short_num": "S34",
            "title": "Antipatrón Open Session in View (OSIV) y Gestión Limpia de Lazy Loading",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> En Spring Boot, <code>spring.jpa.open-in-view</code> viene en <code>true</code> por compatibilidad histórica. Esto registra <code>OpenEntityManagerInViewInterceptor</code>, que abre un <code>EntityManager</code> al inicio de la petición HTTP y lo mantiene vivo hasta que Jackson termina de serializar el JSON de respuesta. En producción de alto tráfico es un antipatrón severo que un arquitecto debe desactivar obligatoriamente (<code>open-in-view: false</code>).</p>
<ul>
  <li><strong>Por qué daña la producción:</strong> (1) Mantiene la conexión JDBC retenida durante llamadas a servicios externos o serialización hacia clientes lentos, agotando HikariCP; (2) dispara consultas SQL ocultas (N+1) en modo <em>auto-commit</em> durante la serialización JSON fuera de la transacción; (3) acopla la API REST a la estructura física de las entidades JPA.</li>
  <li><strong>Plan de refactorización limpio:</strong>
    <ul>
      <li>Nunca retornar entidades JPA desde un <code>@RestController</code>; mapear siempre a <strong>DTOs inmutables (Java Records)</strong> dentro del método <code>@Transactional(readOnly = true)</code> del servicio.</li>
      <li>Utilizar <strong>DTO Projections</strong> directas en el repositorio o <code>@EntityGraph</code> / <code>JOIN FETCH</code> para cargar explícitamente solo las asociaciones requeridas por ese endpoint.</li>
      <li>Migrar progresivamente activando tests de integración con <code>spring.jpa.open-in-view=false</code> para detectar todos los puntos que dependían de carga perezosa en la capa web antes de pasar a producción.</li>
    </ul>
  </li>
</ul>
<pre><code># application.yml: desactivación obligatoria en servicios productivos
spring:
  jpa:
    open-in-view: false

// Servicio: frontera explícita de carga y mapeo a DTO dentro de la tx
@Transactional(readOnly = true)
public OrderSummaryDto getOrderSummary(UUID id) {
  Order order = orderRepo.findWithItemsById(id)
      .orElseThrow(() -&gt; new OrderNotFoundException(id));
  return OrderSummaryDto.from(order);
}</code></pre>
<div class="callout callout-tip"><div class="callout-title">Trade-off de Arquitecto</div>Desactivar OSIV genera un poco más de código explícito al definir proyecciones y grafos de carga por caso de uso, pero a cambio hace 100% predecible el número de consultas SQL, el uso de HikariCP y la evolución independiente de los contratos API.</div>
<div class="callout callout-warning"><div class="callout-title">Trampa de Entrevista / Red Flag</div>Resolver <code>LazyInitializationException</code> añadiendo <code>Hibernate.initialize()</code> por todas partes, activando <code>hibernate.enable_lazy_load_no_trans=true</code> (aún peor: abre y cierra una conexión temporal por cada getter) o volviendo relaciones <code>EAGER</code>.</div>
""",
        },
        {
            "id": "sol-035",
            "q_id": "q-035",
            "num": "S35 (4.5):",
            "short_num": "S35",
            "title": "Dimensionamiento de HikariCP y Métricas Críticas de Pool en Microservicios",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Configurar 150 conexiones × 12 pods equivale a <strong>1.800 conexiones concurrentes</strong> contra un PostgreSQL de 16 vCPUs. En PostgreSQL cada conexión es un proceso del SO (~5–10 MB de RAM base más memoria de trabajo), y cuando hay cientos de consultas activas simultáneamente sobre 16 núcleos, el servidor entra en <strong>thrashing</strong> por cambios de contexto del planificador, contención en <em>LWLock/Spinlock</em> y caída abrupta de throughput (<em>Universal Scalability Law</em>).</p>
<ul>
  <li><strong>Dimensionamiento científico:</strong> Como regla base (documentación oficial de HikariCP/PostgreSQL), el óptimo global de conexiones activas en la BD suele situarse cerca de <code>(cores_BD * 2) + effective_spindle_count</code> (en SSD modernos, ~2× a 4× los núcleos de la BD, es decir, ~32–64 conexiones concurrentes activas en 16 vCPUs).</li>
  <li><strong>Reparto entre réplicas y pooling externo:</strong> Con 12 pods, cada pod debería tener un pool pequeño (ej. <code>maximum-pool-size: 8–12</code>), y ante alto número de microservicios/réplicas (ej. autoscaling en Kubernetes o serverless) introducir un multiplexor externo en modo transacción como <strong>PgBouncer</strong> o <strong>AWS RDS Proxy</strong>.</li>
  <li><strong>Observabilidad esencial (Micrometer):</strong> Alertar sobre <code>hikaricp.connections.pending &gt; 0</code> sostenido, <code>hikaricp.connections.acquire</code> (tiempo de espera de conexión), <code>hikaricp.connections.usage</code> (transacciones lentas) y <code>hikaricp.connections.timeout</code>.</li>
</ul>
<pre><code>spring:
  datasource:
    hikari:
      pool-name: orders-hikari-pool
      maximum-pool-size: 10
      minimum-idle: 10              # Pool fijo evita picos de handshake TCP
      connection-timeout: 3000      # Fallar rápido (3s) en vez de encolar 30s
      max-lifetime: 1500000         # 25m (inferior al timeout de firewall/BD)
      leak-detection-threshold: 5000 # Loguear stack trace si se retiene &gt;5s</code></pre>
<div class="callout callout-tip"><div class="callout-title">Trade-off de Arquitecto</div>Un pool pequeño con <code>connection-timeout</code> agresivo (2–3s) protege a la base de datos y falla rápido hacia los circuit breakers del llamador; cuando faltan conexiones, la causa raíz casi siempre son transacciones largas o consultas sin índice, no un pool demasiado pequeño.</div>
<div class="callout callout-warning"><div class="callout-title">Trampa de Entrevista / Red Flag</div>Aumentar <code>maximum-pool-size</code> como primera reacción ante <code>SQLTransientConnectionException</code> sin verificar primero <code>hikaricp.connections.usage</code>, llamadas HTTP dentro de <code>@Transactional</code> o el límite <code>max_connections</code> del motor SQL.</div>
""",
        },
        {
            "id": "sol-036",
            "q_id": "q-036",
            "num": "S36 (4.6):",
            "short_num": "S36",
            "title": "Control de Concurrencia: Optimistic vs. Pessimistic Locking y SKIP LOCKED",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r'''
<p><strong>Respuesta Arquitectónica:</strong> La elección del mecanismo de concurrencia depende directamente de la <strong>tasa de contención sobre la misma fila</strong> y de la duración de la interacción:</p>
<table>
  <thead>
    <tr><th>Escenario</th><th>Mecanismo Óptimo</th><th>Motivo Arquitectónico</th></tr>
  </thead>
  <tbody>
    <tr><td>A. Edición de catálogo por operadores</td><td><strong>Optimistic Locking</strong> (<code>@Version</code> + <code>ETag</code>)</td><td>Baja contención; evita retener locks en BD durante minutos de edición humana.</td></tr>
    <tr><td>B. Venta flash (500 usuarios / 20 uds)</td><td><strong>Update atómico</strong> o <strong>Pessimistic Write</strong></td><td>Alta contención; optimista provocaría tormenta de reintentos y 96% de rollbacks.</td></tr>
    <tr><td>C. Workers consumiendo tabla de jobs</td><td><strong><code>FOR UPDATE SKIP LOCKED</code></strong></td><td>Cada worker toma lotes libres sin bloquearse esperando a otros workers.</td></tr>
  </tbody>
</table>
<ul>
  <li><strong>Venta flash:</strong> La opción de mayor rendimiento es un <code>UPDATE</code> condicional atómico en una sola sentencia (<code>UPDATE inventory SET qty = qty - :n WHERE sku = :sku AND qty &gt;= :n</code>), validando que las filas afectadas sean 1. Si el cálculo involucra múltiples reglas en memoria, usar <code>@Lock(LockModeType.PESSIMISTIC_WRITE)</code> con <code>jakarta.persistence.lock.timeout</code> acotado y orden consistente de claves para prevenir deadlocks.</li>
  <li><strong>Catálogo humano:</strong> Exponer <code>@Version</code> como cabecera HTTP <code>ETag</code> / <code>If-Match</code>; ante conflicto (<code>ObjectOptimisticLockingFailureException</code>), devolver <code>409 Conflict</code> o <code>412 Precondition Failed</code>.</li>
</ul>
<pre><code>// 1. Update atómico en alta contención (sin leer-modificar-escribir en JVM)
@Modifying
@Query("""
    UPDATE Inventory i SET i.available = i.available - :qty
    WHERE i.sku = :sku AND i.available &gt;= :qty
    """)
int reserveStock(@Param("sku") String sku, @Param("qty") int qty);

// 2. Cola SQL concurrente para workers con SKIP LOCKED
@Query(value = """
    SELECT * FROM outbox_jobs WHERE status = 'PENDING'
    ORDER BY created_at LIMIT :batch
    FOR UPDATE SKIP LOCKED
    """, nativeQuery = true)
List&lt;OutboxJob&gt; claimBatch(@Param("batch") int batch);</code></pre>
<div class="callout callout-tip"><div class="callout-title">Trade-off de Arquitecto</div>El <code>UPDATE</code> condicional atómico evita el round-trip de bloqueo previo y reduce drásticamente la duración del lock en PostgreSQL frente a <code>SELECT FOR UPDATE</code>, aunque requiere cuidar la sincronización del caché de primer nivel de JPA (<code>clearAutomatically = true</code>).</div>
<div class="callout callout-warning"><div class="callout-title">Trampa de Entrevista / Red Flag</div>Usar <code>@Version</code> con reintentos infinitos en una fila "caliente" (hot row) de alta contención o adquirir bloqueos pesimistas sobre múltiples filas en distinto orden entre transacciones, provocando deadlocks cíclicos en producción.</div>
''',
        },
        {
            "id": "sol-037",
            "q_id": "q-037",
            "num": "S37 (4.7):",
            "short_num": "S37",
            "title": "Separación Lectura/Escritura (Read Replicas) y CQRS Ligero en Spring Boot",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Para enrutar dinámicamente consultas de solo lectura hacia Read Replicas en Spring Boot se combina <code>AbstractRoutingDataSource</code> con <code>TransactionSynchronizationManager.isCurrentTransactionReadOnly()</code>. Sin embargo, existen dos trampas críticas que diferencian una implementación de tutorial de una solución de producción:</p>
<ul>
  <li><strong>1. Envolver obligatoriamente en <code>LazyConnectionDataSourceProxy</code>:</strong> Por defecto, <code>JpaTransactionManager</code> solicita la conexión al <code>DataSource</code> <em>antes</em> de exponer el flag <code>readOnly</code> en el hilo, por lo que <code>AbstractRoutingDataSource</code> siempre enruta al primario. <code>LazyConnectionDataSourceProxy</code> retrasa la obtención física de la conexión hasta la primera sentencia SQL, cuando <code>isCurrentTransactionReadOnly()</code> ya está activo.</li>
  <li><strong>2. Mitigación del Replication Lag (Read-Your-Own-Writes):</strong> Como la replicación suele ser asíncrona (decenas/cientos de ms), se aplican tres estrategias complementarias: (a) retornar el recurso recién creado/actualizado en la respuesta de la mutación para que el frontend no relea; (b) marcar lecturas de consistencia fuerte (ej. saldo tras pago) sin <code>readOnly=true</code> o con un enrutado explícito al primario; (c) usar una marca de tiempo/LSN por sesión de usuario (ventana corta de 2–5s de pinning al primario tras una escritura).</li>
</ul>
<pre><code>public class ReadWriteRoutingDataSource extends AbstractRoutingDataSource {
  @Override
  protected Object determineCurrentLookupKey() {
    boolean readOnly =
        TransactionSynchronizationManager.isCurrentTransactionReadOnly();
    boolean forcePrimary = RoutingContext.isPrimaryForced();
    return (readOnly &amp;&amp; !forcePrimary) ? DbType.REPLICA : DbType.PRIMARY;
  }
}

@Bean @Primary
public DataSource dataSource(DataSource primaryDs, DataSource replicaDs) {
  var routing = new ReadWriteRoutingDataSource();
  routing.setTargetDataSources(
      Map.of(DbType.PRIMARY, primaryDs, DbType.REPLICA, replicaDs));
  routing.setDefaultTargetDataSource(primaryDs);
  routing.afterPropertiesSet();
  return new LazyConnectionDataSourceProxy(routing);
}</code></pre>
<div class="callout callout-tip"><div class="callout-title">Trade-off de Arquitecto</div>Cuando las consultas de lectura requieren joins pesados o modelos muy distintos al esquema transaccional, el enrutamiento físico a réplicas no basta: evoluciona a un <strong>CQRS ligero</strong> con vistas materializadas o proyecciones asíncronas alimentadas por CDC (Debezium) o eventos de dominio.</div>
<div class="callout callout-warning"><div class="callout-title">Trampa de Entrevista / Red Flag</div>Olvidar <code>LazyConnectionDataSourceProxy</code> al configurar <code>AbstractRoutingDataSource</code>, o asumir que una réplica de lectura está sincronizada en tiempo real (cero lag) en flujos financieros o de autorización inmediata.</div>
""",
        },
        {
            "id": "sol-038",
            "q_id": "q-038",
            "num": "S38 (4.8):",
            "short_num": "S38",
            "title": "Spring Data JPA vs. JdbcClient / jOOQ: Criterios de Selección de Persistencia",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r'''
<p><strong>Respuesta Arquitectónica:</strong> En un servicio de liquidación con cargas mixtas, la decisión arquitectónica óptima es un <strong>enfoque híbrido sobre el mismo <code>DataSource</code> y gestor transaccional</strong>: usar Spring Data JPA para comandos sobre agregados complejos y SQL explícito (<code>JdbcClient</code> o <strong>jOOQ</strong>) para ingesta masiva y analítica avanzada.</p>
<table>
  <thead>
    <tr><th>Caso de Uso</th><th>Tecnología Ideal</th><th>Razón Técnica</th></tr>
  </thead>
  <tbody>
    <tr><td>CRUD / Agregados DDD</td><td><strong>Spring Data JPA</strong></td><td>Dirty checking, gestión de relaciones, optimistic locking y velocidad de desarrollo.</td></tr>
    <tr><td>Batching de 500k filas/h</td><td><strong>JDBC Batch / <code>COPY</code></strong></td><td>Evita sobrecarga de heap de Hibernate; en JPA, <code>GenerationType.IDENTITY</code> desactiva el batching JDBC.</td></tr>
    <tr><td>Window Functions / CTEs</td><td><strong>jOOQ o <code>JdbcClient</code></strong></td><td>Control total del plan de ejecución SQL y características nativas de PostgreSQL; jOOQ añade type-safety en compilación.</td></tr>
  </tbody>
</table>
<p><strong>Regla de convivencia en la misma transacción:</strong> Tanto <code>JdbcClient</code> como jOOQ comparten la conexión transaccional gestionada por Spring (<code>TransactionAwareDataSourceProxy</code> / <code>DataSourceUtils</code>). Si mezclas escrituras JPA y lecturas SQL en la misma transacción, ejecuta <code>entityManager.flush()</code> antes de la consulta SQL para evitar leer datos desactualizados.</p>
<pre><code>// JdbcClient (Spring 6.1+): consulta analítica con Window Function limpia
public List&lt;DailySettlement&gt; topSettlements(LocalDate date) {
  return jdbcClient.sql("""
      SELECT merchant_id, amount,
             RANK() OVER (PARTITION BY currency ORDER BY amount DESC) AS rnk
      FROM settlements
      WHERE settled_on = :date
      """)
      .param("date", date)
      .query(DailySettlement.class)
      .list();
}</code></pre>
<div class="callout callout-tip"><div class="callout-title">Trade-off de Arquitecto</div>Elige <code>JdbcClient</code> para consultas SQL puntuales y bajo acoplamiento; adopta <strong>jOOQ</strong> cuando el servicio tenga decenas de consultas dinámicas complejas donde la validación de columnas y tipos en tiempo de compilación (generadas desde Flyway/Testcontainers) previene errores en producción.</div>
<div class="callout callout-warning"><div class="callout-title">Trampa de Entrevista / Red Flag</div>Intentar insertar 500.000 registros con <code>jpaRepository.saveAll()</code> usando <code>GenerationType.IDENTITY</code> sin <code>SEQUENCE</code> ni <code>flush/clear</code> periódico: ejecutará 500.000 round-trips individuales y saturará el heap de la JVM.</div>
''',
        },
        {
            "id": "sol-039",
            "q_id": "q-039",
            "num": "S39 (4.9):",
            "short_num": "S39",
            "title": "Migraciones Zero-Downtime con Flyway/Liquibase: Patrón Expand-Migrate-Contract",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> En despliegues Rolling Update o Blue-Green donde conviven pods <code>v1</code> y <code>v2</code> simultáneamente, toda migración de esquema debe mantener <strong>compatibilidad N y N-1</strong>. Un <code>ALTER TABLE RENAME COLUMN</code> o <code>SET NOT NULL</code> directo rompe los pods <code>v1</code> y adquiere un <code>ACCESS EXCLUSIVE LOCK</code> que bloquea lecturas y escrituras sobre los 100 millones de filas. Se aplica el patrón <strong>Expand-Migrate-Contract</strong>:</p>
<ul>
  <li><strong>1. Expand (Migración V2):</strong> Añadir las nuevas columnas como <em>nullable</em> (en PostgreSQL 11+ añadir columnas con default constante es instantáneo) y crear índices con <code>CREATE INDEX CONCURRENTLY</code> (en Flyway requiere script sin transacción) fijando <code>SET lock_timeout = '2s'</code> para abortar en lugar de encolar tráfico si hay contención.</li>
  <li><strong>2. Migrate (Código v2 + Backfill):</strong> Desplegar <code>v2</code> con <strong>dual-write</strong> (escribe en columnas antiguas y nuevas, lee con fallback de nueva a antigua). Ejecutar un backfill en segundo plano por lotes pequeños (ej. 5.000 filas por transacción con pausas) para evitar bloat de VACUUM y lag de réplicas.</li>
  <li><strong>3. Enforce sin bloqueo:</strong> Añadir restricción en dos pasos en PostgreSQL: <code>ADD CONSTRAINT ... CHECK (col IS NOT NULL) NOT VALID</code> (lock breve) y luego <code>VALIDATE CONSTRAINT</code> (escanea sin bloquear escrituras).</li>
  <li><strong>4. Contract (Código v3 + Migración V3):</strong> Desplegar <code>v3</code> leyendo/escribiendo solo las nuevas columnas y, una vez retirado <code>v2</code>, eliminar las columnas antiguas en una migración posterior.</li>
</ul>
<pre><code>-- V20260501__expand_invoice_currency.sql (sin bloqueo largo en PostgreSQL)
SET lock_timeout = '2s';
ALTER TABLE invoices ADD COLUMN IF NOT EXISTS amount_cents BIGINT;
ALTER TABLE invoices ADD COLUMN IF NOT EXISTS currency_code CHAR(3);

-- V20260515__enforce_not_null_non_blocking.sql (tras backfill en lotes)
ALTER TABLE invoices
  ADD CONSTRAINT chk_invoices_currency_nn
  CHECK (currency_code IS NOT NULL) NOT VALID;
ALTER TABLE invoices VALIDATE CONSTRAINT chk_invoices_currency_nn;</code></pre>
<div class="callout callout-tip"><div class="callout-title">Trade-off de Arquitecto</div>Desacopla la ejecución de Flyway/Liquibase del arranque de los pods (<code>spring.flyway.enabled=false</code> en runtime) y ejecútala como un <strong>Kubernetes Job / Helm pre-upgrade hook</strong> dedicado con privilegios DDL mínimos; así evitas condiciones de carrera al escalar réplicas y aplicas principio de mínimo privilegio (la app solo necesita permisos DML).</div>
<div class="callout callout-warning"><div class="callout-title">Trampa de Entrevista / Red Flag</div>Ejecutar <code>CREATE INDEX</code> sin <code>CONCURRENTLY</code>, renombrar columnas en una sola release o habilitar <code>spring.jpa.hibernate.ddl-auto=update</code> en producción: causa caídas inmediatas por locks exclusivos o pérdida silenciosa de consistencia.</div>
""",
        },
        {
            "id": "sol-040",
            "q_id": "q-040",
            "num": "S40 (4.10):",
            "short_num": "S40",
            "title": "Multi-tenancy en Spring Boot: Estrategias de Aislamiento y TenantContext",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Para 3.000 pymes y 15 grandes cuentas bancarias, ningún modelo único es óptimo; el diseño estándar SaaS enterprise es un <strong>modelo híbrido (Pool + Silo)</strong>:</p>
<table>
  <thead>
    <tr><th>Modelo</th><th>Aislamiento</th><th>Coste y Operación</th><th>Segmento</th></tr>
  </thead>
  <tbody>
    <tr><td>Database-per-tenant (Silo)</td><td>Máximo (físico, claves KMS propias)</td><td>Alto (pools, backups y migraciones × N)</td><td>15 bancos regulados</td></tr>
    <tr><td>Schema-per-tenant</td><td>Medio (lógico en misma instancia)</td><td>Complejo &gt;500 esquemas (catálogo PG, Flyway × N)</td><td>Evitar a 3.000 tenants</td></tr>
    <tr><td>Discriminator + <strong>PG RLS</strong> (Pool)</td><td>Fuerte a nivel motor BD</td><td>Óptimo en coste, escalabilidad y 1 sola migración</td><td>3.000 pymes</td></tr>
  </tbody>
</table>
<ul>
  <li><strong>Defensa en profundidad contra cross-tenant leaks:</strong> Extraer siempre el <code>tenantId</code> del claim firmado del JWT (nunca confiar ciegamente en una cabecera manipulable) en un <code>OncePerRequestFilter</code> que establezca <code>TenantContext</code> y lo limpie incondicionalmente en <code>finally</code>.</li>
  <li><strong>Capa de persistencia:</strong> Combinar <code>@TenantId</code> de Hibernate 6 (vía <code>CurrentTenantIdentifierResolver</code>) con <strong>Row-Level Security (RLS)</strong> en PostgreSQL ejecutando <code>SET LOCAL app.current_tenant = :tenantId</code> al adquirir la conexión transaccional. Así, incluso un bug en una query nativa o <code>JdbcClient</code> nunca puede leer filas de otro cliente.</li>
  <li><strong>Propagación transversal:</strong> Propagar <code>tenantId</code> en el prefijo de claves de caché (Redis), cabeceras de eventos Kafka, <code>MDC</code> y <code>TaskDecorator</code> de <code>@Async</code>.</li>
</ul>
<pre><code>@Component
public class TenantIdentifierResolver
    implements CurrentTenantIdentifierResolver&lt;String&gt; {
  @Override
  public String resolveCurrentTenantIdentifier() {
    String tenant = TenantContext.currentTenant();
    if (tenant == null) {
      throw new IllegalStateException("TenantContext ausente en acceso a BD");
    }
    return tenant;
  }

  @Override
  public boolean validateExistingCurrentSessions() {
    return true;
  }
}</code></pre>
<div class="callout callout-tip"><div class="callout-title">Trade-off de Arquitecto</div>PostgreSQL RLS añade un filtro mínimo por consulta y exige que los índices comiencen por <code>tenant_id</code> (índice compuesto <code>(tenant_id, ...)</code>), pero aporta una barrera criptográfica/estructural en la BD que reduce drásticamente el riesgo de fugas por errores humanos en código.</div>
<div class="callout callout-warning"><div class="callout-title">Trampa de Entrevista / Red Flag</div>Dejar un <code>tenantId</code> por defecto ("default") cuando falta el contexto o no limpiar el <code>ThreadLocal</code> en el bloque <code>finally</code> del filtro: el hilo reutilizado del pool atenderá la siguiente petición con la identidad del tenant anterior, causando una brecha crítica de datos.</div>
""",
        },
    ],
}

MODULES_WEB_DATA = [
    MODULE_APIS_CONCURRENCY,
    MODULE_PERSISTENCE_TRANSACTIONS,
]
