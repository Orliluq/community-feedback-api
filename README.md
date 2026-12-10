# Community Feedback API 🦙

Una API REST para recopilar y gestionar comentarios de la comunidad, construida con FastAPI y desarrollada mediante flujos de ingeniería asistida por IA.

Este proyecto demuestra cómo combinar **Kiro Specs, Steering, Hooks y pruebas automatizadas** para construir una API REST pequeña, estructurada y fácil de probar.

## Funcionalidades

- Enviar comentarios de la comunidad.
- Listar todas las entradas de feedback.
- Consultar un comentario por su ID.
- Actualizar el estado de un comentario.
- Validar los datos de entrada.
- Manejar errores HTTP de forma consistente.
- Ejecutar pruebas de integración automatizadas con una base de datos SQLite aislada.

## Stack Tecnológico

| Tecnología | Propósito |
|---|---|
| Python 3.11.5 / 3.12.10 | Entornos de ejecución validados |
| FastAPI | Framework para la API REST |
| SQLAlchemy 2.x | ORM de base de datos |
| Pydantic 2.x | Validación de datos |
| SQLite | Base de datos local |
| Pytest | Pruebas automatizadas |

## Prerrequisitos

- Python 3.11.5 (o Python 3.12+)
- pip
- Git

`Python 3.11.5` es la versión utilizada en la ejecución documentada originalmente (también validada en `Python 3.12.10`).

## Instalación

Clona el repositorio:

```bash
git clone <URL_DEL_REPOSITORIO_GITHUB>
cd community-feedback-api
```

Crea un entorno virtual:

```bash
python -m venv .venv
```

Actívalo según tu terminal.

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Git Bash:

```bash
source .venv/Scripts/activate
```

macOS / Linux:

```bash
source .venv/bin/activate
```

Instala las dependencias:

```bash
python -m pip install -r requirements.txt
```

## Ejecución de la API

Inicia el servidor de desarrollo:

```bash
python -m uvicorn app.main:app --reload
```

La API estará disponible en:

`http://127.0.0.1:8000`

Documentación interactiva (Swagger UI):

`http://127.0.0.1:8000/docs`

## Endpoints de la API

| Método | Endpoint | Descripción |
|---|---|---|
| POST | `/feedback` | Crear un comentario |
| GET | `/feedback` | Listar comentarios |
| GET | `/feedback/{id}` | Consultar comentario por ID |
| PATCH | `/feedback/{id}` | Actualizar estado del comentario |

### Categorías de feedback

- `bug`
- `idea`
- `question`

### Estados de feedback

- `new`
- `triaged`
- `resolved`

### Ejemplo: Crear feedback

```json
{
  "message": "I would like more AWS workshops.",
  "category": "idea"
}
```

Respuesta esperada: `201 Created`.

### Ejemplo: Actualizar estado del feedback

```json
{
  "status": "triaged"
}
```

Respuesta esperada: `200 OK`.

## Ejecución de Pruebas

Ejecuta la suite completa de pruebas:

```bash
python -m pytest -q
```

Para obtener la salida detallada de cada prueba:

```bash
python -m pytest -v
```

### Resultados verificados de las pruebas

Última ejecución documentada:

```text
14 passed, 2 warnings in 0.37s
```

Los escenarios de prueba cubren:

- Creación exitosa de feedback.
- Validación de datos de entrada.
- Campos requeridos faltantes.
- Categorías y estados inválidos.
- Listado de feedback.
- Consulta de registros existentes e inexistentes.
- Actualización del estado de un feedback.
- Respuestas de error HTTP.

### Aislamiento de pruebas

Las pruebas de integración utilizan fixtures definidos en `tests/conftest.py` y una base de datos SQLite temporal.

La configuración de pruebas sobrescribe la dependencia de base de datos de la aplicación (`get_db`), manteniendo los datos de prueba completamente separados de la base de datos de desarrollo (`feedback.db`).

## Ingeniería Asistida por IA con Kiro

Este proyecto fue desarrollado utilizando Kiro para explorar un flujo de trabajo estructurado y asistido por agentes.

### Specs

Se crearon dos especificaciones de funcionalidades:

- `community-feedback-api`: requisitos, diseño técnico y tareas de implementación.
- `document-test-execution-in-readme`: requisitos y tareas relacionadas con la documentación.

Cada especificación sigue un flujo de trabajo **Requirements-First**.

### Steering

El proyecto utiliza instrucciones persistentes de desarrollo en:

`.kiro/steering/project-standards.md`

