# -*- coding: utf-8 -*-
"""
Módulos 5 y 6:
  - Módulo 5: Microservicios y Patrones de Sistemas Distribuidos (P41–P50)
  - Módulo 6: Event-Driven Architecture y Mensajería (Kafka / RabbitMQ) (P51–P60)
"""

MODULE_MICROSERVICES = {
    "id": "microservices-distributed",
    "num": "5",
    "name": "Microservicios y Patrones de Sistemas Distribuidos",
    "tag": "P41–P50 · Distributed Systems",
    "description": (
        "Domina los patrones estructurales de sistemas distribuidos con Spring Boot: "
        "aislamiento de datos, consistencia eventual con Saga y Transactional Outbox, "
        "y fronteras de infraestructura en Kubernetes y Service Mesh. Evalúa decisiones "
        "arquitectónicas bajo CAP/PACELC, bloqueo distribuido, idempotencia y comunicación "
        "resiliente sin caer en el antipatrón del monolito distribuido."
    ),
    "questions": [
        {
            "id": "q-041",
            "sol_id": "sol-041",
            "num": "P41 (5.1):",
            "short_num": "P41",
            "title": "Database-per-Service y consultas agregadas sin base de datos compartida",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "En una plataforma de e-commerce con microservicios Spring Boot independientes "
                "(Orders, Customers, Inventory y Payments), cada uno con su propia base de datos "
                "PostgreSQL, el equipo de producto pide un panel de administración que filtre "
                "pedidos por nombre de cliente, SKU con stock bajo y estado de cobro con paginación "
                "en menos de 200 ms. Un desarrollador propone crear vistas SQL cruzadas sobre un "
                "único clúster compartido para hacer JOINs directos. ¿Cómo rechazas esa propuesta y "
                "qué patrones alternativos diseñarías?"
            ),
            "focus_points": [
                "Por qué la base de datos compartida rompe el despliegue independiente y acopla esquemas internos.",
                "Cuándo aplicar API Composition vs CQRS con vista materializada (Read Model) alimentada por eventos.",
                "Trade-offs de consistencia eventual, latencia de cola, paginación y filtrado complejo entre servicios."
            ],
            "interviewer_signal": (
                "Evalúa si el candidato defiende el encapsulamiento de datos sin dogmatismo y sabe "
                "distinguir cuándo basta un agregador HTTP frente a cuándo se justifica una proyección CQRS."
            ),
        },
        {
            "id": "q-042",
            "sol_id": "sol-042",
            "num": "P42 (5.2):",
            "short_num": "P42",
            "title": "Transacciones distribuidas: por qué evitar 2PC (XA) y diseñar el patrón Saga",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "El flujo de compra de tu arquitectura atraviesa cuatro microservicios Spring Boot: "
                "Order Service, Payment Service, Inventory Service y Shipping Service. Si falla la "
                "reserva de stock después de cobrar la tarjeta, la empresa no puede dejar cargos "
                "huérfanos ni inventario bloqueado. Dirección técnica pregunta por qué no usar "
                "transacciones distribuidas XA / Two-Phase Commit (2PC) como en el monolito JEE "
                "anterior. ¿Cómo justificas descartar 2PC y cómo diseñarías una Saga robusta?"
            ),
            "focus_points": [
                "Limitaciones de 2PC/XA en microservicios: bloqueos de larga duración, coordinador como SPOF y falta de soporte en NoSQL/Kafka.",
                "Saga por Coreografía vs Saga por Orquestación: criterios de elección según complejidad del flujo y visibilidad operativa.",
                "Diseño de transacciones pivot, reintentables y compensatorias (semántica de negocio, no rollback de BD) e inconsistencias temporales (ACD sin I)."
            ],
            "interviewer_signal": (
                "Busca dominio real del modelo de compensación, manejo de contramedidas de aislamiento "
                "(como estados PENDING) y criterio maduro entre coreografía y orquestación."
            ),
        },
        {
            "id": "q-043",
            "sol_id": "sol-043",
            "num": "P43 (5.3):",
            "short_num": "P43",
            "title": "El problema del Dual-Write y su solución con Transactional Outbox (Polling vs CDC)",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "En un servicio Spring Boot de facturación, un método `@Transactional` guarda la "
                "entidad `Invoice` en PostgreSQL y, justo después, invoca `kafkaTemplate.send(...)` "
                "para notificar al servicio de contabilidad. En producción detectan facturas grabadas "
                "sin evento en Kafka y eventos publicados cuya transacción en PostgreSQL hizo rollback "
                "al hacer commit. ¿Por qué ocurre este problema de Dual-Write y cómo implementas el "
                "patrón Transactional Outbox comparando Polling Publisher frente a CDC con Debezium?"
            ),
            "focus_points": [
                "Modos de fallo del Dual-Write (crash tras commit de BD, rollback tardío tras envío al broker, timeouts de red).",
                "Atomicidad local de la tabla `outbox_events` en la misma transacción ACID del agregado de negocio.",
                "Comparativa técnica y operativa entre Polling Publisher (`SKIP LOCKED`) y Change Data Capture (Debezium sobre WAL/binlog)."
            ],
            "interviewer_signal": (
                "Diferencia a un arquitecto Staff que conoce fallos reales de consistencia entre BD y "
                "broker de alguien que cree que poner `kafkaTemplate.send` al final de `@Transactional` es atómico."
            ),
        },
        {
            "id": "q-044",
            "sol_id": "sol-044",
            "num": "P44 (5.4):",
            "short_num": "P44",
            "title": "API Gateway (Spring Cloud Gateway) vs Backend for Frontend (BFF) y sus límites",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "Tu organización expone 25 microservicios consumidos por una app móvil iOS/Android, "
                "una SPA web de clientes y un portal interno de operaciones. El equipo ha centralizado "
                "Spring Cloud Gateway y ahora quiere añadir dentro de sus filtros transformaciones "
                "específicas de DTOs móviles, reglas de descuentos por canal y orquestación de cinco "
                "llamadas downstream. ¿Qué responsabilidades pertenecen realmente al API Gateway, "
                "cuándo introducir uno o varios BFF y por qué meter lógica de negocio en el Gateway es un antipatrón?"
            ),
            "focus_points": [
                "Responsabilidades transversales legítimas del Gateway: routing, TLS/CORS, rate limiting, validación JWT/OAuth2 y observabilidad.",
                "Antipatrón del Gateway obeso (Mini-ESB): acoplamiento de despliegues, cuello de botella del equipo plataforma y explosión de latencia.",
                "Patrón BFF por experiencia de usuario (Mobile BFF, Web BFF) manteniendo la lógica de dominio en los microservicios."
            ],
            "interviewer_signal": (
                "Comprueba si el candidato establece fronteras claras entre edge routing, adaptación de "
                "canal (BFF) y dominio de negocio, evitando recrear un ESB monolítico."
            ),
        },
        {
            "id": "q-045",
            "sol_id": "sol-045",
            "num": "P45 (5.5):",
            "short_num": "P45",
            "title": "Service Discovery y configuración distribuida: Kubernetes nativo vs Spring Cloud",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Un equipo migra 30 microservicios Spring Boot 3 desde máquinas virtuales con "
                "Spring Cloud Netflix Eureka y Spring Cloud Config Server hacia un clúster "
                "Kubernetes en producción (EKS/GKE). Quieren levantar Eureka y Config Server "
                "también dentro de Kubernetes 'para no tocar la arquitectura de Spring'. ¿Cuándo "
                "sobra Spring Cloud en Kubernetes, qué piezas reemplaza nativamente la plataforma "
                "y en qué escenarios híbridos todavía tiene sentido mantener Config Server o Discovery?"
            ),
            "focus_points": [
                "Sustitución de Eureka y load balancing cliente por Kubernetes Service, CoreDNS y kube-proxy (o Service Mesh).",
                "Gestión de configuración con ConfigMaps, External Secrets Operator y recarga controlada vs Spring Cloud Config Server con Git.",
                "Riesgo de doble capa de abstracción, coste operativo extra y excepciones legítimas (multi-clúster, cargas fuera de K8s)."
            ],
            "interviewer_signal": (
                "Evalúa pensamiento pragmático cloud-native: capacidad de eliminar piezas legacy de "
                "Spring Cloud cuando el orquestador ya resuelve el problema de forma superior."
            ),
        },
        {
            "id": "q-046",
            "sol_id": "sol-046",
            "num": "P46 (5.6):",
            "short_num": "P46",
            "title": "Bloqueo distribuido y tareas `@Scheduled` en múltiples réplicas: ShedLock, Redis y fencing tokens",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "Un microservicio Spring Boot escalado a 4 pods en Kubernetes ejecuta un job "
                "`@Scheduled(cron = \"0 0 2 * * *\")` que genera liquidaciones diarias de comisiones "
                "y envía transferencias a un proveedor bancario. Tras escalar horizontalmente, "
                "el job se ejecutó 4 veces en paralelo duplicando pagos. Además, otro flujo crítico "
                "requiere exclusión mutua temporal sobre un recurso compartido. ¿Cómo resuelves "
                "la coordinación de `@Scheduled` con ShedLock y qué riesgos conlleva usar Redis/Redisson "
                "como lock distribuido sin fencing tokens?"
            ),
            "focus_points": [
                "Diferencia entre coordinación de jobs periódicos (ShedLock sobre BD/Redis) y exclusión mutua estricta para corrección de datos.",
                "Fallos de locks basados en TTL ante pausas GC Stop-The-World o particiones de red.",
                "Uso de fencing tokens monotónicos verificados por el almacén destino e idempotencia como defensa en profundidad."
            ],
            "interviewer_signal": (
                "Distingue entre candidatos que solo conocen anotaciones de ShedLock y arquitectos "
                "que entienden los límites teóricos de Redlock/Redis ante pausas de JVM y relojes desincronizados."
            ),
        },
        {
            "id": "q-047",
            "sol_id": "sol-047",
            "num": "P47 (5.7):",
            "short_num": "P47",
            "title": "Patrón Idempotent Consumer / Inbox Pattern ante entregas duplicadas y reintentos",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Tu servicio Spring Boot de suscripciones consume eventos `PaymentCaptured` desde "
                "Kafka con garantía At-Least-Once y también recibe webhooks HTTP del procesador de "
                "pagos que reintenta ante cualquier timeout. Durante un pico de latencia, varios "
                "eventos se procesaron dos veces extendiendo erróneamente la vigencia de suscripciones "
                "y enviando correos duplicados. ¿Cómo diseñas un Idempotent Consumer / Inbox Pattern "
                "con garantías ACID en Spring Boot y cómo gestionas retención, concurrencia y efectos secundarios?"
            ),
            "focus_points": [
                "Clave de idempotencia natural o `event_id` persistida con restricción `UNIQUE` en la misma transacción del estado de negocio.",
                "Diferencia entre deduplicación en caché volátil (Redis) frente a tabla `processed_messages` / Inbox en BD relacional.",
                "Manejo de race conditions con `INSERT ... ON CONFLICT DO NOTHING` y estrategia de purga/particionado por fecha."
            ],
            "interviewer_signal": (
                "Verifica si el candidato entiende que la idempotencia exige atomicidad entre el registro "
                "del mensaje procesado y el cambio de estado, no un `if (!redis.exists)` vulnerable a condiciones de carrera."
            ),
        },
        {
            "id": "q-048",
            "sol_id": "sol-048",
            "num": "P48 (5.8):",
            "short_num": "P48",
            "title": "Teoremas CAP y PACELC aplicados a decisiones reales con Spring Boot",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "Estás diseñando la arquitectura multi-zona en la nube de un marketplace con "
                "cuatro subdominios en Spring Boot: (1) saldo/pagos de wallet, (2) reserva de "
                "inventario en ventas flash, (3) catálogo de productos y reseñas, y (4) sesiones "
                "de carrito de compra. El CTO pide 'consistencia fuerte, disponibilidad del 99.999% "
                "y latencia inferior a 10 ms en todos los servicios'. ¿Cómo usas CAP y PACELC para "
                "aterrizar expectativas y elegir estrategias de persistencia y replicación por subdominio?"
            ),
            "focus_points": [
                "Por qué CAP solo aplica durante particiones de red (P) y por qué PACELC explica el trade-off cotidiano entre Latencia (L) y Consistencia (C) en estado normal (E).",
                "Clasificación por subdominio: CP/PC-EC en pagos, reservas híbridas en inventario, AP/PA-EL en catálogo y carrito.",
                "Mecanismos concretos en Spring Boot: read replicas con tolerancia a lag, quórum/consensus, TTL y reconciliación asíncrona."
            ],
            "interviewer_signal": (
                "Mide madurez arquitectónica para desmontar requisitos imposibles y traducir teoría "
                "de sistemas distribuidos en decisiones concretas de negocio y almacenamiento por bounded context."
            ),
        },
        {
            "id": "q-049",
            "sol_id": "sol-049",
            "num": "P49 (5.9):",
            "short_num": "P49",
            "title": "Comunicación síncrona vs asíncrona: evitar el Distributed Monolith y cadenas profundas",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Al revisar la traza distribuida de `POST /api/v1/orders` en una arquitectura Spring "
                "Boot, descubres que el servicio de Orders llama de forma síncrona por REST a Pricing, "
                "que llama a Promotions, que llama a Customer Tier, y Orders luego llama síncronamente "
                "a Risk, Loyalty y Notifications (6 saltos encadenados). Cada servicio tiene un SLA "
                "del 99.5% y P99 de 180 ms, y cualquier despliegue coordinado rompe el flujo. ¿Cómo "
                "cuantificas el riesgo de esta topología y cómo refactorizas hacia un diseño desacoplado?"
            ),
            "focus_points": [
                "Cálculo de disponibilidad compuesta en serie ($0.995^6 \\approx 97.0\\%$) y amplificación de latencia de cola (tail latency).",
                "Síntomas del Distributed Monolith: acoplamiento temporal, despliegues en lockstep y fallos en cascada.",
                "Criterios para mantener llamadas síncronas (consultas con respuesta inmediata necesaria) vs mover a eventos asíncronos o replicación local de datos de referencia."
            ],
            "interviewer_signal": (
                "Evalúa si el arquitecto sabe usar matemáticas de disponibilidad y latencia para "
                "justificar rediseños y distinguir comandos síncronos críticos de efectos secundarios asíncronos."
            ),
        },
        {
            "id": "q-050",
            "sol_id": "sol-050",
            "num": "P50 (5.10):",
            "short_num": "P50",
            "title": "Service Mesh (Istio/Linkerd) vs librerías en la aplicación (Spring Cloud / Resilience4j)",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "El equipo de plataforma acaba de desplegar Istio en los clústeres Kubernetes donde "
                "corren 40 microservicios (30 en Spring Boot y 10 en Go/Python) y propone eliminar "
                "completamente Resilience4j y toda la lógica de reintentos, timeouts y circuit breakers "
                "del código Spring Boot para delegarlo al proxy Envoy del sidecar. ¿Qué responsabilidades "
                "conviene delegar al Service Mesh, qué debe permanecer obligatoriamente en Spring Boot "
                "y qué peligros surgen si ambas capas se configuran a la vez?"
            ),
            "focus_points": [
                "Qué resuelve mejor el Service Mesh en entornos políglotas: mTLS automático, tráfico L4/L7 (canary/mirroring), telemetría base y políticas de red.",
                "Qué exige contexto de aplicación en Spring Boot: fallbacks de negocio, bulkheads por pool/hilo, retries solo en operaciones idempotentes y timeouts acordes al caso de uso.",
                "Peligro de retry storms al apilar reintentos en Resilience4j + Istio y overhead de memoria/latencia de los sidecars (o modo ambient)."
            ],
            "interviewer_signal": (
                "Identifica a un arquitecto con experiencia operativa en Kubernetes + Spring Boot "
                "que evita duplicar políticas de resiliencia y entiende la frontera entre red y semántica de dominio."
            ),
        },
    ],
    "solutions": [
        {
            "id": "sol-041",
            "q_id": "q-041",
            "num": "S41 (5.1):",
            "short_num": "S41",
            "title": "Database-per-Service y consultas agregadas sin base de datos compartida",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Una base de datos compartida con vistas SQL cruzadas
destruye el pilar central de los microservicios: la autonomía de evolución y despliegue. Cualquier
migración de esquema en <em>Customers</em> o <em>Inventory</em> rompe silenciosamente consultas de
<em>Orders</em>, provoca contención de bloqueos/IOPS entre bounded contexts y elimina la libertad
de elegir el motor óptimo por dominio. Para resolver consultas agregadas manteniendo
<strong>Database-per-Service</strong> existen tres patrones principales:</p>

<table>
  <thead>
    <tr>
      <th>Patrón</th>
      <th>Mecanismo</th>
      <th>Cuándo elegirlo</th>
      <th>Limitación principal</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>API Composition</strong></td>
      <td>Un agregador/BFF consulta en paralelo por HTTP/gRPC y une en memoria.</td>
      <td>Vistas puntuales por ID, bajo volumen, datos en tiempo real.</td>
      <td>Mala paginación/ordenamiento distribuido y latencia = <code>max(T_i)</code>.</td>
    </tr>
    <tr>
      <td><strong>CQRS Read Model</strong></td>
      <td>Servicio de lectura consume eventos y mantiene vista materializada (PostgreSQL/OpenSearch).</td>
      <td>Filtros complejos, búsqueda full-text, paginación y SLA &lt; 200 ms.</td>
      <td>Consistencia eventual y coste de mantener/reconstruir proyecciones.</td>
    </tr>
    <tr>
      <td><strong>Replicación selectiva</strong></td>
      <td>Un servicio guarda caché/copia local mínima de atributos ajenos (p. ej. <code>customer_name</code>).</td>
      <td>Datos de referencia estables necesarios para operar sin llamadas síncronas.</td>
      <td>Riesgo de desactualización si fallan eventos de sincronización.</td>
    </tr>
  </tbody>
</table>

<p>Para el panel de administración del escenario (filtros multi-dominio, paginación y &lt; 200 ms),
<strong>API Composition no escala</strong> porque filtrar por <em>nombre de cliente</em> y
<em>SKU con stock bajo</em> obligaría a traer miles de filas en memoria. La solución recomendada es
un servicio <strong>Order Query (CQRS)</strong> con su propia vista materializada alimentada por
eventos de dominio:</p>

<pre><code>[Orders DB] ---(OrderCreated)---&gt; [Kafka] ---+
[Customers] ---(CustomerUpdated)-&gt; [Kafka] ---+-&gt; [Order-Query Service]
[Inventory] ---(StockChanged)----&gt; [Kafka] ---+         |
[Payments]  ---(PaymentSettled)--&gt; [Kafka] ---+         v
                                              [Read Model DB / OpenSearch]
                                                        ^
                                      GET /admin/orders | (&lt; 50 ms, paginado)
                                                        |
                                                 [Admin Portal]</code></pre>

<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Inicia con <strong>API Composition</strong> cuando el volumen sea bajo y el acceso sea por clave
  primaria (<code>GET /orders/{id}</code>). Da el salto a <strong>CQRS Materialized View</strong>
  únicamente cuando necesites filtros cruzados, agregaciones o desacoplar picos de lectura del
  modelo transaccional; diseña siempre un mecanismo de <em>replay/backfill</em> para reconstruir
  la proyección ante nuevos requisitos.
</div>

<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Aceptar "un único esquema compartido solo para lecturas" sin replicación desacoplada o proponer
  paginación en memoria trayendo todas las páginas de tres microservicios REST en cada request.
</div>
""",
        },
        {
            "id": "sol-042",
            "q_id": "q-042",
            "num": "S42 (5.2):",
            "short_num": "S42",
            "title": "Transacciones distribuidas: por qué evitar 2PC (XA) y diseñar el patrón Saga",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> En microservicios se descarta <strong>2PC / XA</strong>
porque viola la escalabilidad y resiliencia de los sistemas distribuidos modernos: mantiene
<em>locks</em> de base de datos abiertos durante múltiples viajes de red (colapsando el throughput),
convierte al coordinador de transacciones en un punto bloqueante ante fallos (estado <em>in-doubt</em>)
y carece de soporte nativo en la mayoría de motores NoSQL, brokers de mensajes y APIs SaaS de
terceros (como pasarelas de pago).</p>

<p>El reemplazo estándar es el <strong>patrón Saga</strong>: una secuencia de transacciones locales
ACID donde cada paso publica un evento o comando y, ante un fallo posterior, ejecuta
<strong>acciones compensatorias</strong> semánticas (por ejemplo, emitir un reembolso o liberar la
reserva de inventario). Para un flujo de 4 servicios con alto impacto financiero (Order, Payment,
Inventory, Shipping), conviene elegir <strong>Saga por Orquestación</strong> frente a Coreografía:</p>

<ul>
  <li><strong>Coreografía:</strong> Cada servicio reacciona a eventos del anterior. Útil en flujos
  de 2–3 pasos; con 4+ pasos genera dependencias cíclicas difíciles de depurar y sin visibilidad
  central del estado del pedido.</li>
  <li><strong>Orquestación:</strong> Un <code>OrderSagaOrchestrator</code> (máquina de estados
  persistida en BD o motor durable como Temporal/Camunda) envía comandos, controla timeouts y
  dispara compensaciones en orden inverso.</li>
  <li><strong>Contramedidas de aislamiento (ACD sin I):</strong> Como las Sagas exponen estados
  intermedios, se aplican bloqueos semánticos (<code>status = APPROVAL_PENDING</code>), pasos
  conmutativos y ordenamiento con <em>transacción pivot</em> (el cobro o confirmación final que
  decide éxito o compensación).</li>
</ul>

<pre><code>// Estado persistido de la Saga en Spring Boot + Java 21
public sealed interface SagaStep permits ReserveStock, ChargePayment,
    CreateShipment, CompensateStock, RefundPayment {}

@Transactional
public void onStockReservationFailed(String sagaId, String reason) {
  SagaInstance saga = sagaRepo.findByIdForUpdate(sagaId).orElseThrow();
  if (saga.status() == SagaStatus.COMPENSATING) return; // Idempotente
  saga.transitionTo(SagaStatus.COMPENSATING);
  outbox.saveCommand("payment.commands",
      new RefundPaymentCommand(saga.orderId(), saga.paymentId(), reason));
  outbox.saveCommand("order.commands",
      new CancelOrderCommand(saga.orderId(), reason));
}</code></pre>

<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Ordena los pasos de la Saga colocando al final (como <em>pivot</em>) la operación más costosa o
  irreversible (p. ej., reserva de inventario antes de capturar el pago, usando pre-autorización).
  Todas las compensaciones deben ser <strong>idempotentes y reintentables</strong> hasta completarse.
</div>

<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Tratar una compensación como un <code>ROLLBACK</code> SQL invisible: una vez enviado un correo o
  capturado un pago, no puedes "deshacer" el pasado; debes modelar explícitamente la acción de
  negocio compensatoria (reembolso, nota de crédito, notificación de cancelación).
</div>
""",
        },
        {
            "id": "sol-043",
            "q_id": "q-043",
            "num": "S43 (5.3):",
            "short_num": "S43",
            "title": "El problema del Dual-Write y su solución con Transactional Outbox (Polling vs CDC)",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Llamar a <code>repository.save(invoice)</code> y a
<code>kafkaTemplate.send(...)</code> dentro del mismo método <code>@Transactional</code> sufre el
<strong>problema del Dual-Write</strong> porque PostgreSQL y Kafka no comparten transacción atómica.
Se producen dos fallos clásicos: (1) el envío a Kafka ocurre antes del <code>COMMIT</code> final y
la BD falla por constraint/deadlock dejando un evento fantasma publicado; o (2) la BD hace
<code>COMMIT</code> pero la JVM cae o Kafka da timeout, perdiendo el evento para siempre. Ni
siquiera <code>@TransactionalEventListener(AFTER_COMMIT)</code> lo resuelve: si el pod muere justo
tras el commit de BD, el evento en memoria desaparece.</p>

<p>La solución definitiva es el patrón <strong>Transactional Outbox</strong>: en la misma transacción
ACID de PostgreSQL se inserta la entidad de negocio y un registro en la tabla
<code>outbox_events</code>. Luego un componente asíncrono garantiza entrega <strong>At-Least-Once</strong>
hacia Kafka:</p>

<pre><code>@Transactional
public Invoice issueInvoice(CreateInvoiceCmd cmd) {
  Invoice invoice = invoiceRepo.save(Invoice.create(cmd));
  OutboxEvent event = OutboxEvent.of(
      "Invoice", invoice.getId().toString(),
      "InvoiceIssued", objectMapper.writeValueAsString(invoice));
  outboxRepo.save(event); // Misma transaccion ACID que Invoice
  return invoice;
}
// Polling Publisher seguro en multiples replicas (PostgreSQL):
// SELECT * FROM outbox_events WHERE status = 'PENDING'
// ORDER BY created_at LIMIT 100 FOR UPDATE SKIP LOCKED;</code></pre>

<table>
  <thead>
    <tr>
      <th>Estrategia Relay</th>
      <th>Ventajas</th>
      <th>Desventajas</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Polling Publisher</strong> (<code>SKIP LOCKED</code>)</td>
      <td>Sin infraestructura adicional; fácil de desplegar en Spring Boot y sencillo de monitorizar.</td>
      <td>Latencia según intervalo de polling; añade carga de lectura/escritura a la BD en alto volumen.</td>
    </tr>
    <tr>
      <td><strong>CDC con Debezium</strong> (WAL / binlog)</td>
      <td>Latencia sub-segundo, mínimo impacto en BD, preserva orden de commit y escala a millones de eventos.</td>
      <td>Requiere operar Kafka Connect + Debezium, gestión de replication slots y monitoreo de crecimiento del WAL.</td>
    </tr>
  </tbody>
</table>

<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Empieza con <strong>Polling Publisher</strong> (<code>FOR UPDATE SKIP LOCKED</code>) si manejas
  decenas o pocos cientos de eventos/segundo y no tienes Kafka Connect en producción. Adopta
  <strong>Debezium Outbox Event Router</strong> cuando necesites baja latencia, alto throughput o
  un estándar uniforme en decenas de microservicios. En ambos casos, los consumidores deben ser
  idempotentes (entrega At-Least-Once).
</div>

<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Proponer <code>@TransactionalEventListener(phase = AFTER_COMMIT)</code> como solución al
  Dual-Write. Eso solo evita publicar si hay rollback, pero no evita perder el evento si la
  instancia cae o el broker no responde después del commit.
</div>
""",
        },
        {
            "id": "sol-044",
            "q_id": "q-044",
            "num": "S44 (5.4):",
            "short_num": "S44",
            "title": "API Gateway (Spring Cloud Gateway) vs Backend for Frontend (BFF) y sus límites",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> El <strong>API Gateway</strong> (como Spring Cloud
Gateway basado en Netty/WebFlux) debe ser un componente de borde delgado y agnóstico al dominio
(<em>dumb pipes, smart endpoints</em>). Introducir reglas de descuentos, transformaciones específicas
por pantalla móvil y orquestación de 5 servicios dentro de los filtros del Gateway recrea el
antipatrón del <strong>ESB monolítico</strong>: todos los equipos compiten por modificar y desplegar
el mismo punto único de fallo, la depuración se complica y cualquier bug en lógica móvil puede
tumbar el tráfico web y de operaciones.</p>

<ul>
  <li><strong>Responsabilidades válidas del API Gateway:</strong> Terminación TLS, enrutamiento
  L7, validación de tokens OAuth2/JWT (<em>Auth Offload</em>), Rate Limiting distribuido (Redis),
  CORS, headers de seguridad, inyección de Correlation ID / trazas y métricas de borde.</li>
  <li><strong>Responsabilidades del BFF (Backend for Frontend):</strong> Un servicio dedicado por
  experiencia de cliente (<code>mobile-bff</code>, <code>web-bff</code>, <code>ops-bff</code>),
  propiedad del equipo del canal, encargado de componer respuestas, recortar payloads para redes
  móviles y gestionar sesión segura (p. ej., OAuth2 Token Handler / cookie HttpOnly para SPA).</li>
  <li><strong>Responsabilidades de los microservicios de dominio:</strong> Las reglas de descuentos
  por canal pertenecen al servicio <em>Pricing/Promotions</em>, nunca al Gateway ni al BFF.</li>
</ul>

<pre><code>[iOS/Android] -&gt; [API Gateway] -&gt; [Mobile BFF] --+
[Web SPA]     -&gt; [TLS, JWT,   ] -&gt; [Web BFF]    --+--&gt; [Domain Services]
[Ops Portal]  -&gt; [RateLimit   ] -&gt; [Ops BFF]    --+    (Orders, Pricing)</code></pre>

<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  No crees un BFF por defecto si todos tus clientes consumen los mismos contratos REST/JSON.
  Introduce BFFs separados cuando divergen los requisitos de payload, ciclo de releases (versionado
  móvil lento) o modelo de autenticación (cookies BFF en navegador vs bearer tokens nativos).
</div>

<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Usar Spring Cloud Gateway con llamadas bloqueantes JDBC/RestTemplate en filtros personalizados
  (bloqueando el event loop de Netty) o acoplar reglas de negocio de precios en un <code>GlobalFilter</code>.
</div>
""",
        },
        {
            "id": "sol-045",
            "q_id": "q-045",
            "num": "S45 (5.5):",
            "short_num": "S45",
            "title": "Service Discovery y configuración distribuida: Kubernetes nativo vs Spring Cloud",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> En un clúster Kubernetes estándar, desplegar
<strong>Spring Cloud Netflix Eureka</strong> es redundante y contraproducente. Kubernetes ya
provee descubrimiento de servicios nativo mediante objetos <code>Service</code> + <strong>CoreDNS</strong>,
comprobaciones de salud (<code>readinessProbe</code>/<code>livenessProbe</code>) y balanceo L4
(<code>kube-proxy</code>/IPVS/eBPF) o L7 mediante Ingress/Gateway API o un Service Mesh. Mantener
Eureka introduce una doble fuente de verdad, latencia extra por cachés de registro (hasta 90 s de
endpoints obsoletos) y más infraestructura JVM que operar.</p>

<table>
  <thead>
    <tr>
      <th>Capacidad</th>
      <th>Enfoque Legacy (VMs)</th>
      <th>Enfoque Cloud-Native (Kubernetes)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Service Discovery</strong></td>
      <td>Eureka Server + cliente</td>
      <td>Kubernetes <code>Service</code> + DNS (<code>http://orders.sales.svc.cluster.local</code>).</td>
    </tr>
    <tr>
      <td><strong>Configuración</strong></td>
      <td>Spring Cloud Config Server</td>
      <td><code>ConfigMap</code> montado como archivo + Spring Boot <code>spring.config.import</code>.</td>
    </tr>
    <tr>
      <td><strong>Secretos</strong></td>
      <td>Config Server cifrado</td>
      <td>External Secrets Operator / Vault CSI sincronizado con AWS/GCP Secret Manager.</td>
    </tr>
    <tr>
      <td><strong>Recarga de cambios</strong></td>
      <td>Spring Cloud Bus + <code>@RefreshScope</code></td>
      <td>Rolling update inmutable (GitOps / ArgoCD + Reloader) para trazabilidad total.</td>
    </tr>
  </tbody>
</table>

<pre><code># application.yaml en Spring Boot 3.3+ sobre K8s (sin Eureka ni Config)
spring:
  application:
    name: order-service
  config:
    import:
      - "optional:configtree:/etc/config/"
      - "optional:configtree:/etc/secrets/"
clients:
  inventory:
    base-url: ${INVENTORY_BASE_URL:http://inventory-service:8080}</code></pre>

<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  <strong>¿Cuándo sí mantener Spring Cloud Config Server o Discovery?</strong> En arquitecturas
  híbridas (microservicios compartidos entre VMs on-premise y Kubernetes), cuando necesitas servir
  configuración dinámica versionada en Git a aplicaciones no contenerizadas, o cuando haces
  <em>client-side load balancing</em> avanzado sin Service Mesh sobre servicios <em>headless</em>
  (gRPC). Para 100% K8s, prefiere despliegue inmutable con ConfigMaps + External Secrets.
</div>

<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Abusar de <code>@RefreshScope</code> en Kubernetes en lugar de rolling restarts controlados por
  GitOps: mutar configuración en caliente sin reiniciar pods produce estado inconsistente entre
  réplicas y dificulta el rollback determinista.
</div>
""",
        },
        {
            "id": "sol-046",
            "q_id": "q-046",
            "num": "S46 (5.6):",
            "short_num": "S46",
            "title": "Bloqueo distribuido y tareas `@Scheduled` en múltiples réplicas: ShedLock, Redis y fencing tokens",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Anotar un método con <code>@Scheduled</code> en un
microservicio replicado hace que todas las réplicas disparen la tarea simultáneamente. Para
coordinar ejecuciones periódicas sin infraestructura pesada, <strong>ShedLock</strong> (respaldado
por PostgreSQL o Redis) garantiza que solo una réplica adquiera el registro de bloqueo por ventana
de ejecución, o bien se externaliza el disparo a un <strong>Kubernetes CronJob</strong>.</p>

<pre><code>@Scheduled(cron = "0 0 2 * * *")
@SchedulerLock(name = "dailySettlementJob",
    lockAtLeastFor = "PT2M", lockAtMostFor = "PT25M")
public void runDailySettlement() {
  // Asegurar tamano de lote e idempotencia por (merchantId, settlementDate)
  settlementService.processPendingBatches(LocalDate.now());
}</code></pre>

<p>Sin embargo, es crucial distinguir entre <strong>locks de eficiencia</strong> (evitar trabajo
duplicado) y <strong>locks de corrección</strong> (evitar transferencias bancarias duplicadas).
Un lock distribuido basado en TTL (Redis/Redisson o incluso ShedLock) <strong>no garantiza
exclusión mutua absoluta</strong>: si el Pod A adquiere el lock, sufre una pausa GC
<em>Stop-The-World</em> de 30 s, el TTL expira y el Pod B adquiere el lock; al despertar, el Pod A
aún cree tener el lock y ambos envían transferencias simultáneas.</p>

<ul>
  <li><strong>Fencing Tokens:</strong> El servicio de lock (p. ej., ZooKeeper, etcd o secuencia SQL)
  entrega un token numérico estrictamente creciente (<code>token = 34</code>). El almacén destino
  rechaza cualquier escritura con un token menor al último visto (<code>33 &lt; 34</code>).</li>
  <li><strong>Idempotencia en destino (defensa principal):</strong> En liquidaciones bancarias,
  genera una <code>Idempotency-Key</code> determinista (p. ej. <code>settlement-2026-05-12-m42</code>)
  persistida en BD con constraint <code>UNIQUE</code> y enviada en la cabecera HTTP al banco.</li>
</ul>

<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Usa <strong>ShedLock sobre tu BD existente</strong> para evitar añadir Redis solo para cron jobs,
  configurando siempre <code>lockAtMostFor</code> mayor que el tiempo real máximo del job y
  <code>lockAtLeastFor</code> para absorber desfases de reloj entre nodos. Para jobs pesados o
  batch largos, prefiere un <strong>Kubernetes CronJob</strong> desacoplado de los pods de API.
</div>

<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Afirmar que Redisson/Redlock hace imposible la doble ejecución financiera sin idempotencia ni
  fencing tokens, o usar un watchdog de renovación infinita sin considerar particiones de red ni
  pausas de JVM.
</div>
""",
        },
        {
            "id": "sol-047",
            "q_id": "q-047",
            "num": "S47 (5.7):",
            "short_num": "S47",
            "title": "Patrón Idempotent Consumer / Inbox Pattern ante entregas duplicadas y reintentos",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> En sistemas distribuidos con entrega
<em>At-Least-Once</em> (Kafka, RabbitMQ, webhooks HTTP), los duplicados son inevitables. La
protección real requiere el patrón <strong>Idempotent Consumer / Inbox</strong>: registrar el
identificador único del evento (<code>event_id</code> o clave natural de negocio) en la
<strong>misma transacción local ACID</strong> donde se actualiza el estado del dominio.</p>

<p>Nunca se debe usar un patrón de <em>check-then-act</em> en Redis (<code>if (!redis.exists)</code>)
ni un <code>SELECT</code> previo sin bloqueo: dos hilos concurrentes o un crash entre actualizar la
BD y escribir en Redis romperán la idempotencia. La implementación robusta en PostgreSQL aprovecha
una restricción <code>UNIQUE</code> y <code>ON CONFLICT DO NOTHING</code>:</p>

<pre><code>@Service
public class PaymentCapturedHandler {
  @Transactional
  public void handle(PaymentCapturedEvent evt) {
    // Insercion atomica: retorna 0 si otro hilo/entrega ya proceso el eventId
    int inserted = processedMsgRepo.insertIfAbsent(
        evt.eventId(), "PaymentCaptured", Instant.now());
    if (inserted == 0) {
      log.info("Evento duplicado ignorado: {}", evt.eventId());
      return;
    }
    subscriptionRepo.extendPeriod(evt.subscriptionId(), evt.months());
    // Efectos externos (email) van a tabla Outbox en la misma transaccion
    outboxRepo.enqueueEmail(evt.subscriptionId(), evt.eventId());
  }
}</code></pre>

<ul>
  <li><strong>Variante Inbox completo:</strong> Si el webhook o consumidor necesita responder rápido
  (200 OK) y procesar desacopladamente, persiste el payload crudo en una tabla <code>inbox_messages</code>
  (con <code>UNIQUE(event_id)</code>) y un worker transaccional lo marca como <code>PROCESSED</code>
  al aplicar el cambio de estado.</li>
  <li><strong>Gestión de retención:</strong> Particiona <code>processed_messages</code> por mes o
  día (<code>RANGE (processed_at)</code>) y haz <code>DROP PARTITION</code> tras la ventana máxima
  de retención/reintento del broker (p. ej., 14–30 días) para evitar que el índice degrade writes.</li>
</ul>

<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Cuando el productor no garantiza un <code>event_id</code> estable entre reintentos, deriva una
  <strong>clave de idempotencia de dominio</strong> (p. ej., <code>provider_charge_id</code>) o usa
  máquinas de estado estrictas (<code>WHERE status = 'PENDING'</code>) para que la transición sea
  naturalmente idempotente.
</div>

<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Invocar un proveedor externo de correo o API REST directamente dentro del método
  <code>@Transactional</code> después de insertar en <code>processed_messages</code>: si el correo
  se envía pero la transacción falla al hacer commit, en el reintento se duplicará el correo. Los
  efectos secundarios deben salir vía Outbox o ser a su vez idempotentes.
</div>
""",
        },
        {
            "id": "sol-048",
            "q_id": "q-048",
            "num": "S48 (5.8):",
            "short_num": "S48",
            "title": "Teoremas CAP y PACELC aplicados a decisiones reales con Spring Boot",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> El requisito del CTO de "consistencia fuerte,
disponibilidad del 99.999% y &lt; 10 ms en todos los servicios multi-zona" es físicamente imposible.
Según <strong>CAP</strong>, cuando ocurre una partición de red (<strong>P</strong>) entre zonas,
debes sacrificar consistencia linealizable (<strong>C</strong>) o disponibilidad (<strong>A</strong>).
Pero en la práctica diaria el teorema más útil es <strong>PACELC</strong>: <em>si hay partición (P),
eliges A o C; de lo contrario (E - Else), en operación normal sin fallos, igual debes elegir entre
<strong>Latencia (L)</strong> y <strong>Consistencia (C)</strong></em>, porque replicar
síncronamente entre zonas añade RTT inevitable.</p>

<table>
  <thead>
    <tr>
      <th>Subdominio</th>
      <th>Perfil PACELC</th>
      <th>Diseño en Spring Boot y Datos</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>1. Wallet / Pagos</strong></td>
      <td><strong>PC / EC</strong> (CP)</td>
      <td>PostgreSQL síncrono / Spanner, <code>SERIALIZABLE</code> o bloqueo pesimista, sin lecturas stale. Preferible rechazar (503) antes que doble gasto.</td>
    </tr>
    <tr>
      <td><strong>2. Inventario Flash</strong></td>
      <td><strong>PC / EL</strong> híbrido</td>
      <td>Reservas atómicas en partición caliente (Redis Lua / contador particionado) con conciliación en BD; acepta sobreventa controlada 0.1% o reserva estricta por SKU.</td>
    </tr>
    <tr>
      <td><strong>3. Catálogo / Reseñas</strong></td>
      <td><strong>PA / EL</strong> (AP)</td>
      <td>Caché local Caffeine + Redis + réplicas de lectura asíncronas / OpenSearch. Latencia &lt; 10 ms tolerando segundos de lag.</td>
    </tr>
    <tr>
      <td><strong>4. Carrito / Sesiones</strong></td>
      <td><strong>PA / EL</strong> (AP)</td>
      <td>Redis Cluster / DynamoDB multi-AZ con resolución de conflictos (CRDT / LWW). Prioriza nunca bloquear la conversión de compra.</td>
    </tr>
  </tbody>
</table>

<pre><code>// Enrutamiento de consistencia por caso de uso en Spring Boot
@Transactional(readOnly = true) // Dirigido a Read Replica (EL: baja latencia)
public ProductView getCatalogItem(String sku) { ... }

@Transactional(isolation = Isolation.REPEATABLE_READ) // Al Primary (EC)
public WalletReceipt debitWallet(UUID walletId, Money amount) { ... }</code></pre>

<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Nunca apliques un único perfil CAP/PACELC a toda la empresa. Segrega por <strong>Bounded
  Context</strong> e incluso por operación (escrituras de saldo en Primary síncrono; consulta del
  historial en réplica asíncrona o caché con <em>read-your-own-writes</em> vía token de sesión).
</div>

<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Decir "nuestra base de datos es CA porque no hay particiones en AWS". En sistemas distribuidos la
  red siempre puede particionarse (fallo de AZ, congestión, GC pause): CA no existe en un clúster
  distribuido real.
</div>
""",
        },
        {
            "id": "sol-049",
            "q_id": "q-049",
            "num": "S49 (5.9):",
            "short_num": "S49",
            "title": "Comunicación síncrona vs asíncrona: evitar el Distributed Monolith y cadenas profundas",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Encadenar 6 llamadas síncronas REST en un flujo
crítico es el síntoma clásico de un <strong>Distributed Monolith</strong>: heredas toda la
complejidad de red de los microservicios conservando el acoplamiento temporal de un monolito.
La matemática de sistemas en serie demuestra por qué esta topología colapsa en producción:</p>

<ul>
  <li><strong>Multiplicación de disponibilidad:</strong> Con 6 servicios independientes al 99.5% en
  serie, la disponibilidad efectiva cae a <code>0.995^6 = 97.04%</code> (más de 21 horas de caída al
  mes frente a las 3.6 h de un servicio aislado).</li>
  <li><strong>Amplificación de tail latency:</strong> Si cada salto tiene una probabilidad de 1% de
  tardar &gt; 180 ms (P99), en 6 llamadas secuenciales la probabilidad de sufrir al menos un salto
  lento sube a <code>1 - 0.99^6 = 5.85%</code>, y las latencias se suman.</li>
  <li><strong>Fallo en cascada:</strong> Un pico de latencia en <em>Customer Tier</em> agota el
  pool de hilos de <em>Promotions</em>, <em>Pricing</em> y finalmente <em>Orders</em>.</li>
</ul>

<pre><code>ANTES (Cadena sincrona fragil, 6 saltos, disponibilidad 97.0%):
Orders -&gt; Pricing -&gt; Promotions -&gt; CustomerTier
   +--&gt; Risk -&gt; Loyalty -&gt; Notifications

DESPUES (Frontera sincrona minima + eventos asincronos):
POST /orders -&gt; [Orders] --(sync solo si bloquea checkout)--&gt; [Risk]
                   | (Outbox -&gt; OrderPlaced)
                   +--&gt; Kafka --&gt; [Loyalty]       (asincrono)
                              --&gt; [Notifications] (asincrono)
* Pricing usa replica local cacheada de Promotions/CustomerTier (ECST).</code></pre>

<p><strong>Criterio de refactorización:</strong></p>
<ul>
  <li><strong>Mantener síncrono:</strong> Solo validaciones que el usuario debe conocer antes de
  recibir respuesta (p. ej., autorización antifraude bloqueante o reserva inmediata), limitando la
  profundidad a 1–2 saltos con timeouts estrictos y circuit breakers.</li>
  <li><strong>Mover a asíncrono (eventos):</strong> Efectos secundarios no bloqueantes
  (<em>Loyalty</em>, <em>Notifications</em>, analítica, facturación posterior).</li>
  <li><strong>Replicar datos de referencia:</strong> <em>Pricing</em> suscribe eventos de cambio
  de promociones y niveles de cliente en caché/BD local, eliminando 2 saltos síncronos en el camino
  crítico.</li>
</ul>

<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Si dos servicios siempre se despliegan juntos y se llaman síncronamente en cada operación, cuestiona
  el corte de dominios: fusionarlos en un único servicio cohesivo (o módulo dentro de un monolito
  modular) suele aportar más fiabilidad que forzar asincronía artificial.
</div>

<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Proponer "convertir todo a asíncrono con Kafka" incluso para consultas simples donde el cliente
  necesita confirmación inmediata (creando request-reply sobre Kafka innecesariamente complejo) o
  ignorar el presupuesto de timeouts acumulados (deadline propagation).
</div>
""",
        },
        {
            "id": "sol-050",
            "q_id": "q-050",
            "num": "S50 (5.10):",
            "short_num": "S50",
            "title": "Service Mesh (Istio/Linkerd) vs librerías en la aplicación (Spring Cloud / Resilience4j)",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Eliminar completamente Resilience4j al adoptar Istio
es un error arquitectónico frecuente. El <strong>Service Mesh</strong> opera en la capa de red (L4/L7)
sin conocimiento del dominio ni del estado interno de la JVM, mientras que las librerías dentro de
Spring Boot controlan el comportamiento de negocio y los recursos internos de la aplicación. En un
ecosistema políglota (Spring Boot + Go + Python), la división correcta de responsabilidades es:</p>

<table>
  <thead>
    <tr>
      <th>Capacidad</th>
      <th>Mejor dueño</th>
      <th>Justificación técnica</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>mTLS, identidad SPIFFE, authz L7</strong></td>
      <td>Service Mesh</td>
      <td>Rotación automática de certificados y política zero-trust uniforme en Java, Go y Python.</td>
    </tr>
    <tr>
      <td><strong>Canary, traffic mirroring, L7 LB</strong></td>
      <td>Service Mesh</td>
      <td>Control declarativo en Kubernetes sin recompilar servicios.</td>
    </tr>
    <tr>
      <td><strong>Fallbacks de negocio / caché</strong></td>
      <td>Spring Boot (Resilience4j)</td>
      <td>Envoy solo devuelve un error HTTP; solo la app sabe servir un precio cacheado o degradación graciosa.</td>
    </tr>
    <tr>
      <td><strong>Bulkhead / Rate Limit por endpoint</strong></td>
      <td>Spring Boot (Resilience4j)</td>
      <td>Protege pools de hilos/conexiones JDBC internos de la JVM por caso de uso.</td>
    </tr>
    <tr>
      <td><strong>Retries y Timeouts</strong></td>
      <td><strong>Una sola capa</strong> (coordinada)</td>
      <td>La app conoce qué <code>POST</code> es idempotente; el mesh solo debe reintentar fallos de conexión (<code>connect-failure</code>) o métodos seguros.</td>
    </tr>
  </tbody>
</table>

<pre><code>// Peligro de Retry Storm si se apilan ambas capas:
// App (Resilience4j: 3 intentos) x Mesh (Istio: 3 intentos) = 9 intentos
// En cadena de 3 servicios: 9^3 = 729 requests por cada fallo inicial!

// Estrategia sana:
// 1) Istio: retryOn: "connect-failure,refused-stream,reset" (errores de red)
// 2) Spring Boot: Resilience4j para fallbacks, bulkheads y retry idempotente
//    con timeout_app &lt; timeout_mesh (evita cortes abruptos sin fallback).</code></pre>

<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Evalúa también el coste operativo y de recursos del Service Mesh (sidecars Envoy consumen CPU,
  memoria y añaden 1–3 ms por salto, aunque modos como <em>Istio Ambient</em> reducen overhead). Si
  tu organización tiene pocos servicios y todos son Spring Boot, puede que no necesites un Mesh
  completo; si tienes 40+ servicios políglotas con requisitos estrictos de mTLS y tráfico canary,
  el Mesh brilla delegándole la red y manteniendo la lógica de degradación en Spring Boot.
</div>

<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Activar reintentos automáticos en Istio sobre peticiones <code>POST /payments</code> sin verificar
  idempotencia o configurar timeouts más cortos en el proxy Envoy que en el cliente Spring Boot,
  impidiendo que se ejecuten los fallbacks de negocio.
</div>
""",
        },
    ],
}

MODULE_EVENT_DRIVEN = {
    "id": "event-driven-messaging",
    "num": "6",
    "name": "Event-Driven Architecture y Mensajería (Kafka / RabbitMQ)",
    "tag": "P51–P60 · EDA & Messaging",
    "description": (
        "Profundiza en arquitecturas orientadas a eventos con Apache Kafka, RabbitMQ y "
        "Spring Cloud Stream: semánticas de entrega, ordenamiento por clave, manejo de "
        "poison pills y evolución segura de esquemas. Aprende a diseñar sistemas de alto "
        "volumen controlando consumer lag, backpressure, Event Sourcing y payloads pesados."
    ),
    "questions": [
        {
            "id": "q-051",
            "sol_id": "sol-051",
            "num": "P51 (6.1):",
            "short_num": "P51",
            "title": "Apache Kafka vs RabbitMQ: arquitectura interna y criterios de selección",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "Tu empresa inicia dos nuevos proyectos en Spring Boot: (A) una plataforma de "
                "telemetría y auditoría financiera que procesa 40,000 eventos/segundo con múltiples "
                "consumidores independientes y requisito de reprocesar los últimos 7 días; y (B) una "
                "cola de tareas de generación de facturas PDF y envío de notificaciones con enrutamiento "
                "complejo por prioridad y eliminación inmediata tras el ACK. ¿Por qué Kafka y RabbitMQ "
                "responden a paradigmas distintos y cuál asignarías a cada proyecto?"
            ),
            "focus_points": [
                "Diferencia arquitectónica: commit log distribuido pull-based (dumb broker / smart consumer) en Kafka vs colas push-based con exchanges AMQP (smart broker / dumb consumer) en RabbitMQ.",
                "Retención, replay de eventos y fan-out por Consumer Groups vs enrutamiento dinámico, colas prioritarias y ACK por mensaje individual.",
                "Coste operativo y riesgo de usar un único broker para todo sin evaluar el patrón de mensajería."
            ],
            "interviewer_signal": (
                "Evalúa si el candidato elige el broker según semántica de consumo, retención y "
                "enrutamiento en lugar de caer en modas ('todo a Kafka')."
            ),
        },
        {
            "id": "q-052",
            "sol_id": "sol-052",
            "num": "P52 (6.2):",
            "short_num": "P52",
            "title": "Semánticas de entrega en Spring Kafka: At-Most-Once, At-Least-Once y mito de EOS con BD externa",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "Un equipo Spring Kafka configura `enable.idempotence=true`, `transactional.id` y "
                "`isolation.level=read_committed` afirmando que su microservicio de pagos ahora tiene "
                "Exactly-Once Semantics (EOS) garantizado de extremo a extremo al leer de Kafka, "
                "actualizar PostgreSQL y publicar otro evento en Kafka. ¿Qué garantiza realmente EOS "
                "en Kafka, dónde se rompe esa ilusión cuando interviene PostgreSQL y cómo lograr "
                "efectivamente procesamiento Exactly-Once (effectively-once) en producción?"
            ),
            "focus_points": [
                "Configuración y trade-offs de At-Most-Once vs At-Least-Once vs Kafka EOS (`read-process-write` Kafka-to-Kafka).",
                "Por qué Kafka Transactions no abarcan una base de datos externa (PostgreSQL) y qué pasa si falla el commit del offset tras el commit SQL.",
                "Cómo combinar At-Least-Once + Idempotent Consumer (Inbox) + Transactional Outbox para lograr semántica effectively-once end-to-end."
            ],
            "interviewer_signal": (
                "Es una pregunta filtro de nivel Staff: distingue a quien repite marketing de Kafka "
                "EOS de quien domina los límites de las transacciones distribuidas con almacenes externos."
            ),
        },
        {
            "id": "q-053",
            "sol_id": "sol-053",
            "num": "P53 (6.3):",
            "short_num": "P53",
            "title": "Particionamiento, `message key`, garantía de orden y rebalances en Consumer Groups",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Un consumidor Spring Kafka procesa eventos de ciclo de vida de pedidos (`OrderCreated`, "
                "`OrderPaid`, `OrderCancelled`). Tras escalar el tópico a 12 particiones y desplegar 6 "
                "réplicas del servicio, en producción aparecen eventos `OrderCancelled` procesados antes "
                "de `OrderCreated`, además de pausas de procesamiento de 20 segundos cada vez que "
                "Kubernetes hace rolling restart. ¿Cómo garantizas orden estricto por entidad, cómo "
                "dimensionas particiones/instancias y cómo minimizas el impacto de los rebalances?"
            ),
            "focus_points": [
                "Orden garantizado solo dentro de una partición: elección correcta de `message key` (p. ej. `orderId`) y prevención de hot partitions.",
                "Relación entre número de particiones, `concurrency` de Spring Kafka y réplicas máximas activas en un Consumer Group.",
                "Rebalanceo `CooperativeStickyAssignor`, membresía estática (`group.instance.id`) y riesgo de cambiar el número de particiones en tópicos keyed."
            ],
            "interviewer_signal": (
                "Comprueba dominio práctico de particionamiento en Kafka, escalado de consumidores "
                "en Spring Boot y tuning moderno de rebalances sin detener todo el Consumer Group."
            ),
        },
        {
            "id": "q-054",
            "sol_id": "sol-054",
            "num": "P54 (6.4):",
            "short_num": "P54",
            "title": "Poison Pills y manejo de errores en Spring Kafka: reintentos bloqueantes vs `@RetryableTopic` y DLT",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Un productor envió un evento JSON malformado y otro con un campo nulo inesperado a "
                "un tópico crítico de Spring Kafka. El consumidor entró en un bucle infinito de "
                "reintentos sobre ese único mensaje (Poison Pill), bloqueando toda la partición y "
                "disparando el Consumer Lag de miles de clientes legítimos. ¿Cómo diferencias errores "
                "transitorios de permanentes, cuándo usar reintentos bloqueantes frente a `@RetryableTopic` "
                "(Non-Blocking Retries) y cómo diseñar el Dead Letter Topic (DLT) para reprocesar con seguridad?"
            ),
            "focus_points": [
                "Manejo de errores de deserialización (`ErrorHandlingDeserializer`) vs excepciones transitorias (red/503) y no recuperables (validación/negocio).",
                "Trade-off clave: `DefaultErrorHandler` bloqueante preserva el orden estricto pero frena la partición; `@RetryableTopic` evita bloqueo pero puede alterar el orden relativo.",
                "Observabilidad, metadatos de diagnóstico en cabeceras DLT y estrategia controlada de replay tras corregir el bug."
            ],
            "interviewer_signal": (
                "Evalúa si el arquitecto conoce `ErrorHandlingDeserializer`, entiende el impacto "
                "de `@RetryableTopic` sobre el ordenamiento y diseña procesos operativos reales para la DLT."
            ),
        },
        {
            "id": "q-055",
            "sol_id": "sol-055",
            "num": "P55 (6.5):",
            "short_num": "P55",
            "title": "Evolución de contratos en eventos: Schema Registry y modos de compatibilidad",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "En una arquitectura EDA con 15 microservicios productores y consumidores Spring Kafka, "
                "un equipo renombró el campo `totalAmount` a `grossAmount` en el JSON del evento "
                "`OrderCreated` y rompió tres consumidores aguas abajo en producción. Se decide introducir "
                "un Schema Registry con Avro o Protobuf. ¿Cómo funcionan los modos de compatibilidad "
                "`BACKWARD`, `FORWARD` y `FULL`, qué orden de despliegue exige cada uno y cómo gestionar "
                "un cambio rompedor inevitable sin detener la plataforma?"
            ),
            "focus_points": [
                "Ventajas de Schema Registry (Avro/Protobuf/JSON Schema): validación en publish, menor tamaño de payload y gobernanza en CI/CD.",
                "Reglas concretas de `BACKWARD`, `FORWARD` y `FULL` (y variantes `*_TRANSITIVE`) junto con el orden seguro de despliegue productor/consumidor.",
                "Estrategia Expand-and-Contract o tópicos versionados cuando un cambio rompe la compatibilidad."
            ],
            "interviewer_signal": (
                "Mide si el candidato entiende la relación exacta entre el modo de compatibilidad del "
                "registro y el orden de despliegue en producción (consumidor primero vs productor primero)."
            ),
        },
        {
            "id": "q-056",
            "sol_id": "sol-056",
            "num": "P56 (6.6):",
            "short_num": "P56",
            "title": "Tipos de eventos en EDA: Event Notification vs ECST vs Domain Event",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Al definir los eventos del dominio `Customer` en Kafka, dos arquitectos debaten: "
                "uno quiere publicar solo `{ \"customerId\": \"123\", \"type\": \"UPDATED\" }` para "
                "mantener mensajes diminutos; el otro quiere incluir toda la ficha completa del cliente "
                "(direcciones, perfil fiscal, preferencias y estado) en cada evento para que nadie tenga "
                "que llamar al servicio `Customer`. ¿Cómo analizas Event Notification, Event-Carried "
                "State Transfer (ECST) y Domain Event según la taxonomía de Martin Fowler y qué criterio aplicas?"
            ),
            "focus_points": [
                "Event Notification: bajo acoplamiento de datos pero provoca llamadas síncronas de vuelta (chatty callbacks / thundering herd) y acoplamiento de disponibilidad.",
                "ECST (Event-Carried State Transfer): máxima autonomía de consumidores con réplica local, a costa de mayor payload, PII duplicada y consistencia eventual.",
                "Domain Event: expresa intención y hecho semántico de negocio (`CustomerAddressChanged`), evitando eventos CRUD genéricos (`CustomerUpdated`)."
            ],
            "interviewer_signal": (
                "Busca capacidad para equilibrar acoplamiento temporal, privacidad/PII, volumen de "
                "datos y semántica de dominio al diseñar contratos de eventos."
            ),
        },
        {
            "id": "q-057",
            "sol_id": "sol-057",
            "num": "P57 (6.7):",
            "short_num": "P57",
            "title": "Event Sourcing + CQRS: cuándo aporta valor real y cuándo es sobreingeniería",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "Un equipo entusiasmado con DDD propone implementar Event Sourcing completo junto con "
                "CQRS en todos los microservicios nuevos de la compañía (incluyendo gestión de perfiles "
                "de usuario, catálogo CRUD y un módulo de ledger contable regulado). Como arquitecto "
                "principal debes revisar la propuesta. ¿En qué subdominios aporta Event Sourcing valor "
                "diferencial, qué desafíos operativos introduce (snapshots, upcasting, GDPR, consistencia "
                "eventual) y dónde recomendarías persistencia tradicional orientada a estado?"
            ),
            "focus_points": [
                "Casos de alto valor: ledger financiero, auditoría regulatoria inmutable, consultas temporales (estado en fecha T) y resolución de conflictos complejos.",
                "Costes reales: hidratación de agregados largos (snapshots), evolución de eventos históricos (upcasting), borrado GDPR (crypto-shredding) y aprendizaje del equipo.",
                "Separar conceptos: puedes usar CQRS o publicar Domain Events sin adoptar Event Sourcing como almacén primario."
            ],
            "interviewer_signal": (
                "Evalúa criterio senior/staff para frenar la sobreingeniería (resume-driven development) "
                "y aplicar Event Sourcing quirúrgicamente solo donde el historial es un activo central del negocio."
            ),
        },
        {
            "id": "q-058",
            "sol_id": "sol-058",
            "num": "P58 (6.8):",
            "short_num": "P58",
            "title": "Spring Cloud Stream (modelo funcional) vs Spring Kafka nativo",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "Tu empresa estandariza su plataforma de mensajería sobre Apache Kafka con Spring Boot 3. "
                "Un arquitecto sugiere obligar a todos los equipos a usar Spring Cloud Stream con beans "
                "funcionales (`Function<I, O>`, `Consumer<T>`, `Supplier<T>`) con el argumento de que "
                "'así mañana podemos cambiar Kafka por RabbitMQ sin tocar código'. ¿Qué ventajas reales "
                "ofrece Spring Cloud Stream, qué tan realista es la portabilidad de broker y cuándo "
                "conviene usar Spring Kafka directamente?"
            ),
            "focus_points": [
                "Modelo funcional de Spring Cloud Stream: código de negocio limpio sin boilerplate de mensajería, pruebas unitarias simples y binding declarativo.",
                "El mito de la portabilidad transparente: semánticas distintas (particiones, compactación, consumer groups vs exchanges/routing keys) siempre filtran en configuración y diseño.",
                "Cuándo preferir Spring Kafka nativo: control fino de batch listeners, `Acknowledgment` manual, seek/assign, `@RetryableTopic`, transacciones y tuning avanzado."
            ],
            "interviewer_signal": (
                "Mide pragmatismo tecnológico: detectar que las abstracciones 'por si cambiamos de "
                "broker' rara vez se amortizan si ocultan capacidades clave del broker elegido."
            ),
        },
        {
            "id": "q-059",
            "sol_id": "sol-059",
            "num": "P59 (6.9):",
            "short_num": "P59",
            "title": "Backpressure, `max.poll.records`, `max.poll.interval.ms` y gestión de Consumer Lag en Spring Kafka",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Durante una campaña de Black Friday, un consumidor Spring Kafka que llama a una BD "
                "y a un servicio externo lento (~400 ms por mensaje) entra en un ciclo continuo de "
                "`CommitFailedException` y expulsiones del Consumer Group, disparando el Consumer Lag "
                "y procesando mensajes repetidos sin avanzar. Con `max.poll.records=500` y "
                "`max.poll.interval.ms=300000`, ¿por qué ocurre este colapso, cómo ajustas el "
                "backpressure y qué arquitectura aplicas para drenar picos sin provocar rebalances?"
            ),
            "focus_points": [
                "Cálculo exacto: 500 registros x 400 ms = 200 s (y cualquier degradación a 700 ms supera los 300 s de `max.poll.interval.ms`), disparando expulsión del grupo.",
                "Separación de `session.timeout.ms`/`heartbeat.interval.ms` (hilo heartbeat) vs `max.poll.interval.ms` (hilo de procesamiento).",
                "Técnicas de control: reducir `max.poll.records`, procesamiento batch/bulk en BD, `pause()`/`resume()` del contenedor, escalado con KEDA por lag y concurrencia controlada."
            ],
            "interviewer_signal": (
                "Evalúa experiencia real depurando consumidores Kafka bajo carga: comprender la "
                "aritmética del poll loop y distinguir salud de red (heartbeat) de progreso de negocio."
            ),
        },
        {
            "id": "q-060",
            "sol_id": "sol-060",
            "num": "P60 (6.10):",
            "short_num": "P60",
            "title": "Patrón Claim Check para payloads pesados en Kafka y RabbitMQ",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "Un flujo de onboarding de clientes en Spring Boot necesita propagar expedientes "
                "con PDFs escaneados e imágenes de alta resolución (entre 8 MB y 35 MB por envío) "
                "hacia tres microservicios (OCR, Antifraude y Archivo Legal). Un desarrollador "
                "propone subir `message.max.bytes` en Kafka a 50 MB para enviar los binarios en Base64 "
                "dentro del evento. ¿Por qué es un antipatrón y cómo implementas el patrón Claim Check "
                "con Object Storage (S3/GCS), seguridad y gestión de ciclo de vida?"
            ),
            "focus_points": [
                "Impacto de mensajes gigantes en brokers: presión de GC/memoria, saturación de replicación entre brokers, bloqueo de head-of-line y bloat del disco.",
                "Mecánica del Claim Check: subir binario a S3/GCS, emitir evento ligero con URI, checksum SHA-256, metadatos y contenido MIME; el consumidor descarga bajo demanda.",
                "Gobernanza: cifrado SSE-KMS, permisos mínimos IAM o presigned URLs de corta duración, políticas de retención/lifecycle y manejo de blobs huérfanos."
            ],
            "interviewer_signal": (
                "Comprueba si el candidato protege la estabilidad del broker y resuelve detalles "
                "de producción del Claim Check: integridad (checksum), limpieza de objetos y seguridad de acceso."
            ),
        },
    ],
    "solutions": [
        {
            "id": "sol-051",
            "q_id": "q-051",
            "num": "S51 (6.1):",
            "short_num": "S51",
            "title": "Apache Kafka vs RabbitMQ: arquitectura interna y criterios de selección",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Aunque ambos transportan mensajes de forma asíncrona,
responden a arquitecturas opuestas: <strong>Apache Kafka</strong> es un <em>commit log distribuido
e inmutable</em> (broker simple / consumidor inteligente, modelo <em>pull</em>), mientras que
<strong>RabbitMQ</strong> es un <em>message broker tradicional AMQP</em> orientado a colas y
enrutamiento complejo (broker inteligente / consumidor simple, modelo <em>push</em> con prefetch).</p>

<table>
  <thead>
    <tr>
      <th>Dimensión</th>
      <th>Apache Kafka</th>
      <th>RabbitMQ</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Modelo de datos</strong></td>
      <td>Tópicos particionados persistidos por tiempo/tamaño (retención 7 días o indefinida).</td>
      <td>Exchanges (direct, topic, headers) + colas; el mensaje se elimina al recibir ACK (salvo Streams).</td>
    </tr>
    <tr>
      <td><strong>Consumo y replay</strong></td>
      <td>Múltiples Consumer Groups leen el mismo log a su ritmo; replay nativo moviendo offsets.</td>
      <td>Ideal para colas de trabajo (competing consumers); no pensado para replay histórico masivo.</td>
    </tr>
    <tr>
      <td><strong>Throughput y orden</strong></td>
      <td>Decenas/cientos de miles msg/s; orden estricto por partición.</td>
      <td>Excelente en baja latencia y volumen moderado; soporta colas con prioridad y ACK por mensaje.</td>
    </tr>
    <tr>
      <td><strong>Enrutamiento</strong></td>
      <td>Simple (por tópico y clave).</td>
      <td>Muy rico (routing keys con wildcards, headers, TTL y DLX por cola).</td>
    </tr>
  </tbody>
</table>

<pre><code>Proyecto A (40k evt/s, multi-consumidor, replay 7d) --&gt; Apache Kafka
  [Producer] -&gt; [Topic: telemetry (N particiones, 7d)]
                   |--&gt; Consumer Group 1 (Auditoria)
                   +--&gt; Consumer Group 2 (Alertas Real-Time)

Proyecto B (PDFs, prioridades, borrar al ACK) --&gt; RabbitMQ
  [Producer] -&gt; [Topic Exchange] -(pdf.high)-&gt; [Q Priority] -&gt; [Workers]
                                 -(email.*)---&gt; [Q Notify]   -&gt; [Workers]</code></pre>

<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  En organizaciones pequeñas donde operar dos plataformas de mensajería añade demasiada carga
  operativa, consolidar en un solo broker puede ser una decisión pragmática válida (incluso
  aprovechando <em>RabbitMQ Streams</em> para logs o Kafka con tópicos separados por prioridad),
  siempre documentando explícitamente las limitaciones asumidas.
</div>

<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Tratar Kafka como una cola de trabajos con prioridades por mensaje o intentar hacer ACK selectivo
  de mensajes desordenados dentro de una partición (Kafka confirma un offset acumulado, no mensajes
  individuales fuera de secuencia).
</div>
""",
        },
        {
            "id": "sol-052",
            "q_id": "q-052",
            "num": "S52 (6.2):",
            "short_num": "S52",
            "title": "Semánticas de entrega en Spring Kafka: At-Most-Once, At-Least-Once y mito de EOS con BD externa",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> El equipo comete uno de los errores conceptuales más
extendidos en sistemas Kafka: <strong>Exactly-Once Semantics (EOS)</strong> de Kafka solo garantiza
atomicidad de extremo a extremo en flujos <strong>Kafka-a-Kafka</strong> (<em>consume-transform-produce</em>:
leer de un tópico, producir en otro y confirmar los offsets del consumidor dentro de la misma
transacción de Kafka). En cuanto el consumidor escribe en una base de datos externa como
<strong>PostgreSQL</strong>, las transacciones de Kafka <strong>no abarcan PostgreSQL</strong>.</p>

<ul>
  <li><strong>At-Most-Once:</strong> Se confirma el offset antes de procesar (o <code>acks=0</code>).
  Rápido pero pierde mensajes si el consumidor falla. Solo aceptable en métricas no críticas.</li>
  <li><strong>At-Least-Once (estándar práctico):</strong> El productor usa <code>acks=all</code> +
  <code>enable.idempotence=true</code> y el consumidor confirma el offset <em>después</em> de
  procesar. Nunca pierde mensajes, pero puede entregar duplicados si el pod cae entre el
  <code>COMMIT</code> de PostgreSQL y el commit del offset en Kafka.</li>
  <li><strong>Dónde falla EOS con BD externa:</strong> Si sincronizas con <code>ChainedKafkaTransactionManager</code>
  (deprecado en Spring Kafka), sigue existiendo la ventana de fallo entre ambos commits (no es 2PC).
  El mensaje se reentregará tras el reinicio y se aplicará dos veces en PostgreSQL si no hay control.</li>
</ul>

<pre><code>// Efectivamente Exactly-Once (Effectively-Once) con PostgreSQL + Kafka:
// 1) Consumidor At-Least-Once (AckMode.RECORD / MANUAL_IMMEDIATE)
// 2) Deduplicacion atomica en PostgreSQL (Inbox / processed_events UNIQUE)
// 3) Publicacion aguas abajo via Transactional Outbox en la misma TX SQL
@KafkaListener(topics = "payment.requests")
@Transactional
public void onPayment(ConsumerRecord&lt;String, PaymentReq&gt; rec) {
  if (inboxRepo.insertIfAbsent(rec.value().eventId()) == 0) return;
  paymentRepo.applyCharge(rec.value());
  outboxRepo.save("payment.completed", rec.value().toCompletedEvent());
} // Al salir con exito, Spring Kafka hace commit del offset.</code></pre>

<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Usa <strong>Kafka EOS</strong> en pipelines puros Kafka-to-Kafka (Kafka Streams, enriquecimiento
  o agregación de eventos). Para microservicios transaccionales con BD externa, asume
  <strong>At-Least-Once</strong> en el transporte y garantiza <strong>Effectively-Once</strong>
  mediante <em>Idempotent Consumer + Transactional Outbox</em>; es más simple, más rápido (sin
  penalización de transacciones Kafka) y realmente seguro ante crashes.
</div>

<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Proponer <code>ChainedKafkaTransactionManager</code> o creer que activar
  <code>enable.idempotence=true</code> en el productor evita duplicados en el consumidor: el
  productor idempotente solo deduplica reintentos de red dentro de una misma sesión de productor.
</div>
""",
        },
        {
            "id": "sol-053",
            "q_id": "q-053",
            "num": "S53 (6.3):",
            "short_num": "S53",
            "title": "Particionamiento, `message key`, garantía de orden y rebalances en Consumer Groups",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Apache Kafka garantiza orden estricto
<strong>únicamente dentro de una misma partición</strong>, nunca a nivel de tópico completo.
Si los eventos de un pedido se enviaron sin clave (<em>sticky/round-robin partitioner</em>) o con
una clave distinta por evento, <code>OrderCreated</code> y <code>OrderCancelled</code> terminan en
particiones diferentes y consumidores paralelos los procesan fuera de orden.</p>

<ul>
  <li><strong>Orden por entidad:</strong> Usa siempre <code>orderId</code> como <code>message key</code>
  (<code>kafkaTemplate.send("orders", orderId, event)</code>). El particionador determinista
  (<code>murmur2(key) % numPartitions</code>) asegura que toda la historia del pedido caiga en la
  misma partición. Además, habilita <code>enable.idempotence=true</code> (permite
  <code>max.in.flight.requests.per.connection &lt;= 5</code> preservando orden ante reintentos).</li>
  <li><strong>Escalado de consumidores:</strong> Una partición solo puede ser leída por un único hilo
  consumidor dentro de un mismo Consumer Group. Con 12 particiones y 6 pods, configurar
  <code>concurrency = 2</code> ocupa las 12 particiones (6 x 2 = 12). Añadir un séptimo pod dejaría
  hilos ociosos.</li>
  <li><strong>Rebalances sin pausas de 20 s:</strong> Sustituye el protocolo eager clásico por
  <code>CooperativeStickyAssignor</code> (rebalanceo incremental que no detiene las particiones
  que no cambian de dueño) y configura <em>Static Group Membership</em>
  (<code>group.instance.id</code> con StatefulSet o <code>session.timeout.ms</code> ajustado) para
  evitar rebalances innecesarios durante reinicios breves de pods.</li>
</ul>

<pre><code># application.yaml (Spring Boot 3.3+ / Spring Kafka)
spring:
  kafka:
    listener:
      concurrency: 2 # 6 pods x 2 hilos = 12 particiones activas
    consumer:
      properties:
        partition.assignment.strategy: &gt;
          org.apache.kafka.clients.consumer.CooperativeStickyAssignor
        session.timeout.ms: 45000
        heartbeat.interval.ms: 3000</code></pre>

<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  <strong>Nunca aumentes particiones a la ligera en tópicos con orden estricto por clave:</strong>
  cambiar el número de particiones altera el resultado del módulo hash, enviando eventos nuevos de
  un <code>orderId</code> a una partición distinta mientras aún quedan eventos viejos en la anterior.
  Sobredimensiona ligeramente al crear el tópico (p. ej., 12 o 24) y vigila <em>hot keys</em>
  (clientes masivos que saturen una sola partición).
</div>

<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Asumir que añadir más réplicas de Spring Boot que particiones aumenta el paralelismo, o introducir
  un <code>@Async</code> / thread pool propio dentro del <code>@KafkaListener</code> rompiendo tanto
  el orden por partición como la seguridad del commit de offsets.
</div>
""",
        },
        {
            "id": "sol-054",
            "q_id": "q-054",
            "num": "S54 (6.4):",
            "short_num": "S54",
            "title": "Poison Pills y manejo de errores en Spring Kafka: reintentos bloqueantes vs `@RetryableTopic` y DLT",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Una <strong>Poison Pill</strong> (mensaje corrupto o
inválido que siempre lanza excepción) paraliza una partición entera si el consumidor reintenta
indefinidamente en sitio. La solución combina tres capas defensivas en Spring Kafka:</p>

<ol>
  <li><strong>Aislar errores de deserialización:</strong> Envuelve el deserializador con
  <code>ErrorHandlingDeserializer</code> para que un JSON corrupto no rompa el <code>poll()</code>
  en bucle infinito antes de llegar al manejador de errores, sino que se envíe de inmediato al DLT.</li>
  <li><strong>Clasificar excepciones:</strong> Marca excepciones no recuperables
  (<code>DeserializationException</code>, <code>ValidationException</code>, <code>IllegalArgumentException</code>)
  para que salten los reintentos y vayan directo al <strong>Dead Letter Topic (DLT)</strong>;
  reintenta con backoff exponencial solo fallos transitorios (timeouts, 503, deadlocks).</li>
  <li><strong>Elegir estrategia de reintento según requisito de orden:</strong>
    <ul>
      <li><strong>Bloqueante (<code>DefaultErrorHandler</code>):</strong> Reintenta en memoria
      frenando la partición antes de derivar a DLT. Úsalo cuando el <strong>orden estricto</strong>
      por clave sea inviolable (p. ej., secuencia de saldo de cuenta).</li>
      <li><strong>No bloqueante (<code>@RetryableTopic</code>):</strong> Reenvía el mensaje a
      tópicos de reintento diferido (<code>orders-retry-0</code>, <code>orders-retry-1</code>,
      <code>orders-dlt</code>) liberando la partición principal para otros clientes. Acepta posible
      reordenamiento relativo entre el mensaje fallido y eventos posteriores de la misma clave.</li>
    </ul>
  </li>
</ol>

<pre><code>@RetryableTopic(
    attempts = "4",
    backoff = @Backoff(delay = 2000, multiplier = 2.0, maxDelay = 30000),
    exclude = {ValidationException.class, DeserializationException.class},
    dltStrategy = DltStrategy.FAIL_ON_ERROR
)
@KafkaListener(topics = "orders.events")
public void consume(OrderEvent event) {
  orderProcessor.process(event);
}

@DltHandler
public void handleDlt(OrderEvent event,
    @Header(KafkaHeaders.EXCEPTION_MESSAGE) String error,
    @Header(KafkaHeaders.ORIGINAL_OFFSET) long offset) {
  metrics.incrementDlt("orders.events");
  log.error("Mensaje en DLT offset={} error={}", offset, error);
}</code></pre>

<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Una DLT sin alertas ni procedimiento de reprocesamiento es un "cementerio de datos". Configura
  alertas cuando entre <strong>1 solo mensaje</strong> a la DLT, conserva cabeceras originales
  (<code>original-topic</code>, <code>exception-stacktrace</code>) y provee un endpoint operativo
  (o herramienta CLI) para reinyectar mensajes tras desplegar el fix, siempre con consumidores idempotentes.
</div>

<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Usar <code>@RetryableTopic</code> en un flujo financiero que exige orden estricto por cuenta sin
  advertir que el reintento asíncrono puede procesar un evento nuevo antes que el evento fallido
  original.
</div>
""",
        },
        {
            "id": "sol-055",
            "q_id": "q-055",
            "num": "S55 (6.5):",
            "short_num": "S55",
            "title": "Evolución de contratos en eventos: Schema Registry y modos de compatibilidad",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> En EDA los eventos son <strong>APIs públicas
asíncronas</strong> que además persisten en el log de Kafka durante días o años. Usar JSON libre
sin gobernanza convierte cualquier renombrado de campo en un incidente productivo. Incorporar un
<strong>Schema Registry</strong> (Confluent / Apicurio) con <strong>Avro</strong> o
<strong>Protobuf</strong> valida automáticamente cada nueva versión de esquema antes de publicarla,
compacta el mensaje enviando un <em>Schema ID</em> de 4 bytes y permite automatizar chequeos de
compatibilidad en el pipeline de CI/CD.</p>

<table>
  <thead>
    <tr>
      <th>Modo</th>
      <th>Qué garantiza</th>
      <th>Cambios permitidos</th>
      <th>Orden de despliegue</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>BACKWARD</strong></td>
      <td>Consumidor nuevo lee datos viejos.</td>
      <td>Eliminar campos; añadir campos <strong>con default</strong>.</td>
      <td><strong>Consumidores primero</strong>, luego productores.</td>
    </tr>
    <tr>
      <td><strong>FORWARD</strong></td>
      <td>Consumidor viejo lee datos nuevos.</td>
      <td>Añadir campos; eliminar campos opcionales con default.</td>
      <td><strong>Productores primero</strong>, luego consumidores.</td>
    </tr>
    <tr>
      <td><strong>FULL</strong></td>
      <td>Ambas direcciones simultáneamente.</td>
      <td>Solo añadir/eliminar campos opcionales con valor por defecto.</td>
      <td><strong>Cualquier orden</strong> (ideal en microservicios independientes).</td>
    </tr>
  </tbody>
</table>

<p>Para garantizar compatibilidad con todos los mensajes históricos retenidos en Kafka (y no solo con
la versión inmediatamente anterior), se recomienda activar las variantes transitivas
(<strong><code>FULL_TRANSITIVE</code></strong> o <strong><code>BACKWARD_TRANSITIVE</code></strong>).</p>

<pre><code>// Renombrar totalAmount -&gt; grossAmount (patron Expand &amp; Contract):
// Fase 1 (Expand): Avro/Protobuf anade "grossAmount" opcional con default;
//                  el productor envia ambos (totalAmount + grossAmount).
// Fase 2 (Migrate): Todos los consumidores migran a leer "grossAmount".
// Fase 3 (Contract): Se depreca "totalAmount" y se retira en v2
//                    (o se publica en topico versionado orders.created.v2).</code></pre>

<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Elige <strong>Protobuf</strong> si tu ecosistema es políglota y ya usas gRPC (excelente soporte
  de evolución por número de campo). Elige <strong>Avro</strong> si tienes fuerte integración con el
  ecosistema analítico/data lake (Spark, BigQuery, Kafka Connect). En ambos casos, desactiva
  <code>auto.register.schemas=false</code> en producción y registra esquemas solo desde CI/CD.
</div>

<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Creer que renombrar un campo en Avro/Protobuf o cambiar su tipo (de <code>int</code> a
  <code>string</code>) es compatible, o permitir que los microservicios auto-registren esquemas en
  tiempo de ejecución en producción sin revisión de contrato.
</div>
""",
        },
        {
            "id": "sol-056",
            "q_id": "q-056",
            "num": "S56 (6.6):",
            "short_num": "S56",
            "title": "Tipos de eventos en EDA: Event Notification vs ECST vs Domain Event",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Ambos extremos del debate tienen riesgos reales. La
taxonomía de Martin Fowler ayuda a diseñar el contrato con criterio en lugar de enviar payloads
mínimos ciegos o volcados gigantes de toda la base de datos:</p>

<table>
  <thead>
    <tr>
      <th>Tipo de Evento</th>
      <th>Contenido del payload</th>
      <th>Ventaja clave</th>
      <th>Riesgo principal</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Event Notification</strong></td>
      <td>Mínimo: <code>customerId</code> + tipo de cambio.</td>
      <td>Sin fuga de PII ni acoplamiento de esquema; estado siempre fresco al consultar.</td>
      <td>Genera <em>callback storms</em> (10 consumidores llamando vía REST al origen simultáneamente).</td>
    </tr>
    <tr>
      <td><strong>ECST</strong> (State Transfer)</td>
      <td>Snapshot de los atributos relevantes del agregado.</td>
      <td>Autonomía total del consumidor (mantiene copia local sin llamadas síncronas).</td>
      <td>Payloads pesados, dispersión de PII/GDPR y consistencia eventual.</td>
    </tr>
    <tr>
      <td><strong>Domain Event</strong></td>
      <td>Hecho semántico específico + delta necesario (<code>CustomerAddressChanged</code>).</td>
      <td>Expresa intención de negocio clara; evita que los consumidores adivinen qué cambió.</td>
      <td>Requiere buen modelado DDD y disciplina para no degradar en eventos CRUD.</td>
    </tr>
  </tbody>
</table>

<pre><code>// Enfoque hibrido: Domain Event rico y acotado (evitar CRUD generico)
{
  "eventId": "evt-9f31c8",
  "eventType": "CustomerShippingAddressChanged",
  "occurredAt": "2026-05-12T10:15:00Z",
  "aggregateId": "cust-123",
  "payload": {
    "country": "ES",
    "postalCode": "28001",
    "addressRef": "/api/v1/customers/cust-123/addresses/addr-9"
  }
}</code></pre>

<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Evita eventos anémicos tipo <code>CustomerUpdated</code> que obligan al consumidor a inferir qué
  cambió. Usa <strong>Domain Events específicos</strong> enriquecidos con los campos estables de
  mayor uso (ECST acotado), y mantén fuera del broker datos sensibles o muy voluminosos (PII fiscal,
  documentos) exponiéndolos bajo demanda con autorización estricta (Event Notification).
</div>

<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Publicar la entidad JPA completa serializada como evento ECST: expone tu modelo interno de base de
  datos, filtra datos personales regulados a consumidores que no los necesitan y acopla cada cambio
  de tabla a toda la empresa.
</div>
""",
        },
        {
            "id": "sol-057",
            "q_id": "q-057",
            "num": "S57 (6.7):",
            "short_num": "S57",
            "title": "Event Sourcing + CQRS: cuándo aporta valor real y cuándo es sobreingeniería",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Aplicar <strong>Event Sourcing</strong> de forma
universal a perfiles de usuario y catálogos CRUD es un caso de libro de <strong>sobreingeniería</strong>.
En Event Sourcing el estado actual no se sobrescribe en una tabla, sino que se reconstruye aplicando
secuencialmente todos los eventos inmutables del <em>Event Store</em>. Eso multiplica la complejidad
del ciclo de vida de datos y solo se justifica cuando el <strong>historial de transiciones es un
requisito central del negocio</strong>.</p>

<ul>
  <li><strong>Dónde SÍ aporta valor (Ledger contable regulado):</strong> Auditoría inmutable
  criptográficamente verificable, reconstrucción exacta del saldo en cualquier fecha pasada
  (<em>time-travel queries</em>), depuración forense de disputas y creación de nuevas proyecciones
  financieras retroactivas.</li>
  <li><strong>Dónde NO usarlo (Perfiles de usuario y Catálogo CRUD):</strong> Operaciones simples de
  actualización donde el estado actual es suficiente; basta persistencia relacional + tabla de
  auditoría ligera o publicación de Domain Events vía Outbox.</li>
</ul>

<p><strong>Costes operativos reales que debes planificar si adoptas Event Sourcing:</strong></p>
<ul>
  <li><strong>Snapshots:</strong> Agregados con miles de eventos (p. ej., una cuenta bancaria activa
  durante años) degradan la hidratación si no se guardan snapshots periódicos cada N eventos.</li>
  <li><strong>Upcasting / Evolución inmutable:</strong> Los eventos históricos nunca se modifican;
  el código debe transformar versiones antiguas (<code>v1 -&gt; v2</code>) al leerlos para siempre.</li>
  <li><strong>GDPR / Derecho al olvido:</strong> No puedes hacer <code>DELETE</code> fácil en un log
  inmutable; exige técnicas como <em>Crypto-Shredding</em> (cifrar PII con clave por usuario y
  destruir la clave).</li>
  <li><strong>Consistencia eventual en lecturas (CQRS):</strong> El usuario puede escribir un comando
  y no ver el cambio en la consulta inmediatamente si la proyección va rezagada.</li>
</ul>

<pre><code>// Flujo Event Sourcing (solo para el subdominio Ledger):
Command (PostEntry) -&gt; Load Snapshot(v100) + Events(v101..v115)
                    -&gt; Validate Invariants (saldo, moneda, idempotencia)
                    -&gt; Append Event v116 (expectedVersion=115)
                    -&gt; Async Projector -&gt; Read Model (BalanceView)</code></pre>

<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Recuerda desacoplar los tres conceptos: puedes publicar <strong>Domain Events</strong> sin CQRS,
  y puedes usar <strong>CQRS</strong> (modelos separados de lectura/escritura sobre PostgreSQL +
  OpenSearch) sin adoptar Event Sourcing. Reserva Event Sourcing para el 5–10% de subdominios de
  núcleo donde la trazabilidad temporal sea irremplazable.
</div>

<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Confundir "usar Kafka como bus de eventos entre microservicios" con Event Sourcing, o proponer
  Kafka con retención por defecto (7 días) como Event Store sin control de concurrencia optimista
  por <code>expectedVersion</code> del agregado.
</div>
""",
        },
        {
            "id": "sol-058",
            "q_id": "q-058",
            "num": "S58 (6.8):",
            "short_num": "S58",
            "title": "Spring Cloud Stream (modelo funcional) vs Spring Kafka nativo",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> El argumento de "cambiar Kafka por RabbitMQ mañana sin
tocar código" rara vez se cumple en la práctica. Aunque <strong>Spring Cloud Stream</strong> abstrae
el envío/recepción mediante interfaces funcionales de Java (<code>Function</code>,
<code>Consumer</code>, <code>Supplier</code>), las semánticas profundas del broker (particiones,
claves de particionamiento, compactación, transacciones, DLQs y rebalances frente a exchanges AMQP)
siempre terminan filtrándose en la configuración y en el diseño del dominio.</p>

<table>
  <thead>
    <tr>
      <th>Criterio</th>
      <th>Spring Cloud Stream (Funcional)</th>
      <th>Spring Kafka Nativo</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Ergonomía y testing</strong></td>
      <td>Excelente: lógica pura en <code>Function&lt;I, O&gt;</code>, fácil de probar sin broker y soporta composición de funciones.</td>
      <td>Más acoplado a anotaciones <code>@KafkaListener</code>, pero muy claro y directo.</td>
    </tr>
    <tr>
      <td><strong>Control fino de Kafka</strong></td>
      <td>Limitado o requiere escapar hacia propiedades específicas del binder (<code>spring.cloud.stream.kafka.binder.*</code>).</td>
      <td>Total: batch listeners, <code>Acknowledgment</code> manual, <code>@RetryableTopic</code>, seek/assign, Kafka Transactions.</td>
    </tr>
    <tr>
      <td><strong>Curva de depuración</strong></td>
      <td>Capa extra de Spring Integration / canales que complica stacktraces y tuning avanzado.</td>
      <td>Menor abstracción; mapeo casi 1:1 con el cliente oficial de Apache Kafka.</td>
    </tr>
  </tbody>
</table>

<pre><code>// Modelo funcional limpio en Spring Cloud Stream (transformacion simple)
@Bean
public Function&lt;OrderCreatedEvent, InvoiceRequestedEvent&gt; orderToInvoice() {
  return order -&gt; new InvoiceRequestedEvent(
      order.orderId(), order.customerId(), order.total());
}
// En application.yaml se enlazan orderToInvoice-in-0 y orderToInvoice-out-0</code></pre>

<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Si tu empresa ha apostado estratégicamente por <strong>Apache Kafka</strong> como estándar y
  necesita alto rendimiento, control estricto de commits, procesamiento por lotes y manejo avanzado
  de errores (<code>@RetryableTopic</code>), elige <strong>Spring Kafka nativo</strong>. Adopta
  <strong>Spring Cloud Stream</strong> cuando construyas pipelines de micro-transformaciones
  sencillas, trabajes activamente con múltiples brokers (p. ej., Kafka + RabbitMQ + Pub/Sub en la
  misma plataforma) o quieras estandarizar plantillas de microservicios con mínima configuración.
</div>

<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Justificar Spring Cloud Stream únicamente por "independencia de proveedor" cuando el equipo ya
  depende de KTables, compactación de tópicos, Schema Registry y cabeceras específicas de Kafka.
</div>
""",
        },
        {
            "id": "sol-059",
            "q_id": "q-059",
            "num": "S59 (6.9):",
            "short_num": "S59",
            "title": "Backpressure, `max.poll.records`, `max.poll.interval.ms` y gestión de Consumer Lag en Spring Kafka",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> El colapso ocurre por pura aritmética del bucle
<code>poll()</code>. En Kafka existen dos temporizadores independientes: el hilo en segundo plano
de <strong>heartbeats</strong> (<code>session.timeout.ms</code> / <code>heartbeat.interval.ms</code>,
que verifica si el proceso sigue vivo) y el límite de progreso de procesamiento
(<strong><code>max.poll.interval.ms</code></strong>, tiempo máximo entre dos invocaciones sucesivas
a <code>poll()</code>). Con <code>max.poll.records=500</code> y 400 ms por mensaje, un lote tarda
200 s; en Black Friday basta que el servicio externo suba a 650 ms para tardar <strong>325 s &gt;
300 s</strong>. El broker expulsa al consumidor, dispara un rebalanceo masivo, falla el commit del
offset (<code>CommitFailedException</code>) y otro pod reprocesa los mismos 500 mensajes repitiendo
el bucle indefinidamente.</p>

<p><strong>Plan de mitigación y control de backpressure en Spring Kafka:</strong></p>
<ul>
  <li><strong>Ajuste inmediato del tamaño de lote:</strong> Reduce drásticamente
  <code>max.poll.records</code> (p. ej., de 500 a <strong>20–50</strong>) para que el tiempo peor
  caso del lote quede muy por debajo de <code>max.poll.interval.ms</code> (regla:
  <code>max.poll.records * timeout_por_msg * 3 &lt; max.poll.interval.ms</code>).</li>
  <li><strong>Acelerar el procesamiento por lote:</strong> Usa <em>Batch Listener</em>
  (<code>batch-listener: true</code>) para hacer <code>INSERT/UPDATE</code> en bulk en BD en vez de
  500 round-trips individuales, y aplica timeouts estrictos al servicio externo.</li>
  <li><strong>Backpressure explícito:</strong> Si el downstream está saturado (Circuit Breaker
  abierto en Resilience4j), invoca <code>registry.getListenerContainer(id).pause()</code> y
  <code>resume()</code> al recuperarse; el contenedor sigue llamando a <code>poll()</code> sin
  entregar registros, manteniendo viva la membresía sin rebalances.</li>
  <li><strong>Autoscaling guiado por lag:</strong> Configura <strong>KEDA</strong> en Kubernetes
  escalando pods según el Consumer Lag hasta el límite de particiones disponibles.</li>
</ul>

<pre><code># Tuning seguro para consumidor con I/O externo (~400 ms/msg, timeout 2 s)
spring:
  kafka:
    consumer:
      max-poll-records: 25 # 25 x 2s peor caso = 50s &lt;&lt; 300s
      properties:
        max.poll.interval.ms: 300000
        session.timeout.ms: 45000
    listener:
      ack-mode: BATCH</code></pre>

<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Aumentar <code>max.poll.interval.ms</code> a valores gigantes (30 minutos) es un parche peligroso
  porque retrasa la detección de consumidores bloqueados de verdad. Siempre es preferible
  <strong>reducir <code>max.poll.records</code></strong>, optimizar I/O con batching y usar
  <code>pause()</code>/<code>resume()</code> integrado con el Circuit Breaker.
</div>

<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Confundir <code>session.timeout.ms</code> con <code>max.poll.interval.ms</code> o lanzar hilos
  asíncronos sin control desde el listener devolviendo inmediatamente el control a
  <code>poll()</code>, lo que provoca commits de offsets antes de terminar el procesamiento y pérdida
  de datos ante un reinicio.
</div>
""",
        },
        {
            "id": "sol-060",
            "q_id": "q-060",
            "num": "S60 (6.10):",
            "short_num": "S60",
            "title": "Patrón Claim Check para payloads pesados en Kafka y RabbitMQ",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Subir <code>message.max.bytes</code> a 50 MB y enviar
PDFs/imágenes en Base64 (que además infla el tamaño un +33%) a través de Kafka o RabbitMQ es un
antipatrón grave. Los brokers están optimizados para flujos de mensajes pequeños (unos pocos KB):
payloads de decenas de MB provocan picos de GC y OOM en productores/consumidores, degradan la
replicación ISR entre brokers, bloquean mensajes pequeños detrás de transferencias lentas
(<em>head-of-line blocking</em>) y disparan costes de almacenamiento en los discos rápidos del clúster.</p>

<p>La solución estándar es el patrón <strong>Claim Check</strong>: el binario pesado se almacena en
<strong>Object Storage</strong> (Amazon S3, Google Cloud Storage o Azure Blob) y por Kafka/RabbitMQ
solo viaja una referencia ligera ("el ticket de guardarropa"):</p>

<pre><code>[Onboarding Service]
   | 1) PUT s3://kyc-vault/2026/05/exp-901.pdf (SSE-KMS + SHA-256)
   v
[Object Storage (S3/GCS)] &lt;--- 3) GET bajo demanda (IAM minimo) ---+
   |                                                               |
   | 2) Evento ligero (~400 bytes) en Kafka                        |
   v                                                               |
{                                                                  |
  "eventId": "evt-771", "caseId": "exp-901",                       |
  "bucket": "kyc-vault", "objectKey": "2026/05/exp-901.pdf",       |
  "sha256": "a94a8fe5...", "contentType": "application/pdf",       |
  "sizeBytes": 14820412                                            |
} ---&gt; [OCR Service] / [Antifraude] / [Archivo Legal] -------------+</code></pre>

<ul>
  <li><strong>Integridad y seguridad:</strong> Incluye siempre el hash <code>sha256</code> y el
  <code>contentType</code> en el evento para validar integridad al descargar. Usa cifrado en reposo
  (SSE-KMS) y permisos IAM estrictos por bucket/prefijo (evita meter URLs prefirmadas de larga
  duración dentro de eventos retenidos semanas en Kafka).</li>
  <li><strong>Ciclo de vida y limpieza:</strong> Sube primero el objeto a S3/GCS y, solo si el PUT
  tiene éxito, guarda/publica el evento vía Outbox. Configura políticas de <em>Lifecycle</em> en el
  bucket (transición a Glacier/Archive o expiración automática) para eliminar objetos huérfanos si
  falla la transacción posterior.</li>
</ul>

<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Establece un umbral corporativo claro (p. ej., <strong>&gt; 256 KB o &gt; 512 KB</strong>) a partir
  del cual es obligatorio usar Claim Check. Si los tres consumidores necesitan leer el archivo, el
  coste de tres lecturas en S3/GCS es mínimo frente a multiplicar tráfico de replicación interna en
  Kafka; además, <em>Archivo Legal</em> puede incluso evitar descargar y solo copiar metadatos o
  aplicar retención WORM directamente en el bucket.
</div>

<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Incluir credenciales temporales o presigned URLs en el mensaje de Kafka (expiran antes de un
  replay o DLT, o filtran acceso a cualquier consumidor del tópico) y olvidar definir políticas de
  expiración para blobs huérfanos cuando falla la publicación del evento.
</div>
""",
        },
    ],
}

MODULES_DISTRIBUTED = [MODULE_MICROSERVICES, MODULE_EVENT_DRIVEN]
