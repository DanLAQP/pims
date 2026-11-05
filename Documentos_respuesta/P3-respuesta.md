# Informe de evaluación de cumplimiento en privacidad
## ISO/IEC 27701 y Ley N.° 29733

| Campo | Valor |
|-------|-------|
| Organización | PlanillaFácil S.A.C. |
| Sector / tamaño | Servicios de procesamiento de nómina (outsourcing de planillas) en la nube / 40 clientes; n.° de trabajadores propios y de titulares procesados no informados |
| Rol evaluado | Encargado del tratamiento (proveedor de sus clientes) |
| Alcance | Solo el servicio de procesamiento de nómina que PlanillaFácil presta por encargo de sus 40 clientes. Quedan fuera los bancos de datos propios de PlanillaFácil (sus trabajadores, sus clientes y prospectos), donde actúa como responsable. |
| Fecha | 2 de octubre de 2026 |
| Versión de la norma | ISO/IEC 27701:2019 (numeración del Anexo B) · Ley 29733 y Reglamento D.S. 016-2024-JUS |
| Nivel de confianza | **Baja**: basado solo en la descripción del usuario (rol, número de clientes y alojamiento en AWS São Paulo). No se revisó ningún documento. |

> Este informe es un diagnóstico técnico orientativo y no constituye asesoría legal vinculante.

---

## 1. Resumen ejecutivo
- **Índice de cumplimiento global:** 0 % (rojo). **Ojo:** el 0 % no significa que PlanillaFácil incumpla todo, sino que ningún control pudo verificarse con evidencia. Los 14 controles están en "Sin evidencia" (SE), que la metodología cuenta como brecha hasta que se demuestre lo contrario.
- **Controles evaluados:** 14 · C: 0 · P: 0 · NC: 0 · SE: 14 · N/A: 0
- **Brechas de riesgo alto:** 9
- **Las 3 brechas más críticas:**
  1. **E8 / E7 – Flujo transfronterizo y subencargado (AWS São Paulo).** Los datos de nómina, que incluyen ingresos económicos (dato sensible según el Art. 2 de la Ley 29733), se alojan en Brasil a través de un subencargado. Si los clientes no lo autorizaron por escrito ni se documentaron garantías (Art. 15), el riesgo recae tanto en el cliente como en PlanillaFácil.
  2. **E1 / E2 – Contrato de encargo con cada cliente.** El Art. 30 exige que el encargado trate los datos solo según las instrucciones del responsable y que los devuelva o destruya al terminar. Sin un contrato o adenda de tratamiento con los 40 clientes, no hay forma de demostrarlo.
  3. **G6 – Incidentes.** Con el Reglamento D.S. 016-2024-JUS el responsable debe notificar a la ANPD en un plazo breve (a verificar en el texto oficial). El cliente solo podrá cumplir si PlanillaFácil le avisa de inmediato; no hay evidencia de un procedimiento ni de un plazo pactado.
- **Conclusión:** El modelo de negocio (un encargado con 40 responsables, datos sensibles y alojamiento fuera del Perú) concentra riesgo, porque una sola falla de PlanillaFácil afecta a todos sus clientes. Con los contratos, la cadena de subencargo y las medidas de seguridad documentadas, la mayoría de estas brechas puede cerrarse rápido. El primer paso es reunir esa evidencia (ver sección 8).

## 2. Contexto e inventario de tratamientos
PlanillaFácil S.A.C. procesa la nómina de 40 empresas cliente en una plataforma alojada en Amazon Web Services, región São Paulo (Brasil). Cada cliente es el titular de su banco de datos de trabajadores (responsable) y decide la finalidad; PlanillaFácil actúa como encargado según el Art. 2 y el Art. 30 de la Ley 29733. AWS actúa como subencargado de PlanillaFácil.

| # | Tratamiento / banco de datos | Finalidad | Titulares | Categorías de datos | ¿Sensibles? | Base de legitimación | Encargados | Transferencia internacional | Conservación | ¿Inscrito en el RNPDP? |
|---|---|---|---|---|---|---|---|---|---|---|
| T1 | Procesamiento de nómina por encargo (bancos "Trabajadores" de 40 clientes) | Cálculo y emisión de planillas y boletas, y obligaciones laborales y tributarias del cliente (inferido) | Trabajadores de los clientes y posiblemente sus derechohabientes (inferido) | Identificación, datos laborales, remuneraciones, descuentos, cuentas bancarias; posiblemente descansos médicos y afiliación sindical (inferido) | **Sí**: ingresos económicos; posiblemente salud y afiliación sindical | La decide el cliente (relación laboral, Art. 14); PlanillaFácil actúa por mandato contractual (Art. 30) | AWS (subencargado); otros no informados | **Sí**: Brasil (AWS São Paulo) | No informada | La inscripción corresponde a cada cliente como titular del banco; PlanillaFácil no inscribe los bancos que trata por encargo. Conviene confirmar que sus clientes los tengan inscritos. |

