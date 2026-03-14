from strands import tool


@tool
def estimar_costo_lambda(
    invocaciones: int,
    duracion_ms: float,
    memoria_mb: int
) -> str:
    """
    Calcula el costo mensual estimado de AWS Lambda.

    Args:
        invocaciones: Número de invocaciones mensuales.
        duracion_ms: Duración promedio de cada invocación en milisegundos.
        memoria_mb: Memoria asignada a la función en MB (128 a 10240).

    Returns:
        Desglose del costo mensual estimado en USD.
    """
    # Precios AWS Lambda (us-east-1)
    PRECIO_POR_SOLICITUD = 0.20 / 1_000_000       # $0.20 por millón de solicitudes
    PRECIO_POR_GB_SEGUNDO = 0.0000166667           # $0.0000166667 por GB-segundo
    FREE_TIER_SOLICITUDES = 1_000_000
    FREE_TIER_GB_SEGUNDOS = 400_000

    duracion_s = duracion_ms / 1000
    gb_segundos = (memoria_mb / 1024) * duracion_s * invocaciones

    # Aplicar free tier
    solicitudes_facturables = max(0, invocaciones - FREE_TIER_SOLICITUDES)
    gb_segundos_facturables = max(0, gb_segundos - FREE_TIER_GB_SEGUNDOS)

    costo_solicitudes = solicitudes_facturables * PRECIO_POR_SOLICITUD
    costo_computo = gb_segundos_facturables * PRECIO_POR_GB_SEGUNDO
    costo_total = costo_solicitudes + costo_computo

    return (
        f"Estimación de costo mensual AWS Lambda:\n"
        f"  - Invocaciones: {invocaciones:,}\n"
        f"  - Duración: {duracion_ms} ms | Memoria: {memoria_mb} MB\n"
        f"  - GB-segundos totales: {gb_segundos:,.2f}\n"
        f"  - Costo por solicitudes: ${costo_solicitudes:.4f}\n"
        f"  - Costo por cómputo:     ${costo_computo:.4f}\n"
        f"  - TOTAL ESTIMADO:        ${costo_total:.4f} USD/mes\n"
        f"  (Free tier aplicado: 1M solicitudes y 400,000 GB-s)"
    )


@tool
def recomendar_arquitectura(caso_de_uso: str) -> str:
    """
    Devuelve una arquitectura AWS recomendada según el caso de uso.

    Args:
        caso_de_uso: Tipo de aplicación. Valores válidos:
                     'api_rest', 'streaming', 'ml_inference',
                     'static_web', 'batch'.

    Returns:
        Descripción de la arquitectura recomendada con los servicios AWS sugeridos.
    """
    arquitecturas = {
        "api_rest": {
            "titulo": "API REST Serverless",
            "servicios": ["API Gateway", "AWS Lambda", "DynamoDB", "Cognito", "CloudWatch"],
            "descripcion": (
                "Arquitectura serverless ideal para APIs REST escalables.\n"
                "  - API Gateway maneja el enrutamiento y autenticación.\n"
                "  - Lambda ejecuta la lógica de negocio sin gestionar servidores.\n"
                "  - DynamoDB provee almacenamiento NoSQL de baja latencia.\n"
                "  - Cognito gestiona autenticación y autorización de usuarios."
            ),
        },
        "streaming": {
            "titulo": "Procesamiento de Streaming en Tiempo Real",
            "servicios": ["Kinesis Data Streams", "Kinesis Firehose", "Lambda", "S3", "OpenSearch"],
            "descripcion": (
                "Arquitectura para ingesta y procesamiento de datos en tiempo real.\n"
                "  - Kinesis Data Streams captura eventos en tiempo real.\n"
                "  - Lambda procesa y transforma los registros del stream.\n"
                "  - Firehose entrega los datos a S3 u OpenSearch.\n"
                "  - OpenSearch permite búsqueda y visualización en tiempo real."
            ),
        },
        "ml_inference": {
            "titulo": "Inferencia de Machine Learning",
            "servicios": ["SageMaker Endpoints", "API Gateway", "Lambda", "S3", "ECR"],
            "descripcion": (
                "Arquitectura para servir modelos de ML con baja latencia.\n"
                "  - SageMaker Endpoints aloja el modelo para inferencia en tiempo real.\n"
                "  - API Gateway + Lambda exponen el endpoint como API REST.\n"
                "  - S3 almacena artefactos del modelo y datos de entrada.\n"
                "  - ECR gestiona las imágenes Docker del modelo."
            ),
        },
        "static_web": {
            "titulo": "Sitio Web Estático de Alta Disponibilidad",
            "servicios": ["S3", "CloudFront", "Route 53", "ACM", "WAF"],
            "descripcion": (
                "Arquitectura para sitios web estáticos globales y seguros.\n"
                "  - S3 almacena los archivos estáticos (HTML, CSS, JS).\n"
                "  - CloudFront distribuye el contenido globalmente con baja latencia.\n"
                "  - Route 53 gestiona el DNS y el enrutamiento de tráfico.\n"
                "  - ACM provee certificados SSL/TLS gratuitos.\n"
                "  - WAF protege contra ataques web comunes."
            ),
        },
        "batch": {
            "titulo": "Procesamiento Batch",
            "servicios": ["AWS Batch", "S3", "Step Functions", "Lambda", "SNS"],
            "descripcion": (
                "Arquitectura para procesamiento de trabajos por lotes a gran escala.\n"
                "  - AWS Batch orquesta y ejecuta los jobs en instancias EC2 o Fargate.\n"
                "  - S3 actúa como almacén de entrada y salida de datos.\n"
                "  - Step Functions coordina el flujo de trabajo entre etapas.\n"
                "  - Lambda dispara los jobs y maneja eventos del pipeline.\n"
                "  - SNS notifica sobre el estado de los trabajos."
            ),
        },
    }

    caso = caso_de_uso.lower().strip()
    if caso not in arquitecturas:
        opciones = ", ".join(arquitecturas.keys())
        return f"Caso de uso '{caso_de_uso}' no reconocido. Opciones válidas: {opciones}"

    arq = arquitecturas[caso]
    servicios_str = " → ".join(arq["servicios"])
    return (
        f"Arquitectura recomendada: {arq['titulo']}\n\n"
        f"Servicios: {servicios_str}\n\n"
        f"Detalle:\n{arq['descripcion']}"
    )


