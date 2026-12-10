# Arquitectura de Remedia: agente de acciones correctivas PIMS

## 1. Diseño del agente

| Elemento | Definición |
|----------|-----------|
| **Objetivo** | Convertir las brechas de una evaluación de privacidad (ISO/IEC 27701 + Ley N.° 29733) en planes de acción correctiva trazables, y llevar su seguimiento hasta verificar la eficacia, como exige la cláusula 10.2 de ISO/IEC 27001 (heredada por ISO/IEC 27701). |
| **Datos** | Brechas del informe de evaluación (entrada A1: código, controles, hallazgo, estado NC/P/SE, riesgo, recomendación), organización y roles (A2), fecha de inicio (A3), evidencias de cierre y mediciones que registran los responsables. Catálogo de 36 controles para las referencias normativas. |
| **Contexto** | El skill `acciones-correctivas` (SKILL.md + `criterios-acciones.md`) como system prompt. El skill `evaluacion-pims` solo se usa en la ruta opcional en la que el agente genera las brechas. |
| **Herramientas** | **Planificador:** `listar_brechas`, `crear_plan`, `ver_cobertura`, `finalizar_plan`, `consultar_referencia`. **Verificador:** `ver_plan`, `dictaminar_acciones`, `dictaminar_plan`, `replantear_plan`, `consultar_referencia`. **Evaluador (opcional):** `obtener_contexto`, `listar_controles_aplicables`, `registrar_resultados`, `ver_progreso`, `finalizar_evaluacion`. |
| **Salidas** | Plan de acciones correctivas (contención, causa raíz, acciones, evidencia, eficacia), tablero de seguimiento, cronograma, dictámenes de cierre y eficacia, versiones de los planes replanteados y traza auditable. |
| **Reglas (guardarraíles en código)** | Toda brecha NC/P queda en un plan correctivo y toda SE en uno de verificación. La causa raíz no puede ser "error humano" ni "falta de presupuesto". Hay de 3 a 5 porqués y de 1 a 4 acciones con un solo responsable. Los plazos dependen del riesgo (Alto ≤ 90, Medio ≤ 180, Bajo ≤ 365 días) y la contención va en ≤ 7 días. La verificación de eficacia se fija entre 30 y 90 días. **No se acepta una acción sin evidencia presentada, no se cierra un plan con acciones abiertas, no se dictamina eficacia sin medición del indicador y un replanteamiento no puede repetir la misma causa raíz.** |

**Principio de diseño: el modelo propone y el código decide.** El LLM analiza causas, agrupa brechas, redacta acciones y juzga si una evidencia prueba el entregable. El código valida cada propuesta, calcula el riesgo del plan, las fechas, los indicadores del tablero y la reincidencia, y bloquea los cambios de estado que no cumplen la cláusula 10.2.

**Proveedor del modelo intercambiable:** Google Gemini (plan gratuito, por defecto), Claude o cualquier API compatible con OpenAI (Groq, OpenRouter, Ollama local).

## 2. Diagrama de arquitectura (despliegue)

```mermaid
flowchart LR
    U([Oficial de datos /<br/>responsables de acciones]) -- HTTPS --> C[Nginx<br/>TLS + HSTS]
    P[[Informe de evaluación<br/>Priva · sección 5]] -. importar .-> UI
    C --> UI

    subgraph VPS["VPS · Docker Compose"]
        C
        subgraph W["Contenedor web · Flask + Gunicorn"]
            UI[Interfaz web<br/>login · CSRF]
            API[API JSON]
            IMP[Importador<br/>de brechas A1]
            ORQ[Orquestador<br/>flujos + validadores]
            PL[Agente Planificador<br/>cl. 10.2 a–c]
            VE[Agente Verificador<br/>cl. 10.2 d–e]
            EV[Agente Evaluador<br/>opcional]
            HER[Herramientas +<br/>reglas deterministas]
            TAB[Tablero y documentos<br/>plan · cronograma]
            SK[(skills/<br/>acciones-correctivas<br/>evaluacion-pims)]
            UI --> IMP
            UI --> ORQ
            API --> TAB
            ORQ --> PL
            ORQ --> VE
            ORQ -.-> EV
            PL --> HER
            VE --> HER
            EV --> HER
            PL -. lee .-> SK
            VE -. lee .-> SK
            UI --> TAB
        end
        DB[(PostgreSQL 16<br/>sin puerto público)]
        IMP --> DB
        HER <--> DB
        TAB --> DB
    end

    PL <-- tool use --> LLM[[LLM intercambiable<br/>Gemini gratis · Claude · Ollama]]
    VE <-- tool use --> LLM
    EV <-- tool use --> LLM
```

## 3. Diagrama de orquestación