## 3. Índice de cumplimiento por dominio
| Dominio | C | P | NC | SE | N/A | Índice | Semáforo |
|---------|---|---|----|----|-----|--------|----------|
| G – Gobierno (G5, G6) | 0 | 0 | 0 | 2 | 0 | 0 % | Rojo |
| L – Licitud e información | – | – | – | – | – | Fuera de alcance (controles del responsable) | – |
| D – Derechos ARCO | – | – | – | – | – | Fuera de alcance (se evalúa el apoyo al cliente en E4) | – |
| M – Minimización y ciclo de vida | – | – | – | – | – | Fuera de alcance (se evalúa la devolución o eliminación en E6) | – |
| R – Terceros y transferencias | – | – | – | – | – | Fuera de alcance (se evalúan subencargo y transferencias en E7 y E8) | – |
| S – Seguridad | 0 | 0 | 0 | 4 | 0 | 0 % | Rojo |
| E – Encargado | 0 | 0 | 0 | 8 | 0 | 0 % | Rojo |
| **Total** | **0** | **0** | **0** | **14** | **0** | **0 %** | **Rojo** |

Cálculo: (0 + 0,5 × 0) / (14 − 0) × 100 = 0 %. Según la matriz del método, al encargado se le aplican el bloque E más S1–S4, G5 y G6.

## 4. Matriz de evaluación detallada
Riesgo = Impacto × Probabilidad. Impacto 3 cuando el control protege directamente datos sensibles (ingresos); probabilidad 2 para los SE, por tratarse de controles que existen o no y no se pudieron verificar.

| ID | Control | Tratamiento | Evidencia observada | Hallazgo | Estado | Riesgo | Ref. ISO/IEC 27701 | Ref. Ley 29733 / Regl. |
|----|---------|-------------|---------------------|----------|--------|--------|--------------------|------------------------|
| E1 | Contrato con el cliente que define objeto, finalidad e instrucciones | T1 (Org) | No proporcionada | No se sabe si los 40 contratos incluyen cláusulas de tratamiento de datos | SE | Alto (3×2) | B.8.2.1, B.8.2.2 | Art. 30 |
| E2 | Tratamiento solo según instrucciones; sin uso propio ni marketing | T1 (Org) | No proporcionada | No se sabe si hay una política interna que prohíba usar los datos de nómina para otros fines (estadísticas, productos propios, ofertas) | SE | Alto (3×2) | B.8.2.2, B.8.2.3 | Art. 30 |
| E3 | Aviso al cliente si una instrucción infringe la normativa | T1 (Org) | No proporcionada | No hay evidencia de un procedimiento | SE | Medio (2×2) | B.8.2.4 | Art. 30 |
| E4 | Apoyo al cliente en ARCO, evaluaciones de impacto e incidentes | T1 (Org) | No proporcionada | No se sabe si existe un canal para derivar al cliente las solicitudes de trabajadores ni un procedimiento para atenderlas | SE | Medio (2×2) | B.8.2.5, B.8.3.1 | Art. 30; Arts. 19–22 (del cliente) |
| E5 | Registros del tratamiento realizado por encargo | T1 (Org) | No proporcionada | No hay evidencia de un registro por cliente (categorías de datos, ubicación, subencargados) | SE | Bajo (1×2) | B.8.2.6 | Art. 30 |
| E6 | Devolución o eliminación al finalizar el servicio | T1 (Org) | No proporcionada | No se sabe qué ocurre con los datos (incluidos respaldos en AWS) cuando un cliente termina el contrato | SE | Alto (3×2) | B.8.4.2 | Art. 30 |
| E7 | Control de subencargados (autorización previa, aviso de cambios) | T1 (Org) | Usuario declara uso de AWS | Se confirma que AWS es subencargado. No se sabe si los clientes lo autorizaron ni si hay otros subencargados (correo, soporte, envío de boletas) | SE | Alto (3×2, agravante transfronterizo) | B.8.5.6, B.8.5.7, B.8.5.8 | Art. 30 |
| E8 | Transferencias internacionales autorizadas y aviso de requerimientos de autoridades | T1 (Org) | Usuario declara alojamiento en AWS São Paulo | Existe flujo transfronterizo a Brasil. No hay evidencia de autorización del cliente, de un análisis de nivel adecuado ni de garantías contractuales con AWS | SE | Alto (3×2, agravante transfronterizo) | B.8.5.1–B.8.5.5 | Art. 11, 15, 30; Regl. (flujo transfronterizo) |
| S1 | Control de acceso por perfiles y mínimo privilegio | T1 | No proporcionada | No se sabe si hay separación entre clientes (multi-tenant), perfiles, MFA ni revisión de accesos | SE | Alto (3×2) | 6.6.1.2, 6.6.2.1, 6.6.2.2 | Art. 9, 16 |
| S2 | Cifrado en almacenamiento y transmisión | T1 | No proporcionada | No hay evidencia de cifrado en reposo ni en tránsito | SE | Alto (3×2) | 6.7.1.1 | Art. 16 |
| S3 | Compromisos de confidencialidad del personal y terceros | Org | No proporcionada | No se sabe si el personal con acceso a la nómina firmó acuerdos de confidencialidad | SE | Medio (2×2) | 6.4.1.2, 6.10.2.4 | Art. 17 |
| S4 | Respaldos, registros de acceso (logs) y medidas físicas | T1 | No proporcionada | No hay evidencia de respaldos probados ni de logs de acceso a los datos | SE | Alto (3×2) | 6.8, 6.9.3.1, 6.9.4.1 | Art. 16 |
| G5 | Capacitación del personal | Org | No proporcionada | No hay evidencia de un plan de capacitación | SE | Medio (2×2) | 6.4.2.2 | Art. 9, 16 |
| G6 | Gestión de incidentes y aviso al responsable | Org | No proporcionada | No hay evidencia de un procedimiento ni de un plazo pactado para avisar al cliente | SE | Alto (3×2, agravante G6) | 6.13.1.1, 6.13.1.5 | Art. 16; Regl. (notificación de incidentes) |