Estas instrucciones definen:

- Propósito del proyecto y stack tecnológico.
- Convenciones de arquitectura.
- Estándares de código.
- Consideraciones de seguridad.
- Expectativas de pruebas.

### Hooks

Hay un Hook de ejecución posterior a tareas configurado en:

`.kiro/hooks/run-tests-after-spec-task.json`

Ejecuta:

```bash
python -m pytest -q
```

El tiempo límite configurado (`timeout`) es de 120 segundos.

**Nota de verificación:** La configuración del Hook ha sido creada y su sintaxis JSON validada. Su ejecución automática tras completar una tarea de Spec en Kiro IDE todavía está pendiente de verificación.

## Visual Project Workflows

Este repositorio incluye diagramas visuales que documentan tanto el **ciclo de desarrollo asistido por Kiro** como el **flujo en tiempo de ejecución de la API**.

- **Dashboard HTML Interactivo:** [docs/kiro-development-workflow.html](docs/kiro-development-workflow.html)
- **Fuente Mermaid (Flujo Kiro):** [docs/kiro-development-workflow.mmd](docs/kiro-development-workflow.mmd)
- **Fuente Mermaid (Flujo de la API):** [docs/api-runtime-flow.mmd](docs/api-runtime-flow.mmd)

### Cómo abrir la visualización interactiva localmente

La visualización interactiva es una página autónoma en HTML, CSS y JavaScript vanilla sin dependencias externas.

1. **Apertura directa:** Abre [docs/kiro-development-workflow.html](docs/kiro-development-workflow.html) directamente en tu navegador web (haciendo doble clic sobre el archivo o ejecutando `start docs\kiro-development-workflow.html` en Windows PowerShell / `open docs/kiro-development-workflow.html` en macOS).
2. **Servidor HTTP local (opcional):** Desde la raíz del proyecto, ejecuta:
   ```bash
   python -m http.server 8080
   ```
   Luego abre `http://127.0.0.1:8080/docs/kiro-development-workflow.html`.

### Diagrama 1: Kiro Development Workflow

Ilustra el flujo de ingeniería en 7 etapas desde la idea inicial del desarrollador, pasando por las Specs (Requirements-First), las reglas persistentes de Steering, la generación de código, el Agent Hook `PostTaskExec` (configurado, con ejecución automática aún pendiente de verificación), la evaluación `PASS` / `FAIL` de las pruebas y la entrega final.

```mermaid
flowchart TD
    S1["STAGE 1: DEVELOPER / IDEA<br/>Define problem, goal, and core API features"]
    S2["STAGE 2: SPECS (Requirements-First)<br/>requirements.md | design.md | tasks.md"]
    S3["STAGE 3: STEERING<br/>.kiro/steering/project-standards.md<br/>Tech & Architecture | Code Style | Security | Testing"]
    S4["STAGE 4: IMPLEMENTATION<br/>FastAPI app | SQLAlchemy models | Pydantic schemas<br/>Database layer | API routes | Pytest tests"]
    S5["STAGE 5: AGENT HOOK<br/>.kiro/hooks/run-tests-after-spec-task.json<br/>PostTaskExec -> python -m pytest -q -> Return results to agent<br/>(Configured; automatic execution pending verification)"]
    S6{"STAGE 6: TESTING<br/>Hook reports test outcome to agent<br/>(Never alters code to hide errors)"}
    PASS["PASS<br/>14/14 tests passed -> Human review -><br/>Approve changes -> Git commit -> GitHub push"]
    FAIL["FAIL<br/>Show errors -> Investigate failure -><br/>Create fix task -> Review -> Re-run tests"]
    S7["STAGE 7: DELIVERY<br/>github.com/Orliluq/community-feedback-api<br/>14 integration tests passed | FastAPI + SQLite<br/>Kiro Specs | Steering | Hook config | Public repo"]

    S1 --> S2
    S2 --> S4
    S3 -.->|"Persistent context & standards"| S2
    S3 -.->|"Guides implementation"| S4
    S4 --> S5
    S5 --> S6
    S6 -->|"PASS"| PASS
    S6 -->|"FAIL"| FAIL
    FAIL -.->|"Fix task & re-verify"| S4
    PASS --> S7
```

### Diagrama 2: API Runtime Flow

Ilustra cómo las solicitudes HTTP entrantes recorren FastAPI, el router de feedback, la validación con Pydantic, el ORM SQLAlchemy y SQLite (`./feedback.db`), junto con la base de datos SQLite temporal aislada que utiliza Pytest (`tests/conftest.py`).