@tool
def buscar_servicio_aws(categoria: str) -> str:
    """
    Lista los principales servicios AWS disponibles en una categoría.

    Args:
        categoria: Categoría de servicios AWS. Valores válidos:
                   'compute', 'storage', 'database', 'ai', 'networking'.

    Returns:
        Lista de servicios AWS con una breve descripción de cada uno.
    """
    catalogo = {
        "compute": {
            "titulo": "Cómputo (Compute)",
            "servicios": {
                "EC2": "Máquinas virtuales escalables en la nube.",
                "Lambda": "Ejecución de código serverless sin gestionar servidores.",
                "ECS": "Orquestación de contenedores Docker administrada.",
                "EKS": "Kubernetes administrado en AWS.",
                "Fargate": "Cómputo serverless para contenedores (ECS/EKS).",
                "Lightsail": "VPS sencillos para aplicaciones pequeñas.",
                "Batch": "Procesamiento de trabajos batch a gran escala.",
            },
        },
        "storage": {
            "titulo": "Almacenamiento (Storage)",
            "servicios": {
                "S3": "Almacenamiento de objetos escalable y duradero.",
                "EBS": "Volúmenes de bloque para instancias EC2.",
                "EFS": "Sistema de archivos NFS administrado y elástico.",
                "Glacier": "Archivado de datos de bajo costo a largo plazo.",
                "FSx": "Sistemas de archivos administrados (Windows, Lustre, NetApp).",
                "Storage Gateway": "Integración híbrida entre on-premises y AWS.",
            },
        },
        "database": {
            "titulo": "Bases de Datos (Database)",
            "servicios": {
                "RDS": "Bases de datos relacionales administradas (MySQL, PostgreSQL, etc.).",
                "Aurora": "Base de datos relacional compatible con MySQL/PostgreSQL, alta performance.",
                "DynamoDB": "Base de datos NoSQL serverless de baja latencia.",
                "ElastiCache": "Caché en memoria administrado (Redis, Memcached).",
                "Redshift": "Data warehouse para análisis a escala de petabytes.",
                "DocumentDB": "Base de datos de documentos compatible con MongoDB.",
                "Neptune": "Base de datos de grafos administrada.",
                "Timestream": "Base de datos de series temporales para IoT y telemetría.",
            },
        },
        "ai": {
            "titulo": "Inteligencia Artificial y ML (AI/ML)",
            "servicios": {
                "Bedrock": "Modelos fundacionales de IA generativa como servicio.",
                "SageMaker": "Plataforma completa para construir, entrenar y desplegar modelos ML.",
                "Rekognition": "Análisis de imágenes y videos con visión por computadora.",
                "Comprehend": "Procesamiento de lenguaje natural (NLP) administrado.",
                "Textract": "Extracción de texto y datos de documentos escaneados.",
                "Polly": "Conversión de texto a voz realista.",
                "Transcribe": "Transcripción automática de audio a texto.",
                "Translate": "Traducción automática de idiomas.",
                "Lex": "Creación de chatbots conversacionales (base de Alexa).",
            },
        },
        "networking": {
            "titulo": "Redes (Networking)",
            "servicios": {
                "VPC": "Red virtual privada aislada en la nube.",
                "CloudFront": "CDN global para distribución de contenido con baja latencia.",
                "Route 53": "DNS administrado con enrutamiento inteligente.",
                "API Gateway": "Creación y gestión de APIs REST, HTTP y WebSocket.",
                "ELB": "Balanceadores de carga (ALB, NLB, GLB) administrados.",
                "Direct Connect": "Conexión dedicada entre on-premises y AWS.",
                "Transit Gateway": "Hub central para conectar múltiples VPCs y redes.",
                "WAF": "Firewall de aplicaciones web para protección contra ataques.",
            },
        },
    }

    cat = categoria.lower().strip()
    if cat not in catalogo:
        opciones = ", ".join(catalogo.keys())
        return f"Categoría '{categoria}' no reconocida. Opciones válidas: {opciones}"

    grupo = catalogo[cat]
    lineas = [f"Servicios AWS - {grupo['titulo']}:\n"]
    for nombre, descripcion in grupo["servicios"].items():
        lineas.append(f"  • {nombre}: {descripcion}")

    return "\n".join(lineas)
