# -*- coding: utf-8 -*-
# =============================================================================
# scripts/modules_resilience_sec.py
# Módulos 7 y 8: Resiliencia, Caching y Seguridad Enterprise en Spring Boot
# Preguntas P61-P80 y Soluciones S61-S80 para Software Architect (Java 21+)
# =============================================================================

MODULE_RESILIENCE_CACHING = {
    "id": "resilience-caching",
    "num": "7",
    "name": "Resiliencia, Escalabilidad y Estrategias de Caching",
    "tag": "P61–P70 · Resilience & Cache",
    "description": (
        "Diseño de sistemas tolerantes a fallos con Resilience4j, control de "
        "cascadas de latencia, rate limiting distribuido y degradación elegante. "
        "Abarca estrategias de caching multinivel (Caffeine + Redis), mitigación "
        "de patologías de caché, apagado limpio en Kubernetes y escalado stateless."
    ),
    "questions": [
        {
            "id": "q-061",
            "sol_id": "sol-061",
            "num": "P61 (7.1):",
            "short_num": "P61",
            "title": "Circuit Breaker con Resilience4j: estados, ventanas deslizantes y fallbacks seguros",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Un servicio de checkout en Spring Boot consulta un proveedor externo "
                "de scoring antifraude que empieza a degradarse pasando de 80 ms a 9 s "
                "y devolviendo errores HTTP 503. El equipo propone poner un "
                "<code>@CircuitBreaker</code> con valores por defecto y un fallback que "
                "aprueba automáticamente las compras para no perder ventas. ¿Cómo "
                "diseñarías la máquina de estados, la ventana deslizante, el fallback "
                "y la observabilidad de este disyuntor?"
            ),
            "focus_points": [
                "Transiciones CLOSED, OPEN y HALF_OPEN (más estados especiales FORCED_OPEN y DISABLED).",
                "Diferencia entre ventana deslizante <code>COUNT_BASED</code> y <code>TIME_BASED</code>, junto con <code>slowCallRateThreshold</code>.",
                "Diseño de fallbacks seguros (fail-closed vs fail-open, caché degradada, nunca reintentar otro servicio lento).",
                "Clasificación de excepciones (<code>recordExceptions</code> vs <code>ignoreExceptions</code>) y métricas en Micrometer."
            ],
            "interviewer_signal": (
                "Evalúa si el candidato entiende que un Circuit Breaker protege tanto al "
                "llamador como al destino, distingue fallos de negocio (4xx) de fallos "
                "de infraestructura (5xx/timeouts) y evita fallbacks peligrosos."
            ),
        },
        {
            "id": "q-062",
            "sol_id": "sol-062",
            "num": "P62 (7.2):",
            "short_num": "P62",
            "title": "Patrón Bulkhead (Semaphore vs ThreadPool) y orden de ejecución de aspectos Resilience4j",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Un BFF en Spring Boot consume tres microservicios: Catálogo (rápido), "
                "Recomendaciones (a veces lento) y Facturación (crítico). Cuando "
                "Recomendaciones se vuelve lento, los endpoints de Catálogo y Facturación "
                "dejan de responder por agotamiento de hilos de Tomcat. Además, al apilar "
                "<code>@Retry</code>, <code>@CircuitBreaker</code>, <code>@RateLimiter</code>, "
                "<code>@TimeLimiter</code> y <code>@Bulkhead</code> sobre un mismo método, "
                "el equipo no entiende por qué los reintentos no abren el disyuntor como esperaban."
            ),
            "focus_points": [
                "Comparativa técnica entre <code>SemaphoreBulkhead</code> y <code>ThreadPoolBulkhead</code> (hilos, colas, contexto y Virtual Threads).",
                "Orden de ejecución por defecto de los aspectos en Resilience4j Spring Boot.",
                "Impacto de invertir el orden entre <code>Retry</code> y <code>CircuitBreaker</code> en métricas y tormentas de peticiones.",
                "Dimensionamiento de concurrencia máxima y rechazo rápido (<code>BulkheadFullException</code>)."
            ],
            "interviewer_signal": (
                "Comprueba dominio real del aislamiento de recursos en la JVM y si el "
                "arquitecto conoce cómo interactúan los decoradores de Resilience4j en "
                "tiempo de ejecución en lugar de apilar anotaciones a ciegas."
            ),
        },
        {
            "id": "q-063",
            "sol_id": "sol-063",
            "num": "P63 (7.3):",
            "short_num": "P63",
            "title": "Reintentos inteligentes (Exponential Backoff + Full Jitter), idempotencia y prevención de Retry Storms",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Tras una breve pérdida de conectividad de 15 segundos en una base de "
                "datos, una malla de 4 microservicios en cadena tarda 20 minutos en "
                "recuperarse porque cada capa tiene configurado <code>maxAttempts=3</code> "
                "con espera fija de 500 ms. Además, un servicio de pagos ha generado "
                "cargos duplicados durante el incidente. ¿Cómo rediseñas la política de "
                "reintentos en Spring Boot?"
            ),
            "focus_points": [
                "Amplificación exponencial en cadena (3x3x3x3 = 81 llamadas) y efecto Retry Storm.",
                "Exponential Backoff con Full Jitter (<code>enableRandomizedWait</code>) y presupuesto de reintentos (Retry Budget).",
                "Clasificación estricta de errores reintentables (5xx/timeouts transitorios) frente a no reintentables (4xx de negocio).",
                "Requisito obligatorio de idempotencia (<code>Idempotency-Key</code>) antes de reintentar operaciones mutables (POST)."
            ],
            "interviewer_signal": (
                "Busca conciencia sistémica: un Senior pone <code>@Retry</code>; un "
                "Architect analiza amplificación de carga entre saltos, sincronización "
                "de oleadas sin jitter y garantías de idempotencia."
            ),
        },
        {
            "id": "q-064",
            "sol_id": "sol-064",
            "num": "P64 (7.4):",
            "short_num": "P64",
            "title": "Presupuesto de Timeouts en cascada y propagación de Deadlines end-to-end",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "Un API Gateway expone un SLA de 2 segundos para una operación que "
                "atraviesa los servicios A -&gt; B -&gt; C -&gt; D. Actualmente todos "
                "los clientes HTTP (<code>RestClient</code>/<code>WebClient</code>) usan "
                "un timeout de lectura de 30 segundos o el valor por defecto del sistema. "
                "Cuando D tarda 12 segundos, el Gateway ya respondió 504 al usuario, "
                "pero B, C y D siguen quemando CPU, hilos y conexiones de BD durante "
                "varios segundos más. ¿Cómo arquitectas el presupuesto de timeouts?"
            ),
            "focus_points": [
                "Distinción entre Connect Timeout, Read/Response Timeout, Pool Acquire Timeout y Query Timeout.",
                "Regla de presupuesto descendente: el timeout del llamador debe absorber reintentos y latencia de red del downstream.",
                "Propagación de Deadline absoluto o tiempo restante vía cabeceras HTTP (p. ej. <code>X-Request-Deadline</code> o gRPC deadline).",
                "Cancelación cooperativa para descartar trabajo cuyo cliente ya abandonó la espera."
            ],
            "interviewer_signal": (
                "Diferencia perfiles Staff/Principal capaces de modelar presupuestos de "
                "latencia distribuidos y prevenir trabajo zombi en cadenas de microservicios."
            ),
        },
        {
            "id": "q-065",
            "sol_id": "sol-065",
            "num": "P65 (7.5):",
            "short_num": "P65",
            "title": "Rate Limiting distribuido con Redis (Token Bucket / Sliding Window) frente a límites en memoria local",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Una API pública B2B desplegada con 12 réplicas en Kubernetes necesita "
                "limitar a cada tenant según su plan comercial (p. ej., 100 req/s con "
                "ráfagas de hasta 150) y devolver cabeceras estándar de cuota. Un "
                "desarrollador implementó <code>@RateLimiter</code> de Resilience4j en "
                "memoria local, pero un cliente con 12 conexiones paralelas supera el "
                "límite por un factor de 12. ¿Cómo diseñarías un rate limiter distribuido "
                "preciso y resiliente?"
            ),
            "focus_points": [
                "Por qué el rate limiting local no garantiza cuotas globales ante autoscaling horizontal.",
                "Algoritmos Token Bucket vs Sliding Window Log/Counter y ejecución atómica en Redis vía scripts Lua (Spring Cloud Gateway / Bucket4j).",
                "Contrato HTTP: código <code>429 Too Many Requests</code>, <code>Retry-After</code> y cabeceras <code>X-RateLimit-*</code>.",
                "Política de fallo ante caída de Redis (fail-open con degradación local vs fail-closed)."
            ],
            "interviewer_signal": (
                "Verifica entendimiento de atomicidad distribuida (evitar race conditions "
                "GET+SET en Redis), elección de algoritmo según ráfagas y estrategia de "
                "contingencia si Redis se vuelve inalcanzable."
            ),
        },
        {
            "id": "q-066",
            "sol_id": "sol-066",
            "num": "P66 (7.6):",
            "short_num": "P66",
            "title": "Estrategias de Caching con Spring Cache: Cache-Aside, Read-Through, Write-Through y Write-Behind",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "Un servicio de catálogo y precios con relación lectura/escritura 95:5 "
                "sufre saturación en PostgreSQL. El equipo quiere introducir Spring "
                "Cache (<code>@Cacheable</code>, <code>@CachePut</code>, "
                "<code>@CacheEvict</code>), pero duda entre actualizar la caché al "
                "escribir, invalidarla tras el commit o delegar escrituras en modo "
                "asíncrono. ¿Cómo elegirías el patrón de caché y evitarías datos "
                "inconsistentes o fallos por proxies de Spring?"
            ),
            "focus_points": [
                "Comparativa entre Cache-Aside (Lazy Loading), Read-Through, Write-Through y Write-Behind (Write-Back).",
                "Sincronización entre transacciones JPA y caché (<code>transactionAware</code> / invalidación post-commit).",
                "Diferencia entre <code>@CacheEvict</code> vs <code>@CachePut</code> ante concurrencia de escrituras.",
                "Trampas clásicas de Spring Cache: self-invocation, claves mutables y serialización de entidades JPA con proxies lazy."
            ],
            "interviewer_signal": (
                "Evalúa criterio práctico para elegir patrones según consistencia y carga "
                "de escritura, así como el conocimiento de cómo interactúa Spring AOP con "
                "transacciones y serialización."
            ),
        },
        {
            "id": "q-067",
            "sol_id": "sol-067",
            "num": "P67 (7.7):",
            "short_num": "P67",
            "title": "Caché multinivel L1 (Caffeine) + L2 (Redis): coherencia vía Pub/Sub y control de memoria",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "Un servicio de configuración de tarifas con 20 pods atiende 40.000 "
                "peticiones/segundo. Aunque usa Redis, la latencia de red y la "
                "serialización JSON consumen el 35% de la CPU y saturan el ancho de "
                "banda del clúster Redis. Propones una caché de dos niveles: L1 local "
                "con Caffeine y L2 compartida en Redis. ¿Cómo mantienes coherencia entre "
                "pods al actualizar una tarifa y cómo evitas <code>OutOfMemoryError</code>?"
            ),
            "focus_points": [
                "Flujo de lectura/escritura en arquitectura L1 (in-process) + L2 (distribuida).",
                "Invalidación entre instancias usando Redis Pub/Sub o Redis Streams (y TTL corto en L1 como red de seguridad).",
                "Control estricto de memoria en Caffeine (<code>maximumSize</code> / <code>maximumWeight</code>, política W-TinyLFU y métricas de eviction).",
                "Trade-offs de consistencia eventual frente a lecturas fuertemente consistentes."
            ],
            "interviewer_signal": (
                "Valora la capacidad de diseñar arquitecturas de ultra-baja latencia "
                "asumiendo que Pub/Sub no garantiza entrega en red particionada, por lo "
                "que el TTL acotado en L1 es indispensable."
            ),
        },
        {
            "id": "q-068",
            "sol_id": "sol-068",
            "num": "P68 (7.8):",
            "short_num": "P68",
            "title": "Patologías de caché en producción: Cache Stampede, Cache Penetration y Cache Avalanche",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Durante una campaña de Black Friday en un e-commerce con Spring Boot "
                "y Redis se producen tres caídas de la base de datos: primero al expirar "
                "el producto estrella del día, luego por un bot que consulta millones de "
                "IDs inexistentes, y finalmente a las 00:00 cuando expiran en bloque "
                "50.000 promociones cargadas con el mismo TTL. ¿Cómo identificas y "
                "mitigas cada una de estas tres patologías?"
            ),
            "focus_points": [
                "Cache Stampede (Thundering Herd): <code>sync=true</code> local, locks distribuidos / coalescing (singleflight) o Probabilistic Early Expiration.",
                "Cache Penetration: cacheo de nulos con TTL corto (evitando <code>unless = '#result == null'</code> indiscriminado) y Bloom Filters.",
                "Cache Avalanche: TTL con jitter aleatorio, precalentamiento (cache warming) y circuit breaker hacia la BD.",
                "Observabilidad de hit ratio y latencia de recarga en producción."
            ],
            "interviewer_signal": (
                "Mide experiencia real en incidentes de alta concurrencia: reconocer los "
                "tres modos de fallo clásicos de caché y aplicar la defensa específica "
                "para cada uno."
            ),
        },
        {
            "id": "q-069",
            "sol_id": "sol-069",
            "num": "P69 (7.9):",
            "short_num": "P69",
            "title": "Graceful Shutdown en Spring Boot y drenado de conexiones en Kubernetes (preStop y terminationGracePeriodSeconds)",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "Cada vez que realizáis un Rolling Update en Kubernetes, el API Gateway "
                "registra picos de errores 502 Bad Gateway y transacciones interrumpidas "
                "a mitad de proceso, a pesar de tener <code>server.shutdown=graceful</code> "
                "en Spring Boot. ¿Por qué siguen fallando peticiones durante el despliegue "
                "y cómo coordinas Spring Boot con el ciclo de vida de un Pod?"
            ),
            "focus_points": [
                "Condición de carrera en Kubernetes: <code>SIGTERM</code> llega al contenedor antes de que kube-proxy / Ingress propaguen la retirada del Endpoint.",
                "Configuración coordinada: <code>server.shutdown=graceful</code>, <code>spring.lifecycle.timeout-per-shutdown-phase</code> y <code>readinessProbe</code>.",
                "Uso de <code>lifecycle.preStop</code> (pausa de drenado) y dimensionamiento de <code>terminationGracePeriodSeconds</code>.",
                "Cierre ordenado de consumidores Kafka/RabbitMQ, <code>ThreadPoolTaskExecutor</code> y pools HikariCP."
            ],
            "interviewer_signal": (
                "Evalúa dominio del despliegue zero-downtime real en Kubernetes, más allá "
                "de activar una propiedad en <code>application.yml</code> sin comprender "
                "la propagación asíncrona de iptables/Endpoints."
            ),
        },
        {
            "id": "q-070",
            "sol_id": "sol-070",
            "num": "P70 (7.10):",
            "short_num": "P70",
            "title": "Escalado horizontal Stateless, Spring Session con Redis y despliegues Canary / Blue-Green con Feature Flags",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "Un monolito modular Spring Boot que guarda el carrito y datos de sesión "
                "en <code>HttpSession</code> en memoria necesita escalar horizontalmente "
                "con HPA y reducir el riesgo en entregas semanales de un nuevo motor de "
                "precios. El equipo plantea usar Sticky Sessions en el balanceador. ¿Qué "
                "limitaciones tiene ese enfoque y cómo diseñarías el escalado stateless "
                "junto con una estrategia de despliegue progresivo?"
            ),
            "focus_points": [
                "Por qué Sticky Sessions rompe la elasticidad real, el balanceo uniforme y la resiliencia ante reinicios de pods.",
                "Externalización de estado con Spring Session + Redis (o arquitectura 100% stateless basada en tokens) y cuidado con el tamaño/serialización de sesión.",
                "Desacoplamiento entre deploy y release mediante Feature Flags (OpenFeature / Togglz / Unleash).",
                "Criterios para elegir Blue-Green vs Canary Release y compatibilidad hacia atrás en esquemas de BD (Expand & Contract)."
            ],
            "interviewer_signal": (
                "Verifica pensamiento de arquitectura evolutiva: eliminar estado en nodo "
                "para escalar sin fricción y separar el riesgo de infraestructura del "
                "riesgo de negocio en los lanzamientos."
            ),
        },
    ],
    "solutions": [
        {
            "id": "sol-061",
            "q_id": "q-061",
            "num": "S61 (7.1):",
            "short_num": "S61",
            "title": "Circuit Breaker con Resilience4j: estados, ventanas deslizantes y fallbacks seguros",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> El Circuit Breaker actúa como fusible inteligente que evita agotar los recursos locales cuando una dependencia externa falla o se vuelve extremadamente lenta. En Resilience4j opera como una máquina de estados finitos con tres estados normales: <strong>CLOSED</strong> (tráfico fluye y se evalúan métricas), <strong>OPEN</strong> (rechazo inmediato con <code>CallNotPermittedException</code> sin invocar al destino) y <strong>HALF_OPEN</strong> (permite un número acotado de llamadas sonda para comprobar recuperación), más los estados administrativos <code>DISABLED</code> y <code>FORCED_OPEN</code> para mantenimiento manual.</p>
<p>Para un proveedor antifraude que sufre degradación de latencia (9 s) y 503, configurar solo <code>failureRateThreshold</code> es insuficiente: debes combinarlo con <code>slowCallDurationThreshold</code> y <code>slowCallRateThreshold</code>, ignorando errores 4xx de validación (que no implican caída del proveedor).</p>
<table>
  <thead>
    <tr>
      <th>Ventana Deslizante</th>
      <th>Mecanismo</th>
      <th>Cuándo elegirla</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>COUNT_BASED</code></td>
      <td>Evalúa las últimas N llamadas (ring buffer fijo).</td>
      <td>Tráfico estable o bajo; evita abrir por 1 fallo aislado usando <code>minimumNumberOfCalls</code>.</td>
    </tr>
    <tr>
      <td><code>TIME_BASED</code></td>
      <td>Agrega métricas en los últimos N segundos.</td>
      <td>Tráfico alto o variable; reacciona rápido a incidentes recientes sin arrastrar historial antiguo.</td>
    </tr>
  </tbody>
</table>
<pre><code>resilience4j:
  circuitbreaker:
    instances:
      fraudScoring:
        slidingWindowType: TIME_BASED
        slidingWindowSize: 30
        minimumNumberOfCalls: 20
        failureRateThreshold: 50
        slowCallDurationThreshold: 1500ms
        slowCallRateThreshold: 60
        waitDurationInOpenState: 15s
        permittedNumberOfCallsInHalfOpenState: 5
        automaticTransitionFromOpenToHalfOpenEnabled: true
        recordExceptions:
          - java.io.IOException
          - org.springframework.web.client.HttpServerErrorException
        ignoreExceptions:
          - org.springframework.web.client.HttpClientErrorException</code></pre>
<p>Respecto al <strong>fallback</strong>: aprobar automáticamente compras ante caída de antifraude (<em>fail-open</em> ciego) abre una brecha masiva de fraude financiero (un atacante podría provocar DoS al proveedor para comprar gratis). Un fallback arquitectónicamente seguro aplica <strong>degradación controlada por riesgo</strong>: aprobar solo importes bajos de clientes verificados con reglas locales/caché, o encolar en estado <code>PENDING_REVIEW</code> (fail-closed/asíncrono) para pedidos de alto importe. Publica métricas en Prometheus vía <code>resilience4j_circuitbreaker_state</code> y alerta cuando permanezca en <code>OPEN</code>.</p>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Un <code>waitDurationInOpenState</code> demasiado corto reabre el tráfico antes de que el proveedor se recupere (efecto flaping); uno demasiado largo prolonga la degradación innecesariamente. Combina <code>automaticTransitionFromOpenToHalfOpenEnabled</code> con alertas de negocio sobre la tasa de ejecuciones de fallback.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Proponer un fallback que realiza otra llamada síncrona a una dependencia pesada no protegida, o registrar excepciones <code>4xx</code> de negocio como fallos del disyuntor (un pico de peticiones inválidas de un cliente tumbaría el circuito para todos los usuarios).
</div>
""",
        },
        {
            "id": "sol-062",
            "q_id": "q-062",
            "num": "S62 (7.2):",
            "short_num": "S62",
            "title": "Patrón Bulkhead (Semaphore vs ThreadPool) y orden de ejecución de aspectos Resilience4j",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> El patrón <strong>Bulkhead</strong> (mamparo estanco) limita la concurrencia máxima que cada dependencia puede consumir, impidiendo que un servicio lento (Recomendaciones) secuestre los 200 hilos del pool de Tomcat y deje sin servicio a Catálogo y Facturación. Cuando se alcanza el cupo, las peticiones sobrantes fallan rápido con <code>BulkheadFullException</code>, permitiendo devolver un fallback inmediato (p. ej. lista vacía o top ventas cacheadas).</p>
<table>
  <thead>
    <tr>
      <th>Tipo de Bulkhead</th>
      <th>Aislamiento</th>
      <th>Ventajas / Riesgos</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>SemaphoreBulkhead</strong></td>
      <td>Contador de permisos en el hilo del llamador (sin cambio de hilo).</td>
      <td>Overhead mínimo, ideal con Virtual Threads (Java 21) y WebFlux. No puede interrumpir llamadas bloqueantes por timeout por sí solo.</td>
    </tr>
    <tr>
      <td><strong>ThreadPoolBulkhead</strong></td>
      <td>Pool dedicado + cola acotada (<code>CompletableFuture</code>).</td>
      <td>Aislamiento físico total y cancelación con <code>TimeLimiter</code>. Mayor consumo de RAM/context-switching y requiere propagar <code>ThreadLocal</code> (MDC/Security).</td>
    </tr>
  </tbody>
</table>
<p>En <strong>Resilience4j con Spring Boot AOP</strong>, los aspectos tienen un orden de precedencia por defecto (de exterior a interior en la llamada):</p>
<ul>
  <li><strong>Orden por defecto:</strong> <code>Retry ( CircuitBreaker ( RateLimiter ( TimeLimiter ( Bulkhead ( Function ) ) ) ) )</code>.</li>
  <li>Con este orden, <strong>cada reintento</strong> pasa por el <code>CircuitBreaker</code> y cuenta como llamada individual en su ventana; si el circuito se abre en el intento 2, el intento 3 es rechazado de inmediato sin tocar la red.</li>
  <li>Si el equipo personalizó <code>retryAspectOrder</code> para poner <code>CircuitBreaker</code> fuera de <code>Retry</code>, entonces los 3 reintentos cuentan como una sola llamada al disyuntor y se ejecutan incluso si la dependencia está colapsada.</li>
</ul>
<pre><code>@Service
public class ProductPageFacade {

  @CircuitBreaker(name = "reco", fallbackMethod = "emptyRecos")
  @Bulkhead(name = "reco", type = Bulkhead.Type.SEMAPHORE)
  public List&lt;ProductDto&gt; fetchRecommendations(String userId) {
    return recoClient.getForUser(userId);
  }

  private List&lt;ProductDto&gt; emptyRecos(String userId, Throwable ex) {
    return List.of(); // Degradación elegante sin afectar Catálogo
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Con <strong>Virtual Threads</strong> en Spring Boot 3.2+ / Java 21, prefiere <code>SemaphoreBulkhead</code> sobre <code>ThreadPoolBulkhead</code>: los hilos virtuales no deben agruparse en pools pequeños, mientras que el semáforo acota exactamente la concurrencia hacia el downstream sin bloquear hilos de plataforma.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Configurar colas enormes en <code>ThreadPoolBulkhead</code> (p. ej. <code>queueCapacity=1000</code>): la cola solo añade latencia oculta y consumo de memoria en lugar de aplicar <em>load shedding</em> rápido.
</div>
""",
        },
        {
            "id": "sol-063",
            "q_id": "q-063",
            "num": "S63 (7.3):",
            "short_num": "S63",
            "title": "Reintentos inteligentes (Exponential Backoff + Full Jitter), idempotencia y prevención de Retry Storms",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Reintentar de forma ingenua en cada capa de una arquitectura de microservicios convierte un fallo breve en una <strong>Retry Storm</strong> (tormenta de reintentos). Con 4 saltos y <code>maxAttempts=3</code> en cada uno, un único fallo en la capa más profunda dispara <code>3^4 = 81</code> peticiones contra una base de datos que intenta recuperarse. Además, el intervalo fijo de 500 ms sincroniza a todos los clientes en oleadas simultáneas.</p>
<ul>
  <li><strong>Reintentar solo en el borde o en un único salto controlado:</strong> Evita reintentos anidados; si un servicio intermedio recibe error tras reintentar, devuelve un error explícito o deja que el cliente más externo gestione el reintento con un <strong>Retry Budget</strong> (p. ej. máximo 10%-20% de tráfico extra en reintentos).</li>
  <li><strong>Exponential Backoff + Full Jitter:</strong> Incrementa exponencialmente la espera (<code>200ms -&gt; 400ms -&gt; 800ms</code>) y aplica aleatoriedad (<code>randomizedWaitFactor</code>) para desincronizar los clientes.</li>
  <li><strong>Filtrado estricto de excepciones:</strong> Reintentar solo fallos transitorios de red, <code>502</code>, <code>503</code>, <code>504</code> o <code>429</code> (respetando <code>Retry-After</code>). <strong>Nunca</strong> reintentar <code>400</code>, <code>401</code>, <code>403</code>, <code>404</code> o <code>422</code>.</li>
  <li><strong>Idempotencia obligatoria en escrituras:</strong> Ningún <code>POST</code> de pago debe reintentarse sin una <code>Idempotency-Key</code> persistida atómicamente en el servidor destino (clave única + respuesta almacenada) para evitar cargos duplicados.</li>
</ul>
<pre><code>resilience4j:
  retry:
    instances:
      paymentGateway:
        maxAttempts: 3
        waitDuration: 300ms
        enableExponentialBackoff: true
        exponentialBackoffMultiplier: 2
        enableRandomizedWait: true
        randomizedWaitFactor: 0.5
        retryExceptions:
          - java.net.SocketTimeoutException
          - org.springframework.web.client.HttpServerErrorException
        ignoreExceptions:
          - org.springframework.web.client.HttpClientErrorException</code></pre>
<pre><code>// Cliente de pagos enviando clave determinista de idempotencia
public PaymentResult charge(Order order) {
  return restClient.post().uri("/v1/charges")
      .header("Idempotency-Key", "order-" + order.id())
      .body(order.toChargeRequest())
      .retrieve()
      .body(PaymentResult.class);
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Si el servidor downstream soporta <code>Retry-After</code> en respuestas <code>429/503</code>, usa un <code>IntervalBiFunction</code> personalizado en Resilience4j para honrar el tiempo exacto indicado por el proveedor en lugar de adivinar el backoff.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Habilitar <code>@Retry</code> sobre operaciones mutables sin verificar idempotencia, o usar <code>Retry</code> con esperas largas dentro de un hilo HTTP síncrono consumiendo el presupuesto de latencia del usuario.
</div>
""",
        },
        {
            "id": "sol-064",
            "q_id": "q-064",
            "num": "S64 (7.4):",
            "short_num": "S64",
            "title": "Presupuesto de Timeouts en cascada y propagación de Deadlines end-to-end",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Sin timeouts explícitos y coordinados, una degradación en el servicio hoja (D) propaga saturación hacia atrás hasta tumbar toda la plataforma, mientras los nodos internos siguen ejecutando <em>trabajo zombi</em> para peticiones que el Gateway ya abortó con 504.</p>
<p>El diseño exige descomponer los tipos de timeout en cada cliente y aplicar un <strong>presupuesto descendente (Cascading Timeout Budget)</strong> junto con <strong>Deadline Propagation</strong>:</p>
<ul>
  <li><strong>Niveles de timeout:</strong> <code>Connect Timeout</code> corto (200-500 ms para handshake TCP/TLS), <code>Connection Pool Acquire Timeout</code> (100-300 ms), <code>Read/Response Timeout</code> acotado al SLA del salto, y <code>Query/Lock Timeout</code> en JDBC (<code>jakarta.persistence.query.timeout</code>) menor que el timeout HTTP del servicio.</li>
  <li><strong>Presupuesto descendente:</strong> Si el SLA del Gateway es 2000 ms, A dispone de ~1800 ms, B de ~1300 ms, C de ~900 ms y D de ~500 ms (dejando margen para serialización, red y posibles reintentos acotados).</li>
  <li><strong>Propagación de Deadline:</strong> El Gateway calcula un instante límite absoluto en epoch ms (<code>X-Request-Deadline: now + 2000</code>) y lo propaga en cada salto. Cada servicio verifica al entrar cuánto tiempo queda (<code>remaining = deadline - now</code>): si es menor a un umbral mínimo (p. ej. 50 ms), aborta inmediatamente sin invocar downstream ni BD.</li>
</ul>
<pre><code>@Configuration
public class HttpClientConfig {
  @Bean
  RestClient downstreamClient(RestClient.Builder builder) {
    var httpClient = HttpClient.newBuilder()
        .connectTimeout(Duration.ofMillis(300))
        .build();
    var factory = new JdkClientHttpRequestFactory(httpClient);
    factory.setReadTimeout(Duration.ofMillis(800));
    return builder
        .requestFactory(factory)
        .requestInterceptor((req, body, exec) -&gt; {
          long rem = DeadlineContext.remainingMillis();
          if (rem &lt;= 50) throw new DeadlineExceededException();
          req.getHeaders().set("X-Request-Deadline",
              String.valueOf(System.currentTimeMillis() + rem));
          return exec.execute(req, body);
        }).build();
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  En sistemas con relojes entre nodos que pueden sufrir <em>clock skew</em> (desfase NTP), propaga mejor el tiempo restante relativo (<code>X-Timeout-Remaining-Ms</code>) descontando el tiempo ya consumido localmente, o usa gRPC que implementa propagación nativa de <code>Deadline</code> y cancelación cooperativa.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Dejar el timeout por defecto (a menudo infinito o 30-60 s en clientes HTTP y drivers JDBC) o configurar el timeout del llamador <em>más corto</em> que el del llamado más sus reintentos, generando trabajo huérfano masivo.
</div>
""",
        },
        {
            "id": "sol-065",
            "q_id": "q-065",
            "num": "S65 (7.5):",
            "short_num": "S65",
            "title": "Rate Limiting distribuido con Redis (Token Bucket / Sliding Window) frente a límites en memoria local",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> El <code>@RateLimiter</code> en memoria de Resilience4j solo controla el tráfico dentro de una JVM aislada; con 12 pods, la cuota efectiva se multiplica por 12 y varía con cada evento de autoscaling. Para aplicar SLAs comerciales por tenant de forma global se requiere un <strong>almacén de estado centralizado de baja latencia como Redis</strong> ejecutando algoritmos mediante <strong>scripts Lua atómicos</strong> (evitando condiciones de carrera entre lectura y decremento).</p>
<table>
  <thead>
    <tr>
      <th>Algoritmo</th>
      <th>Comportamiento</th>
      <th>Uso recomendado</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Token Bucket</strong></td>
      <td>Recarga constante + permite ráfagas hasta <code>burstCapacity</code>.</td>
      <td>APIs públicas B2B (ej. 100 req/s con ráfaga de 150). Soporte nativo en Spring Cloud Gateway y Bucket4j.</td>
    </tr>
    <tr>
      <td><strong>Sliding Window Counter</strong></td>
      <td>Pondera ventana actual y previa; suaviza picos en el cambio de minuto.</td>
      <td>Cuotas estrictas sin permitir doble ráfaga en los bordes de ventana fija.</td>
    </tr>
  </tbody>
</table>
<pre><code>// Spring Cloud Gateway + RedisRateLimiter (Token Bucket atómico en Lua)
@Bean
public KeyResolver tenantKeyResolver() {
  return exchange -&gt; Mono.justOrEmpty(
      exchange.getRequest().getHeaders().getFirst("X-Tenant-Id")
  ).defaultIfEmpty("anonymous");
}

// application.yml (filtro de ruta)
// filters:
//   - name: RequestRateLimiter
//     args:
//       redis-rate-limiter.replenishRate: 100
//       redis-rate-limiter.burstCapacity: 150
//       key-resolver: "#{@tenantKeyResolver}"</code></pre>
<p>Cuando se supera la cuota, responde <code>HTTP 429 Too Many Requests</code> con cabeceras <code>Retry-After</code>, <code>X-RateLimit-Remaining</code> y <code>X-RateLimit-Replenish-Rate</code>. Si Redis cae, define una estrategia consciente: en APIs de negocio suele aplicarse <strong>fail-open con fallback a un RateLimiter local conservador</strong> (<code>cuota / replicas_estimadas</code>) para no tirar todo el tráfico legítimo; en endpoints sensibles (login/OTP/anti-abuso) se aplica <strong>fail-closed</strong>.</p>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Para latencia mínima a gran escala, Bucket4j permite sincronización asíncrona o reserva de lotes de tokens en memoria local (<em>local batching</em>) reduciendo los round-trips a Redis a cambio de una pequeña tolerancia de imprecisión temporal.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Implementar el contador en Redis con <code>GET</code> seguido de <code>INCR</code> y <code>EXPIRE</code> desde Java sin Lua ni transacción atómica: bajo concurrencia permite sobrepasar límites y deja claves sin TTL si falla entre comandos.
</div>
""",
        },
        {
            "id": "sol-066",
            "q_id": "q-066",
            "num": "S66 (7.6):",
            "short_num": "S66",
            "title": "Estrategias de Caching con Spring Cache: Cache-Aside, Read-Through, Write-Through y Write-Behind",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Para una carga 95:5 de catálogo y precios, el patrón más equilibrado en Spring Boot es <strong>Cache-Aside (Lazy Loading)</strong> con <code>@Cacheable</code> en lecturas e invalidación determinista con <code>@CacheEvict</code> tras el commit de escritura en base de datos.</p>
<table>
  <thead>
    <tr>
      <th>Patrón</th>
      <th>Flujo</th>
      <th>Trade-off principal</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Cache-Aside</strong></td>
      <td>La app consulta caché; en miss lee BD y puebla caché.</td>
      <td>Resiliente a caídas de caché; riesgo de cache miss inicial y ligera ventana de stale data.</td>
    </tr>
    <tr>
      <td><strong>Read-Through</strong></td>
      <td>La librería de caché carga desde BD de forma transparente.</td>
      <td>Desacopla código de aplicación, pero acopla la caché al loader de BD.</td>
    </tr>
    <tr>
      <td><strong>Write-Through</strong></td>
      <td>Escritura síncrona a caché y BD en la misma operación.</td>
      <td>Alta frescura de datos, pero penaliza latencia de escritura y llena caché con datos fríos.</td>
    </tr>
    <tr>
      <td><strong>Write-Behind</strong></td>
      <td>Escribe en caché y vuelca asíncronamente en lotes a BD.</td>
      <td>Máximo throughput de escritura, pero riesgo de pérdida de datos ante caída del nodo caché.</td>
    </tr>
  </tbody>
</table>
<p><strong>Consistencia transaccional y trampas de Spring:</strong></p>
<ul>
  <li>Configura <code>transactionAware()</code> en <code>RedisCacheManager</code> para que <code>@CacheEvict</code> y <code>@CachePut</code> solo se ejecuten <strong>después del commit</strong> de <code>@Transactional</code> (evitando contaminar la caché si ocurre un rollback).</li>
  <li>En escrituras concurrentes, prefiere <code>@CacheEvict</code> sobre <code>@CachePut</code>: dos hilos escribiendo en paralelo pueden guardar en caché el valor antiguo si sus operaciones de red se reordenan.</li>
  <li>Nunca cachees entidades JPA directamente (riesgo de <code>LazyInitializationException</code> y acoplamiento de serialización): cachea <strong>DTOs inmutables (Java <code>record</code>)</strong>.</li>
  <li>Recuerda que Spring Cache usa proxies AOP: invocar un método <code>@Cacheable</code> desde otro método de la misma clase (<em>self-invocation</em>) omite completamente la caché.</li>
</ul>
<pre><code>@Service
public class ProductPriceService {

  @Cacheable(cacheNames = "prices", key = "#sku", sync = true)
  public PriceDto getPrice(String sku) {
    return repository.findPriceDtoBySku(sku)
        .orElseThrow(() -&gt; new NotFoundException(sku));
  }

  @Transactional
  @CacheEvict(cacheNames = "prices", key = "#cmd.sku()")
  public void updatePrice(UpdatePriceCmd cmd) {
    repository.updatePrice(cmd.sku(), cmd.amount());
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Si el cambio de precio exige propagación fiable incluso ante fallos de red hacia Redis, aplica el patrón <strong>Transactional Outbox + CDC (Debezium)</strong> para invalidar Redis de forma asíncrona y garantizada sin acoplar el commit de PostgreSQL a la disponibilidad de la caché.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Usar <code>@CacheEvict(allEntries = true)</code> en cada escritura individual de un producto, destruyendo todo el hit ratio del catálogo y provocando una oleada masiva hacia PostgreSQL.
</div>
""",
        },
        {
            "id": "sol-067",
            "q_id": "q-067",
            "num": "S67 (7.7):",
            "short_num": "S67",
            "title": "Caché multinivel L1 (Caffeine) + L2 (Redis): coherencia vía Pub/Sub y control de memoria",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> En escenarios de 40.000 RPS con datos de tarifas que cambian con poca frecuencia, una arquitectura <strong>Near-Cache / Multinivel (L1 Caffeine + L2 Redis)</strong> elimina casi por completo los saltos de red y el coste de deserialización, bajando la latencia p99 de milisegundos a microsegundos.</p>
<ul>
  <li><strong>Ruta de lectura:</strong> Consulta L1 (Caffeine en heap). Si hay miss, consulta L2 (Redis). Si hay hit en L2, promueve el valor a L1. Si hay miss en ambos, lee BD, escribe en L2 y en L1.</li>
  <li><strong>Coherencia entre los 20 pods:</strong> Al actualizar una tarifa, el pod escritor actualiza BD, invalida la clave en L2 (Redis) y publica un mensaje de invalidación (solo la clave, no el payload) en un canal <strong>Redis Pub/Sub</strong> (o Redis Streams). Todos los pods suscritos reciben el evento y ejecutan <code>caffeineCache.invalidate(key)</code> en su L1 local.</li>
  <li><strong>Red de seguridad obligatoria:</strong> Redis Pub/Sub es <em>fire-and-forget</em> (si un pod sufre un microcorte de red, pierde el evento). Por ello, L1 debe tener siempre un <strong>TTL corto</strong> (p. ej. 30-60 s) menor que el de L2 (p. ej. 15-30 min), acotando la ventana máxima de inconsistencia.</li>
  <li><strong>Control de memoria JVM:</strong> Configura siempre <code>maximumSize</code> o <code>maximumWeight</code> en Caffeine (algoritmo W-TinyLFU) y activa <code>recordStats()</code> expuesto a Micrometer para vigilar evictions y hit ratio.</li>
</ul>
<pre><code>@Component
public class TwoLevelTariffCache {
  private final Cache&lt;String, TariffDto&gt; l1 = Caffeine.newBuilder()
      .maximumSize(10_000)
      .expireAfterWrite(Duration.ofSeconds(45))
      .recordStats()
      .build();
  private final StringRedisTemplate redis;

  public TariffDto get(String key, Supplier&lt;TariffDto&gt; dbLoader) {
    return l1.get(key, k -&gt; readFromL2OrDb(k, dbLoader));
  }

  public void evictClusterWide(String key) {
    redis.delete("tariff:" + key);
    redis.convertAndSend("cache:evict:tariff", key);
  }

  public void onEvictMessage(String key) {
    l1.invalidate(key); // Invocado por RedisMessageListenerContainer
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Una caché multinivel ofrece <strong>consistencia eventual</strong> (milisegundos vía Pub/Sub). No la uses para datos que requieran consistencia estricta inmediata (como saldos bancarios o stock final de inventario), donde L2 con operaciones atómicas o BD directa es obligatoria.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Crear cachés Caffeine sin <code>maximumSize</code>/<code>maximumWeight</code> fiándose únicamente del TTL: bajo un pico de claves distintas provoca <code>OutOfMemoryError</code> y pausas severas de GC en los pods.
</div>
""",
        },
        {
            "id": "sol-068",
            "q_id": "q-068",
            "num": "S68 (7.8):",
            "short_num": "S68",
            "title": "Patologías de caché en producción: Cache Stampede, Cache Penetration y Cache Avalanche",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Los tres incidentes del Black Friday corresponden exactamente a las tres patologías clásicas de sistemas cacheados a escala. Cada una tiene una causa raíz distinta y exige una defensa específica:</p>
<table>
  <thead>
    <tr>
      <th>Patología</th>
      <th>Causa raíz en el escenario</th>
      <th>Mitigaciones en Spring Boot / Redis</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Cache Stampede</strong> (Thundering Herd)</td>
      <td>Expira una clave muy caliente (producto estrella) y miles de hilos concurrentes golpean la BD a la vez.</td>
      <td><code>@Cacheable(sync = true)</code> (coalescing local), lock distribuido corto en Redis (singleflight), o <strong>Probabilistic Early Expiration</strong> / refresco asíncrono en background (<code>refreshAfterWrite</code>).</td>
    </tr>
    <tr>
      <td><strong>Cache Penetration</strong></td>
      <td>Un bot solicita millones de IDs inexistentes que nunca se cachean, atravesando Redis directo a la BD.</td>
      <td><strong>Cacheo de nulos/sentinelas</strong> con TTL muy corto (30-60 s), validación estricta de formato de ID y <strong>Bloom Filter</strong> (ej. RedisBloom) antes de consultar BD.</td>
    </tr>
    <tr>
      <td><strong>Cache Avalanche</strong></td>
      <td>50.000 promociones cargadas juntas con el mismo TTL expiran simultáneamente a las 00:00.</td>
      <td><strong>TTL con jitter aleatorio</strong> (<code>baseTTL + random(0..20%)</code>), cache warming escalonado, claves críticas sin expiración física (refresco lógico) y Circuit Breaker hacia la BD.</td>
    </tr>
  </tbody>
</table>
<pre><code>@Bean
public RedisCacheManagerBuilderCustomizer jitterCacheCustomizer() {
  return builder -&gt; builder.withCacheConfiguration("promotions",
      RedisCacheConfiguration.defaultCacheConfig()
          .entryTtl(key -&gt; {
            long baseSec = 3600L;
            long jitter = ThreadLocalRandom.current().nextLong(600L);
            return Duration.ofSeconds(baseSec + jitter);
          }));
}

// En el servicio: permitir cacheo de valor ausente controlado
@Cacheable(cacheNames = "products", key = "#id", sync = true)
public Optional&lt;ProductDto&gt; findProduct(UUID id) {
  return repo.findDtoById(id); // TTL corto si Optional.empty()
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Al cachear valores nulos para frenar Cache Penetration, usa un espacio de caché o TTL mucho más corto (30-60 s) que para hits reales, y recuerda invalidar la entrada nula si ese ID llega a crearse posteriormente.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Añadir <code>unless = "#result == null"</code> en todos los <code>@Cacheable</code> por costumbre: deja el servicio totalmente expuesto a ataques de Cache Penetration sobre claves inexistentes.
</div>
""",
        },
        {
            "id": "sol-069",
            "q_id": "q-069",
            "num": "S69 (7.9):",
            "short_num": "S69",
            "title": "Graceful Shutdown en Spring Boot y drenado de conexiones en Kubernetes (preStop y terminationGracePeriodSeconds)",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Los errores 502 durante un Rolling Update ocurren por una <strong>condición de carrera arquitectónica en Kubernetes</strong>: al terminar un Pod, Kubernetes ejecuta en <em>paralelo</em> (1) la retirada de la IP del Pod de los <code>Endpoints/EndpointSlices</code> (propagación asíncrona a kube-proxy, CoreDNS e Ingress) y (2) el envío de <code>SIGTERM</code> al contenedor. Si Spring Boot recibe <code>SIGTERM</code> inmediatamente, entra en modo graceful y rechaza nuevas conexiones TCP antes de que el Ingress deje de enrutarle tráfico.</p>
<p>La solución zero-downtime requiere sincronizar cuatro piezas:</p>
<ul>
  <li><strong>Hook <code>preStop</code> en el Pod:</strong> Pausa breve (p. ej. <code>sleep 10</code>) antes de que Kubernetes envíe <code>SIGTERM</code> al proceso Java, dando tiempo a que el load balancer retire el pod de la rotación mientras Spring Boot sigue atendiendo el tráfico residual.</li>
  <li><strong>Spring Boot Graceful Shutdown:</strong> Activar <code>server.shutdown=graceful</code> y dimensionar <code>spring.lifecycle.timeout-per-shutdown-phase</code> (p. ej. <code>25s</code>) para completar peticiones HTTP activas, consumidores Kafka/RabbitMQ y tareas de <code>ThreadPoolTaskExecutor</code> (<code>setWaitForTasksToCompleteOnShutdown(true)</code>).</li>
  <li><strong><code>terminationGracePeriodSeconds</code> superior a la suma:</strong> Debe cumplir <code>terminationGracePeriodSeconds &gt; preStop + timeout-per-shutdown-phase + margen</code> (ej. <code>10s + 25s + 10s = 45s</code>) para evitar un <code>SIGKILL</code> prematuro.</li>
  <li><strong>Probes separadas:</strong> Usar Actuator <code>/actuator/health/readiness</code> y <code>/actuator/health/liveness</code> (<code>management.endpoint.health.probes.enabled=true</code>) para reflejar <code>REFUSING_TRAFFIC</code> inmediatamente.</li>
</ul>
<pre><code># application.yml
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

# Kubernetes Deployment (fragmento)
# terminationGracePeriodSeconds: 45
# lifecycle:
#   preStop:
#     exec:
#       command: ["sh", "-c", "sleep 10"]</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Asegúrate de que el contenedor ejecute Java como PID 1 (forma <code>exec</code> en <code>ENTRYPOINT ["java", "-jar", "app.jar"]</code>) y no envuelto en un shell script sin <code>exec</code>, o la señal <code>SIGTERM</code> nunca llegará a la JVM y Kubernetes matará el pod con <code>SIGKILL</code> al vencer el grace period.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Creer que basta con poner <code>server.shutdown=graceful</code> para lograr zero-downtime en Kubernetes, ignorando la propagación asíncrona de Endpoints y el hook <code>preStop</code>.
</div>
""",
        },
        {
            "id": "sol-070",
            "q_id": "q-070",
            "num": "S70 (7.10):",
            "short_num": "S70",
            "title": "Escalado horizontal Stateless, Spring Session con Redis y despliegues Canary / Blue-Green con Feature Flags",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Usar <strong>Sticky Sessions</strong> (afinidad por cookie en el balanceador) es un antipatrón en arquitecturas cloud-native: impide balancear uniformemente nuevos pods añadidos por el HPA (los usuarios activos quedan anclados a pods antiguos sobrecargados) y provoca pérdida instantánea de sesiones/carritos ante cualquier reinicio, despliegue o fallo de nodo.</p>
<p>Para escalar horizontalmente de forma limpia, el servicio debe ser <strong>Stateless</strong>:</p>
<ul>
  <li><strong>Externalización de sesión:</strong> Si la aplicación requiere sesión de servidor, integra <strong>Spring Session Data Redis</strong> (<code>spring-session-data-redis</code>), que reemplaza transparentemente <code>HttpSession</code> mediante un filtro servlet almacenando atributos en Redis con TTL acotado. Para APIs puras, elimina por completo la sesión HTTP y usa tokens JWT/opaque + estado de carrito en un dominio persistente propio.</li>
  <li><strong>Control de payload de sesión:</strong> Almacena únicamente identificadores y estado mínimo serializable (JSON en lugar de serialización binaria Java) para evitar latencia en cada request y problemas de compatibilidad entre versiones durante rolling updates.</li>
  <li><strong>Desacoplar Deploy de Release:</strong> Envuelve el nuevo motor de precios detrás de un <strong>Feature Flag</strong> (p. ej. OpenFeature / Unleash) que permita activarlo por porcentaje de usuarios o segmento interno y apagarlo en milisegundos sin redeploy.</li>
</ul>
<table>
  <thead>
    <tr>
      <th>Estrategia</th>
      <th>Mecanismo</th>
      <th>Cuándo aplicarla</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Blue-Green</strong></td>
      <td>Dos entornos completos idénticos; conmutación instantánea de tráfico.</td>
      <td>Rollback instantáneo al 100%, coste temporal 2x de cómputo.</td>
    </tr>
    <tr>
      <td><strong>Canary Release</strong></td>
      <td>Desvío progresivo (1% -&gt; 10% -&gt; 50% -&gt; 100%) validando métricas SLO.</td>
      <td>Cambios de alto impacto en negocio (nuevo motor de precios) con radio de explosión mínimo.</td>
    </tr>
  </tbody>
</table>
<pre><code>@Configuration
@EnableRedisHttpSession(maxInactiveIntervalInSeconds = 1800)
public class SessionConfig {
  @Bean
  RedisSerializer&lt;Object&gt; springSessionDefaultRedisSerializer() {
    return new GenericJackson2JsonRedisSerializer();
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Tanto en Canary como en Blue-Green, las versiones antigua y nueva conviven contra la misma base de datos y caché Redis. Por eso todo cambio de esquema o estructura serializada debe seguir el patrón <strong>Expand &amp; Contract</strong> (retrocompatible en al menos N-1 versiones).
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Usar la serialización Java por defecto (<code>Serializable</code>) en Spring Session con Redis: un simple cambio de campo en una clase durante un despliegue Canary provoca <code>InvalidClassException</code> y cierra la sesión a los usuarios activos.
</div>
""",
        },
    ],
}


MODULE_ENTERPRISE_SECURITY = {
    "id": "enterprise-security",
    "num": "8",
    "name": "Seguridad Enterprise (Spring Security 6, OAuth2/OIDC)",
    "tag": "P71–P80 · Security & Zero-Trust",
    "description": (
        "Arquitectura de seguridad enterprise con Spring Security 6, validación "
        "de identidades OAuth2/OIDC, patrón BFF para SPAs, autorización granular "
        "RBAC/ABAC y comunicación Zero-Trust con mTLS. Incluye gobierno de "
        "secretos, hardening de Actuator, prevención OWASP API Top 10 y "
        "aislamiento de contexto en hilos asíncronos y entornos multi-tenant."
    ),
    "questions": [
        {
            "id": "q-071",
            "sol_id": "sol-071",
            "num": "P71 (8.1):",
            "short_num": "P71",
            "title": "Arquitectura interna de Spring Security 6, Lambda DSL y múltiples SecurityFilterChain con @Order",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "Una aplicación Spring Boot 3 expone en el mismo despliegue: (1) una API "
                "REST bajo <code>/api/**</code> autenticada con JWT stateless, (2) un "
                "portal administrativo bajo <code>/admin/**</code> con OAuth2 Login y "
                "sesión, y (3) endpoints públicos bajo <code>/public/**</code>. Al migrar "
                "desde Spring Security 5, el equipo intenta meter todas las reglas en un "
                "único bean <code>SecurityFilterChain</code> y sufre bucles de "
                "redirección 302 en las llamadas de la API. ¿Cómo lo estructurarías?"
            ),
            "focus_points": [
                "Flujo interno en el contenedor Servlet: <code>DelegatingFilterProxy</code> -&gt; <code>FilterChainProxy</code> -&gt; <code>SecurityFilterChain</code>.",
                "Declaración de múltiples beans <code>SecurityFilterChain</code> ordenados con <code>@Order</code> y acotados con <code>securityMatcher(...)</code>.",
                "Uso obligatorio del Lambda DSL de Spring Security 6 (eliminación de <code>.and()</code> y <code>WebSecurityConfigurerAdapter</code>).",
                "Por qué evitar <code>web.ignoring()</code> frente a <code>permitAll()</code> para mantener cabeceras de seguridad."
            ],
            "interviewer_signal": (
                "Comprueba comprensión del pipeline de filtros de Spring Security 6 y "
                "capacidad para aislar estrategias de autenticación incompatibles "
                "(stateless vs stateful) sin efectos colaterales."
            ),
        },
        {
            "id": "q-072",
            "sol_id": "sol-072",
            "num": "P72 (8.2):",
            "short_num": "P72",
            "title": "OAuth2 Resource Server: validación stateless de JWT (JWKS) vs Token Introspection y revocación",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "En una plataforma bancaria con 30 microservicios Spring Boot protegidos "
                "como OAuth2 Resource Servers, el equipo de Seguridad exige poder revocar "
                "el acceso de un usuario comprometido en menos de 10 segundos, pero el "
                "equipo de Arquitectura quiere mantener validación local stateless con JWT "
                "para evitar un punto único de fallo y latencia extra. ¿Cómo evalúas "
                "JWT vs Opaque Tokens (Introspection) y qué arquitectura híbrida propones?"
            ),
            "focus_points": [
                "Validación completa de JWT en Spring Boot: firma vía JWKS con cacheo y rotación de claves, <code>iss</code>, <code>aud</code>, <code>exp</code> y <code>nbf</code>.",
                "Trade-offs entre JWT stateless y Opaque Tokens con RFC 7662 Token Introspection (latencia, acoplamiento al IdP, privacidad de claims).",
                "Estrategias de revocación con JWT: Access Tokens de vida muy corta (2-5 min) + Refresh Token Rotation, o denylist acotada en Redis / Phantom Token pattern.",
                "Validación estricta del claim <code>aud</code> (audience) para evitar confusión de tokens entre servicios."
            ],
            "interviewer_signal": (
                "Evalúa madurez arquitectónica en seguridad: no existe magia para revocar "
                "JWTs puros sin estado; el candidato debe articular TTL corto, Phantom "
                "Token en Gateway o lista de revocación distribuida."
            ),
        },
        {
            "id": "q-073",
            "sol_id": "sol-073",
            "num": "P73 (8.3):",
            "short_num": "P73",
            "title": "Seguridad para SPAs modernas: riesgos de localStorage y patrón BFF con cookies HttpOnly/SameSite",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Una SPA en React/Angular realiza el flujo OAuth2 Authorization Code + "
                "PKCE directamente desde el navegador y almacena el Access Token y el "
                "Refresh Token en <code>localStorage</code> para enviarlos en la cabecera "
                "<code>Authorization: Bearer</code>. Una auditoría de seguridad marca "
                "este diseño como riesgo alto. ¿Por qué es vulnerable y cómo implementarías "
                "el patrón BFF (Backend for Frontend) usando Spring Cloud Gateway?"
            ),
            "focus_points": [
                "Por qué <code>localStorage</code> y <code>sessionStorage</code> son vulnerables a exfiltración de tokens ante cualquier XSS (incluso vía dependencia npm).",
                "Arquitectura BFF: el navegador solo mantiene una cookie de sesión <code>HttpOnly</code>, <code>Secure</code> y <code>SameSite=Lax/Strict</code> con el Gateway.",
                "El BFF actúa como cliente OAuth2 confidencial (<code>oauth2Login</code>), guarda tokens en Redis y aplica <code>TokenRelay</code> hacia los microservicios internos.",
                "Implicación obligatoria al usar cookies: reactivar protección CSRF adecuada (p. ej. <code>CookieCsrfTokenRepository</code>)."
            ],
            "interviewer_signal": (
                "Verifica conocimiento de las recomendaciones actuales de la IETF (OAuth "
                "2.0 for Browser-Based Applications) y cómo Spring Cloud Gateway resuelve "
                "el patrón BFF en producción."
            ),
        },
        {
            "id": "q-074",
            "sol_id": "sol-074",
            "num": "P74 (8.4):",
            "short_num": "P74",
            "title": "Seguridad Service-to-Service (M2M): Client Credentials vs mTLS y propagación de identidad (Token Exchange)",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "En una malla de microservicios Spring Boot, el servicio de Pedidos "
                "necesita invocar al servicio de Pagos y al de Notificaciones. Actualmente "
                "confían en estar dentro de la misma VPC sin autenticación interna y "
                "reenvían el mismo JWT del usuario final a todos los servicios internos. "
                "¿Cómo evolucionas esto a Zero-Trust combinando mTLS, OAuth2 Client "
                "Credentials y propagación segura de identidad?"
            ),
            "focus_points": [
                "Por qué la seguridad perimetral de VPC no basta (movimiento lateral) y qué aporta Zero-Trust con mTLS (identidad de carga de trabajo vía SPIFFE/certificados cortos).",
                "Cuándo usar OAuth2 <code>client_credentials</code> (procesos M2M sin usuario) frente a propagación de identidad de usuario.",
                "Riesgos de reenviar el mismo JWT del usuario a múltiples saltos (<code>Token Relay</code> con audiencia amplia) vs <strong>OAuth2 Token Exchange (RFC 8693)</strong> con reducción de privilegios (downscoping).",
                "Rotación automatizada de certificados mTLS con Service Mesh (Istio/Linkerd) o SSL Bundles de Spring Boot 3.1+."
            ],
            "interviewer_signal": (
                "Distingue perfiles Staff capaces de separar identidad de transporte/carga "
                "(mTLS) de identidad/autorización de negocio (OAuth2), y mitigar el "
                "problema del <em>confused deputy</em> en cadenas de llamadas."
            ),
        },
        {
            "id": "q-075",
            "sol_id": "sol-075",
            "num": "P75 (8.5):",
            "short_num": "P75",
            "title": "Autorización granular en Spring Security 6: RBAC vs ABAC con @EnableMethodSecurity y AuthorizationManager",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Un ERP multi-país en Spring Boot comenzó usando roles simples "
                "(<code>ROLE_USER</code>, <code>ROLE_MANAGER</code>), pero ahora debe "
                "aplicar reglas complejas: 'un aprobador solo puede autorizar facturas "
                "de su región, por debajo de 50.000 EUR y si no fue él quien las creó'. "
                "Además, el equipo confunde scopes OAuth2 con roles de usuario. ¿Cómo "
                "diseñas la autorización granular en Spring Security 6?"
            ),
            "focus_points": [
                "Diferencia conceptual y práctica entre <strong>Scopes</strong> (qué puede hacer la aplicación cliente) y <strong>Roles/Permisos</strong> (qué puede hacer el usuario).",
                "Cuándo RBAC se queda corto (explosión de roles) y cómo pasar a ABAC/PBAC evaluando atributos de sujeto, recurso, acción y entorno.",
                "Uso de <code>@EnableMethodSecurity</code>, beans de autorización en <code>@PreAuthorize</code> (evitando lógica compleja en strings SpEL) y <code>AuthorizationManager</code> personalizado.",
                "Integración con motores de políticas externos (OPA / Cedar) cuando las reglas deben compartirse entre múltiples lenguajes."
            ],
            "interviewer_signal": (
                "Evalúa diseño limpio de autorización: separar scopes de roles, evitar "
                "SpEL ilegible o difícil de testear, y elegir entre autorización en código "
                "vs policy engine externo."
            ),
        },
        {
            "id": "q-076",
            "sol_id": "sol-076",
            "num": "P76 (8.6):",
            "short_num": "P76",
            "title": "CSRF y CORS en APIs REST stateless vs aplicaciones con cookies: mitigaciones y errores críticos",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "Durante una revisión de código encuentras dos patrones en producción: "
                "(1) un BFF basado en cookies tiene <code>csrf.disable()</code> 'porque "
                "es JSON/REST', y (2) una API configura <code>allowedOriginPatterns('*')</code> "
                "junto con <code>allowCredentials(true)</code> 'para arreglar errores de "
                "CORS en local'. Explica los riesgos exactos de ambos errores y cómo "
                "configurar CSRF y CORS correctamente en Spring Security 6."
            ),
            "focus_points": [
                "Cuándo es seguro deshabilitar CSRF (autenticación exclusivamente vía cabecera <code>Authorization: Bearer</code> sin cookies) y por qué es crítico mantenerlo si hay cookies.",
                "Configuración de CSRF en Spring Security 6 para SPAs (<code>CookieCsrfTokenRepository</code> + <code>SpaCsrfTokenRequestHandler</code> frente a BREACH).",
                "Por qué CORS es una política del navegador (no un firewall de servidor) y el peligro de reflejar cualquier origen con <code>allowCredentials(true)</code>.",
                "Orden de ejecución: registrar CORS dentro de Spring Security (<code>http.cors(...)</code>) para que los preflight <code>OPTIONS</code> no sean bloqueados con 401."
            ],
            "interviewer_signal": (
                "Comprueba dominio sólido de seguridad web: distinguir el modelo de "
                "amenaza de CSRF frente a CORS y conocer los cambios introducidos en "
                "Spring Security 6 para el manejo de tokens CSRF."
            ),
        },
        {
            "id": "q-077",
            "sol_id": "sol-077",
            "num": "P77 (8.7):",
            "short_num": "P77",
            "title": "Gestión de secretos enterprise (Vault / Secret Managers), rotación dinámica y prevención de fugas de PII",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Una auditoría PCI-DSS detecta contraseñas de base de datos cifradas con "
                "Jasypt dentro del repositorio Git, credenciales estáticas que no rotan "
                "en 2 años y tokens Bearer impresos en logs cuando falla un cliente HTTP. "
                "¿Qué arquitectura de gestión de secretos y protección de PII diseñarías "
                "para microservicios Spring Boot en la nube o Kubernetes?"
            ),
            "focus_points": [
                "Por qué cifrar secretos en Git no es suficiente y cómo integrar HashiCorp Vault o Cloud Secret Managers (AWS/GCP/Azure) mediante Workload Identity / Kubernetes Auth.",
                "Secretos dinámicos de BD (Database Secrets Engine de Vault) y rotación sin reinicio (<code>@RefreshScope</code> / renovación de HikariCP).",
                "Prevención de fugas en logs: enmascaramiento en Logback/JSON encoder, evitar <code>toString()</code> por defecto en DTOs con PII y nunca loguear cabeceras <code>Authorization</code>/<code>Cookie</code>.",
                "Escaneo automático de secretos en CI/CD (pre-commit / gitleaks) y principio de mínimo privilegio."
            ],
            "interviewer_signal": (
                "Mide madurez operacional y de cumplimiento normativo: pasar de secretos "
                "estáticos compartidos a credenciales efímeras con rotación automática y "
                "defensa en profundidad en observabilidad."
            ),
        },
        {
            "id": "q-078",
            "sol_id": "sol-078",
            "num": "P78 (8.8):",
            "short_num": "P78",
            "title": "Hardening de Spring Boot Actuator: puerto dedicado, exposición mínima y protección de endpoints sensibles",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "Para facilitar la depuración en producción, un equipo habilitó "
                "<code>management.endpoints.web.exposure.include=*</code> en el mismo "
                "puerto 8080 que la API pública, dejando accesibles <code>/actuator/env</code>, "
                "<code>/actuator/beans</code> y <code>/actuator/heapdump</code>. Un "
                "pentester obtuvo las credenciales de AWS y sesiones activas en 5 minutos. "
                "¿Cómo aseguras Spring Boot Actuator en producción?"
            ),
            "focus_points": [
                "Vector de ataque real de <code>/heapdump</code> (extrae secretos en memoria aunque <code>/env</code> los enmascare), <code>/env</code>, <code>/mappings</code> y <code>/loggers</code>.",
                "Principio de exposición mínima: exponer solo <code>health</code> y <code>prometheus</code>/<code>metrics</code>, deshabilitando explícitamente endpoints peligrosos.",
                "Separación de plano de gestión en un puerto interno (<code>management.server.port</code>) no enrutado por el Ingress/API Gateway público.",
                "Autenticación dedicada y <code>show-details=when-authorized</code> para evitar revelar topología interna en <code>/actuator/health</code>."
            ],
            "interviewer_signal": (
                "Verifica higiene crítica de producción en Spring Boot: <code>/heapdump</code> "
                "expuesto públicamente es una de las vulnerabilidades más explotadas en "
                "entornos Java enterprise."
            ),
        },
        {
            "id": "q-079",
            "sol_id": "sol-079",
            "num": "P79 (8.9):",
            "short_num": "P79",
            "title": "Mitigación de OWASP API Top 10 en Spring Boot: BOLA/IDOR, Mass Assignment y SQL Injection",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Una revisión de seguridad sobre una API de seguros en Spring Boot detecta "
                "tres hallazgos críticos: (1) cualquier usuario autenticado puede ver la "
                "póliza de otro cambiando el ID numérico en <code>GET /api/policies/1042</code>, "
                "(2) el endpoint <code>PUT /api/users/me</code> recibe directamente la "
                "entidad JPA <code>User</code> permitiendo sobrescribir <code>role=ADMIN</code>, "
                "y (3) un buscador dinámico concatena el parámetro <code>sortBy</code> en "
                "una consulta JPQL. ¿Cómo resuelves de raíz estos tres problemas?"
            ),
            "focus_points": [
                "<strong>API1 BOLA/IDOR:</strong> verificación obligatoria de ownership en servicio/repositorio (<code>findByIdAndOwnerId</code>) o autorización basada en recurso; UUIDs no sustituyen control de acceso.",
                "<strong>API3 BOPLA / Mass Assignment:</strong> prohibir entidades JPA en <code>@RequestBody</code>; usar DTOs/<code>record</code> de entrada explícitos con Bean Validation y proyección estricta en salida.",
                "<strong>SQL/JPQL Injection:</strong> consultas parametrizadas, Criteria API y <strong>allowlist</strong> estricta para nombres de columnas dinámicas en <code>ORDER BY</code> (no se pueden parametrizar con <code>?</code>).",
                "Pruebas de seguridad automatizadas (tests negativos de BOLA) en el pipeline."
            ],
            "interviewer_signal": (
                "Evalúa si el candidato conoce las vulnerabilidades más frecuentes de "
                "OWASP API Security Top 10 y sabe que los parámetros bind no protegen "
                "identificadores dinámicos como <code>ORDER BY</code> ni los UUID evitan IDOR."
            ),
        },
        {
            "id": "q-080",
            "sol_id": "sol-080",
            "num": "P80 (8.10):",
            "short_num": "P80",
            "title": "Propagación de SecurityContext en código asíncrono (Virtual Threads / @Async) y aislamiento Multi-tenant",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "Un SaaS B2B multi-tenant en Spring Boot usa <code>@Async</code> y "
                "<code>CompletableFuture</code> para generar informes en paralelo. En "
                "producción surgen dos bugs gravísimos: los métodos <code>@Async</code> "
                "fallan con <code>AccessDeniedException</code> por perder el "
                "<code>SecurityContext</code>, y tras un parche rápido usando un "
                "<code>ThreadLocal</code> para el <code>tenantId</code>, un cliente "
                "recibe datos de otro tenant en hilos reutilizados del pool. ¿Cómo "
                "arquitectas la propagación segura y el aislamiento multi-tenant?"
            ),
            "focus_points": [
                "Por qué <code>SecurityContextHolder</code> (<code>MODE_THREADLOCAL</code>) no se propaga automáticamente a <code>@Async</code> ni a <code>CompletableFuture.supplyAsync</code>.",
                "Propagación segura con <code>DelegatingSecurityContextAsyncTaskExecutor</code>, <code>TaskDecorator</code> (limpieza obligatoria en <code>finally</code>) y Micrometer <code>ContextSnapshot</code>.",
                "Riesgo de contaminación cruzada entre tenants en pools de hilos reutilizados y por qué evitar <code>MODE_INHERITABLETHREADLOCAL</code> en pools.",
                "Transición hacia Virtual Threads y <code>ScopedValue</code> (Java 21+ preview / 25) + defensa en profundidad con Row-Level Security (RLS) en PostgreSQL."
            ],
            "interviewer_signal": (
                "Diferencia a un Staff/Principal que comprende fugas de <code>ThreadLocal</code> "
                "en pools, diseña aislamiento multi-tenant en múltiples capas (aplicación "
                "+ BD) y conoce la evolución del modelo de concurrencia en Java moderno."
            ),
        },
    ],
    "solutions": [
        {
            "id": "sol-071",
            "q_id": "q-071",
            "num": "S71 (8.1):",
            "short_num": "S71",
            "title": "Arquitectura interna de Spring Security 6, Lambda DSL y múltiples SecurityFilterChain con @Order",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> En el contenedor Servlet, Spring Security intercepta cada petición mediante <code>DelegatingFilterProxy</code> (puente del servlet container hacia el contexto Spring), que delega en <code>FilterChainProxy</code>. Este evalúa en orden la lista de beans <code>SecurityFilterChain</code> registrados y ejecuta <strong>únicamente la primera cadena cuyo <code>securityMatcher</code> coincida</strong> con la petición.</p>
<p>El bucle de redirecciones 302 en <code>/api/**</code> ocurre porque al mezclar <code>oauth2Login()</code> con la API en una sola cadena, cualquier fallo de autenticación en la API dispara el <code>LoginUrlAuthenticationEntryPoint</code> en lugar de devolver <code>401 Unauthorized</code>. La solución idiomática en Spring Security 6 es declarar <strong>múltiples <code>SecurityFilterChain</code> aisladas</strong> con <code>@Order</code> y Lambda DSL:</p>
<pre><code>@Configuration
@EnableWebSecurity
public class SecurityConfig {

  @Bean @Order(1)
  SecurityFilterChain apiChain(HttpSecurity http) throws Exception {
    return http
        .securityMatcher("/api/**")
        .csrf(AbstractHttpConfigurer::disable)
        .sessionManagement(s -&gt; s.sessionCreationPolicy(
            SessionCreationPolicy.STATELESS))
        .authorizeHttpRequests(a -&gt; a.anyRequest().authenticated())
        .oauth2ResourceServer(o -&gt; o.jwt(Customizer.withDefaults()))
        .build();
  }

  @Bean @Order(2)
  SecurityFilterChain webChain(HttpSecurity http) throws Exception {
    return http
        .authorizeHttpRequests(a -&gt; a
            .requestMatchers("/public/**").permitAll()
            .requestMatchers("/admin/**").hasRole("ADMIN")
            .anyRequest().authenticated())
        .oauth2Login(Customizer.withDefaults())
        .build();
  }
}</code></pre>
<ul>
  <li><strong>Regla de oro de ordenación:</strong> Las cadenas más específicas (<code>@Order(1)</code> con <code>securityMatcher("/api/**")</code>) van primero; la cadena general sin matcher actúa como fallback al final.</li>
  <li><strong><code>permitAll()</code> frente a <code>web.ignoring()</code>:</strong> Usa <code>permitAll()</code> para <code>/public/**</code> para que Spring Security siga aplicando cabeceras defensivas (<code>X-Content-Type-Options</code>, <code>X-Frame-Options</code>, HSTS, CSP).</li>
</ul>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Aislar cadenas por superficie de ataque (API stateless, Web stateful, Actuator) hace que la configuración sea auditable, predecible y fácil de verificar con <code>@WebMvcTest</code> y <code>MockMvc</code>.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Olvidar <code>securityMatcher(...)</code> en la cadena <code>@Order(1)</code>: interceptará el 100% de las rutas (<code>/**</code>) dejando completamente muerta la cadena <code>@Order(2)</code>.
</div>
""",
        },
        {
            "id": "sol-072",
            "q_id": "q-072",
            "num": "S72 (8.2):",
            "short_num": "S72",
            "title": "OAuth2 Resource Server: validación stateless de JWT (JWKS) vs Token Introspection y revocación",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Elegir entre JWT autocontenido y Opaque Token con Introspection (RFC 7662) es un trade-off directo entre <strong>latencia/autonomía</strong> y <strong>revocación inmediata/privacidad</strong>:</p>
<table>
  <thead>
    <tr>
      <th>Dimensión</th>
      <th>JWT Stateless (JWKS)</th>
      <th>Opaque Token (Introspection)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Rendimiento</strong></td>
      <td>Validación criptográfica local (~0.1 ms) cacheando el JWKS del IdP.</td>
      <td>Llamada de red al IdP en cada request (o caché corta en Resource Server).</td>
    </tr>
    <tr>
      <td><strong>Revocación</strong></td>
      <td>Válido hasta <code>exp</code> salvo control extra.</td>
      <td>Inmediata al revocar sesión en el Authorization Server.</td>
    </tr>
    <tr>
      <td><strong>Privacidad</strong></td>
      <td>Claims legibles (Base64) si sale al cliente; nunca incluir secretos/PII sensible.</td>
      <td>Cadena opaca aleatoria; los claims nunca salen del perímetro interno.</td>
    </tr>
  </tbody>
</table>
<p><strong>Arquitectura recomendada para el banco (Híbrida / Phantom Token):</strong> En el borde (API Gateway), entrega un <strong>Opaque Token</strong> al exterior y realiza introspección/intercambio cacheado por un JWT interno de vida corta, <strong>o bien</strong> utiliza JWTs con <strong>TTL muy corto (2-5 min)</strong> + Refresh Token Rotation en el IdP, combinado con una <strong>denylist de emergencia en Redis</strong> (indexada por <code>jti</code> o <code>sub + iat</code> con TTL igual al tiempo restante del token) consultada solo mediante un <code>OAuth2TokenValidator&lt;Jwt&gt;</code> en eventos de revocación explícita (robo de cuenta / logout forzoso).</p>
<pre><code>@Bean
JwtDecoder jwtDecoder(
    @Value("${security.oauth2.issuer}") String issuer,
    RevocationCacheService revocationCache) {
  NimbusJwtDecoder decoder = JwtDecoders.fromIssuerLocation(issuer);
  OAuth2TokenValidator&lt;Jwt&gt; withIssuer =
      JwtValidators.createDefaultWithIssuer(issuer);
  OAuth2TokenValidator&lt;Jwt&gt; audienceAndRevocation = jwt -&gt; {
    if (!jwt.getAudience().contains("banking-api")) {
      return OAuth2TokenValidatorResult.failure(
          new OAuth2Error("invalid_token", "Bad audience", null));
    }
    if (revocationCache.isRevoked(jwt.getId())) {
      return OAuth2TokenValidatorResult.failure(
          new OAuth2Error("invalid_token", "Token revoked", null));
    }
    return OAuth2TokenValidatorResult.success();
  };
  decoder.setJwtValidator(new DelegatingOAuth2TokenValidator&lt;&gt;(
      withIssuer, audienceAndRevocation));
  return decoder;
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Valida siempre <code>iss</code> (emisor) y <code>aud</code> (audiencia) además de la firma y expiración. Spring Security valida <code>iss</code> y <code>exp/nbf</code> por defecto, pero la validación de <code>aud</code> debes añadirla explícitamente para evitar que un token emitido para otro microservicio sea aceptado aquí.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Emitir JWTs con expiración de 24 horas o 7 días sin mecanismo de revocación, o desactivar la validación de firma/algoritmo (permitiendo ataques de <code>alg: none</code> o confusión de clave RS256/HS256).
</div>
""",
        },
        {
            "id": "sol-073",
            "q_id": "q-073",
            "num": "S73 (8.3):",
            "short_num": "S73",
            "title": "Seguridad para SPAs modernas: riesgos de localStorage y patrón BFF con cookies HttpOnly/SameSite",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Almacenar Access Tokens o Refresh Tokens en <code>localStorage</code> o <code>sessionStorage</code> expone la identidad del usuario a cualquier script ejecutado en el origen de la SPA. En el ecosistema frontend moderno (con cientos de dependencias npm y scripts de terceros), una sola vulnerabilidad <strong>XSS</strong> permite exfiltrar los tokens silenciosamente y suplantar al usuario desde otro país hasta que expiren.</p>
<p>Siguiendo la especificación actual <em>OAuth 2.0 for Browser-Based Applications</em>, la arquitectura enterprise recomendada es el <strong>patrón BFF (Backend for Frontend)</strong> implementado con <strong>Spring Cloud Gateway</strong>:</p>
<ul>
  <li><strong>Cero tokens en el navegador:</strong> El BFF ejecuta el flujo OAuth2 Authorization Code + PKCE como cliente confidencial (con <code>client_secret</code> seguro en servidor).</li>
  <li><strong>Sesión blindada por cookie:</strong> El BFF emite únicamente una cookie de sesión con atributos <code>HttpOnly</code> (inaccesible desde JavaScript), <code>Secure</code> (solo HTTPS) y <code>SameSite=Lax</code> (o <code>Strict</code>). El estado de sesión y los tokens OAuth2 se guardan en Redis (Spring Session).</li>
  <li><strong>Token Relay hacia microservicios:</strong> Cuando la SPA invoca <code>/api/orders</code> sobre el mismo dominio del BFF, el Gateway valida la cookie, recupera el Access Token de Redis (refrescándolo automáticamente si caducó) e inyecta la cabecera <code>Authorization: Bearer ...</code> en la llamada interna al Resource Server.</li>
  <li><strong>Protección CSRF obligatoria:</strong> Al volver a usar cookies como credencial del navegador, el BFF debe exigir token CSRF (patrón Double Submit Cookie con <code>CookieCsrfTokenRepository</code>).</li>
</ul>
<pre><code># Spring Cloud Gateway (BFF) - application.yml
spring:
  cloud:
    gateway:
      default-filters:
        - TokenRelay=
      routes:
        - id: orders-api
          uri: http://orders-service:8080
          predicates:
            - Path=/api/orders/**
server:
  servlet:
    session:
      cookie:
        http-only: true
        secure: true
        same-site: lax</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  El BFF introduce estado de sesión en el borde (resuelto horizontalmente con Spring Session + Redis) y añade un salto de proxy de 1-2 ms, pero elimina por completo el robo de tokens por XSS y simplifica drásticamente el código de seguridad de la SPA.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Responder que "PKCE protege los tokens guardados en <code>localStorage</code>": PKCE solo protege la interceptación del código de autorización durante el intercambio inicial; no ofrece ninguna protección contra el robo posterior por XSS.
</div>
""",
        },
        {
            "id": "sol-074",
            "q_id": "q-074",
            "num": "S74 (8.4):",
            "short_num": "S74",
            "title": "Seguridad Service-to-Service (M2M): Client Credentials vs mTLS y propagación de identidad (Token Exchange)",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Confiar en la red interna de la VPC (seguridad perimetral) viola el principio de <strong>Zero-Trust</strong>: si un pod o una vulnerabilidad SSRF queda comprometida, un atacante puede invocar directamente a Pagos sin restricciones. En una arquitectura Zero-Trust madura se combinan <strong>dos capas complementarias</strong>: identidad de carga de trabajo (transporte) e identidad/autorización de negocio (aplicación).</p>
<ul>
  <li><strong>Capa de transporte — mTLS (Mutual TLS):</strong> Tanto cliente como servidor presentan certificados X.509 de vida corta (gestionados automáticamente por un Service Mesh como Istio/SPIFFE o mediante <strong>Spring Boot SSL Bundles</strong> con recarga en caliente). Garantiza cifrado en tránsito e identidad criptográfica fuerte del servicio llamador.</li>
  <li><strong>M2M puro (sin usuario final) — OAuth2 Client Credentials:</strong> Ideal para trabajos batch, cron o llamadas de sistema (Pedidos -&gt; Notificaciones). Spring Security gestiona la obtención y caché automática del token vía <code>OAuth2AuthorizedClientManager</code>.</li>
  <li><strong>Propagación de identidad del usuario — Token Relay vs Token Exchange (RFC 8693):</strong> Reenviar ciegamente el mismo JWT del usuario a todos los microservicios (Token Relay) obliga a crear tokens con audiencias y scopes excesivos (riesgo de <em>confused deputy</em>). En operaciones críticas (Pedidos -&gt; Pagos), usa <strong>OAuth2 Token Exchange (RFC 8693)</strong>: Pedidos intercambia el token del usuario por un nuevo token con audiencia estricta (<code>aud: payments-service</code>), scope reducido (<code>payments:charge</code>) y claim <code>act</code> (actor) indicando qué servicio actúa en nombre del usuario.</li>
</ul>
<pre><code>// Cliente M2M en Spring Boot 3.3+ usando RestClient + Client Credentials
@Bean
RestClient notificationsClient(
    RestClient.Builder builder,
    OAuth2AuthorizedClientManager clientManager) {
  var interceptor = new OAuth2ClientHttpRequestInterceptor(clientManager);
  interceptor.setClientRegistrationIdResolver(
      req -&gt; "notifications-m2m");
  return builder
      .baseUrl("https://notifications.internal")
      .requestInterceptor(interceptor)
      .build();
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  mTLS aporta autenticación de servicio a servicio con latencia casi nula (gestionado en sidecar/eBPF), pero no transporta claims de negocio del usuario final ni scopes granulares. Combinar mTLS en infraestructura + JWT/Token Exchange en capa HTTP da defensa en profundidad real.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Compartir una API Key estática global entre todos los microservicios internos o reenviar el JWT del usuario con <code>aud: *</code> sin restringir permisos entre servicios de distinto nivel de criticidad.
</div>
""",
        },
        {
            "id": "sol-075",
            "q_id": "q-075",
            "num": "S75 (8.5):",
            "short_num": "S75",
            "title": "Autorización granular en Spring Security 6: RBAC vs ABAC con @EnableMethodSecurity y AuthorizationManager",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Primero hay que corregir la confusión habitual entre <strong>Scopes</strong> y <strong>Roles</strong>: los <em>scopes</em> OAuth2 (ej. <code>SCOPE_invoices:write</code>) limitan qué puede hacer la <strong>aplicación cliente</strong> delegada; los <em>roles/permisos</em> (ej. <code>ROLE_APPROVER</code>) definen qué puede hacer el <strong>usuario</strong>. En Spring Security 6, una petición debe satisfacer ambos si aplica delegación.</p>
<p>Para reglas dependientes del contexto y del recurso ('misma región, importe &lt; 50.000 EUR, separación de funciones creator != approver'), <strong>RBAC puro falla</strong> porque provocaría una explosión de roles combinatorios (<code>APPROVER_EU_UNDER50K</code>). La solución es <strong>ABAC (Attribute-Based Access Control)</strong> implementado con <code>@EnableMethodSecurity</code> (reemplazo moderno de <code>@EnableGlobalMethodSecurity</code>) delegando la regla a un componente Java fuertemente tipado y testeable (o a un <code>AuthorizationManager</code> personalizado en rutas/métodos):</p>
<pre><code>@Component("invoiceAuthz")
public class InvoiceAuthorizationService {

  public boolean canApprove(Authentication auth, Invoice invoice) {
    var user = (CorporatePrincipal) auth.getPrincipal();
    boolean hasRole = auth.getAuthorities().stream()
        .anyMatch(a -&gt; a.getAuthority().equals("ROLE_APPROVER"));
    boolean sameRegion = user.region().equals(invoice.region());
    boolean withinLimit = invoice.amount().compareTo(
        new BigDecimal("50000")) &lt; 0;
    boolean notCreator = !invoice.createdBy().equals(user.userId());
    return hasRole &amp;&amp; sameRegion &amp;&amp; withinLimit &amp;&amp; notCreator;
  }
}

@Service
public class InvoiceService {
  @PreAuthorize("@invoiceAuthz.canApprove(authentication, #invoice)")
  public void approve(Invoice invoice) {
    // Ejecutado solo si cumple la política ABAC completa
  }
}</code></pre>
<ul>
  <li><strong>Separación de responsabilidades:</strong> Evita escribir lógica de negocio compleja incrustada en cadenas SpEL; delegar a un bean Java permite refactorización segura, auditoría y pruebas unitarias directas.</li>
  <li><strong>Externalización (PBAC):</strong> Si estas mismas reglas deben aplicarse en microservicios Java, Go y Python o cambiar sin redeploy, desacopla el Punto de Decisión de Políticas (PDP) con <strong>Open Policy Agent (OPA)</strong> o <strong>AWS Verified Permissions / Cedar</strong>.</li>
</ul>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Spring Security 6 permite también <code>@AuthorizeReturnObject</code> y anotaciones meta-personalizadas (ej. <code>@CanApproveInvoice</code>) para reducir repetición de SpEL y centralizar la semántica de autorización del dominio.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Tratar los scopes OAuth2 como si fueran roles del usuario final, o aplicar la comprobación solo en el controlador REST dejando la capa de servicio desprotegida frente a otros canales (mensajería, GraphQL, batch).
</div>
""",
        },
        {
            "id": "sol-076",
            "q_id": "q-076",
            "num": "S76 (8.6):",
            "short_num": "S76",
            "title": "CSRF y CORS en APIs REST stateless vs aplicaciones con cookies: mitigaciones y errores críticos",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Ambos hallazgos representan vulnerabilidades críticas nacidas de confundir el modelo de amenaza de CSRF y CORS:</p>
<ul>
  <li><strong>Error 1 (<code>csrf.disable()</code> en un BFF con cookies):</strong> El ataque CSRF ocurre porque el navegador adjunta automáticamente cookies de sesión en peticiones cross-site, sin importar si el payload es formulario o JSON. Deshabilitar CSRF solo es seguro en <strong>APIs estrictamente stateless autenticadas mediante cabeceras explícitas</strong> (<code>Authorization: Bearer</code>) que el navegador nunca envía automáticamente. En un BFF con cookies debes habilitar CSRF usando <code>CookieCsrfTokenRepository.withHttpOnlyFalse()</code> junto con el nuevo manejo de Spring Security 6 (<code>CsrfTokenRequestAttributeHandler</code> / <code>SpaCsrfTokenRequestHandler</code> para compatibilidad con protección BREACH XOR).</li>
  <li><strong>Error 2 (<code>allowedOriginPatterns("*")</code> + <code>allowCredentials(true)</code>):</strong> Aunque el estándar CORS prohíbe el literal <code>Access-Control-Allow-Origin: *</code> con credenciales, <code>allowedOriginPatterns("*")</code> en Spring refleja dinámicamente la cabecera <code>Origin</code> del atacante. Esto permite a cualquier web maliciosa hacer llamadas autenticadas con las cookies del usuario y <strong>leer las respuestas privadas</strong>.</li>
</ul>
<pre><code>@Bean
CorsConfigurationSource corsConfigurationSource(
    @Value("${app.cors.allowed-origins}") List&lt;String&gt; origins) {
  var cfg = new CorsConfiguration();
  cfg.setAllowedOrigins(origins); // Lista exacta, nunca "*"
  cfg.setAllowedMethods(List.of("GET", "POST", "PUT", "DELETE"));
  cfg.setAllowedHeaders(List.of(
      "Authorization", "Content-Type", "X-XSRF-TOKEN"));
  cfg.setAllowCredentials(true);
  cfg.setMaxAge(3600L);
  var source = new UrlBasedCorsConfigurationSource();
  source.registerCorsConfiguration("/api/**", cfg);
  return source;
}

// En SecurityFilterChain: activar http.cors(Customizer.withDefaults())
// para procesar preflight OPTIONS antes de los filtros de autenticación.</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Recuerda que <strong>CORS es una protección del navegador</strong>, no un control de acceso del servidor: herramientas como <code>curl</code> o scripts backend ignoran CORS por completo. Nunca sustituyas autenticación/autorización en servidor por reglas CORS.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Afirmar que "como la API consume <code>application/json</code> o usa <code>SameSite=Lax</code> ya no hace falta CSRF": las peticiones simples o subdominios comprometidos aún pueden explotar endpoints mutables si se desactiva la defensa en profundidad.
</div>
""",
        },
        {
            "id": "sol-077",
            "q_id": "q-077",
            "num": "S77 (8.7):",
            "short_num": "S77",
            "title": "Gestión de secretos enterprise (Vault / Secret Managers), rotación dinámica y prevención de fugas de PII",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Guardar secretos cifrados con Jasypt dentro de Git solo traslada el problema (la clave maestra suele compartirse manualmente, no hay auditoría granular de accesos ni rotación automática, y el historial de Git conserva los blobs cifrados indefinidamente). Para cumplimiento PCI-DSS/enterprise se requiere externalizar el ciclo de vida completo de secretos:</p>
<ul>
  <li><strong>Almacén centralizado e identidad sin secreto previo (Secret Zero):</strong> Usa <strong>HashiCorp Vault</strong> o Cloud Secret Managers (AWS Secrets Manager / GCP Secret Manager / Azure Key Vault). El pod en Kubernetes se autentica con su <strong>ServiceAccount JWT / Workload Identity</strong>, eliminando credenciales estáticas de arranque.</li>
  <li><strong>Credenciales dinámicas y rotación sin reinicio:</strong> El <em>Database Secrets Engine</em> de Vault genera usuarios temporales de PostgreSQL/Oracle exclusivos para cada instancia con lease limitado (ej. 1-4 h). Con <strong>Spring Cloud Vault</strong> (<code>spring.config.import=vault://</code>), la renovación del lease es automática y al rotar credenciales se refresca el pool HikariCP (o se inyecta con External Secrets Operator + reload controlado).</li>
  <li><strong>Prevención de fugas de PII y tokens en logs:</strong> Prohíbe loguear cabeceras <code>Authorization</code>, <code>Cookie</code> o <code>Set-Cookie</code> en clientes HTTP y filtros; enmascara PAN/DNI/emails a nivel de encoder JSON en Logback (<code>MaskingMessageProvider</code> / regex estructural); y sobrescribe <code>toString()</code> en DTOs/<code>record</code> con campos sensibles para evitar exposiciones accidentales en excepciones.</li>
  <li><strong>Defensa en CI/CD:</strong> Añade escaneo automático (<code>gitleaks</code> / <code>trufflehog</code>) en hooks pre-commit y pipelines de pull request.</li>
</ul>
<pre><code># application.yml con Spring Cloud Vault (Kubernetes Auth + BD dinámica)
spring:
  config:
    import: vault://
  cloud:
    vault:
      authentication: KUBERNETES
      kubernetes:
        role: payments-service-role
      database:
        enabled: true
        role: payments-rw-dynamic
        backend: database</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Prefiere montar secretos como archivos en memoria (<code>tmpfs</code> vía CSI Secrets Store Driver) o leerlos por API (Spring Cloud Vault) antes que inyectarlos como variables de entorno del proceso, ya que las variables de entorno suelen filtrarse en crash dumps, <code>/proc/self/environ</code> y reportes de diagnóstico.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Activar <code>logging.level.org.springframework.web.client=DEBUG</code> o <code>feign.client.config.default.loggerLevel=FULL</code> en producción: vuelca en texto plano tokens Bearer, API keys y datos PII de los clientes directamente a ELK/Datadog.
</div>
""",
        },
        {
            "id": "sol-078",
            "q_id": "q-078",
            "num": "S78 (8.8):",
            "short_num": "S78",
            "title": "Hardening de Spring Boot Actuator: puerto dedicado, exposición mínima y protección de endpoints sensibles",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Exponer <code>management.endpoints.web.exposure.include=*</code> en el puerto público es una vulnerabilidad crítica de severidad máxima. Aunque Spring Boot 3 sanitiza valores en <code>/actuator/env</code> por defecto, <strong><code>/actuator/heapdump</code> descarga el volcado completo de memoria de la JVM</strong>, donde un atacante extrae en segundos credenciales de BD, claves AWS, tokens JWT activos y datos PII de sesiones en curso. Otros endpoints como <code>/mappings</code>, <code>/beans</code> o <code>/loggers</code> facilitan el reconocimiento o permiten degradar el servicio cambiando niveles de log a TRACE.</p>
<p>El hardening obligatorio en producción aplica cuatro controles en defensa en profundidad:</p>
<ul>
  <li><strong>Exposición mínima estricta (Allowlist):</strong> Expone únicamente <code>health</code>, <code>info</code> y <code>prometheus</code> (si usas scrape pull). Deshabilita por completo <code>heapdump</code>, <code>threaddump</code> y <code>env</code> vía <code>management.endpoint.&lt;id&gt;.enabled=false</code>.</li>
  <li><strong>Separación de plano de red:</strong> Mueve Actuator a un puerto interno dedicado (<code>management.server.port=8081</code>) y asegura mediante Kubernetes NetworkPolicy / Ingress que solo el puerto 8080 reciba tráfico externo, mientras que 8081 sea accesible únicamente desde kubelet y Prometheus.</li>
  <li><strong>Detalles de salud restringidos:</strong> Configura <code>management.endpoint.health.show-details=never</code> (o <code>when-authorized</code>) para no revelar versiones de BD, discos ni topología interna a usuarios anónimos.</li>
  <li><strong>Protección en Spring Security:</strong> Si algún endpoint operativo adicional requiere acceso interno, protégelo con una <code>SecurityFilterChain</code> dedicada con rol específico (<code>ROLE_OPS</code>).</li>
</ul>
<pre><code># application-prod.yml (Hardening de Actuator)
management:
  server:
    port: 8081
  endpoints:
    enabled-by-default: false
    web:
      exposure:
        include: health,prometheus
  endpoint:
    health:
      enabled: true
      probes:
        enabled: true
      show-details: never
    prometheus:
      enabled: true</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Activar <code>management.endpoints.enabled-by-default=false</code> sigue el principio de denegación por defecto: evita que al actualizar Spring Boot o añadir una dependencia nueva aparezca inadvertidamente un nuevo endpoint de gestión expuesto.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Creer que basta con bloquear <code>/actuator/env</code> o que el enmascaramiento de Spring Boot 3 protege los secretos si <code>/actuator/heapdump</code> sigue habilitado.
</div>
""",
        },
        {
            "id": "sol-079",
            "q_id": "q-079",
            "num": "S79 (8.9):",
            "short_num": "S79",
            "title": "Mitigación de OWASP API Top 10 en Spring Boot: BOLA/IDOR, Mass Assignment y SQL Injection",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Los tres hallazgos corresponden a vulnerabilidades de primera línea en el <strong>OWASP API Security Top 10</strong> (API1, API3 y API8/Injection). Cada una requiere un patrón estructural en Spring Boot, no parches superficiales:</p>
<ul>
  <li><strong>1. BOLA / IDOR (API1 — Broken Object Level Authorization):</strong> Autenticar al usuario no implica autorizarlo sobre el recurso <code>1042</code>. Cada consulta o mutación debe incluir el propietario autenticado (extraído del <code>Authentication</code>/JWT, nunca de un parámetro del request) en el predicado de acceso (<code>findByIdAndOwnerId</code>) o en un control ABAC. Cambiar a UUIDs reduce la enumeración, pero <strong>no soluciona BOLA</strong> si un UUID se filtra en logs o URLs.</li>
  <li><strong>2. Mass Assignment / BOPLA (API3):</strong> Prohibición arquitectónica absoluta de usar entidades <code>@Entity</code> en <code>@RequestBody</code> o como respuesta directa. Usa <strong>Java <code>record</code> DTOs</strong> dedicados por caso de uso (conteniendo solo los campos editables permitidos como <code>phone</code> o <code>address</code>) con anotaciones de Bean Validation (<code>@Valid</code>).</li>
  <li><strong>3. SQL/JPQL Injection en <code>ORDER BY</code> dinámico:</strong> Los parámetros preparados (<code>:param</code>) solo protegen valores, nunca nombres de columnas ni direcciones de ordenación. Mapea <code>sortBy</code> contra un <strong>allowlist estático</strong> (<code>Map</code>/<code>Enum</code>) y rechaza cualquier valor no listado con <code>400 Bad Request</code>.</li>
</ul>
<pre><code>public record UpdateProfileRequest(
    @NotBlank @Size(max = 80) String displayName,
    @Pattern(regexp = "^\\+?[0-9]{9,15}$") String phone
) {} // Imposible inyectar 'role' o 'active'

@Service
public class PolicyQueryService {
  private static final Map&lt;String, String&gt; ALLOWED_SORTS = Map.of(
      "createdAt", "createdAt", "premium", "annualPremium");

  public PolicyDto getOwnedPolicy(Long id, String ownerSub) {
    return policyRepo.findByIdAndOwnerSub(id, ownerSub)
        .map(PolicyDto::from)
        .orElseThrow(ResourceNotFoundException::new);
  }

  public Page&lt;PolicyDto&gt; search(String ownerSub, String sortBy, int p) {
    String col = ALLOWED_SORTS.getOrDefault(sortBy, "createdAt");
    return policyRepo.findByOwnerSub(
        ownerSub, PageRequest.of(p, 20, Sort.by(col)));
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Ante un acceso BOLA no autorizado, devolver <code>404 Not Found</code> en lugar de <code>403 Forbidden</code> evita revelar a un atacante si el ID de póliza existe para otro cliente (prevención de enumeración de existencia).
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Proponer "cambiar los IDs numéricos por UUID v4" como solución principal a BOLA/IDOR, o confiar en <code>@JsonIgnore</code> en una entidad JPA compartida entre varios endpoints donde unos requieren serializar el campo y otros no.
</div>
""",
        },
        {
            "id": "sol-080",
            "q_id": "q-080",
            "num": "S80 (8.10):",
            "short_num": "S80",
            "title": "Propagación de SecurityContext en código asíncrono (Virtual Threads / @Async) y aislamiento Multi-tenant",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Por defecto, <code>SecurityContextHolder</code> usa <code>MODE_THREADLOCAL</code>: cuando un método <code>@Async</code> o un <code>CompletableFuture</code> salta a otro hilo del pool, ese hilo no tiene <code>SecurityContext</code> y falla con <code>AccessDeniedException</code>. Por otro lado, la fuga de datos entre tenants es el fallo clásico de <strong>contaminación de <code>ThreadLocal</code> en pools reutilizados</strong>: un hilo procesa al Tenant A, ocurre una excepción o falta un bloque <code>finally { TenantContext.clear(); }</code>, y el siguiente trabajo del pool para el Tenant B hereda el <code>tenantId</code> residual.</p>
<p>La arquitectura segura combina propagación explícita con limpieza garantizada y <strong>defensa en profundidad en base de datos</strong>:</p>
<ul>
  <li><strong>Propagación controlada con <code>TaskDecorator</code>:</strong> Captura tanto el <code>SecurityContext</code> como el <code>tenantId</code> (y MDC de trazas vía Micrometer <code>ContextSnapshotFactory</code>) en el hilo invocador, los instala en el hilo ejecutor y <strong>siempre los limpia en <code>finally</code></strong>.</li>
  <li><strong>Evitar <code>MODE_INHERITABLETHREADLOCAL</code> en pools:</strong> Solo copia el contexto al <em>crear</em> un hilo nuevo; en un <code>ThreadPoolTaskExecutor</code> los hilos se reutilizan indefinidamente, provocando fugas graves de identidad entre peticiones.</li>
  <li><strong>Aislamiento con Virtual Threads y <code>ScopedValue</code>:</strong> En Java 21+ con Virtual Threads (un hilo nuevo por tarea, sin pooling), los riesgos de reutilización desaparecen y el modelo converge hacia <code>ScopedValue</code> (inmutable y acotado léxicamente al alcance de la tarea).</li>
  <li><strong>Defensa en profundidad en BD:</strong> Nunca confíes únicamente en el código Java para aislar tenants: aplica <strong>PostgreSQL Row-Level Security (RLS)</strong> vinculando <code>SET LOCAL app.current_tenant</code> en cada transacción (o filtros Hibernate <code>@Filter</code> obligatorios validados por tests de integración).</li>
</ul>
<pre><code>@Configuration
@EnableAsync
public class AsyncContextConfig {

  @Bean
  TaskExecutor contextAwareExecutor() {
    var exec = new ThreadPoolTaskExecutor();
    exec.setCorePoolSize(8);
    exec.setMaxPoolSize(32);
    exec.setTaskDecorator(runnable -&gt; {
      var secCtx = SecurityContextHolder.getContext();
      var tenant = TenantContext.getCurrentTenant();
      return () -&gt; {
        try {
          SecurityContextHolder.setContext(secCtx);
          TenantContext.setCurrentTenant(tenant);
          runnable.run();
        } finally {
          SecurityContextHolder.clearContext();
          TenantContext.clear();
        }
      };
    });
    exec.initialize();
    return exec;
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  En sistemas multi-tenant de alta criticidad, prefiere pasar el <code>TenantId</code> y el <code>Principal</code> explícitamente en el comando/mensaje (diseño sin estado ambiental oculto) para tareas asíncronas y eventos Kafka, reservando el contexto implícito solo para trazabilidad y middleware transversal.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Recomendar <code>SecurityContextHolder.setStrategyName(MODE_INHERITABLETHREADLOCAL)</code> como solución para <code>@Async</code>: con pools de hilos reutilizados provoca fugas silenciosas de sesión y privilegios entre usuarios distintos.
</div>
""",
        },
    ],
}


MODULES_RESILIENCE_SEC = [
    MODULE_RESILIENCE_CACHING,
    MODULE_ENTERPRISE_SECURITY,
]