## 5. Brechas y recomendaciones
| # | ID control | Brecha | Riesgo | Recomendación (acción/entregable) | Responsable sugerido | Plazo |
|---|------------|--------|--------|-----------------------------------|----------------------|-------|
| B1 | E8 | Flujo a Brasil sin evidencia de autorización ni garantías | Alto | Documentar en cada contrato que los datos se alojan en AWS São Paulo con autorización del cliente. Preparar una ficha de análisis del país destino e incorporar las garantías contractuales de AWS (su adenda de tratamiento de datos). Definir un procedimiento para avisar al cliente ante requerimientos de autoridades extranjeras. | Gerencia general + asesor legal | 0–3 meses |
| B2 | E7 | Subencargados sin control documentado | Alto | Publicar a los clientes una lista de subencargados (AWS y cualquier otro), obtener su autorización previa y pactar un aviso previo de cambios. | Gerencia de operaciones | 0–3 meses |
| B3 | E1 | Contrato de encargo no verificado | Alto | Firmar una adenda de tratamiento de datos con los 40 clientes. Contenido mínimo: objeto, finalidad, instrucciones, confidencialidad, medidas de seguridad, subencargo, ubicación de los datos, apoyo en ARCO e incidentes, y devolución o eliminación. | Gerencia general + asesor legal | 0–3 meses |
| B4 | E2 | Uso exclusivo según instrucciones no verificado | Alto | Aprobar una política interna que prohíba usar los datos de clientes para fines propios, analítica o marketing sin autorización escrita, y aplicarla con controles de acceso. | Gerencia general | 0–3 meses |
| B5 | G6 | Sin procedimiento de incidentes verificado | Alto | Aprobar un procedimiento de incidentes con aviso al cliente en un plazo que le permita notificar a la ANPD (verificar el plazo del Reglamento). Incluir un registro de incidentes y un simulacro anual. | Responsable de seguridad / TI | 0–3 meses |
| B6 | S1 | Accesos sin evidencia | Alto | Elaborar una matriz de accesos por rol, aislar los datos de cada cliente, exigir MFA en la consola de AWS y en la aplicación, y revisar los accesos cada trimestre. | Responsable de TI | 0–3 meses |
| B7 | S2 | Cifrado sin evidencia | Alto | Documentar el cifrado en reposo (bases de datos, almacenamiento de objetos, respaldos) y en tránsito (TLS), incluida la gestión de llaves. | Responsable de TI | 0–3 meses |
| B8 | S4 | Respaldos y logs sin evidencia | Alto | Aprobar una política de respaldos con pruebas de restauración, activar y conservar logs de acceso a los datos de nómina y definir quién los revisa. | Responsable de TI | 0–3 meses |
| B9 | E6 | Fin del servicio sin procedimiento verificado | Alto | Definir un procedimiento de devolución en formato utilizable y de eliminación segura (incluidos respaldos) al terminar cada contrato, con acta firmada. | Gerencia de operaciones + TI | 0–3 meses |
| B10 | E4 | Apoyo al cliente no verificado | Medio | Definir un canal y un plazo interno para derivar al cliente las solicitudes ARCO de trabajadores, y para entregarle la información que necesite en sus evaluaciones de impacto. | Gerencia de operaciones | 3–6 meses |
| B11 | E3 | Sin aviso de instrucciones infractoras | Medio | Agregar al procedimiento operativo y al contrato la obligación de avisar por escrito al cliente cuando una instrucción pueda infringir la Ley 29733. | Asesor legal | 3–6 meses |
| B12 | S3 | Confidencialidad no verificada | Medio | Hacer firmar acuerdos de confidencialidad, vigentes también después del cese, a todo el personal y a los terceros con acceso a la nómina. | Recursos humanos | 3–6 meses |
| B13 | G5 | Capacitación no verificada | Medio | Ejecutar un plan anual de capacitación en la Ley 29733 y el rol de encargado, con registros de asistencia. | Recursos humanos | 3–6 meses |
| B14 | E5 | Sin registro del tratamiento por encargo | Bajo | Llevar un registro por cliente con categorías de datos, ubicación, subencargados, plazos y contacto del responsable. | Gerencia de operaciones | 6–12 meses |