```mermaid
flowchart TD
    A[Informe de evaluación<br/>sección 5: brechas] --> I[Importador<br/>código · controles · riesgo · NC/P/SE]
    A2[Opcional: Agente Evaluador<br/>skill evaluacion-pims] -.-> I
    I --> R[Revisión humana del estado<br/>NC / P / SE]
    R --> P1

    subgraph F1["Flujo 1 · Planificación · cl. 10.2 a–c"]
        P1[listar_brechas] --> P2[Agrupar por causa raíz común]
        P2 --> P3[crear_plan: contención ≤ 7 d ·<br/>5 porqués + categoría · 1–4 acciones ·<br/>evidencia · indicador + meta]
        P3 --> G{¿Cumple reglas?<br/>causa válida, plazos por riesgo,<br/>1 responsable}
        G -- No --> P3
        G -- Sí --> P4[ver_cobertura → finalizar_plan]
    end
    P4 --> V{Validador: ¿toda NC/P<br/>con plan y toda SE<br/>con verificación?}
    V -- No --> P3
    V -- SE pendientes tras reintentos --> AV[Plan de verificación automático]
    V -- Sí --> SEG
    AV --> SEG

    subgraph F2["Flujo 2 · Seguimiento · cl. 10.2 d–g"]
        SEG[Responsable registra avance:<br/>contención · evidencias · medición] --> V1[ver_plan]
        V1 --> V2[dictaminar_acciones<br/>acepta / rechaza evidencia]
        V2 --> V3{dictaminar_plan}
        V3 -- acciones abiertas --> EC[En curso]
        V3 -- todo con evidencia,<br/>sin medición --> CE[Cerrada]
        V3 -- medición ≥ meta --> EF[Eficaz]
        V3 -- medición < meta --> NE[No eficaz]
        NE --> RP[replantear_plan<br/>nueva causa raíz · versión +1]
        RP --> SEG
        EC --> SEG
        CE --> SEG
    end
    EF --> TB[Tablero: avance · eficacia · vencidas ·<br/>contención a tiempo · reincidencia]
    TB -. nuevo ciclo: reevaluar .-> A
```

## 4. Componentes

| Capa | Archivo | Responsabilidad |
|------|---------|-----------------|
| Entrada | `app/importador.py` | Lee la tabla de brechas del informe (pegado o .md), reconoce controles múltiples ("L1, M1"), tratamientos (T1…), riesgo y estado |
| Orquestación | `app/agentes/orquestador.py` | Flujo 1 (planificación) y flujo 2 (verificación), validación con retroalimentación, reintentos, reanudación tras corte de cuota y ejecución en segundo plano |
| Agentes | `app/agentes/motor.py`, `motor_compat.py` | Bucle de uso de herramientas sobre Claude o sobre APIs compatibles con OpenAI (Gemini), control de cuota y traza |
| Herramientas | `app/agentes/herramientas.py` | Lectura y escritura en la BD; cada herramienta valida las reglas antes de guardar |
| Reglas | `app/calculos.py` | Plazos por riesgo, causas inválidas, porqués, contención, fechas límite, vencimientos y tablero (§4 de los criterios) |
| Presentación | `app/routes.py`, `app/templates/ciclo.html` | Importación, revisión de brechas, lanzamiento, tablero, cronograma, planes, formulario de seguimiento y API JSON |
| Entregables | `app/informe.py` | Plan de acciones con el orden de secciones de la plantilla del skill, más versiones y dictámenes |
| Datos | `app/models.py`, `app/migraciones.py` + PostgreSQL | Ciclo, Brecha, PlanAccion, Accion, SeguimientoPlan y TrazaAgente; migración automática de columnas |
| Despliegue | `Dockerfile`, `docker-compose.yml`, `deploy/nginx/remedia.conf` | Imagen sin root, BD aislada, TLS automático |

## 5. Modelo de datos

```mermaid
erDiagram
    ORGANIZACION ||--o{ CICLO : "tiene (tabla evaluacion)"
    CICLO ||--o{ BRECHA : "importa (tabla resultado_control)"
    CONTROL ||--o{ BRECHA : "referencia"
    CICLO ||--o{ PLAN_ACCION : genera
    PLAN_ACCION }o--o{ BRECHA : "corrige (plan_brecha)"
    PLAN_ACCION ||--o{ ACCION : incluye
    PLAN_ACCION ||--o{ SEGUIMIENTO_PLAN : "se verifica con"
    CICLO ||--o{ TRAZA_AGENTE : registra
```

## 6. Estados de un plan (criterios-acciones §3)

```mermaid
stateDiagram-v2
    [*] --> Abierta: crear_plan
    Abierta --> EnCurso: primera evidencia aceptada
    EnCurso --> Cerrada: todas las acciones con evidencia
    Cerrada --> Eficaz: medición ≥ meta
    Cerrada --> NoEficaz: medición < meta
    NoEficaz --> Abierta: replantear_plan (versión + 1)
    Eficaz --> [*]
```