```mermaid
flowchart TD
    CLIENT["API CLIENT<br/>HTTP Consumer / Swagger UI"]
    REQ["HTTP REQUEST<br/>JSON payload & path params"]
    APP["FASTAPI APPLICATION<br/>app/main.py (lifespan -> Base.metadata.create_all)"]
    ROUTER["FEEDBACK ROUTER<br/>app/routes/feedback.py"]

    OP1["POST /feedback<br/>Crear comentario"]
    OP2["GET /feedback<br/>Listar comentarios"]
    OP3["GET /feedback/{id}<br/>Consultar comentario"]
    OP4["PATCH /feedback/{id}<br/>Actualizar estado"]

    PYD["PYDANTIC VALIDATION<br/>app/schemas.py<br/>FeedbackCreate | FeedbackUpdate | CategoryEnum | StatusEnum"]
    ORM["SQLALCHEMY ORM<br/>app/models.py & app/database.py<br/>Feedback model | get_db() SessionLocal"]
    DB[("SQLITE DATABASE<br/>./feedback.db")]
    RESP["JSON RESPONSE<br/>FeedbackResponse / HTTP Status"]

    R201["201 Created"]
    R200["200 OK"]
    R404["404 Not Found"]
    R422["422 Unprocessable Entity"]

    TEST_RUN["Pytest Runner<br/>tests/test_feedback.py (14 tests)"]
    TEST_CLIENT["TestClient + override_get_db<br/>tests/conftest.py"]
    TEST_DB[("Temporary SQLite DB<br/>tempfile.mkstemp(.db)<br/>Isolated from feedback.db")]

    CLIENT --> REQ
    REQ --> APP
    APP --> ROUTER

    ROUTER --> OP1
    ROUTER --> OP2
    ROUTER --> OP3
    ROUTER --> OP4

    OP1 --> PYD
    OP2 --> ORM
    OP3 --> PYD
    OP4 --> PYD

    PYD -->|"Valid input"| ORM
    PYD -.->|"Invalid payload / ID format"| R422
    ORM --> DB
    DB --> ORM
    ORM -->|"Created"| R201
    ORM -->|"Found / Listed / Updated"| R200
    ORM -.->|"ID not found"| R404

    R201 --> RESP
    R200 --> RESP
    R404 --> RESP
    R422 --> RESP
    RESP --> CLIENT

    TEST_RUN --> TEST_CLIENT
    TEST_CLIENT -->|"Overrides get_db"| APP
    TEST_CLIENT --> TEST_DB
```

## Estructura del Proyecto

```text
community-feedback-api/
│
├── .kiro/
│   ├── hooks/
│   │   └── run-tests-after-spec-task.json
│   ├── specs/
│   │   ├── community-feedback-api/
│   │   │   ├── requirements.md
│   │   │   ├── design.md
│   │   │   ├── tasks.md
│   │   │   └── .config.kiro
│   │   └── document-test-execution-in-readme/
│   │       ├── requirements.md
│   │       ├── design.md
│   │       ├── tasks.md
│   │       └── .config.kiro
│   └── steering/
│       └── project-standards.md
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── routes/
│       ├── __init__.py
│       └── feedback.py
│
├── docs/
│   ├── api-runtime-flow.mmd
│   ├── kiro-development-workflow.html
│   └── kiro-development-workflow.mmd
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   └── test_feedback.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## Consideraciones de Seguridad

- Validación de entrada mediante Pydantic.
- SQLAlchemy ORM para operaciones de base de datos.
- Sin exposición de trazas internas (`stack traces`) en las respuestas de la API.
- Sin secretos ni credenciales confirmados en el repositorio.
- Base de datos local y archivos temporales excluidos mediante `.gitignore`.

La autenticación y la autorización quedan intencionalmente fuera del alcance de este proyecto educativo.

## Estado del Proyecto

- [x] Estructura del proyecto creada.
- [x] Capa de base de datos implementada.
- [x] Esquemas Pydantic implementados.
- [x] Endpoints REST implementados.
- [x] Pruebas de integración automatizadas creadas.
- [x] 14 pruebas aprobadas.
- [x] Kiro Specs y Steering documentados.
- [x] Configuración del Hook creada.
- [x] Repositorio público en GitHub publicado.
- [ ] Ejecución automática del Hook verificada.


---

Construido como un experimento práctico de ingeniería de software asistida por IA.

**Code with heart — Create with soul.** 💜
