# =============================================================================
# scripts/modules_core_arch.py
# Módulos 1 y 2: Spring Core, IoC y Patrones Internos (P01-P10) y
# Arquitectura Limpia, Hexagonal, DDD y Modulith (P11-P20).
# =============================================================================

MODULE_CORE_IOC = {
    "id": "core-ioc",
    "num": "1",
    "name": "Spring Core, IoC y Patrones Internos",
    "tag": "P01–P10 · Core & Patterns",
    "description": (
        "Domina la arquitectura interna del contenedor IoC de Spring: ciclo de vida de Beans, "
        "generación de proxies, autoconfiguración, patrones GoF embebidos y compilación AOT. "
        "Estas preguntas evalúan si realmente comprendes qué ocurre bajo el capó al arrancar y "
        "operar una aplicación Spring Boot 3.x en producción."
    ),
    "questions": [
        {
            "id": "q-001",
            "sol_id": "sol-001",
            "num": "P01 (1.1):",
            "short_num": "P01",
            "title": "Ciclo de vida de un Bean y puntos de extensión del contenedor",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "En una plataforma financiera con Spring Boot 3.3, necesitas: (1) alterar dinámicamente "
                "definiciones de beans antes de instanciarlos según metadatos corporativos, (2) envolver "
                "ciertos beans con un proxy de auditoría tras inicializarlos y (3) abrir consumidores de "
                "mensajería únicamente cuando todo el contexto esté sano y cerrarlos de forma ordenada en "
                "graceful shutdown. ¿En qué fase exacta del ciclo de vida actúas en cada caso?"
            ),
            "focus_points": [
                "Orden completo de fases: BeanDefinition, BeanFactoryPostProcessor, instanciación, inyección, Aware, BeanPostProcessor (before/after), @PostConstruct y destrucción.",
                "Diferencia crítica entre BeanFactoryPostProcessor (opera sobre metadatos) y BeanPostProcessor (opera sobre instancias reales y crea proxies).",
                "Uso de SmartLifecycle (fases, autoStartup y callback de stop) para arranques y apagados ordenados.",
            ],
            "interviewer_signal": (
                "Evalúa si distingues la fase de metadatos de la fase de instancias y si conoces "
                "SmartLifecycle frente a abusar de @PostConstruct para tareas pesadas o con estado."
            ),
        },
        {
            "id": "q-002",
            "sol_id": "sol-002",
            "num": "P02 (1.2):",
            "short_num": "P02",
            "title": "Proxies JDK vs CGLIB y el problema de self-invocation",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "Un servicio de pagos tiene un método público <code>processBatch()</code> que invoca "
                "internamente a <code>this.chargeItem()</code> anotado con "
                "<code>@Transactional(propagation = REQUIRES_NEW)</code> y <code>@Cacheable</code>. "
                "En producción descubres que nunca se crea una nueva transacción ni se usa la caché. "
                "¿Por qué ocurre esto en Spring AOP y cuál es la solución arquitectónica correcta?"
            ),
            "focus_points": [
                "Cómo decide Spring Boot 3 entre proxy CGLIB (por defecto desde Spring Boot 2+) y JDK Dynamic Proxy.",
                "Por qué las llamadas sobre <code>this</code> evitan el proxy interceptor (self-invocation) y qué limitaciones tienen métodos private o final con CGLIB.",
                "Alternativas de diseño: extraer un colaborador (recomendado), evitar la auto-inyección salvo último recurso, o valorar AspectJ weaving.",
            ],
            "interviewer_signal": (
                "Comprueba si entiendes el mecanismo real de intercepción basada en proxies y si prefieres "
                "refactorizar responsabilidades antes que aplicar parches frágiles como AopContext.currentProxy()."
            ),
        },
        {
            "id": "q-003",
            "sol_id": "sol-003",
            "num": "P03 (1.3):",
            "short_num": "P03",
            "title": "Internals de Auto-Configuration y diseño de un Starter corporativo",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Debes liderar la creación de un starter interno (<code>acme-audit-spring-boot-starter</code>) "
                "que será adoptado por 40 microservicios Spring Boot 3.x. Debe autoconfigurar un cliente "
                "de auditoría solo si existe cierta librería en classpath, permitir sobreescribir el bean "
                "sin conflictos y exponer configuración tipada. ¿Cómo funciona la autoconfiguración y cómo "
                "estructurarías este starter?"
            ),
            "focus_points": [
                "Mecanismo de @EnableAutoConfiguration y descubrimiento vía META-INF/spring/org.springframework.boot.autoconfigure.AutoConfiguration.imports en Spring Boot 3.",
                "Uso disciplinado de @AutoConfiguration, ordenación (after/before) y condiciones (@ConditionalOnClass, @ConditionalOnMissingBean, @ConditionalOnProperty).",
                "Separación en módulos starter vs autoconfigure, naming convention y prevención de @ComponentScan accidental.",
            ],
            "interviewer_signal": (
                "Mide experiencia real en Platform Engineering: saber diseñar librerías no invasivas, "
                "fáciles de sobreescribir y compatibles con el modelo moderno de Spring Boot 3 (sin spring.factories)."
            ),
        },
        {
            "id": "q-004",
            "sol_id": "sol-004",
            "num": "P04 (1.4):",
            "short_num": "P04",
            "title": "Bean Scopes e inyección de Prototype/Request dentro de Singleton",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "Un desarrollador inyectó un bean <code>@Scope(\"prototype\")</code> con estado mutable "
                "(un acumulador de contexto de cálculo) y un bean <code>@RequestScope</code> dentro de un "
                "<code>@Service</code> singleton. En pruebas de carga aparecen fugas de datos entre "
                "clientes concurrentes y comportamientos erráticos. ¿Qué ha sucedido y cómo lo resuelves?"
            ),
            "focus_points": [
                "Comportamiento de los scopes singleton, prototype, request y session en el contenedor IoC.",
                "Por qué un prototype inyectado directamente en un singleton se resuelve una sola vez y queda capturado durante toda la vida del singleton.",
                "Soluciones limpias: ObjectProvider&lt;T&gt;, Scoped Proxy (ScopedProxyMode.TARGET_CLASS), @Lookup y preferir diseño stateless cuando sea posible.",
            ],
            "interviewer_signal": (
                "Verifica dominio de concurrencia en beans singleton y criterio para elegir entre "
                "ObjectProvider, scoped proxy o eliminar el estado mutable del bean."
            ),
        },
        {
            "id": "q-005",
            "sol_id": "sol-005",
            "num": "P05 (1.5):",
            "short_num": "P05",
            "title": "Patrones GoF en Spring Framework y Strategy con inyección de colecciones",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "Un equipo tiene un bloque <code>switch</code> de 200 líneas para calcular comisiones según "
                "el método de pago (tarjeta, transferencia, Bizum, SEPA). Te piden explicar qué patrones "
                "GoF utiliza Spring internamente y cómo aprovechar la inyección de colecciones de Spring "
                "para reemplazar ese condicional por un diseño extensible cumpliendo Open/Closed."
            ),
            "focus_points": [
                "Patrones GoF clave dentro de Spring: Proxy (AOP/Tx), Factory (BeanFactory/FactoryBean), Template Method (JdbcTemplate/RestClient), Strategy (Resource/HandlerMapping), Observer (ApplicationEvent) y Decorator.",
                "Implementación de Strategy Pattern inyectando List&lt;Strategy&gt; o Map&lt;String, Strategy&gt;.",
                "Prevención de acoplamiento al nombre del bean y validación de unicidad en arranque.",
            ],
            "interviewer_signal": (
                "Evalúa madurez en diseño orientado a objetos y capacidad de convertir mecanismos nativos "
                "de Spring en arquitecturas limpias y mantenibles."
            ),
        },
        {
            "id": "q-006",
            "sol_id": "sol-006",
            "num": "P06 (1.6):",
            "short_num": "P06",
            "title": "Constructor Injection vs Field Injection vs Setter Injection",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "En una revisión de estándares de arquitectura propones prohibir <code>@Autowired</code> en "
                "campos mediante una regla de ArchUnit/SonarQube. Parte del equipo protesta alegando que "
                "es más verboso. ¿Qué argumentos técnicos de peso presentas para defender Constructor "
                "Injection como estándar obligatorio y cuándo aceptarías Setter Injection?"
            ),
            "focus_points": [
                "Inmutabilidad (campos final), estado siempre válido tras instanciación y eliminación de NullPointerException en tests unitarios puros.",
                "Visibilidad inmediata de code smells (clases con 8+ dependencias que violan SRP).",
                "Detección temprana de dependencias circulares y casos legítimos de dependencias opcionales (ObjectProvider o setter).",
            ],
            "interviewer_signal": (
                "Mide si tus estándares arquitectónicos se basan en fundamentos técnicos sólidos "
                "(testabilidad, SRP, seguridad de hilos) y no en dogmas."
            ),
        },
        {
            "id": "q-007",
            "sol_id": "sol-007",
            "num": "P07 (1.7):",
            "short_num": "P07",
            "title": "Dependencias circulares en Spring Boot 3 y refactorización arquitectónica",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Tras migrar un servicio crítico a Spring Boot 3, la aplicación falla al arrancar con "
                "<code>BeanCurrentlyInCreationException</code> porque <code>OrderService</code> y "
                "<code>BillingService</code> se referencian mutuamente. Un compañero propone activar "
                "<code>spring.main.allow-circular-references=true</code> o poner <code>@Lazy</code>. "
                "¿Por qué rechazarías esos atajos y cómo lo refactorizas?"
            ),
            "focus_points": [
                "Por qué Spring Boot 2.6+/3 deshabilita referencias circulares por defecto (ciclo de vida frágil y alto acoplamiento).",
                "Riesgos reales de @Lazy (oculta deuda técnica y retrasa fallos a tiempo de ejecución).",
                "Tres estrategias de refactorización: extracción de un tercer servicio/política, inversión de dependencias (interfaz) y desacoplamiento por eventos de dominio.",
            ],
            "interviewer_signal": (
                "Comprueba si ves una dependencia circular como un síntoma de mal reparto de "
                "responsabilidades y no como un problema de configuración de Spring."
            ),
        },
        {
            "id": "q-008",
            "sol_id": "sol-008",
            "num": "P08 (1.8):",
            "short_num": "P08",
            "title": "Configuración tipada con @ConfigurationProperties, validación y PropertySources",
            "level_label": "Senior",
            "level_class": "senior",
            "scenario": (
                "Un microservicio tiene decenas de <code>@Value(\"${...}\")</code> repartidos por 15 clases; "
                "al desplegar en producción con un typo en una variable de entorno, el error solo explota "
                "dos horas después al ejecutarse un flujo poco frecuente. ¿Cómo rediseñas la gestión de "
                "configuración con Spring Boot 3 y Java 21, y cómo funciona la precedencia de fuentes?"
            ),
            "focus_points": [
                "Inmutabilidad y tipado fuerte con @ConfigurationProperties sobre Java record + @Validated (fail-fast al arrancar).",
                "Relaxed binding, metadatos para IDE (configuration-processor) y agrupamiento cohesivo frente a @Value disperso.",
                "Jerarquía de precedencia de PropertySources (argumentos CLI, variables de entorno, ConfigMaps, perfiles, defaults).",
            ],
            "interviewer_signal": (
                "Evalúa prácticas de configuración fail-fast orientadas a Cloud Native (12-Factor App) y "
                "comprensión exacta del orden de sobreescritura de propiedades."
            ),
        },
        {
            "id": "q-009",
            "sol_id": "sol-009",
            "num": "P09 (1.9):",
            "short_num": "P09",
            "title": "Spring AOP vs AspectJ Weaving: límites, rendimiento y casos de uso",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Tu equipo propone usar Spring AOP para implementar trazabilidad de auditoría, control "
                "de idempotencia y además interceptar constructores de entidades JPA y métodos privados "
                "en un motor de cálculo de baja latencia (50k req/s). ¿Qué parte es viable con Spring AOP, "
                "dónde necesitas AspectJ (CTW/LTW) y dónde directamente evitarías AOP?"
            ),
            "focus_points": [
                "Límites estructurales de Spring AOP: solo beans gestionados por Spring, solo ejecución de métodos públicos/no-final, sin interceptación de campos ni constructores.",
                "Diferencias operativas con AspectJ Compile-Time Weaving (CTW) y Load-Time Weaving (LTW).",
                "Criterio arquitectónico: separar cross-cutting concerns válidos (métricas, seguridad, auditoría) de lógica de negocio oculta («magia» difícil de depurar).",
            ],
            "interviewer_signal": (
                "Busca pragmatismo: saber cuándo un aspecto simplifica código transversal y cuándo el "
                "flujo implícito destruye la legibilidad o el rendimiento."
            ),
        },
        {
            "id": "q-010",
            "sol_id": "sol-010",
            "num": "P10 (1.10):",
            "short_num": "P10",
            "title": "Spring AOT y GraalVM Native Image: trade-offs frente a JVM JIT",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "El CTO sugiere compilar los 30 microservicios Spring Boot 3.3 de la empresa a GraalVM "
                "Native Image «para ahorrar factura cloud y arrancar en milisegundos». Como Principal "
                "Architect debes preparar una recomendación técnica basada en evidencia: ¿para qué cargas "
                "de trabajo merece la pena, qué sacrificas respecto a JVM JIT y qué restricciones técnicas implica?"
            ),
            "focus_points": [
                "Cómo Spring AOT mueve la resolución de beans, condiciones y generación de proxies a tiempo de compilación.",
                "Trade-offs medibles: cold start (&lt;100 ms) y menor RSS en Native vs mayor peak throughput, GC avanzado (ZGC/G1) y optimización PGO/JIT en JVM tradicional (y alternativas como CRaC / CDS).",
                "Restricciones del closed-world assumption: reflexión dinámica, proxies JDK, recursos y RuntimeHints.",
            ],
            "interviewer_signal": (
                "Distingue a un Staff/Principal Architect: evita modas tecnológicas, evalúa coste de "
                "build/CI, perfil de tráfico y compara alternativas como AppCDS o Project Leyden/CRaC."
            ),
        },
    ],
    "solutions": [
        {
            "id": "sol-001",
            "q_id": "q-001",
            "num": "S01 (1.1):",
            "short_num": "S01",
            "title": "Ciclo de vida de un Bean y puntos de extensión del contenedor",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> El contenedor IoC de Spring separa estrictamente la fase de <strong>metadatos</strong> (definición de beans) de la fase de <strong>instanciación e inicialización</strong>, y añade una capa de <strong>gestión de ciclo de vida del contexto</strong> para arranques y paradas coordinadas. Cada uno de los tres requisitos del escenario encaja en un punto de extensión distinto:</p>
<table>
  <thead>
    <tr><th>Requisito</th><th>Punto de Extensión</th><th>Momento exacto de ejecución</th></tr>
  </thead>
  <tbody>
    <tr><td>1. Alterar metadatos antes de crear instancias</td><td><code>BeanFactoryPostProcessor</code> / <code>BeanDefinitionRegistryPostProcessor</code></td><td>Tras cargar todos los <code>BeanDefinition</code>, antes de instanciar cualquier bean regular.</td></tr>
    <tr><td>2. Envolver beans con proxy de auditoría</td><td><code>BeanPostProcessor.postProcessAfterInitialization()</code></td><td>Tras inyección de dependencias y <code>@PostConstruct</code>; aquí actúa <code>AbstractAutoProxyCreator</code>.</td></tr>
    <tr><td>3. Arrancar/parar consumidores ordenadamente</td><td><code>SmartLifecycle</code> (<code>getPhase()</code>, <code>start()</code>, <code>stop(Runnable)</code>)</td><td><code>start()</code> tras estar listos todos los singletons; <code>stop()</code> al recibir SIGTERM antes de destruir beans.</td></tr>
  </tbody>
</table>
<ul>
  <li><strong>Secuencia resumida de una instancia:</strong> Instanciación (constructor) &rarr; Populate properties (DI) &rarr; Interfaces <code>*Aware</code> (<code>BeanNameAware</code>, <code>ApplicationContextAware</code>) &rarr; <code>BPP.postProcessBeforeInitialization</code> &rarr; <code>@PostConstruct</code> / <code>InitializingBean.afterPropertiesSet</code> / <code>initMethod</code> &rarr; <code>BPP.postProcessAfterInitialization</code> (proxying) &rarr; Bean listo &rarr; <code>SmartLifecycle.stop()</code> &rarr; <code>@PreDestroy</code> / <code>DisposableBean</code>.</li>
</ul>
<pre><code>@Component
public class AuditConsumerLifecycle implements SmartLifecycle {
  private volatile boolean running = false;

  @Override
  public void start() {
    // Abrir canales tras validar todo el ApplicationContext
    running = true;
  }

  @Override
  public void stop(Runnable callback) {
    // Drenar mensajes en vuelo antes de cerrar pools
    running = false;
    callback.run();
  }

  @Override public boolean isRunning() { return running; }
  @Override public int getPhase() { return Integer.MAX_VALUE - 100; }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  <code>@PostConstruct</code> debe reservarse para validaciones ligeras o inicialización local sin red. Abrir consumidores Kafka/RabbitMQ o lanzar hilos en <code>@PostConstruct</code> puede procesar tráfico antes de que otros beans o la capa HTTP estén listos; <code>SmartLifecycle</code> controla el orden mediante <code>getPhase()</code> (fases menores arrancan primero y paran al final).
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Llamar a <code>beanFactory.getBean(...)</code> dentro de un <code>BeanFactoryPostProcessor</code> provoca <strong>instanciación prematura</strong>, saltándose los <code>BeanPostProcessor</code> (incluidos <code>@Transactional</code> y <code>@Async</code>) para ese bean y generando fallos silenciosos muy difíciles de diagnosticar.
</div>
""",
        },
        {
            "id": "sol-002",
            "q_id": "q-002",
            "num": "S02 (1.2):",
            "short_num": "S02",
            "title": "Proxies JDK vs CGLIB y el problema de self-invocation",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Spring AOP funciona envolviendo el bean real (<em>target</em>) dentro de un objeto <strong>proxy</strong> generado en runtime. Cuando un cliente externo llama a <code>proxy.chargeItem()</code>, la invocación atraviesa la cadena de interceptores (<code>TransactionInterceptor</code>, <code>CacheInterceptor</code>). Sin embargo, cuando <code>processBatch()</code> llama internamente a <code>this.chargeItem()</code>, la referencia <code>this</code> apunta al objeto real, <strong>bypasseando completamente el proxy</strong>.</p>
<table>
  <thead>
    <tr><th>Mecanismo</th><th>Cómo funciona</th><th>Restricciones clave</th></tr>
  </thead>
  <tbody>
    <tr><td><strong>CGLIB (Default en Spring Boot 3)</strong></td><td>Genera una subclase dinámica del bean en runtime (<code>proxyTargetClass=true</code>).</td><td>No puede interceptar clases <code>final</code>, métodos <code>final</code> ni métodos <code>private</code>.</td></tr>
    <tr><td><strong>JDK Dynamic Proxy</strong></td><td>Implementa las interfaces Java del bean vía <code>java.lang.reflect.Proxy</code>.</td><td>Solo intercepta métodos declarados en interfaces; falla si inyectas por clase concreta.</td></tr>
  </tbody>
</table>
<p><strong>Solución arquitectónica recomendada:</strong> Extraer el método con distinta frontera transaccional/caché a un colaborador dedicado (<code>PaymentItemProcessor</code>). Esto respeta el Principio de Responsabilidad Única (SRP) y hace explícita la frontera transaccional.</p>
<pre><code>@Service
public class PaymentBatchService {
  private final PaymentItemProcessor itemProcessor;

  public PaymentBatchService(PaymentItemProcessor itemProcessor) {
    this.itemProcessor = itemProcessor;
  }

  public void processBatch(List&lt;PaymentItem&gt; items) {
    items.forEach(itemProcessor::chargeItem); // Pasa por el proxy
  }
}

@Service
public class PaymentItemProcessor {
  @Transactional(propagation = Propagation.REQUIRES_NEW)
  @Cacheable(cacheNames = "charges", key = "#item.id()")
  public ChargeResult chargeItem(PaymentItem item) {
    return executeCharge(item);
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Extraer una clase dedicada es la solución más limpia y testeable. Solo si necesitas control programático granular dentro del mismo método (por ejemplo, bucles con transacciones cortas), usa <code>TransactionTemplate</code> en lugar de <code>@Transactional</code>. Si el requisito exige interceptar self-invocation sin extraer clases, se debe evaluar AspectJ weaving (CTW/LTW).
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Proponer <code>((PaymentBatchService) AopContext.currentProxy()).chargeItem()</code> o auto-inyectarse con <code>@Lazy</code> como primera opción es un antipatrón: acopla el código de dominio a detalles internos del framework y enmascara una mala cohesión del servicio.
</div>
""",
        },
        {
            "id": "sol-003",
            "q_id": "q-003",
            "num": "S03 (1.3):",
            "short_num": "S03",
            "title": "Internals de Auto-Configuration y diseño de un Starter corporativo",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> En Spring Boot 3.x, <code>@SpringBootApplication</code> incluye <code>@EnableAutoConfiguration</code>, que utiliza <code>AutoConfigurationImportSelector</code> para leer los archivos <code>META-INF/spring/org.springframework.boot.autoconfigure.AutoConfiguration.imports</code> presentes en todos los JARs del classpath (reemplazando al obsoleto <code>spring.factories</code>). Cada clase listada se evalúa de forma perezosa mediante sus anotaciones <code>@ConditionalOn*</code> después de cargar los beans definidos por el usuario.</p>
<ul>
  <li><strong>Separación modular recomendada:</strong> Divide el proyecto en dos artefactos: <code>acme-audit-spring-boot-autoconfigure</code> (contiene <code>@AutoConfiguration</code>, propiedades y lógica) y <code>acme-audit-spring-boot-starter</code> (POM/Gradle agregador sin código que trae el módulo autoconfigure y las dependencias necesarias).</li>
  <li><strong>Convención de nombres oficial:</strong> Los starters de terceros/corporativos deben nombrarse <code>&lt;nombre&gt;-spring-boot-starter</code>, nunca <code>spring-boot-starter-&lt;nombre&gt;</code> (reservado al equipo oficial de Spring).</li>
  <li><strong>Diseño no invasivo:</strong> Usa <code>@AutoConfiguration(after = ...)</code>, habilita propiedades tipadas con <code>@EnableConfigurationProperties</code>, y protege todos los beans por defecto con <code>@ConditionalOnMissingBean</code> para que cualquier microservicio pueda sobreescribirlos limpiamente.</li>
</ul>
<pre><code>@AutoConfiguration(after = JacksonAutoConfiguration.class)
@ConditionalOnClass(AuditClient.class)
@ConditionalOnProperty(
    prefix = "acme.audit", name = "enabled", matchIfMissing = true)
@EnableConfigurationProperties(AuditProperties.class)
public class AcmeAuditAutoConfiguration {

  @Bean
  @ConditionalOnMissingBean
  public AuditClient auditClient(AuditProperties props) {
    return new HttpAuditClient(props.endpoint(), props.timeout());
  }
}</code></pre>
<p>Y registrar el FQCN en <code>src/main/resources/META-INF/spring/org.springframework.boot.autoconfigure.AutoConfiguration.imports</code>. Además, incluye tests unitarios rápidos con <code>ApplicationContextRunner</code> para verificar todas las combinaciones condicionales sin levantar una app completa.</p>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Un buen starter corporativo debe ofrecer <em>sensible defaults</em>, fallar rápido si la configuración es inválida y poder desactivarse con una sola propiedad (<code>enabled=false</code>) para facilitar tests aislados. Documentar la configuración con <code>spring-boot-configuration-processor</code> mejora radicalmente la experiencia de desarrollador (DX).
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Mencionar <code>META-INF/spring.factories</code> para autoconfiguración en Spring Boot 3 (fue eliminado en 3.0) o colocar <code>@ComponentScan</code> dentro de una clase de autoconfiguración (arrastra beans no deseados y rompe el modelo condicional y el procesamiento AOT).
</div>
""",
        },
        {
            "id": "sol-004",
            "q_id": "q-004",
            "num": "S04 (1.4):",
            "short_num": "S04",
            "title": "Bean Scopes e inyección de Prototype/Request dentro de Singleton",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Por defecto, todo bean en Spring es <code>singleton</code> (una única instancia por <code>ApplicationContext</code>). Cuando inyectas directamente un bean <code>prototype</code> en un <code>singleton</code> por constructor, Spring resuelve la dependencia <strong>una sola vez al crear el singleton</strong>. A partir de ese momento, todas las peticiones concurrentes comparten la misma instancia «prototype», provocando <em>race conditions</em> y fuga de datos entre clientes.</p>
<p>En el caso de <code>@RequestScope</code>, el anotado incluye por defecto <code>proxyMode = ScopedProxyMode.TARGET_CLASS</code>, por lo que Spring inyecta un proxy CGLIB que delega al <code>RequestContextHolder</code> (basado en <code>ThreadLocal</code>). El fallo aparece si el desarrollador desactiva el proxy o si el singleton pasa trabajo a hilos hijos (<code>@Async</code> / <code>CompletableFuture</code>) donde el <code>ThreadLocal</code> del request ya no existe.</p>
<table>
  <thead>
    <tr><th>Estrategia</th><th>Cuándo usarla</th><th>Ventajas / Riesgos</th></tr>
  </thead>
  <tbody>
    <tr><td><strong>Diseño Stateless (Preferido)</strong></td><td>Cuando el «acumulador» es en realidad estado de una operación.</td><td>Cero complejidad de scopes; instancia un objeto Java normal (<code>new</code>) o pásalo como argumento.</td></tr>
    <tr><td><strong><code>ObjectProvider&lt;T&gt;</code></strong></td><td>Necesitas crear instancias <code>prototype</code> bajo demanda con dependencias de Spring.</td><td>Explícito, sin proxies ocultos, seguro y compatible con AOT.</td></tr>
    <tr><td><strong>Scoped Proxy (<code>TARGET_CLASS</code>)</strong></td><td>Contexto HTTP (<code>@RequestScope</code> / <code>@SessionScope</code>) usado síncronamente.</td><td>Transparente para el caller, pero falla en hilos asíncronos si no se propaga el contexto.</td></tr>
  </tbody>
</table>
<pre><code>@Service
public class RiskCalculationService {
  private final ObjectProvider&lt;CalculationAccumulator&gt; accProvider;

  public RiskCalculationService(
      ObjectProvider&lt;CalculationAccumulator&gt; accProvider) {
    this.accProvider = accProvider;
  }

  public RiskScore calculate(RiskRequest req) {
    CalculationAccumulator acc = accProvider.getObject(); // Nueva instancia
    acc.addFactors(req.factors());
    return acc.computeScore();
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Como regla de arquitectura, cuestiona primero por qué un objeto con estado por ejecución necesita ser un Bean de Spring. Si no requiere inyección de dependencias ni AOP, crearlo con <code>new</code> o un Factory puro es más rápido, evita problemas de ciclo de vida (Spring <strong>no invoca</strong> <code>@PreDestroy</code> en beans <code>prototype</code>) y elimina cualquier riesgo de concurrencia.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Afirmar que Spring gestiona el ciclo de vida completo de un bean <code>prototype</code> (falso: Spring lo entrega al cliente y <strong>no ejecuta</strong> <code>@PreDestroy</code>) o asumir que un <code>@RequestScope</code> funciona automáticamente dentro de un método <code>@Async</code>.
</div>
""",
        },
        {
            "id": "sol-005",
            "q_id": "q-005",
            "num": "S05 (1.5):",
            "short_num": "S05",
            "title": "Patrones GoF en Spring Framework y Strategy con inyección de colecciones",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Spring Framework es en gran medida un catálogo vivo de patrones GoF que reducen código repetitivo y desacoplan componentes:</p>
<ul>
  <li><strong>Factory / Abstract Factory:</strong> <code>BeanFactory</code>, <code>ApplicationContext</code> y <code>FactoryBean&lt;T&gt;</code>.</li>
  <li><strong>Proxy:</strong> Spring AOP, <code>@Transactional</code>, <code>@Cacheable</code>, <code>@Async</code> y repositorios Spring Data.</li>
  <li><strong>Template Method:</strong> <code>JdbcTemplate</code>, <code>TransactionTemplate</code>, <code>AbstractApplicationContext.refresh()</code>.</li>
  <li><strong>Strategy:</strong> <code>Resource</code> (classpath/file/url), <code>HandlerMapping</code>, <code>ViewResolver</code>, <code>PasswordEncoder</code>.</li>
  <li><strong>Observer:</strong> <code>ApplicationEventPublisher</code> y <code>@EventListener</code> / <code>@TransactionalEventListener</code>.</li>
  <li><strong>Decorator / Adapter:</strong> <code>BeanWrapper</code>, <code>HttpServletRequestWrapper</code>, <code>HandlerAdapter</code>.</li>
</ul>
<p>Para eliminar el <code>switch</code> de comisiones cumpliendo <strong>Open/Closed (OCP)</strong>, declaramos una interfaz <code>CommissionStrategy</code> con un discriminador tipado (<code>PaymentMethod</code>) e inyectamos <code>List&lt;CommissionStrategy&gt;</code> en un registro/fachada que construye un <code>EnumMap</code> en el constructor (mejor que inyectar <code>Map&lt;String, CommissionStrategy&gt;</code>, ya que desacopla del nombre del bean).</p>
<pre><code>public interface CommissionStrategy {
  PaymentMethod supports();
  Money calculate(Money amount);
}

@Service
public class CommissionCalculator {
  private final Map&lt;PaymentMethod, CommissionStrategy&gt; strategies;

  public CommissionCalculator(List&lt;CommissionStrategy&gt; list) {
    this.strategies = list.stream().collect(Collectors.toMap(
        CommissionStrategy::supports, Function.identity()));
  }

  public Money calculate(PaymentMethod method, Money amount) {
    var strategy = Optional.ofNullable(strategies.get(method))
        .orElseThrow(() -&gt; new UnsupportedPaymentException(method));
    return strategy.calculate(amount);
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Inyectar <code>List&lt;Strategy&gt;</code> y mapear por un <code>enum</code> propio falla inmediatamente al arrancar (<code>IllegalStateException</code> de <code>toMap</code>) si alguien registra dos estrategias duplicadas para el mismo método de pago, y permite añadir nuevos métodos simplemente creando una nueva clase <code>@Component</code> sin tocar <code>CommissionCalculator</code>.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Usar <code>Map&lt;String, CommissionStrategy&gt;</code> acoplando la lógica de negocio al nombre exacto del bean (<code>"bizumCommissionStrategy"</code>): un simple refactor del nombre de la clase rompe silenciosamente la aplicación en producción.
</div>
""",
        },
        {
            "id": "sol-006",
            "q_id": "q-006",
            "num": "S06 (1.6):",
            "short_num": "S06",
            "title": "Constructor Injection vs Field Injection vs Setter Injection",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> El propio equipo de Spring recomienda oficialmente <strong>Constructor Injection</strong> para toda dependencia obligatoria y desaconseja <code>@Autowired</code> en campos. Como arquitecto, la prohibición de Field Injection se fundamenta en cinco garantías técnicas objetivas:</p>
<ul>
  <li><strong>Inmutabilidad y seguridad en concurrencia:</strong> Permite marcar las dependencias como <code>private final</code>, garantizando publicación segura en el Java Memory Model (JMM) y evitando mutaciones accidentales.</li>
  <li><strong>Objetos siempre en estado válido:</strong> Es imposible instanciar el servicio con dependencias obligatorias en <code>null</code>; el compilador fuerza el contrato.</li>
  <li><strong>Testabilidad sin contenedor:</strong> Los tests unitarios instancian la clase con <code>new OrderService(repoMock, clock)</code> en milisegundos, sin reflexión ni <code>@SpringBootTest</code>.</li>
  <li><strong>Detección de violaciones de SRP:</strong> Un constructor con 7 u 8 parámetros hace dolorosamente visible que la clase tiene demasiadas responsabilidades y necesita descomponerse; Field Injection oculta ese olor.</li>
  <li><strong>Fail-fast ante dependencias circulares:</strong> El constructor expone ciclos de inmediato al arrancar en lugar de esconderlos.</li>
</ul>
<pre><code>@Service
public class InvoiceService {
  private final InvoiceRepository repository;
  private final TaxCalculator taxCalculator;
  private final ObjectProvider&lt;AuditHook&gt; optionalAudit;

  // Sin @Autowired necesario si existe un único constructor
  public InvoiceService(InvoiceRepository repository,
      TaxCalculator taxCalculator,
      ObjectProvider&lt;AuditHook&gt; optionalAudit) {
    this.repository = repository;
    this.taxCalculator = taxCalculator;
    this.optionalAudit = optionalAudit;
  }
}</code></pre>
<p><strong>¿Cuándo aceptar Setter Injection?</strong> Únicamente para dependencias verdaderamente opcionales con un valor por defecto razonable o reconfigurables en runtime (aunque incluso para opcionales suele preferirse inyectar <code>Optional&lt;T&gt;</code> u <code>ObjectProvider&lt;T&gt;</code> por constructor para mantener la inmutabilidad).</p>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Para mitigar la queja de «verbosidad» del equipo, se puede adoptar una política limpia con Lombok (<code>@RequiredArgsConstructor</code> con precaución en herencia/qualifiers) o simplemente confiar en los constructores generados por el IDE o Java <code>record</code> para componentes inmutables simples. La regla se automatiza con ArchUnit (<code>GeneralCodingRules.NO_CLASSES_SHOULD_USE_FIELD_INJECTION</code>).
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Decir que Field Injection «es más rápido» o «permite hacer tests igualmente con <code>@InjectMocks</code>». Abusar de <code>@InjectMocks</code> depende de reflexión frágil que falla silenciosamente cuando añades nuevas dependencias al servicio.
</div>
""",
        },
        {
            "id": "sol-007",
            "q_id": "q-007",
            "num": "S07 (1.7):",
            "short_num": "S07",
            "title": "Dependencias circulares en Spring Boot 3 y refactorización arquitectónica",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Desde Spring Boot 2.6 y por defecto en Spring Boot 3.x, <code>spring.main.allow-circular-references=false</code>. El motivo no es caprichoso: una dependencia circular entre <code>OrderService</code> y <code>BillingService</code> indica un <strong>acoplamiento bidireccional</strong> que rompe el grafo acíclico dirigido (DAG) de módulos, dificulta el testing aislado y obliga a Spring a exponer referencias semi-inicializadas (early references) que pueden colisionar con proxies AOP.</p>
<p>Activar <code>allow-circular-references=true</code> o colocar <code>@Lazy</code> en el constructor no arregla el diseño: solo oculta el defecto arquitectónico y, con <code>@Lazy</code>, retrasa el error hasta la primera invocación en producción. Las tres vías arquitectónicas reales para eliminar el ciclo son:</p>
<ol>
  <li><strong>Extraer un colaborador / coordinador (Refactorización estructural):</strong> Extraer la lógica compartida a un tercer servicio (<code>PricingPolicy</code> o <code>OrderCheckoutFacade</code>) que orqueste ambos sin que se conozcan entre sí.</li>
  <li><strong>Inversión de Dependencias (DIP):</strong> Definir una interfaz estrecha en el módulo consumidor e implementarla fuera, rompiendo el ciclo a nivel de paquete/módulo.</li>
  <li><strong>Desacoplamiento mediante Eventos de Dominio:</strong> <code>OrderService</code> publica <code>OrderConfirmedEvent</code> y <code>BillingService</code> reacciona como listener sin que <code>OrderService</code> conozca a <code>BillingService</code>.</li>
</ol>
<pre><code>// Antes: OrderService &lt;-&gt; BillingService (ciclo)
// Después: OrderService publica evento; BillingService escucha
@Service
public class OrderService {
  private final OrderRepository orders;
  private final ApplicationEventPublisher events;

  public OrderService(OrderRepository orders,
      ApplicationEventPublisher events) {
    this.orders = orders;
    this.events = events;
  }

  @Transactional
  public OrderId confirm(OrderId id) {
    Order order = orders.findByIdOrThrow(id);
    order.confirm();
    events.publishEvent(new OrderConfirmedEvent(id, order.total()));
    return id;
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Elige <strong>extracción de servicio/fachada</strong> cuando necesites respuesta síncrona inmediata (por ejemplo, validar crédito antes de confirmar), y <strong>eventos</strong> cuando la reacción sea un efecto secundario desacoplado (generar factura tras confirmar pedido). Complementa con tests de ArchUnit (<code>slices().matching("..(*)..").should().beFreeOfCycles()</code>) en CI.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Proponer <code>spring.main.allow-circular-references=true</code> como solución permanente o sugerir cambiar a Setter/Field Injection «porque así Spring lo resuelve con sus tres cachés internas». Eso demuestra desconocimiento de diseño modular y deuda técnica.
</div>
""",
        },
        {
            "id": "sol-008",
            "q_id": "q-008",
            "num": "S08 (1.8):",
            "short_num": "S08",
            "title": "Configuración tipada con @ConfigurationProperties, validación y PropertySources",
            "level_label": "Senior",
            "level_class": "senior",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Dispersar <code>@Value</code> por el código introduce claves mágicas repetidas, impide agrupar propiedades cohesivas, no soporta <em>relaxed binding</em> complejo ni validación estructurada por defecto y dificulta el testing. El estándar en Spring Boot 3 + Java 21 es usar <code>@ConfigurationProperties</code> sobre un <strong>Java <code>record</code> inmutable</strong> combinado con <code>@Validated</code> (Jakarta Bean Validation).</p>
<ul>
  <li><strong>Fail-fast garantizado:</strong> Si falta una propiedad obligatoria o tiene un formato inválido (URL malformada, timeout negativo), Spring aborta el arranque inmediatamente lanzando <code>BindValidationException</code> antes de que el pod reciba tráfico.</li>
  <li><strong>Precedencia de PropertySources (de mayor a menor prioridad en Spring Boot):</strong> (1) Argumentos CLI (<code>--server.port=...</code>) &rarr; (2) <code>SPRING_APPLICATION_JSON</code> &rarr; (3) Propiedades de sistema JVM (<code>-D...</code>) &rarr; (4) Variables de entorno del SO (ideal para Kubernetes/12-Factor) &rarr; (5) Archivos externos <code>application-{profile}.yml</code> fuera del JAR / <code>spring.config.import</code> (ConfigMaps/Secrets/Vault) &rarr; (6) <code>application-{profile}.yml</code> empaquetados &rarr; (7) <code>application.yml</code> por defecto.</li>
</ul>
<pre><code>@Validated
@ConfigurationProperties(prefix = "payments.gateway")
public record PaymentGatewayProperties(
    @NotNull URI baseUrl,
    @NotBlank String apiKey,
    @DurationMin(millis = 100) @NotNull Duration timeout,
    @Min(1) @Max(5) int maxRetries
) {
  public PaymentGatewayProperties {
    if (timeout == null) timeout = Duration.ofSeconds(3);
  }
}

// Registro limpio en clase @Configuration:
@EnableConfigurationProperties(PaymentGatewayProperties.class)</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Evita cargar secretos en archivos <code>application-prod.yml</code> dentro del repositorio. Combina perfiles mínimos con variables de entorno o <code>spring.config.import=configtree:/etc/secrets/</code> en Kubernetes para inyectar secretos montados como volúmenes, manteniendo el mismo artefacto inmutable entre entornos.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Olvidar añadir <code>spring-boot-starter-validation</code> al classpath (sin el proveedor Hibernate Validator, <code>@Validated</code> no valida nada silenciosamente) o usar <code>@ConfigurationPropertiesScan</code> sin controlar qué paquetes escanea.
</div>
""",
        },
        {
            "id": "sol-009",
            "q_id": "q-009",
            "num": "S09 (1.9):",
            "short_num": "S09",
            "title": "Spring AOP vs AspectJ Weaving: límites, rendimiento y casos de uso",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> En el escenario planteado debemos trazar una frontera estricta entre lo que Spring AOP puede hacer y lo que exige AspectJ o un diseño explícito:</p>
<table>
  <thead>
    <tr><th>Dimensión</th><th>Spring AOP (Proxy-based)</th><th>AspectJ (CTW / LTW)</th></tr>
  </thead>
  <tbody>
    <tr><td><strong>Join Points soportados</strong></td><td>Solo ejecución de métodos públicos/no-final en Spring Beans.</td><td>Métodos privados, estáticos, constructores, acceso a campos y objetos creados con <code>new</code>.</td></tr>
    <tr><td><strong>Self-invocation</strong></td><td>No intercepta llamadas internas sobre <code>this</code>.</td><td>Sí intercepta porque modifica directamente el bytecode.</td></tr>
    <tr><td><strong>Overhead en runtime</strong></td><td>Creación de proxies al arrancar + invocación por cadena de interceptores (reflexión/MethodProxy).</td><td>Prácticamente nulo (código inyectado directamente en bytecode); mayor complejidad de build o agente JVM.</td></tr>
  </tbody>
</table>
<ul>
  <li><strong>Auditoría e idempotencia en fronteras de servicio:</strong> Encajan muy bien en Spring AOP usando <strong>anotaciones explícitas personalizadas</strong> (ej. <code>@Audited</code>, <code>@Idempotent</code>) en lugar de pointcuts opacos por nombre de paquete.</li>
  <li><strong>Constructores de entidades JPA y métodos privados:</strong> Imposibles en Spring AOP porque las entidades JPA las instancia Hibernate con <code>new</code> (no son beans de Spring). Requerirían AspectJ CTW/LTW o, mejor aún, <strong>EntityListeners JPA / Hibernate Envers</strong> para auditoría de entidades.</li>
  <li><strong>Motor de cálculo a 50k req/s:</strong> Evitar AOP en hot-paths internos de grano fino; el overhead de <code>ProceedingJoinPoint</code> y creación de arrays de argumentos impacta la latencia p99 y presión de GC.</li>
</ul>
<pre><code>@Aspect
@Component
public class AuditAspect {
  private final AuditRecorder recorder;

  public AuditAspect(AuditRecorder recorder) {
    this.recorder = recorder;
  }

  @Around("@annotation(audited)")
  public Object recordAudit(ProceedingJoinPoint pjp, Audited audited)
      throws Throwable {
    Object result = pjp.proceed();
    recorder.record(audited.action(), pjp.getSignature().getName());
    return result;
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Usa AOP solo para <em>cross-cutting concerns</em> ortogonales (métricas, trazas, seguridad, idempotencia, auditoría) y anclados a anotaciones visibles en el método. Nunca escondas reglas de negocio (descuentos, validaciones de dominio) en un <code>@Aspect</code>: rompe el principio de mínima sorpresa y vuelve infernal la depuración.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Proponer AspectJ Load-Time Weaving (<code>-javaagent:aspectjweaver.jar</code>) sin mencionar su impacto en arranque, complejidad de classloaders en contenedores, incompatibilidad parcial con Native Image y fricción de mantenimiento para el equipo.
</div>
""",
        },
        {
            "id": "sol-010",
            "q_id": "q-010",
            "num": "S10 (1.10):",
            "short_num": "S10",
            "title": "Spring AOT y GraalVM Native Image: trade-offs frente a JVM JIT",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Como Principal Architect, desaconsejaría una migración ciega de los 30 microservicios a GraalVM Native Image. Spring Boot 3 introduce el motor <strong>Spring AOT</strong>, que analiza el <code>ApplicationContext</code> en tiempo de compilación, evalúa condiciones <code>@Conditional</code>, genera código fuente Java para registrar beans y produce <code>RuntimeHints</code> (reflexión, proxies, recursos, serialización) para que GraalVM compile un binario nativo bajo la suposición de <em>closed-world</em>.</p>
<table>
  <thead>
    <tr><th>Criterio</th><th>JVM Tradicional (JIT + G1/ZGC)</th><th>GraalVM Native Image (AOT)</th></tr>
  </thead>
  <tbody>
    <tr><td><strong>Tiempo de arranque</strong></td><td>1.5 – 6 s (mejorable a ~0.8 s con AppCDS / Leyden).</td><td><strong>40 – 120 ms</strong> (ideal para scale-to-zero / serverless).</td></tr>
    <tr><td><strong>Consumo de memoria (RSS)</strong></td><td>Mayor (metaspace, código JIT, heap).</td><td><strong>50–70% menor</strong> en servicios pequeños/medianos.</td></tr>
    <tr><td><strong>Throughput pico y latencia p99</strong></td><td><strong>Superior</strong> gracias a optimizaciones especulativas JIT y ZGC/G1.</td><td>Menor throughput pico (salvo PGO Enterprise) y GC más simple (Serial/G1 básico).</td></tr>
    <tr><td><strong>Build CI/CD y Observabilidad</strong></td><td>Builds rápidos (~30 s), JFR/profilers/heap dumps maduros.</td><td>Builds pesados (3–8 min, 6–12 GB RAM), debugging y agentes APM limitados.</td></tr>
  </tbody>
</table>
<ul>
  <li><strong>Dónde SÍ recomendar Native Image:</strong> Lambdas/Cloud Run con scale-to-zero, CLI tools, API Gateways ligeros o microservicios de borde con escalado horizontal muy elástico y baja intensidad de CPU por petición.</li>
  <li><strong>Dónde mantener JVM (optimizada con CDS/Virtual Threads):</strong> Servicios long-running de alto throughput, procesamiento intensivo de datos o stacks con librerías dinámicas no adaptadas a AOT.</li>
</ul>
<pre><code>// Registro explícito de hints si usas reflexión dinámica en Native
public class CustomRuntimeHints implements RuntimeHintsRegistrar {
  @Override
  public void registerHints(RuntimeHints hints, ClassLoader cl) {
    hints.reflection().registerType(
        LegacyPayload.class,
        MemberCategory.INVOKE_DECLARED_CONSTRUCTORS,
        MemberCategory.INVOKE_PUBLIC_METHODS);
    hints.resources().registerPattern("templates/*.json");
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Antes de pagar el coste operativo de Native Image, evalúa soluciones intermedias en Spring Boot 3.3+ como <strong>CDS (Class Data Sharing)</strong> combinado con Spring AOT en JVM y <strong>CRaC (Coordinated Restore at Checkpoint)</strong>: reducen el arranque en un 40–80% conservando el rendimiento pico del JIT y todo el ecosistema de agentes JVM.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Afirmar que GraalVM Native Image «es siempre más rápido que la JVM». Confundir <em>tiempo de arranque</em> con <em>throughput sostenido y latencia bajo carga</em> es un error clásico en entrevistas de nivel Staff/Principal.
</div>
""",
        },
    ],
}

MODULE_CLEAN_HEXAGONAL_DDD = {
    "id": "clean-hexagonal-ddd",
    "num": "2",
    "name": "Arquitectura Limpia, Hexagonal, DDD y Modulith",
    "tag": "P11–P20 · Architecture & DDD",
    "description": (
        "Aprende a desacoplar las reglas de negocio de los detalles técnicos de Spring Boot y JPA, "
        "modelar Agregados y Eventos de Dominio con rigor DDD, estructurar monolitos modulares con "
        "Spring Modulith y evolucionar sistemas legados hacia arquitecturas limpias sin paralizar el negocio."
    ),
    "questions": [
        {
            "id": "q-011",
            "sol_id": "sol-011",
            "num": "P11 (2.1):",
            "short_num": "P11",
            "title": "Arquitectura Hexagonal en Spring Boot sin contaminar el dominio",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Diseñas un core de suscripciones con reglas de negocio complejas que deberá evolucionar "
                "durante 8+ años. Quieres aplicar Arquitectura Hexagonal (Puertos y Adaptadores) en Spring "
                "Boot 3 sin importar <code>org.springframework.*</code> ni <code>jakarta.persistence.*</code> "
                "dentro del paquete de dominio. ¿Cómo organizas los paquetes, las transacciones y el "
                "ensamblaje de beans?"
            ),
            "focus_points": [
                "Separación clara: domain (entidades, value objects, servicios de dominio), application (casos de uso, puertos de entrada y salida) e infrastructure (adaptadores REST, JPA, Kafka, config).",
                "Ensamblaje de casos de uso mediante clases @Configuration (@Bean) en infraestructura en lugar de @Service en el dominio.",
                "Gestión de fronteras transaccionales sin acoplar el dominio puro a @Transactional.",
            ],
            "interviewer_signal": (
                "Evalúa si sabes aplicar Hexagonal de forma pragmática en Spring Boot sin convertir el "
                "proyecto en un laberinto burocrático de interfaces innecesarias."
            ),
        },
        {
            "id": "q-012",
            "sol_id": "sol-012",
            "num": "P12 (2.2):",
            "short_num": "P12",
            "title": "Monolito Modular frente a Microservicios: criterios de decisión",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "Una startup B2B con 10 ingenieros backend (2 squads) está construyendo un nuevo producto "
                "fintech desde cero. El Engineering Manager propone lanzar 12 microservicios Spring Boot "
                "desde el día uno «para escalar como Netflix». ¿Cómo argumentas a favor de un Monolito "
                "Modular o cuándo justificarías partir en microservicios?"
            ),
            "focus_points": [
                "Alineación organizativa (Ley de Conway y Team Topologies) y madurez del dominio (límites de Bounded Context aún inciertos).",
                "Impuesto de microservicios (Microservices Premium): latencia de red, consistencia eventual, observabilidad distribuida, CI/CD, contratos y on-call.",
                "Criterios objetivos para extraer un servicio: escalado independiente asimétrico, autonomía de despliegue de múltiples equipos, requisitos de aislamiento/cumplimiento o stack heterogéneo.",
            ],
            "interviewer_signal": (
                "Busca criterio de negocio y madurez de Staff Architect: elegir la topología más simple "
                "que soporte la escala organizativa actual preservando opcionalidad futura."
            ),
        },
        {
            "id": "q-013",
            "sol_id": "sol-013",
            "num": "P13 (2.3):",
            "short_num": "P13",
            "title": "Spring Modulith: límites de módulo, verificación y eventos persistentes",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Habéis decidido construir un Monolito Modular en Spring Boot 3.3 con los módulos "
                "<code>orders</code>, <code>inventory</code> y <code>notifications</code>, pero temes que "
                "en seis meses los desarrolladores empiecen a inyectar repositorios cruzados creando una "
                "«Big Ball of Mud». ¿Cómo garantiza Spring Modulith la encapsulación, pruebas aisladas y "
                "comunicación fiable entre módulos?"
            ),
            "focus_points": [
                "Convención de paquetes (API pública en raíz del módulo vs subpaquetes internos encapsulados) y verificación automatizada con ApplicationModules.of(...).verify().",
                "Comunicación desacoplada vía eventos con @ApplicationModuleListener (asíncrono + AFTER_COMMIT + nueva transacción).",
                "Event Publication Registry (tabla event_publication) como implementación nativa del patrón Transactional Outbox dentro del monolito.",
            ],
            "interviewer_signal": (
                "Verifica dominio práctico de Spring Modulith como alternativa real de arquitectura "
                "evolutiva, especialmente en verificación en CI y fiabilidad de eventos."
            ),
        },
        {
            "id": "q-014",
            "sol_id": "sol-014",
            "num": "P14 (2.4):",
            "short_num": "P14",
            "title": "Diseño de Agregados DDD con Spring Data JPA y prevención de modelos anémicos",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "En un e-commerce, la entidad JPA <code>Order</code> tiene relaciones <code>@ManyToOne</code> "
                "directas hacia <code>Customer</code>, <code>Product</code> y <code>Warehouse</code>, con "
                "getters/setters públicos en todos los campos y toda la lógica metida en "
                "<code>OrderService</code>. Las transacciones bloquean 5 tablas y surgen invariantes rotos. "
                "¿Cómo rediseñas el Agregado siguiendo principios de DDD táctico?"
            ),
            "focus_points": [
                "Reglas de diseño de agregados (Vaughn Vernon): proteger invariantes reales, diseñar agregados pequeños, referenciar otros agregados por ID/Value Object y usar consistencia eventual entre agregados.",
                "Un único repositorio por Aggregate Root; encapsulación de estado eliminando setters públicos en favor de métodos con lenguaje ubicuo.",
                "Manejo de concurrencia optimista (@Version) y protección de colecciones internas.",
            ],
            "interviewer_signal": (
                "Evalúa si entiendes DDD más allá de las palabras de moda: fronteras transaccionales, "
                "invariantes y cómo casar JPA sin arrastrar grafos gigantes de entidades."
            ),
        },
        {
            "id": "q-015",
            "sol_id": "sol-015",
            "num": "P15 (2.5):",
            "short_num": "P15",
            "title": "Entidades de Dominio vs Entidades JPA vs DTOs: pragmatismo en el mapeo",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Un equipo debate intensamente: una mitad exige separar siempre Modelo de Dominio puro, "
                "Entidad JPA y DTOs REST (con MapStruct en cada capa) en los 20 módulos de la app; la "
                "otra mitad quiere exponer entidades JPA directamente en los <code>@RestController</code>. "
                "¿Dónde trazas la línea como arquitecto?"
            ),
            "focus_points": [
                "Por qué NUNCA se deben exponer entidades JPA en la API REST (mass assignment, LazyInitializationException, acoplamiento del contrato externo al esquema de BD).",
                "Cuándo SÍ separar Entidad de Dominio de Entidad JPA (Core Domain complejo, herencia/polimorfismo difícil en JPA, múltiples fuentes de persistencia).",
                "Cuándo aceptar un modelo de dominio pragmatizado con JPA (Subdominios de soporte o CRUD) para evitar sobreingeniería y doble mapeo sin retorno.",
            ],
            "interviewer_signal": (
                "Mide pragmatismo arquitectónico: evitar tanto la negligencia de exponer entidades JPA "
                "como el dogmatismo de duplicar clases en un CRUD trivial."
            ),
        },
        {
            "id": "q-016",
            "sol_id": "sol-016",
            "num": "P16 (2.6):",
            "short_num": "P16",
            "title": "Domain Events en Spring con @TransactionalEventListener y sus riesgos",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Al guardar un agregado <code>LoanApplication</code> (heredando de "
                "<code>AbstractAggregateRoot</code>), publicas un <code>LoanApprovedEvent</code> que "
                "consumen dos listeners anotados con <code>@TransactionalEventListener(phase = AFTER_COMMIT)</code>: "
                "uno envía un correo y otro actualiza una tabla de auditoría en la misma BD. En producción "
                "la tabla de auditoría nunca se actualiza y se pierden eventos cuando un pod se reinicia. ¿Por qué?"
            ),
            "focus_points": [
                "Trampa clásica de AFTER_COMMIT: la transacción original ya hizo commit, por lo que una escritura en BD dentro del listener necesita @Transactional(propagation = REQUIRES_NEW).",
                "Riesgo de pérdida de eventos: ApplicationEventPublisher es en memoria; si el listener falla o el pod cae tras el commit, el evento se pierde irreversiblemente.",
                "Solución robusta para efectos críticos: Transactional Outbox / Spring Modulith Event Publication Registry e idempotencia en el consumidor.",
            ],
            "interviewer_signal": (
                "Detecta experiencia real en producción: conocer la sutileza de REQUIRES_NEW en "
                "AFTER_COMMIT y la diferencia entre eventos en memoria y entrega garantizada."
            ),
        },
        {
            "id": "q-017",
            "sol_id": "sol-017",
            "num": "P17 (2.7):",
            "short_num": "P17",
            "title": "Patrón Anti-Corruption Layer (ACL) ante un sistema legacy SOAP/ERP",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "Tu nuevo microservicio Spring Boot de facturación debe integrarse con un ERP legacy "
                "SOAP de hace 15 años cuyos XML tienen códigos crípticos (<code>COD_EST_04</code>), "
                "fechas en formato <code>YYYYMMDD</code> sin zona horaria y fallos devueltos con HTTP 200. "
                "¿Cómo diseñas un Anti-Corruption Layer (ACL) limpio que proteja tu Bounded Context?"
            ),
            "focus_points": [
                "Aislamiento completo detrás de un Puerto de Salida expresado en el Lenguaje Ubicuo de nuestro dominio.",
                "Componentes del ACL: cliente de transporte (WebServiceTemplate/RestClient), traductor bidireccional de modelos y traductor de errores técnicos a excepciones de dominio.",
                "Resiliencia en el adaptador (timeouts, circuit breaker) y contract/wiremock testing sin depender del ERP real.",
            ],
            "interviewer_signal": (
                "Evalúa disciplina de DDD estratégico para impedir que la deuda técnica de un sistema "
                "legacy contamine el modelo de dominio de los nuevos servicios."
            ),
        },
        {
            "id": "q-018",
            "sol_id": "sol-018",
            "num": "P18 (2.8):",
            "short_num": "P18",
            "title": "Migración Strangler Fig de un monolito Spring legado con cero downtime",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "Debes extraer el módulo de «Gestión de Inventario» (que comparte tablas y transacciones "
                "con el resto del monolito Spring MVC antiguo) hacia un nuevo servicio Spring Boot 3 "
                "operando 24/7 sin ventana de mantenimiento ni pérdida de consistencia. Diseña la "
                "estrategia de migración paso a paso con Strangler Fig."
            ),
            "focus_points": [
                "Fase de intercepción: introducir un API Gateway / Reverse Proxy (Spring Cloud Gateway / Envoy) frente al monolito para enrutar progresivamente por ruta/capability.",
                "Validación segura en producción: Dark Launch / Shadow Traffic (comparar resultados sin impactar al usuario) y Canary Releases.",
                "El verdadero reto (los datos): por qué Dual-Write desde aplicación falla con inconsistencias y cómo usar CDC (Debezium + Outbox) o migración por fases (lecturas primero, luego autoridad de escritura).",
            ],
            "interviewer_signal": (
                "Distingue a arquitectos que han liderado migraciones reales: el 80% del riesgo está en "
                "la transición de propiedad de datos y el rollback seguro, no en el código REST."
            ),
        },
        {
            "id": "q-019",
            "sol_id": "sol-019",
            "num": "P19 (2.9):",
            "short_num": "P19",
            "title": "Clean Architecture vs Vertical Slice Architecture en Spring Boot",
            "level_label": "Architect",
            "level_class": "architect",
            "scenario": (
                "En un proyecto Spring Boot tradicional organizado por capas técnicas (<code>controller/</code>, "
                "<code>service/</code>, <code>repository/</code>, <code>dto/</code>), cada cambio funcional "
                "obliga a tocar 6 paquetes distintos y genera conflictos de merge constantes entre equipos. "
                "¿Cómo comparas Clean/Hexagonal Architecture con Vertical Slice Architecture y cómo "
                "podrías combinarlas?"
            ),
            "focus_points": [
                "Acoplamiento horizontal por capas técnicas vs alta cohesión por caso de uso / feature (Vertical Slice).",
                "Ventajas de Vertical Slice: cada feature elige la complejidad justa (SQL directo/jOOQ en una lectura compleja, DDD rico en un comando crítico) y minimiza conflictos de equipo.",
                "Riesgos de Vertical Slice sin gobierno (duplicación de lógica de dominio crítica) y enfoque híbrido (slices por caso de uso compartiendo un núcleo de dominio rico).",
            ],
            "interviewer_signal": (
                "Evalúa conocimiento de estilos arquitectónicos modernos y capacidad de evitar "
                "abstracciones uniformes innecesarias (especialmente entre lecturas y escrituras)."
            ),
        },
        {
            "id": "q-020",
            "sol_id": "sol-020",
            "num": "P20 (2.10):",
            "short_num": "P20",
            "title": "Shared Kernel vs librerías corporativas: controlando el acoplamiento distribuido",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "scenario": (
                "En una arquitectura de 15 microservicios Spring Boot, existe un paquete Maven "
                "<code>acme-common-domain</code> que contiene todas las entidades JPA, DTOs, eventos y "
                "utilidades compartidas. Cada cambio menor obliga a recompilar y redesplegar los 15 "
                "servicios en coordinación (monolito distribuido). ¿Qué debe ir en librerías compartidas "
                "y cómo rediseñas los contratos?"
            ),
            "focus_points": [
                "Diferencia entre librerías técnicas puras (observabilidad, seguridad, starter HTTP sin modelo de negocio) y Shared Kernel de dominio (excepcional y acotado).",
                "Antipatrón de compartir entidades JPA o modelos de dominio completos entre microservicios.",
                "Gobierno de contratos: esquemas versionados (OpenAPI, Avro/Protobuf con Schema Registry), compatibilidad backward/forward y patrón Expand-and-Contract.",
            ],
            "interviewer_signal": (
                "Mide criterio de gobernanza a escala de múltiples equipos: saber distinguir reutilización "
                "saludable de código técnico frente al acoplamiento letal de modelos de negocio."
            ),
        },
    ],
    "solutions": [
        {
            "id": "sol-011",
            "q_id": "q-011",
            "num": "S11 (2.1):",
            "short_num": "S11",
            "title": "Arquitectura Hexagonal en Spring Boot sin contaminar el dominio",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> El objetivo de Arquitectura Hexagonal (Ports &amp; Adapters) es que las dependencias apunten <strong>siempre hacia adentro</strong> (hacia el dominio), de modo que las reglas de negocio sean Java puro, independientes del framework y verificables con tests unitarios en milisegundos.</p>
<ul>
  <li><strong>Estructura de paquetes (o submódulos Maven/Gradle):</strong>
    <code>domain/</code> (entidades puras, Value Objects, políticas),
    <code>application/port/in/</code> (interfaces de casos de uso),
    <code>application/port/out/</code> (interfaces de persistencia/notificación),
    <code>application/service/</code> (implementaciones de casos de uso en Java puro),
    <code>infrastructure/adapter/in/web/</code> (<code>@RestController</code>),
    <code>infrastructure/adapter/out/persistence/</code> (JPA + adaptador) e
    <code>infrastructure/config/</code> (ensamblaje Spring).</li>
  <li><strong>Ensamblaje sin <code>@Service</code> en dominio:</strong> La capa <code>infrastructure/config</code> declara los beans de casos de uso con <code>@Bean</code>.</li>
  <li><strong>Frontera transaccional limpia:</strong> En lugar de ensuciar el dominio con <code>@Transactional</code>, se envuelve el caso de uso mediante un decorador transaccional en infraestructura o se aplica <code>@Transactional</code> en un adaptador/fachada de aplicación (o bien se acepta pragmáticamente <code>@Transactional</code> solo en la capa <code>application</code>, nunca en <code>domain</code>).</li>
</ul>
<pre><code>// Capa application (Java puro, cero imports de Spring/JPA)
public class CancelSubscriptionUseCase implements CancelSubscriptionPort {
  private final SubscriptionRepositoryPort repo;
  public CancelSubscriptionUseCase(SubscriptionRepositoryPort repo) {
    this.repo = repo;
  }
  public void cancel(SubscriptionId id, Reason reason) {
    var sub = repo.findById(id).orElseThrow();
    sub.cancel(reason); // Regla de negocio en el dominio
    repo.save(sub);
  }
}

// Capa infrastructure/config (Ensamblaje + frontera transaccional)
@Configuration
public class SubscriptionBeanConfig {
  @Bean
  CancelSubscriptionPort cancelSubscriptionPort(
      SubscriptionRepositoryPort repo, TransactionTemplate tx) {
    var useCase = new CancelSubscriptionUseCase(repo);
    return (id, r) -&gt; tx.executeWithoutResult(s -&gt; useCase.cancel(id, r));
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  En proyectos medianos, forzar módulos Maven separados para cada capa suele ser suficiente para que el compilador impida fugas de Spring al dominio; en proyectos de un solo módulo, protégelo con <strong>ArchUnit</strong> en CI. Y recuerda: no necesitas crear puertos de entrada si solo existe una única implementación sin múltiples adaptadores de entrada, salvo que quieras imponer un contrato explícito.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Llamar «Hexagonal» a un proyecto que sigue anotando las entidades del paquete <code>domain</code> con <code>@Entity</code>, <code>@Table</code> y <code>@OneToMany</code> y usando <code>@Service</code> en todas partes: eso es simplemente arquitectura en capas con nombres cambiados.
</div>
""",
        },
        {
            "id": "sol-012",
            "q_id": "q-012",
            "num": "S12 (2.2):",
            "short_num": "S12",
            "title": "Monolito Modular frente a Microservicios: criterios de decisión",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Para una startup con 10 ingenieros (2 squads) construyendo un producto nuevo, arrancar con 12 microservicios es un error estratégico grave. Como formula Martin Fowler (<em>MonolithFirst</em>), en fases tempranas los límites de los Bounded Contexts todavía se están descubriendo: equivocarse en un límite dentro de un Monolito Modular cuesta un refactor de paquetes; equivocarse en microservicios cuesta migraciones distribuidas, versionado de APIs y semanas de coordinación.</p>
<table>
  <thead>
    <tr><th>Dimensión</th><th>Monolito Modular (Recomendado hoy)</th><th>Microservicios (Cuando la escala lo exija)</th></tr>
  </thead>
  <tbody>
    <tr><td><strong>Organización (Ley de Conway)</strong></td><td>1–4 equipos; ratio saludable (&gt;5 ingenieros por artefacto).</td><td>Múltiples equipos autónomos (25+ devs) con cadencias independientes.</td></tr>
    <tr><td><strong>Complejidad operativa</strong></td><td>1 pipeline CI/CD, transacciones ACID locales, depuración directa.</td><td>Service discovery, trazas distribuidas, Sagas, latencia de red, gestión de contratos.</td></tr>
    <tr><td><strong>Evolución del dominio</strong></td><td>Refactorización rápida mientras madura el modelo fintech.</td><td>Alto coste de mover responsabilidades entre servicios.</td></tr>
  </tbody>
</table>
<ul>
  <li><strong>Criterios objetivos para extraer un microservicio en el futuro:</strong>
    (1) <strong>Escalado asimétrico:</strong> p. ej., un motor de scoring o ingestión de webhooks con picos 50x superiores al resto;
    (2) <strong>Aislamiento de seguridad/compliance:</strong> aislar el alcance PCI-DSS de tarjetas en un servicio mínimo auditable;
    (3) <strong>Autonomía de despliegue organizativa:</strong> demasiados equipos bloqueándose en el mismo ciclo de release;
    (4) <strong>Heterogeneidad tecnológica real:</strong> un servicio de ML en Python junto al core en Spring Boot.</li>
</ul>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Construir un <strong>Monolito Modular disciplinado</strong> (límites de módulos verificados con Spring Modulith/ArchUnit, esquemas de BD lógicamente separados por módulo y comunicación vía eventos internos) te entrega la velocidad del monolito hoy y reduce drásticamente el coste de extraer un microservicio mañana cuando exista un motivo de negocio medible.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Justificar microservicios con «porque así es más limpio» o «para escalar como Netflix» sin analizar el tamaño del equipo ni el coste operativo. Si un equipo no es capaz de construir un monolito modular bien encapsulado, con microservicios solo construirá un <em>monolito distribuido</em> mucho más caro y frágil.
</div>
""",
        },
        {
            "id": "sol-013",
            "q_id": "q-013",
            "num": "S13 (2.3):",
            "short_num": "S13",
            "title": "Spring Modulith: límites de módulo, verificación y eventos persistentes",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> <strong>Spring Modulith</strong> aporta soporte de primera clase en Spring Boot 3 para diseñar, verificar y evolucionar monolitos modulares sin caer en la <em>Big Ball of Mud</em>. Su modelo combina convenciones de paquetes, verificación estática con ArchUnit y mensajería transaccional interna fiable.</p>
<ul>
  <li><strong>Encapsulación estricta de módulos:</strong> Cada subpaquete directo bajo el paquete raíz de la aplicación (<code>com.acme.orders</code>, <code>com.acme.inventory</code>) es un módulo. Las clases en el paquete raíz del módulo son su <strong>API pública</strong> (DTOs, servicios fachada, eventos), mientras que cualquier subpaquete interno (<code>com.acme.inventory.internal</code>) es privado e inaccesible para otros módulos.</li>
  <li><strong>Verificación arquitectónica en CI:</strong> Un test JUnit ejecuta <code>ApplicationModules.of(App.class).verify()</code>, rompiendo el build si algún módulo importa una clase interna de otro o introduce ciclos entre módulos. También genera documentación C4/PlantUML automáticamente (<code>Documenter</code>).</li>
  <li><strong>Comunicación fiable vía Event Publication Registry:</strong> Al anotar un consumidor con <code>@ApplicationModuleListener</code> (que combina <code>@Async</code> + <code>@Transactional(REQUIRES_NEW)</code> + <code>@TransactionalEventListener</code>) y añadir el starter de persistencia (JPA/JDBC), Spring Modulith registra el evento en la tabla <code>event_publication</code> <strong>dentro de la misma transacción</strong> del emisor y lo marca completado cuando el listener termina, reintentando publicaciones incompletas tras un reinicio.</li>
</ul>
<pre><code>// 1. Test de verificación arquitectónica en CI
class ModularityTests {
  @Test
  void verifiesModularStructure() {
    ApplicationModules.of(ShopApplication.class).verify();
  }
}

// 2. Listener desacoplado y persistente en módulo inventory
@Component
class InventoryEventHandler {
  @ApplicationModuleListener
  void on(OrderPlacedEvent event) {
    // Ejecuta en nueva transacción tras commit de orders
    reserveStock(event.orderId(), event.items());
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Spring Modulith también permite <strong>externalizar eventos</strong> hacia Kafka o RabbitMQ anotando el evento con <code>@Externalized("orders.placed")</code> y probar un módulo en completo aislamiento con <code>@ApplicationModuleTest</code> y <code>Scenario</code>. Esto convierte la futura extracción de un módulo a microservicio en un paso incremental y controlado.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Activar el Event Publication Registry sin configurar una política de <strong>reintento y purga de eventos completados</strong> (<code>IncompleteEventPublications</code> / <code>CompletedEventPublications</code>): la tabla <code>event_publication</code> crecerá indefinidamente degradando la base de datos.
</div>
""",
        },
        {
            "id": "sol-014",
            "q_id": "q-014",
            "num": "S14 (2.4):",
            "short_num": "S14",
            "title": "Diseño de Agregados DDD con Spring Data JPA y prevención de modelos anémicos",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> En DDD, un <strong>Agregado</strong> no es un grafo de tablas conectadas por foreign keys de JPA, sino una <strong>frontera de consistencia transaccional</strong> que protege invariantes de negocio reales. El diseño original falla porque acopla múltiples agregados en una sola transacción (contención de locks y cargas N+1) y usa un <em>Anemic Domain Model</em> donde cualquiera puede mutar el estado con setters rompiendo reglas de negocio.</p>
<ul>
  <li><strong>Cuatro reglas prácticas de diseño de Agregados (Vaughn Vernon):</strong>
    (1) Modelar invariantes verdaderos dentro de la frontera (ej. <code>Order</code> + sus <code>OrderLine</code>s para garantizar importe total coherente);
    (2) Mantener agregados pequeños;
    (3) <strong>Referenciar otros agregados exclusivamente por ID</strong> (<code>CustomerId</code>, <code>ProductId</code>), nunca mediante <code>@ManyToOne</code> entre agregados distintos;
    (4) Usar consistencia eventual (eventos) para actualizar otros agregados (como descontar inventario).</li>
  <li><strong>Modelo Rico + Concurrencia Optimista:</strong> Eliminar setters públicos, exponer métodos en lenguaje ubicuo (<code>addItem()</code>, <code>confirm()</code>), devolver colecciones inmutables y proteger el Aggregate Root con <code>@Version</code>.</li>
</ul>
<pre><code>@Entity
@Table(name = "orders")
public class Order {
  @Id private UUID id;
  @Version private Long version;
  @Embedded private CustomerId customerId; // Referencia por ID, no @ManyToOne
  @Enumerated(EnumType.STRING) private OrderStatus status;
  @OneToMany(cascade = CascadeType.ALL, orphanRemoval = true)
  @JoinColumn(name = "order_id")
  private List&lt;OrderLine&gt; lines = new ArrayList&lt;&gt;();

  protected Order() {} // Requerido por JPA

  public void addItem(ProductId productId, int qty, Money unitPrice) {
    if (status != OrderStatus.DRAFT) {
      throw new IllegalStateException("Solo pedidos DRAFT aceptan líneas");
    }
    this.lines.add(new OrderLine(productId, qty, unitPrice));
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Un único repositorio por Aggregate Root (<code>OrderRepository</code>; nunca <code>OrderLineRepository</code>). Si una pantalla necesita listar pedidos junto con el nombre del cliente, no rompas los agregados añadiendo <code>@ManyToOne</code>: resuelve la consulta de lectura mediante una <strong>proyección DTO / query de lectura (estilo CQRS ligero)</strong>.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Colocar <code>@Data</code> de Lombok en entidades JPA o exponer <code>getLines()</code> devolviendo la lista mutable interna (permite añadir líneas sin pasar por las invariantes del Aggregate Root y rompe <code>equals/hashCode</code> con proxies de Hibernate).
</div>
""",
        },
        {
            "id": "sol-015",
            "q_id": "q-015",
            "num": "S15 (2.5):",
            "short_num": "S15",
            "title": "Entidades de Dominio vs Entidades JPA vs DTOs: pragmatismo en el mapeo",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Ninguno de los dos extremos del equipo tiene toda la razón. Un arquitecto distingue claramente dos fronteras con niveles de riesgo muy distintos:</p>
<ol>
  <li><strong>Frontera API externa (DTOs/Records vs Entidades JPA) — NO negociable:</strong> Nunca se deben exponer ni aceptar Entidades JPA en los <code>@RestController</code>. Hacerlo provoca vulnerabilidades de <em>Mass Assignment</em>, acopla el contrato REST a cambios de esquema SQL, dispara <code>LazyInitializationException</code> o serializaciones infinitas en JSON y filtra campos internos sensibles. Usa siempre Java <code>record</code> inmutables como Request/Response DTOs.</li>
  <li><strong>Frontera interna (Entidad de Dominio vs Entidad JPA) — Decisión pragmática según subdominio:</strong></li>
</ol>
<table>
  <thead>
    <tr><th>Contexto del módulo</th><th>Decisión recomendada</th><th>Justificación</th></tr>
  </thead>
  <tbody>
    <tr><td><strong>Core Domain complejo</strong> (reglas ricas, polimorfismo, múltiples stores)</td><td><strong>Separar</strong> Dominio puro y Entidad JPA + MapStruct en el adaptador.</td><td>Evita que restricciones de Hibernate (constructor vacío, no-final, lazy proxies) distorsionen el modelo de negocio.</td></tr>
    <tr><td><strong>Subdominios de soporte / CRUD</strong> (catálogos, configuración)</td><td><strong>Unificar</strong> Entidad de Dominio con anotaciones JPA (manteniendo DTOs en API).</td><td>Ahorra mapeo duplicado sin valor, conserva <em>dirty checking</em> automático de Hibernate y acelera la entrega.</td></tr>
  </tbody>
</table>
<pre><code>// DTO inmutable en frontera REST (siempre obligatorio)
public record CreateOrderRequest(
    @NotNull UUID customerId,
    @NotEmpty List&lt;OrderItemDto&gt; items) {}

// Mapper compilado (cero reflexión en runtime) con MapStruct
@Mapper(componentModel = "spring")
public interface OrderPersistenceMapper {
  OrderJpaEntity toJpa(Order domain);
  Order toDomain(OrderJpaEntity entity);
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Separar Entidad de Dominio y Entidad JPA tiene un coste oculto en Hibernate: pierdes parcialmente el <em>dirty checking</em> transparente si reconstruyes toda la entidad JPA en cada guardado (puede provocar <code>DELETE</code> + <code>INSERT</code> en colecciones si no actualizas la instancia gestionada o usas JDBC/jOOQ). Usa MapStruct (generado en compilación) en lugar de mappers por reflexión como ModelMapper.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Activar <code>spring.jpa.open-in-view=true</code> (OSIV) para «arreglar» el <code>LazyInitializationException</code> al serializar entidades JPA en controladores: mantiene conexiones de base de datos abiertas durante toda la serialización HTTP y colapsa el pool bajo carga.
</div>
""",
        },
        {
            "id": "sol-016",
            "q_id": "q-016",
            "num": "S16 (2.6):",
            "short_num": "S16",
            "title": "Domain Events en Spring con @TransactionalEventListener y sus riesgos",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> El escenario expone los dos fallos más frecuentes al usar <code>@TransactionalEventListener(phase = AFTER_COMMIT)</code> en producción:</p>
<ol>
  <li><strong>Por qué la tabla de auditoría nunca se actualiza:</strong> En la fase <code>AFTER_COMMIT</code>, la transacción original <strong>ya ha finalizado su commit</strong>, pero sus recursos transaccionales siguen ligados brevemente al hilo. Si el listener invoca un repositorio JPA sin declarar explícitamente <code>@Transactional(propagation = Propagation.REQUIRES_NEW)</code>, Spring se une a una transacción ya cerrada y los cambios <strong>nunca se flushean ni se confirman</strong> (silenciosamente).</li>
  <li><strong>Por qué se pierden eventos al reiniciar el pod:</strong> <code>ApplicationEventPublisher</code> y <code>AbstractAggregateRoot</code> despachan eventos <strong>en memoria</strong>. Si ocurre un crash, un OOMKill o un error de red en el listener SMTP justo después del commit en BD, el evento desaparece para siempre.</li>
</ol>
<pre><code>// 1. Corrección mínima para escritura en BD en AFTER_COMMIT
@Component
public class LoanAuditListener {
  private final AuditRepository auditRepo;

  @TransactionalEventListener(phase = TransactionPhase.AFTER_COMMIT)
  @Transactional(propagation = Propagation.REQUIRES_NEW)
  public void onLoanApproved(LoanApprovedEvent event) {
    auditRepo.save(AuditEntry.from(event));
  }
}

// 2. Si la auditoría DEBE ser atómica con el préstamo: usar BEFORE_COMMIT
// 3. Si es un efecto externo crítico (email/Kafka): Transactional Outbox</code></pre>
<ul>
  <li><strong>Guía de selección de fase y mecanismo:</strong>
    Usa <code>BEFORE_COMMIT</code> (en la misma transacción) si la auditoría debe ser estrictamente atómica con el agregado.
    Usa <strong>Transactional Outbox</strong> (o el <em>Event Publication Registry</em> de Spring Modulith) cuando el efecto secundario involucre sistemas externos (email, broker, otro microservicio) y no puedas permitir pérdida de eventos.</li>
</ul>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Recuerda también otro detalle sutil de <code>@TransactionalEventListener</code>: si alguien publica el evento <strong>fuera</strong> de una transacción activa, el listener <strong>no se ejecutará</strong> salvo que configures <code>fallbackExecution = true</code>. Además, todos los listeners con Outbox deben ser <strong>idempotentes</strong> porque la entrega es <em>at-least-once</em>.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Asumir que <code>AbstractAggregateRoot</code> de Spring Data persiste automáticamente los eventos en base de datos. <code>AbstractAggregateRoot</code> solo mantiene una lista en memoria que Spring Data publica vía <code>ApplicationEventPublisher</code> al llamar a <code>save()</code>; sin Outbox, no ofrece durabilidad.
</div>
""",
        },
        {
            "id": "sol-017",
            "q_id": "q-017",
            "num": "S17 (2.7):",
            "short_num": "S17",
            "title": "Patrón Anti-Corruption Layer (ACL) ante un sistema legacy SOAP/ERP",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> El patrón <strong>Anti-Corruption Layer (ACL)</strong> actúa como una frontera de traducción y aislamiento que impide que el modelo caótico del ERP legacy (códigos <code>COD_EST_04</code>, fechas sin zona horaria, errores encapsulados en HTTP 200) se filtre hacia nuestro Bounded Context. Nuestro dominio nunca importa clases generadas por JAXB/WSDL ni conoce el vocabulario del ERP.</p>
<ul>
  <li><strong>Anatomía de un ACL en Spring Boot 3:</strong>
    (1) <strong>Puerto de Salida en Dominio/Aplicación:</strong> interfaz limpia en nuestro Lenguaje Ubicuo (ej. <code>ExternalBillingGateway</code> con <code>Invoice</code>, <code>InvoiceStatus</code>, <code>Instant</code>);
    (2) <strong>Cliente de Transporte aislado:</strong> <code>WebServiceTemplate</code> o <code>RestClient</code> con timeouts estrictos y resiliencia (Circuit Breaker / Retry en errores transitorios);
    (3) <strong>Traductor bidireccional (Translator):</strong> mapea estados, fechas con <code>ZoneId</code> explícito y convierte los códigos de error embebidos en HTTP 200 en excepciones semánticas de dominio (<code>ErpRejectedInvoiceException</code>, <code>ErpUnavailableException</code>).</li>
</ul>
<pre><code>@Component
public class LegacyErpBillingAcl implements ExternalBillingGateway {
  private final LegacySoapClient soapClient;
  private final ErpInvoiceTranslator translator;

  @Override
  @CircuitBreaker(name = "legacyErp")
  public ExternalInvoiceRef registerInvoice(Invoice invoice) {
    ErpXmlRequest req = translator.toSoapRequest(invoice);
    ErpXmlResponse res = soapClient.send(req);
    // Inspeccionar error lógico aunque el transporte sea HTTP 200
    if (!"OK".equals(res.getCodRetorno())) {
      throw translator.toDomainException(res.getCodRetorno(), res.getMsg());
    }
    return translator.toExternalRef(res);
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Un ACL puede residir como un paquete adaptador dentro de tu servicio (bajo coste operativo, ideal cuando solo un servicio habla con el ERP) o desplegarse como un <strong>microservicio ACL independiente</strong> cuando 5+ servicios modernos necesitan consumir el mismo ERP legacy y quieres centralizar la traducción, el throttling y la caché protectora.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Generar clases Java desde el WSDL del ERP y utilizarlas directamente en los <code>@Service</code> o en los DTOs de nuestra API REST. Cuando el ERP cambie un campo o finalmente sea reemplazado por un SaaS moderno, tendrás que reescribir toda tu aplicación.
</div>
""",
        },
        {
            "id": "sol-018",
            "q_id": "q-018",
            "num": "S18 (2.8):",
            "short_num": "S18",
            "title": "Migración Strangler Fig de un monolito Spring legado con cero downtime",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> El patrón <strong>Strangler Fig</strong> reemplaza capacidades del monolito de forma incremental y reversible sin «Big Bang». El mayor riesgo en un módulo acoplado a tablas compartidas no es el enrutamiento HTTP, sino la <strong>transición segura de la autoridad de datos</strong>.</p>
<ol>
  <li><strong>Paso 1 — Fachada de intercepción:</strong> Colocar un API Gateway (Spring Cloud Gateway / Envoy) delante del monolito enrutando el 100% del tráfico al legado.</li>
  <li><strong>Paso 2 — Replicación inicial vía CDC (evitar Dual-Write):</strong> Crear la base de datos propia del nuevo <code>inventory-service</code> y poblarla mediante <em>Change Data Capture</em> (Debezium sobre WAL/binlog) desde las tablas de inventario del monolito. El monolito sigue siendo el único escritor (<em>source of truth</em>).</li>
  <li><strong>Paso 3 — Shadow Traffic (Dark Launch) en lecturas:</strong> El Gateway duplica peticiones <code>GET</code> al nuevo servicio en segundo plano y se comparan automáticamente respuestas, latencias y errores sin afectar al usuario.</li>
  <li><strong>Paso 4 — Corte gradual de lecturas (Canary):</strong> Desviar 5% &rarr; 25% &rarr; 100% de lecturas al nuevo servicio mediante feature flags / weighted routing.</li>
  <li><strong>Paso 5 — Transición de escrituras con sincronización inversa temporal:</strong> Redirigir escrituras al nuevo servicio (nueva fuente de verdad) y propagar eventos/CDC de vuelta al monolito (si otros módulos legados aún leen esas tablas) hasta eliminar todas las dependencias directas SQL del monolito (reemplazándolas por API/eventos).</li>
  <li><strong>Paso 6 — Retiro del código legado:</strong> Eliminar tablas y endpoints antiguos del monolito tras superar el periodo de estabilización.</li>
</ol>
<pre><code># Spring Cloud Gateway: desvío gradual (Canary) por peso
spring:
  cloud:
    gateway:
      routes:
        - id: inventory-new
          uri: http://inventory-service:8080
          predicates: [Path=/api/v1/inventory/**, Weight=inv, 20]
        - id: inventory-legacy
          uri: http://legacy-monolith:8080
          predicates: [Path=/api/v1/inventory/**, Weight=inv, 80]</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  <strong>Nunca uses Dual-Write síncrono desde la aplicación</strong> (escribir en BD vieja y BD nueva en el mismo método) como estrategia de migración: sin transacciones distribuidas XA, cualquier caída parcial deja ambas bases desincronizadas silenciosamente. CDC (Debezium) + reconciliación periódica ofrece un camino determinista y con rollback inmediato.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Proponer «compartir la misma base de datos entre el monolito y el nuevo microservicio de forma indefinida» o planificar un corte nocturno Big Bang sin plan de rollback de datos si algo falla tras 4 horas en producción.
</div>
""",
        },
        {
            "id": "sol-019",
            "q_id": "q-019",
            "num": "S19 (2.9):",
            "short_num": "S19",
            "title": "Clean Architecture vs Vertical Slice Architecture en Spring Boot",
            "level_label": "Architect",
            "level_class": "architect",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> Organizar paquetes por capas técnicas (<code>controllers/</code>, <code>services/</code>, <code>repositories/</code>) maximiza el <strong>acoplamiento horizontal</strong>: una única funcionalidad se dispersa en 6 carpetas y todos los desarrolladores editan los mismos «God Services» (ej. <code>OrderService</code> de 1.500 líneas). Tanto Clean/Hexagonal bien empaquetada por feature como <strong>Vertical Slice Architecture (VSA)</strong> buscan restaurar la cohesión por caso de uso, pero difieren en cuánta estructura imponen.</p>
<table>
  <thead>
    <tr><th>Criterio</th><th>Clean / Hexagonal Architecture</th><th>Vertical Slice Architecture (VSA)</th></tr>
  </thead>
  <tbody>
    <tr><td><strong>Eje de organización</strong></td><td>Capas concéntricas (Domain &rarr; Use Cases &rarr; Adapters).</td><td>Rebanadas autónomas por caso de uso (<code>cancelorder/</code>, <code>getorderhistory/</code>).</td></tr>
    <tr><td><strong>Uniformidad</strong></td><td>Alta: casi todos los flujos atraviesan puertos, dominio y mappers.</td><td>Baja/Adaptativa: cada slice elige la herramienta óptima (jOOQ/SQL en lecturas, DDD en comandos).</td></tr>
    <tr><td><strong>Riesgo principal</strong></td><td>Sobreingeniería en queries simples y demasiada indirección.</td><td>Duplicación de reglas de negocio críticas si no se extraen al dominio compartido.</td></tr>
  </tbody>
</table>
<p><strong>El patrón ganador en producción (Enfoque Híbrido):</strong> Organizar por <strong>Vertical Slices en la frontera de casos de uso</strong> (un paquete por feature con su Controller/Endpoint, Request/Response record y Handler) delegando las reglas complejas de escritura en un <strong>núcleo de Agregados de Dominio</strong> compartido dentro del módulo, mientras los slices de consulta leen directamente vía proyecciones optimizadas (CQRS ligero).</p>
<pre><code>// Slice de lectura optimizado (sin capas ni entidades JPA innecesarias)
package com.acme.orders.features.getsummary;

@RestController
class GetOrderSummaryEndpoint {
  private final JdbcClient jdbc;
  GetOrderSummaryEndpoint(JdbcClient jdbc) { this.jdbc = jdbc; }

  @GetMapping("/api/orders/{id}/summary")
  OrderSummaryDto handle(@PathVariable UUID id) {
    return jdbc.sql("SELECT id, status, total FROM orders WHERE id = ?")
        .param(id).query(OrderSummaryDto.class).single();
  }
}</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Usar <em>package-private</em> en Spring Boot 3 dentro de cada Vertical Slice reduce drásticamente el radio de explosión: solo las clases que de verdad forman el contrato del módulo son <code>public</code>, minimizando conflictos de merge entre squads.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Tratar Vertical Slice como excusa para escribir lógica de negocio duplicada en controladores sin modelo de dominio (<em>Transaction Script</em> descontrolado), o forzar un mapeo de 4 capas en un simple endpoint de consulta paginada.
</div>
""",
        },
        {
            "id": "sol-020",
            "q_id": "q-020",
            "num": "S20 (2.10):",
            "short_num": "S20",
            "title": "Shared Kernel vs librerías corporativas: controlando el acoplamiento distribuido",
            "level_label": "Staff / Principal",
            "level_class": "staff",
            "content_html": r"""
<p><strong>Respuesta Arquitectónica:</strong> El paquete <code>acme-common-domain</code> que comparte entidades JPA, DTOs y eventos entre 15 microservicios es el antipatrón clásico que destruye el principal beneficio de los microservicios: el <strong>despliegue independiente</strong>. Cuando una librería compartida contiene modelo de negocio, cada cambio obliga a despliegues en tren (<em>lock-step deployment</em>), creando un monolito distribuido.</p>
<ul>
  <li><strong>Qué SÍ pertenece a librerías corporativas (Platform Starters):</strong> Infraestructura transversal completamente agnóstica al negocio — seguridad JWT/OAuth2, propagación de trazas OpenTelemetry, formato estándar de errores (RFC 9457 <code>ProblemDetail</code>), resiliencia y logging estructurado.</li>
  <li><strong>Qué NO debe compartirse nunca:</strong> Entidades JPA, esquemas de base de datos, servicios con reglas de negocio ni modelos de dominio completos. Un <strong>Shared Kernel</strong> en DDD es una excepción rara y mínima (ej. un Value Object estable como <code>Money</code> o <code>TenantId</code>) que requiere acuerdo explícito entre los equipos dueños.</li>
  <li><strong>Cómo gobernar contratos entre servicios:</strong>
    (1) Definir contratos como <strong>esquemas neutrales al lenguaje</strong> (OpenAPI para REST, Avro/Protobuf con Schema Registry para Kafka/eventos) en lugar de compartir JARs de clases Java;
    (2) Cada consumidor genera/define su propia vista mínima de los campos que necesita (<em>Tolerant Reader</em>);
    (3) Aplicar <strong>Expand-and-Contract</strong> (cambios aditivos compatibles hacia atrás primero, migrar consumidores y retirar el campo obsoleto después) verificado con Consumer-Driven Contract Testing (Spring Cloud Contract / Pact).</li>
</ul>
<pre><code>// Tolerant Reader en consumidor: solo mapea lo que su Bounded Context usa
@JsonIgnoreProperties(ignoreUnknown = true)
public record OrderPlacedPayload(
    UUID orderId,
    BigDecimal totalAmount,
    String currency
) {}

// Evolución Expand-and-Contract en productor:
// v1: { "price": 100 }
// v1.1 (Expand): { "price": 100, "amount": { "value": 100, "ccy": "EUR" } }
// v2 (Contract, tras migrar consumidores): retirar "price"</code></pre>
<div class="callout callout-tip">
  <div class="callout-title">Trade-off de Arquitecto</div>
  Un poco de <strong>duplicación controlada de DTOs</strong> entre microservicios es mucho más barata que el acoplamiento binario mediante JARs compartidos. Reserva el versionado estricto (SemVer + deprecation policy con fechas de sunset) para los Starters de plataforma y exige compatibilidad <code>BACKWARD</code> en el Schema Registry como gate automático de CI.
</div>
<div class="callout callout-warning">
  <div class="callout-title">Trampa de Entrevista / Red Flag</div>
  Proponer resolver el problema «publicando snapshots o usando un monorepo para compilar los 15 servicios juntos». Un monorepo mejora la visibilidad, pero si los servicios comparten entidades de dominio y deben desplegarse simultáneamente, el acoplamiento distribuido sigue intacto.
</div>
""",
        },
    ],
}

MODULES_CORE_ARCH = [MODULE_CORE_IOC, MODULE_CLEAN_HEXAGONAL_DDD]
