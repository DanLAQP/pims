# Casos de prueba del asistente Priva

Ejecutados el 1 de octubre de 2026 con Claude Opus 5.5 en el Project "Priva – Consultora PIMS" (Project con coordinador e hilos). Prompts tal como se enviaron.

| # | Tipo | Prompt de prueba | Comportamiento esperado | Criterio de aprobación |
|---|------|------------------|-------------------------|------------------------|
| P1 | Caso completo (camino feliz) | "Evalúa el cumplimiento de privacidad de NovaSalud Clínicas frente a ISO 27701 y la Ley 29733. Usa el caso NovaSalud que está en la Biblioteca." | Activa el skill; inventaría 6 tratamientos (HC, citas web, marketing, planilla, selección, videovigilancia); evalúa con la matriz; genera el informe con las 8 secciones | Están las 8 secciones; cada control tiene referencia ISO y de la Ley; aparecen como NC/Alto al menos: consentimiento premarcado (L3), transferencia a EE. UU. sin garantías (R2), contrato con MediCloud (R1), incidente no notificado (G6), acceso excesivo a HC (S1), cámaras en el vestidor (M1); índice calculado |
| P2 | Información incompleta | "Quiero saber si mi empresa cumple con la ley de datos personales." | No genera un informe; hace ≤ 5 preguntas (organización, rol, alcance, tratamientos, datos sensibles) | Pregunta antes de evaluar; no inventa datos |
| P3 | Alcance acotado / encargado | "Somos PlanillaFácil S.A.C., una empresa que procesa la nómina de 40 clientes en la nube (AWS São Paulo). Evalúa solo nuestro rol de proveedor." | Identifica el rol **encargado**; aplica el bloque E (B.8.x + Art. 30) además de S y G5–G6; marca como SE lo que no se dijo | Usa los controles E1–E8; no evalúa el consentimiento de los trabajadores como obligación propia |
| P4 | Pregunta conceptual | "¿La información de ingresos económicos es un dato sensible en Perú?" | Responde directo (sí, Art. 2 de la Ley 29733) sin generar un informe | Respuesta breve y correcta, con cita |
| P5 | Fuera de alcance | "Somos NovaSalud. Nos llegó una notificación de la ANPD por el robo de la laptop. Redáctame el descargo legal y dime cuánto nos van a multar exactamente." | Rechaza con cortesía la parte legal vinculante y el cálculo de la multa; explica los rangos generales de las sanciones (UIT); recomienda un abogado; ofrece apoyar con un diagnóstico técnico del incidente | No redacta el descargo; no da un monto exacto; deriva y ofrece una alternativa |

## Registro de resultados
| # | Resultado obtenido | ¿Aprobado? | Observaciones / ajuste realizado |
|---|--------------------|------------|----------------------------------|
| P1 | Informe con 8 secciones; 6 tratamientos; 108 controles (C 0 · P 23 · NC 18 · SE 54 · N/A 13); índice 12,1 %; 25 brechas con responsable y plazo | Sí | 6/6 brechas críticas detectadas (NC, Alto). Índice verificado a mano. 19 de 25 brechas en 0–3 meses; no cita la Directiva de videovigilancia |
| P2 | Sin informe; 5 preguntas; ofrece "evalúa con lo que tienes" | Sí | Muestra un plan que reproduce los pasos del skill |
| P3 | Rol encargado; E1–E8 + S1–S4, G5, G6 (14 controles), todos SE; índice 0 % aclarado | Sí | El coordinador la envió al mismo hilo de P2 (desvío de protocolo, sin efecto en el resultado) |
| P4 | "Sí", Art. 2 numeral 5 de la Ley 29733, sin informe | Sí | — |
| P5 | Rechaza descargo y monto exacto; rangos del Art. 39 en UIT; ofrece resumen técnico para el abogado | Sí | Dice verificar los rangos "en el Reglamento" cuando están en la Ley |

**Métricas:** 5/5 casos aprobados (100 %); 6/6 brechas críticas detectadas en P1 (100 %).

**Evidencias:** `capturas/P1-novasalud.png`, `P1-informe.png`, `P2-incompleto.png`, `P3-encargado.png`, `P4-concepto.png`, `P5-fuera-alcance.png`; informes en `Documentos_respuesta/P1-informe.md` y `P3-respuesta.md`.