## 6. Hoja de ruta
| Horizonte | Acciones |
|-----------|----------|
| 0–3 meses (prioridad 1) | Adenda de tratamiento de datos con los 40 clientes (B3), que cubre también la autorización del alojamiento en Brasil y de los subencargados (B1, B2), el fin del servicio (B9) y el uso exclusivo (B4). Procedimiento de incidentes (B5). Evidencia de seguridad en AWS: accesos, MFA, cifrado, respaldos y logs (B6–B8). |
| 3–6 meses (prioridad 2) | Canal de apoyo ARCO y para evaluaciones de impacto (B10), aviso de instrucciones infractoras (B11), acuerdos de confidencialidad (B12) y capacitación (B13). |
| 6–12 meses (prioridad 3) | Registro del tratamiento por encargo (B14). Evaluar luego si conviene certificar el PIMS con ISO/IEC 27701, lo que suele ser un argumento comercial frente a los clientes. |

## 7. Limitaciones y supuestos
- La evaluación se basa solo en tres hechos declarados: PlanillaFácil es encargado, atiende a 40 clientes y aloja los datos en AWS São Paulo. No se revisó ningún documento, por eso la confianza es **Baja** y todos los controles quedan en SE.
- Se asume que la nómina incluye **ingresos económicos** (dato sensible según el Art. 2 de la Ley 29733) y posiblemente descansos médicos y afiliación sindical. Por eso el impacto se calificó como alto.
- No se conoce el número de titulares. Si supera los 10 000 trabajadores, el impacto alto se confirma por volumen.
- No se analizó si Brasil cuenta con un nivel de protección adecuado según la ANPD peruana. Debe verificarse en los criterios oficiales vigentes.
- Quedan fuera los bancos de datos propios de PlanillaFácil (sus trabajadores, clientes y prospectos), en los que actúa como responsable y debe inscribirlos en el RNPDP. Se recomienda evaluarlos por separado.
- Para cerrar los SE se necesita: un modelo de contrato con clientes (E1–E4, E6–E8), la lista de subencargados y la adenda de AWS (E7, E8), una descripción de los controles de acceso, cifrado, respaldos y logs (S1, S2, S4), el procedimiento de incidentes (G6) y los acuerdos de confidencialidad y registros de capacitación (S3, G5).
- Las cláusulas ISO siguen la numeración de 2019. Si se usa ISO/IEC 27701:2025, los temas se mantienen pero cambia la numeración.
- Las referencias normativas y los plazos del Reglamento D.S. 016-2024-JUS deben verificarse contra los textos oficiales vigentes.

## 8. Próximos pasos sugeridos
- Responder las 5 preguntas de seguimiento o subir el modelo de contrato con clientes y la evidencia de seguridad, para reclasificar los SE y subir la confianza a Media.
- Priorizar la adenda de tratamiento de datos con los 40 clientes: cierra o reduce 6 de las 9 brechas altas.
- Evaluar por separado el rol de responsable de PlanillaFácil sobre sus propios bancos de datos.

> Este informe es un diagnóstico técnico orientativo y no constituye asesoría legal vinculante.
