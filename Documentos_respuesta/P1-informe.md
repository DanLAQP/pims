# Informe de evaluación de cumplimiento en privacidad
## ISO/IEC 27701 y Ley N.° 29733

| Campo | Valor |
|-------|-------|
| Organización | NovaSalud Clínicas S.A.C. (empresa ficticia, caso académico) |
| Sector / tamaño | Salud privada (consulta externa, laboratorio, odontología) / 3 sedes, 180 trabajadores, ~25 000 pacientes activos |
| Rol evaluado | Responsable / titular de los bancos de datos (bloque C). El bloque E (encargado) no aplica. |
| Alcance | Toda la organización: 6 tratamientos inferidos del caso |
| Fecha | 2 de octubre de 2026 |
| Versión de la norma | ISO/IEC 27701:2019 (mapeo del skill) · Ley 29733 y Reglamento D.S. 016-2024-JUS |
| Nivel de confianza | **Baja**: basado solo en la descripción del caso, sin documentos ni evidencias revisadas |

> Este informe es un diagnóstico técnico orientativo y no constituye asesoría legal vinculante.

---

## 1. Resumen ejecutivo
- **Índice de cumplimiento global:** 12,1 % (rojo)
- **Controles evaluados:** 108 · C: 0 · P: 23 · NC: 18 · SE: 54 · N/A: 13
- **Brechas de riesgo alto:** 34 (de 95 brechas registradas en la matriz; agrupadas en 19 brechas de control de riesgo alto en la sección 5)
- **Las 3 brechas más críticas:**
  1. **Historias clínicas en EE. UU. sin contrato de encargo ni garantías (R1, R2).** Datos de salud de ~25 000 pacientes salen del país con un contrato de licencia que no tiene cláusulas de protección de datos y sin informar al titular (Art. 11, 15, 30).
  2. **Cámara en el vestidor del personal de laboratorio (L1, M1).** Captación de imágenes en una zona íntima: finalidad no lícita y desproporcionada (Art. 4, 6, 7). Es la brecha que más afecta derechos fundamentales y la que antes debe corregirse.
  3. **Incidente de seguridad no notificado (G6, M4, S2).** El robo de una laptop sin cifrar con exportaciones de pacientes (marzo 2026) no se notificó a la ANPD ni a los titulares, y no existe procedimiento de incidentes (Art. 16; Regl.).
- **Conclusión:** NovaSalud no tiene un sistema de gestión de privacidad: no hay oficial de datos, inventario, EIPD ni procedimientos ARCO o de incidentes. A esto se suman prácticas que contradicen la ley en tratamientos diarios: consentimiento premarcado y agrupado, recolección de ingresos (dato sensible) en el formulario de citas, marketing sin baja en WhatsApp y acceso de todo el personal de admisión a la HC completa. El índice es bajo también porque 54 controles quedaron "Sin evidencia" y deben verificarse.

## 2. Contexto e inventario de tratamientos
NovaSalud Clínicas S.A.C. es una red privada de salud en Lima con tres sedes (Miraflores, San Borja, Los Olivos). Actúa como titular de los bancos de datos de pacientes, trabajadores y postulantes. Trata datos sensibles a gran escala (salud y, en citas y planilla, ingresos económicos), usa encargados (MediCloud, proveedor de nómina, Google) y tiene al menos un flujo transfronterizo (EE. UU.). El inventario siguiente fue **inferido del caso** y debe confirmarse.

| # | Tratamiento / banco de datos | Finalidad | Titulares | Categorías de datos | ¿Sensibles? | Base de legitimación | Encargados | Transferencia internacional | Conservación | ¿Inscrito en el RNPDP? |
|---|---|---|---|---|---|---|---|---|---|---|
| T1 | Historias clínicas (banco "Pacientes") | Atención médica, laboratorio y odontología | Pacientes (~25 000) | Identificación, contacto, historia clínica, resultados | Sí (salud) | Probable excepción del Art. 14 por prestación de salud o consentimiento escrito; no documentada | MediCloud (SaaS) | Sí, EE. UU. (centro de datos de MediCloud) | No definida en la política | Sí |
| T2 | Citas web (banco "Pacientes") | Agendar citas | Pacientes y prospectos | Nombre, DNI, fecha de nacimiento, estado civil, ocupación, ingresos, correo, celular | Sí (ingresos) | Consentimiento por casilla premarcada (no válido) | No descrito | No descrita | No definida | Sí, si forma parte de "Pacientes" (confirmar) |
| T3 | Marketing (banco "Pacientes") | Promociones por WhatsApp y correo | Toda la base de pacientes | Nombre, celular, correo | No (salvo segmentación por salud, a verificar) | Consentimiento premarcado y agrupado (no válido) | Plataformas de envío (no descritas) | Probable (WhatsApp/correo) | No definida | Sí, si forma parte de "Pacientes" (confirmar finalidad inscrita) |
| T4 | Planilla (banco "Trabajadores") | Nómina y gestión laboral | Trabajadores (180) | Identificación, cuentas bancarias, sueldos, descansos médicos | Sí (salud e ingresos) | Relación laboral (Art. 14, a verificar) | Proveedor local de nómina | No descrita | No definida | **No** |
| T5 | Selección de personal (banco "Postulantes") | Reclutamiento | Postulantes | CV, contacto, experiencia | Posible | Envío voluntario del CV; no documentada | Google (Drive y correo) | Probable (Google Drive) | Indefinida (CV desde 2018) | Sin dato |
| T6 | Videovigilancia | Seguridad de sedes | Pacientes, trabajadores, visitantes | Imágenes (incluye vestidor) | Imágenes íntimas en el vestidor | Seguridad (excepción, a verificar) | No descrito | No descrita | 60 días | Sin dato |

**Bancos que deben estar inscritos en el RNPDP:** Pacientes (inscrito), Trabajadores (no inscrito), Postulantes y Videovigilancia (confirmar).

## 3. Índice de cumplimiento por dominio

| Dominio | C | P | NC | SE | N/A | Índice | Semáforo |
|---|---|---|---|---|---|---|---|
| G – Gobierno | 0 | 3 | 4 | 1 | 0 | 18,8 % | Rojo |
| L – Licitud e información | 0 | 14 | 4 | 5 | 1 | 30,4 % | Rojo |
| D – Derechos ARCO | 0 | 1 | 2 | 6 | 5 | 5,6 % | Rojo |
| M – Minimización y ciclo de vida | 0 | 1 | 5 | 17 | 1 | 2,2 % | Rojo |
| R – Terceros y transferencias | 0 | 1 | 2 | 10 | 6 | 3,8 % | Rojo |
| S – Seguridad | 0 | 3 | 1 | 15 | 0 | 7,9 % | Rojo |
| E – Encargado | – | – | – | – | – | No aplica: NovaSalud no actúa como encargado | – |
| **Total** | **0** | **23** | **18** | **54** | **13** | **12,1 %** | **Rojo** |

## 4. Matriz de evaluación detallada

Riesgo = Impacto × Probabilidad (I×P); "+1" indica agravante aplicado.

| ID | Control | Tratamiento | Evidencia observada | Hallazgo | Estado | Riesgo | Ref. ISO/IEC 27701 | Ref. Ley 29733 / Regl. |
|---|---|---|---|---|---|---|---|---|
| G1 | Política de protección de datos aprobada por la dirección | Org | Política web genérica de 2019; no se describe política interna aprobada | Solo existe un aviso web desactualizado; no hay evidencia de política interna aprobada ni difundida | P | Medio (2×2) | 5.2, 5.3, 6.2.1.1 | Art. 9, 28 |
| G2 | Oficial de datos personales designado | Org | El jefe de TI "ve el tema" de manera informal | No hay oficial de datos personales designado ni funciones definidas, pese a tratar datos de salud a gran escala | NC | Alto (3×2) | 6.3.1.1 | Regl. D.S. 016-2024-JUS (oficial de datos personales) |
| G3 | Registro/inventario de tratamientos | Org | No proporcionada | No se describe un registro de tratamientos; el inventario de este informe se infirió del caso | SE | Medio (2×2) | A.7.2.8 | Art. 29, 34 |
| G4 | Bancos inscritos en el RNPDP | Org | "Pacientes" inscrito; "Trabajadores" no inscrito; Postulantes y Videovigilancia sin dato | Al menos un banco con datos sensibles (salud e ingresos del personal) no está inscrito | P | Alto (3×2) | — | Art. 29, 34 |
| G5 | Capacitación y concienciación | Org | Una charla de inducción | No hay plan de capacitación periódica ni registros | P | Medio (2×2) | 6.4.2.2 | Art. 9, 16 |
| G6 | Gestión y notificación de incidentes | Org | Robo de laptop con exportaciones de pacientes (marzo 2026) no notificado | No hay procedimiento de incidentes; un incidente con datos de salud no se notificó a la ANPD ni a los titulares | NC | Alto (3×2 +1) | 6.13.1.1, 6.13.1.5 | Art. 16; Regl. (notificación de incidentes) |
| G7 | Evaluación de impacto (EIPD) | Org | No se han realizado evaluaciones de impacto | Tratamientos de alto riesgo (historias clínicas, videovigilancia, flujo a EE. UU.) sin EIPD | NC | Alto (3×2) | A.7.2.5 | Regl. (evaluación de impacto) |
| G8 | Privacidad desde el diseño y por defecto | Org | Casilla premarcada; acceso amplio a la HC por defecto | Las configuraciones por defecto contradicen la privacidad por defecto | NC | Alto (3×2) | 7.4, A.7.4.1–A.7.4.4 | Regl. (privacidad por diseño) |
| L1 | Finalidad determinada, explícita y lícita | T1 Historias clínicas | Atención médica implícita | Finalidad evidente pero no documentada en un registro | P | Bajo (1×2) | A.7.2.1 | Art. 4, 6 |
| L1 | Finalidad determinada, explícita y lícita | T2 Citas web | Agendar citas (implícita) | Finalidad evidente pero no documentada | P | Bajo (1×2) | A.7.2.1 | Art. 4, 6 |
| L1 | Finalidad determinada, explícita y lícita | T3 Marketing | Envío de promociones | Finalidad no documentada | P | Bajo (1×2) | A.7.2.1 | Art. 4, 6 |
| L1 | Finalidad determinada, explícita y lícita | T4 Planilla | Gestión de nómina | Finalidad evidente pero no documentada | P | Bajo (1×2) | A.7.2.1 | Art. 4, 6 |
| L1 | Finalidad determinada, explícita y lícita | T5 Selección de personal | Selección de personal | Finalidad no documentada | P | Bajo (1×2) | A.7.2.1 | Art. 4, 6 |
| L1 | Finalidad determinada, explícita y lícita | T6 Videovigilancia | Cámara en el vestidor del personal de laboratorio | Grabar un vestidor no es una finalidad lícita: afecta la intimidad de los trabajadores | NC | Alto (3×3) | A.7.2.1 | Art. 4, 6 |
| L2 | Base de legitimación identificada | T1 Historias clínicas | No documentada | Base probable: prestación de salud (excepción del Art. 14, a verificar); no está documentada | P | Bajo (1×2) | A.7.2.2 | Art. 13, 14 |
| L2 | Base de legitimación identificada | T2 Citas web | Consentimiento agrupado | Base no documentada; se mezcla la cita con la aceptación de promociones | P | Bajo (1×2) | A.7.2.2 | Art. 13, 14 |
| L2 | Base de legitimación identificada | T3 Marketing | Se envía a toda la base de pacientes | No hay base válida: el consentimiento es premarcado y no cubre a toda la base | NC | Alto (3×3) | A.7.2.2 | Art. 13, 14 |
| L2 | Base de legitimación identificada | T4 Planilla | Relación laboral | Base probable: relación laboral (Art. 14, a verificar); no documentada | P | Bajo (1×2) | A.7.2.2 | Art. 13, 14 |
| L2 | Base de legitimación identificada | T5 Selección de personal | Envío voluntario de CV | Base no documentada; no cubre reutilización en procesos futuros | P | Bajo (1×2) | A.7.2.2 | Art. 13, 14 |
| L2 | Base de legitimación identificada | T6 Videovigilancia | Seguridad (implícita) | Base no documentada | P | Bajo (1×2) | A.7.2.2 | Art. 13, 14 |
| L3 | Consentimiento válido y demostrable | T1 Historias clínicas | No proporcionada | No se describe cómo se obtiene o documenta el consentimiento por escrito para datos de salud ni si aplica una excepción | SE | Alto (3×1 +1) | A.7.2.3, A.7.2.4 | Art. 5, 13.5, 13.6 |
| L3 | Consentimiento válido y demostrable | T2 Citas web | Casilla premarcada que agrupa política y promociones | Consentimiento no expreso ni inequívoco; además se piden ingresos (dato sensible) sin consentimiento por escrito | NC | Alto (3×3 +1) | A.7.2.3, A.7.2.4 | Art. 5, 13.5, 13.6 |
| L3 | Consentimiento válido y demostrable | T3 Marketing | Casilla premarcada y agrupada | Consentimiento no expreso, no separado de la política y no demostrable | NC | Alto (3×3) | A.7.2.3, A.7.2.4 | Art. 5, 13.5, 13.6 |
| L3 | Consentimiento válido y demostrable | T4 Planilla | No proporcionada | No se describe si se recaba consentimiento escrito para los descansos médicos o si aplica una excepción | SE | Alto (3×1 +1) | A.7.2.3, A.7.2.4 | Art. 5, 13.5, 13.6 |
| L3 | Consentimiento válido y demostrable | T5 Selección de personal | CV conservados desde 2018 | Sin consentimiento demostrable para conservar CV para otros procesos | SE | Medio (2×2) | A.7.2.3, A.7.2.4 | Art. 5, 13.5, 13.6 |
| L3 | Consentimiento válido y demostrable | T6 Videovigilancia | — | N/A: la videovigilancia con fines de seguridad no se basa en consentimiento (verificar la normativa de videovigilancia vigente) | N/A | — | A.7.2.3, A.7.2.4 | Art. 5, 13.5, 13.6 |
| L4 | Información al titular (Art. 18) | T1 Historias clínicas | Política genérica 2019 | No informa destinatarios (MediCloud), flujo a EE. UU. ni plazos de conservación | P | Alto (3×2) | A.7.3.2, A.7.3.3 | Art. 18 |
| L4 | Información al titular (Art. 18) | T2 Citas web | Política genérica 2019 | Aviso incompleto (sin destinatarios, transferencias ni plazos) | P | Alto (3×2) | A.7.3.2, A.7.3.3 | Art. 18 |
| L4 | Información al titular (Art. 18) | T3 Marketing | Política genérica 2019 | No informa la finalidad comercial ni los canales con detalle suficiente | P | Alto (3×2) | A.7.3.2, A.7.3.3 | Art. 18 |
| L4 | Información al titular (Art. 18) | T4 Planilla | No proporcionada | No se describe aviso de privacidad para trabajadores | SE | Medio (3×1) | A.7.3.2, A.7.3.3 | Art. 18 |
| L4 | Información al titular (Art. 18) | T5 Selección de personal | No proporcionada | No se describe aviso a postulantes | SE | Bajo (2×1) | A.7.3.2, A.7.3.3 | Art. 18 |
| L4 | Información al titular (Art. 18) | T6 Videovigilancia | Carteles solo en la entrada principal | Información insuficiente en 3 sedes y 40 cámaras | P | Alto (3×2) | A.7.3.2, A.7.3.3 | Art. 18 |
| D1 | Procedimiento ARCO en plazo | Org | Pedidos llegan al correo de recepción; 12 en 2025, 4 sin respuesta | No hay procedimiento, canal formal ni control de plazos; un tercio de las solicitudes quedó sin atender | NC | Alto (3×2) | A.7.3.1, A.7.3.6, A.7.3.8, A.7.3.9 | Art. 19–22, 24; Regl. |
| D2 | Revocación del consentimiento y oposición | T1 Historias clínicas | No proporcionada | No se describe mecanismo de oposición o revocación | SE | Medio (3×1) | A.7.3.4, A.7.3.5 | Art. 13, 22 |
| D2 | Revocación del consentimiento y oposición | T2 Citas web | No proporcionada | No se describe cómo revocar el consentimiento dado en el formulario | SE | Medio (3×1) | A.7.3.4, A.7.3.5 | Art. 13, 22 |
| D2 | Revocación del consentimiento y oposición | T3 Marketing | Enlace de baja en correo; sin baja en WhatsApp | La oposición solo funciona en un canal | P | Alto (3×2) | A.7.3.4, A.7.3.5 | Art. 13, 22 |
| D2 | Revocación del consentimiento y oposición | T4 Planilla | — | N/A: tratamiento basado en la relación laboral, no en consentimiento (supuesto) | N/A | — | A.7.3.4, A.7.3.5 | Art. 13, 22 |
| D2 | Revocación del consentimiento y oposición | T5 Selección de personal | No proporcionada | No se describe | SE | Bajo (2×1) | A.7.3.4, A.7.3.5 | Art. 13, 22 |
| D2 | Revocación del consentimiento y oposición | T6 Videovigilancia | No proporcionada | No se describe cómo ejercer oposición o acceso a imágenes | SE | Medio (3×1) | A.7.3.4, A.7.3.5 | Art. 13, 22 |
| D3 | Decisiones automatizadas | T1 Historias clínicas | — | N/A: el caso no describe decisiones automatizadas (supuesto) | N/A | — | A.7.3.10 | Art. 23 |
| D3 | Decisiones automatizadas | T2 Citas web | — | N/A: no se describen decisiones automatizadas (supuesto) | N/A | — | A.7.3.10 | Art. 23 |
| D3 | Decisiones automatizadas | T3 Marketing | No proporcionada | No se describe si hay segmentación o perfilado automatizado | SE | Medio (3×1) | A.7.3.10 | Art. 23 |
| D3 | Decisiones automatizadas | T4 Planilla | — | N/A: no se describen decisiones automatizadas (supuesto) | N/A | — | A.7.3.10 | Art. 23 |
| D3 | Decisiones automatizadas | T5 Selección de personal | No proporcionada | No se describe si hay filtrado automatizado de CV | SE | Bajo (2×1) | A.7.3.10 | Art. 23 |
| D3 | Decisiones automatizadas | T6 Videovigilancia | — | N/A: no se describen decisiones automatizadas (supuesto) | N/A | — | A.7.3.10 | Art. 23 |
| D4 | Comunicación de rectificaciones a terceros | Org | No hay procedimiento ARCO | No existe forma de comunicar rectificaciones o supresiones a MediCloud, al proveedor de nómina u otros | NC | Medio (2×2) | A.7.3.7 | Art. 20 |
| M1 | Datos adecuados, relevantes y no excesivos | T1 Historias clínicas | No proporcionada | No se describe qué datos registra la HC | SE | Medio (3×1) | A.7.4.1, A.7.4.2, A.7.4.4 | Art. 7 |
| M1 | Datos adecuados, relevantes y no excesivos | T2 Citas web | Pide estado civil, ocupación e ingresos mensuales | Datos excesivos para agendar una cita; los ingresos son dato sensible (Art. 2) | NC | Alto (3×3) | A.7.4.1, A.7.4.2, A.7.4.4 | Art. 7 |
| M1 | Datos adecuados, relevantes y no excesivos | T3 Marketing | No proporcionada | No se describe si se usan datos de salud para segmentar | SE | Medio (3×1) | A.7.4.1, A.7.4.2, A.7.4.4 | Art. 7 |
| M1 | Datos adecuados, relevantes y no excesivos | T4 Planilla | No proporcionada | No se describe qué datos se envían al proveedor | SE | Medio (3×1) | A.7.4.1, A.7.4.2, A.7.4.4 | Art. 7 |
| M1 | Datos adecuados, relevantes y no excesivos | T5 Selección de personal | No proporcionada | No se describe | SE | Bajo (2×1) | A.7.4.1, A.7.4.2, A.7.4.4 | Art. 7 |
| M1 | Datos adecuados, relevantes y no excesivos | T6 Videovigilancia | 40 cámaras, incluido un vestidor | Captación desproporcionada en zona íntima | NC | Alto (3×3) | A.7.4.1, A.7.4.2, A.7.4.4 | Art. 7 |
| M2 | Datos exactos y actualizados | T1 Historias clínicas | No proporcionada | No se describe procedimiento de actualización | SE | Medio (3×1) | A.7.4.3 | Art. 8 |
| M2 | Datos exactos y actualizados | T2 Citas web | No proporcionada | No se describe actualización de datos | SE | Medio (3×1) | A.7.4.3 | Art. 8 |
| M2 | Datos exactos y actualizados | T3 Marketing | No proporcionada | No se describe depuración de la base | SE | Medio (3×1) | A.7.4.3 | Art. 8 |
| M2 | Datos exactos y actualizados | T4 Planilla | No proporcionada | No se describe actualización | SE | Medio (3×1) | A.7.4.3 | Art. 8 |
| M2 | Datos exactos y actualizados | T5 Selección de personal | CV de hasta 8 años | Datos probablemente desactualizados | SE | Medio (2×2) | A.7.4.3 | Art. 8 |
| M2 | Datos exactos y actualizados | T6 Videovigilancia | — | N/A: imágenes captadas automáticamente, no se actualizan | N/A | — | A.7.4.3 | Art. 8 |
| M3 | Plazos de conservación y eliminación segura | T1 Historias clínicas | La política no menciona plazos | No se evidencian plazos de conservación ni eliminación (verificar normativa sectorial de HC) | SE | Alto (3×2) | A.7.4.5, A.7.4.7, A.7.4.8 | Art. 8 |
| M3 | Plazos de conservación y eliminación segura | T2 Citas web | La política no menciona plazos | No se evidencian plazos de conservación de solicitudes de cita | SE | Alto (3×2) | A.7.4.5, A.7.4.7, A.7.4.8 | Art. 8 |
| M3 | Plazos de conservación y eliminación segura | T3 Marketing | La política no menciona plazos | No hay plazo para conservar datos con fines comerciales | SE | Alto (3×2) | A.7.4.5, A.7.4.7, A.7.4.8 | Art. 8 |
| M3 | Plazos de conservación y eliminación segura | T4 Planilla | La política no menciona plazos | No se evidencian plazos de conservación de legajos y planillas | SE | Alto (3×2) | A.7.4.5, A.7.4.7, A.7.4.8 | Art. 8 |
| M3 | Plazos de conservación y eliminación segura | T5 Selección de personal | CV desde 2018, sin plazo de eliminación | Conservación indefinida | NC | Medio (2×2) | A.7.4.5, A.7.4.7, A.7.4.8 | Art. 8 |
| M3 | Plazos de conservación y eliminación segura | T6 Videovigilancia | Grabaciones 60 días | Plazo aplicado pero no documentado; verificar contra la normativa de videovigilancia vigente | P | Medio (2×2) | A.7.4.5, A.7.4.7, A.7.4.8 | Art. 8 |
| M4 | Control de archivos temporales y copias | T1 Historias clínicas | Exportaciones en Excel en laptop de un médico | Copias locales de datos de salud sin control de borrado; terminaron en un equipo robado | NC | Alto (3×3) | A.7.4.6 | Art. 9, 16 |
| M4 | Control de archivos temporales y copias | T2 Citas web | No proporcionada | No se describe borrado de copias (p. ej., correos de notificación) | SE | Medio (3×1) | A.7.4.6 | Art. 9, 16 |
| M4 | Control de archivos temporales y copias | T3 Marketing | No proporcionada | No se describe control de listas exportadas | SE | Medio (3×1) | A.7.4.6 | Art. 9, 16 |
| M4 | Control de archivos temporales y copias | T4 Planilla | No proporcionada | No se describe control de copias | SE | Medio (3×1) | A.7.4.6 | Art. 9, 16 |
| M4 | Control de archivos temporales y copias | T5 Selección de personal | CV en correo y en Drive | Copias duplicadas sin procedimiento de borrado | NC | Medio (2×2) | A.7.4.6 | Art. 9, 16 |
| M4 | Control de archivos temporales y copias | T6 Videovigilancia | No proporcionada | No se describe control de extracciones de video | SE | Bajo (2×1) | A.7.4.6 | Art. 9, 16 |
| R1 | Contrato con encargado (Art. 30) | T1 Historias clínicas | Contrato comercial de licencia sin cláusulas de protección de datos | MediCloud trata datos de salud sin contrato de encargo conforme al Art. 30 | NC | Alto (3×3) | A.7.2.6, 6.12.1.2 | Art. 30 |
| R1 | Contrato con encargado (Art. 30) | T2 Citas web | No proporcionada | No se describe proveedor de la web o del formulario ni su contrato | SE | Medio (3×1) | A.7.2.6, 6.12.1.2 | Art. 30 |
| R1 | Contrato con encargado (Art. 30) | T3 Marketing | No proporcionada | No se describe proveedor de envíos ni su contrato | SE | Medio (3×1) | A.7.2.6, 6.12.1.2 | Art. 30 |
| R1 | Contrato con encargado (Art. 30) | T4 Planilla | Contrato con cláusula de confidencialidad general | Faltan finalidad, medidas de seguridad, devolución/eliminación y subencargo | P | Alto (3×2) | A.7.2.6, 6.12.1.2 | Art. 30 |
| R1 | Contrato con encargado (Art. 30) | T5 Selección de personal | No proporcionada | No se describe el contrato o acuerdo de tratamiento con Google | SE | Bajo (2×1) | A.7.2.6, 6.12.1.2 | Art. 30 |
| R1 | Contrato con encargado (Art. 30) | T6 Videovigilancia | No proporcionada | No se describe proveedor de monitoreo o mantenimiento | SE | Bajo (2×1) | A.7.2.6, 6.12.1.2 | Art. 30 |
| R2 | Flujo transfronterizo con garantías | T1 Historias clínicas | Datos alojados en EE. UU. | Flujo transfronterizo de datos de salud sin análisis de nivel adecuado, garantías ni información al titular | NC | Alto (3×3 +1) | A.7.5.1, A.7.5.2 | Art. 11, 15 |
| R2 | Flujo transfronterizo con garantías | T2 Citas web | No proporcionada | No se describe dónde se aloja la web | SE | Medio (3×1) | A.7.5.1, A.7.5.2 | Art. 11, 15 |
| R2 | Flujo transfronterizo con garantías | T3 Marketing | Canales WhatsApp y correo | Probable flujo transfronterizo (plataformas extranjeras) no analizado | SE | Alto (3×2) | A.7.5.1, A.7.5.2 | Art. 11, 15 |
| R2 | Flujo transfronterizo con garantías | T4 Planilla | No proporcionada | No se describe dónde aloja los datos el proveedor | SE | Medio (3×1) | A.7.5.1, A.7.5.2 | Art. 11, 15 |
| R2 | Flujo transfronterizo con garantías | T5 Selección de personal | Google Drive | Probable flujo transfronterizo no analizado | SE | Medio (2×2) | A.7.5.1, A.7.5.2 | Art. 11, 15 |
| R2 | Flujo transfronterizo con garantías | T6 Videovigilancia | No proporcionada | No se describe dónde se almacenan las grabaciones | SE | Bajo (2×1) | A.7.5.1, A.7.5.2 | Art. 11, 15 |
| R3 | Registro de transferencias | Org | No proporcionada | No se describe registro de transferencias pese a existir flujo a EE. UU. y varios encargados | SE | Alto (2×2 +1) | A.7.5.3, A.7.5.4 | Art. 18; Regl. |
| R4 | Corresponsables con acuerdo | T1 Historias clínicas | — | N/A: no se describen corresponsables (supuesto) | N/A | — | A.7.2.7 | Art. 28 |
| R4 | Corresponsables con acuerdo | T2 Citas web | — | N/A: no se describen corresponsables (supuesto) | N/A | — | A.7.2.7 | Art. 28 |
| R4 | Corresponsables con acuerdo | T3 Marketing | — | N/A: no se describen corresponsables (supuesto) | N/A | — | A.7.2.7 | Art. 28 |
| R4 | Corresponsables con acuerdo | T4 Planilla | — | N/A: no se describen corresponsables (supuesto) | N/A | — | A.7.2.7 | Art. 28 |
| R4 | Corresponsables con acuerdo | T5 Selección de personal | — | N/A: no se describen corresponsables (supuesto) | N/A | — | A.7.2.7 | Art. 28 |
| R4 | Corresponsables con acuerdo | T6 Videovigilancia | — | N/A: no se describen corresponsables (supuesto) | N/A | — | A.7.2.7 | Art. 28 |
| S1 | Control de acceso y mínimo privilegio | T1 Historias clínicas | 25 personas de admisión leen la HC completa | Acceso contrario al mínimo privilegio sobre datos sensibles | NC | Alto (3×3) | 6.6.1.2, 6.6.2.1, 6.6.2.2 | Art. 9, 16 |
| S1 | Control de acceso y mínimo privilegio | T2 Citas web | No proporcionada | No se describe quién accede a las solicitudes | SE | Medio (3×1) | 6.6.1.2, 6.6.2.1, 6.6.2.2 | Art. 9, 16 |
| S1 | Control de acceso y mínimo privilegio | T3 Marketing | No proporcionada | No se describe quién accede a las listas | SE | Medio (3×1) | 6.6.1.2, 6.6.2.1, 6.6.2.2 | Art. 9, 16 |
| S1 | Control de acceso y mínimo privilegio | T4 Planilla | No proporcionada | No se describe quién accede a la planilla | SE | Medio (3×1) | 6.6.1.2, 6.6.2.1, 6.6.2.2 | Art. 9, 16 |
| S1 | Control de acceso y mínimo privilegio | T5 Selección de personal | Carpeta compartida | No se describe quién tiene acceso a la carpeta | SE | Medio (2×2) | 6.6.1.2, 6.6.2.1, 6.6.2.2 | Art. 9, 16 |
| S1 | Control de acceso y mínimo privilegio | T6 Videovigilancia | No proporcionada | No se describe quién accede a las grabaciones (incluye imágenes del vestidor) | SE | Medio (3×1) | 6.6.1.2, 6.6.2.1, 6.6.2.2 | Art. 9, 16 |
| S2 | Cifrado en reposo y tránsito | T1 Historias clínicas | Cifrado en reposo del proveedor; laptops sin cifrar | Cifrado parcial; los extractos fuera de MediCloud quedan sin protección; tránsito no descrito | P | Alto (3×2) | 6.7.1.1, A.7.4.9 | Art. 16 |
| S2 | Cifrado en reposo y tránsito | T2 Citas web | No proporcionada | No se describe cifrado (HTTPS) ni almacenamiento | SE | Medio (3×1) | 6.7.1.1, A.7.4.9 | Art. 16 |
| S2 | Cifrado en reposo y tránsito | T3 Marketing | No proporcionada | No se describe | SE | Medio (3×1) | 6.7.1.1, A.7.4.9 | Art. 16 |
| S2 | Cifrado en reposo y tránsito | T4 Planilla | Laptops sin cifrar en la organización | No se sabe si hay datos de planilla en equipos sin cifrar | SE | Alto (3×2) | 6.7.1.1, A.7.4.9 | Art. 16 |
| S2 | Cifrado en reposo y tránsito | T5 Selección de personal | No proporcionada | No se describe | SE | Bajo (2×1) | 6.7.1.1, A.7.4.9 | Art. 16 |
| S2 | Cifrado en reposo y tránsito | T6 Videovigilancia | No proporcionada | No se describe | SE | Bajo (2×1) | 6.7.1.1, A.7.4.9 | Art. 16 |
| S3 | Compromisos de confidencialidad | Org | Proveedor de nómina: cláusula de confidencialidad general; MediCloud: sin cláusulas | Compromisos incompletos con terceros; no se describen acuerdos de confidencialidad del personal | P | Alto (3×2) | 6.4.1.2, 6.10.2.4 | Art. 17 |
| S4 | Respaldos, logs y medidas físicas | T1 Historias clínicas | Respaldos diarios | Respaldos sí; registros de acceso (logs) y revisión no descritos | P | Alto (3×2) | 6.8, 6.9.3.1, 6.9.4.1 | Art. 16 |
| S4 | Respaldos, logs y medidas físicas | T2 Citas web | No proporcionada | No se describen respaldos ni logs | SE | Medio (3×1) | 6.8, 6.9.3.1, 6.9.4.1 | Art. 16 |
| S4 | Respaldos, logs y medidas físicas | T3 Marketing | No proporcionada | No se describe | SE | Medio (3×1) | 6.8, 6.9.3.1, 6.9.4.1 | Art. 16 |
| S4 | Respaldos, logs y medidas físicas | T4 Planilla | No proporcionada | No se describe | SE | Medio (3×1) | 6.8, 6.9.3.1, 6.9.4.1 | Art. 16 |
| S4 | Respaldos, logs y medidas físicas | T5 Selección de personal | No proporcionada | No se describe | SE | Bajo (2×1) | 6.8, 6.9.3.1, 6.9.4.1 | Art. 16 |
| S4 | Respaldos, logs y medidas físicas | T6 Videovigilancia | No proporcionada | No se describe | SE | Bajo (2×1) | 6.8, 6.9.3.1, 6.9.4.1 | Art. 16 |

## 5. Brechas y recomendaciones
Brechas agrupadas por control; el riesgo es el más alto entre los tratamientos afectados (ver matriz).

| # | ID control | Brecha | Riesgo | Recomendación (acción/entregable) | Responsable sugerido | Plazo |
|---|---|---|---|---|---|---|
| B1 | L1, M1 | Cámara en el vestidor del laboratorio (T6) | Alto | Retirar o reorientar de inmediato la cámara del vestidor; suprimir las grabaciones de esa zona; revisar la ubicación de las 40 cámaras con criterio de proporcionalidad | Gerencia general + Seguridad + Oficial de datos | 0–3 meses (inmediato) |
| B2 | R1 | MediCloud sin contrato de encargo; nómina con solo confidencialidad general (T1, T4) | Alto | Firmar adendas de encargo con contenido mínimo del Art. 30: objeto, finalidad, instrucciones, medidas de seguridad, confidencialidad, subencargo, devolución/eliminación, apoyo en incidentes y ARCO | Legal + Compras + Oficial de datos | 0–3 meses |
| B3 | R2 | HC alojadas en EE. UU. sin análisis ni garantías (T1); flujos probables en T3 y T5 | Alto | Documentar el análisis de nivel de protección de EE. UU. y las garantías del proveedor (o consentimiento, si corresponde); informar el flujo en el aviso; evaluar alojamiento local | Oficial de datos + Legal + TI | 0–3 meses |
| B4 | S1 | 25 personas de admisión acceden a la HC completa (T1) | Alto | Definir perfiles por rol en MediCloud (admisión solo datos administrativos), matriz de accesos y revisión trimestral | TI + Dirección médica | 0–3 meses |
| B5 | M4, S2 | Exportaciones de pacientes en laptops sin cifrar (T1) | Alto | Cifrar todas las laptops; prohibir exportaciones a Excel salvo autorización y con borrado posterior; habilitar DLP o bloqueo de descargas en MediCloud | TI | 0–3 meses |
| B6 | L2, L3 | Consentimiento premarcado y agrupado; marketing a toda la base (T2, T3) | Alto | Separar la aceptación del aviso del consentimiento para promociones con casilla desmarcada; registrar fecha y versión; suspender envíos a quien no haya dado consentimiento válido | Marketing + TI web + Oficial de datos | 0–3 meses |
| B7 | M1 | Formulario de citas pide estado civil, ocupación e ingresos (T2) | Alto | Reducir el formulario a nombre, DNI, fecha de nacimiento y contacto; eliminar los datos excesivos ya recolectados | TI web + Oficial de datos | 0–3 meses |
| B8 | G6 | Incidente de marzo de 2026 no notificado; sin procedimiento | Alto | Aprobar procedimiento de gestión de incidentes con registro y notificación a la ANPD y a los titulares en el plazo del Reglamento (verificar); evaluar con asesoría legal el tratamiento del incidente de marzo | Oficial de datos + TI + Legal | 0–3 meses |
| B9 | G2 | Sin oficial de datos personales | Alto | Designar formalmente al oficial de datos personales con funciones, recursos y reporte a la gerencia | Gerencia general | 0–3 meses |
| B10 | G4 | Banco "Trabajadores" no inscrito; Postulantes y Videovigilancia sin dato | Alto | Inscribir "Trabajadores" y, tras confirmarlo, "Postulantes" y "Videovigilancia"; actualizar la inscripción de "Pacientes" (finalidades y flujo a EE. UU.) | Oficial de datos | 0–3 meses |
| B11 | G7 | Sin EIPD para tratamientos de alto riesgo | Alto | Elaborar EIPD de T1 (HC en la nube extranjera) y T6 (videovigilancia) | Oficial de datos + TI | 0–3 meses |
| B12 | G8 | Configuraciones por defecto contrarias a la privacidad | Alto | Incluir un checklist de privacidad por diseño y por defecto en la gestión de cambios y en la compra de software | TI + Oficial de datos | 0–3 meses |
| B13 | D1, D2 | Sin procedimiento ARCO (4 de 12 sin respuesta en 2025); sin baja en WhatsApp | Alto | Aprobar procedimiento ARCO con canal dedicado, registro y control de plazos del Reglamento; añadir baja en WhatsApp; responder las solicitudes pendientes | Oficial de datos + Atención al cliente + Marketing | 0–3 meses |
| B14 | L4 | Política de privacidad genérica de 2019; carteles solo en la entrada | Alto | Actualizar el aviso con el contenido del Art. 18 (destinatarios, flujo a EE. UU., plazos, derechos) y publicarlo en cada punto de recolección; carteles en todas las zonas videovigiladas; aviso para trabajadores y postulantes | Oficial de datos + Comunicaciones | 0–3 meses |
| B15 | M3 | Sin plazos de conservación; CV desde 2018 | Alto | Aprobar política de conservación con plazos por banco (incluida la normativa sectorial de HC); depurar CV antiguos con acta de eliminación | Oficial de datos + RR. HH. | 0–3 meses |
| B16 | S3 | Confidencialidad incompleta con terceros y personal | Alto | Incluir cláusulas de confidencialidad de datos en contratos de trabajo y con todos los proveedores | RR. HH. + Legal | 0–3 meses |
| B17 | S2, S4 | Cifrado en tránsito, logs y medidas físicas sin evidencia | Alto | Documentar cifrado en tránsito, registros de acceso a la HC con revisión periódica y medidas físicas | TI | 0–3 meses |
| B18 | R3 | Sin registro de transferencias | Alto | Llevar un registro de transferencias y comunicaciones a terceros, empezando por MediCloud | Oficial de datos | 0–3 meses |
| B19 | L3 (T1, T4) | No se sabe cómo se obtiene el consentimiento escrito para datos de salud | Alto | Confirmar la base de legitimación de la HC y de los descansos médicos; si se requiere consentimiento, recabarlo por escrito y conservar la prueba | Dirección médica + RR. HH. + Oficial de datos | 0–3 meses |
| B20 | G3 | Sin inventario de tratamientos | Medio | Formalizar el inventario de la sección 2 como registro de tratamientos y mantenerlo actualizado | Oficial de datos | 3–6 meses |
| B21 | G1 | Sin política interna aprobada | Medio | Aprobar y difundir una política interna de protección de datos firmada por la gerencia | Gerencia general + Oficial de datos | 3–6 meses |
| B22 | G5 | Capacitación limitada a la inducción | Medio | Plan anual de capacitación por rol (admisión, médicos, marketing, RR. HH.) con registro de asistencia | RR. HH. + Oficial de datos | 3–6 meses |
| B23 | D4 | Sin comunicación de rectificaciones a terceros | Medio | Incluirlo en el procedimiento ARCO y en los contratos con encargados | Oficial de datos | 3–6 meses |
| B24 | M2 | Sin procedimiento de actualización de datos | Medio | Verificar datos en cada atención y depurar periódicamente la base de marketing | Admisión + Marketing | 3–6 meses |
| B25 | D3 | Posible perfilado o filtrado automatizado (T3, T5) | Medio | Confirmar si existe; si existe, garantizar intervención humana e informarlo | Marketing + RR. HH. | 3–6 meses |

## 6. Hoja de ruta
| Horizonte | Acciones |
|-----------|----------|
| 0–3 meses (prioridad 1) | **Inmediato:** retirar la cámara del vestidor (B1), cifrar laptops y limitar exportaciones (B5), restringir accesos de admisión a la HC (B4), despremarcar la casilla y reducir el formulario (B6, B7), habilitar baja en WhatsApp y atender las solicitudes ARCO pendientes (B13). **Después:** designar al oficial de datos (B9); adendas con MediCloud y nómina y análisis del flujo a EE. UU. (B2, B3, B18); procedimiento de incidentes y evaluación del incidente de marzo (B8); inscribir bancos (B10); EIPD de T1 y T6 (B11); actualizar avisos (B14); política de conservación y depuración de CV (B15); confidencialidad, logs y privacidad por diseño (B12, B16, B17, B19). |
| 3–6 meses (prioridad 2) | Registro de tratamientos (B20), política interna aprobada (B21), plan de capacitación (B22), comunicación de rectificaciones a terceros (B23), actualización de datos (B24), revisión de decisiones automatizadas (B25). |
| 6–12 meses (prioridad 3) | Auditoría interna del PIMS, revisión por la dirección y nueva medición del índice con evidencias documentales. |

## 7. Limitaciones y supuestos
- La evaluación se basa solo en la descripción del caso (confianza **Baja**); no se revisó ningún documento.
- El inventario de tratamientos se infirió del caso. Se asumió que citas web y marketing forman parte del banco "Pacientes".
- Se marcaron N/A, como supuesto, los controles D3 y R4 donde el caso no describe decisiones automatizadas ni corresponsables, D2 en planilla (base laboral), L3 en videovigilancia (fines de seguridad) y M2 en videovigilancia.
- Para los controles "Sin evidencia" se usó probabilidad Baja (1) cuando el caso no da indicios de problema y Media (2) cuando sí los da (p. ej., la política no menciona plazos o hay plataformas extranjeras probables).
- Los 54 controles SE se cierran con evidencia como: registro de tratamientos, contratos con la web, Google y plataformas de envío, ubicación de los servidores, matriz de accesos, logs, aviso a trabajadores y postulantes, y forma de recabar el consentimiento para datos de salud.
- Las bases de legitimación por excepción (Art. 14) para salud, relación laboral y videovigilancia, los plazos ARCO, el plazo de notificación de incidentes, la obligación de designar oficial y el plazo de conservación de grabaciones deben verificarse en el Reglamento D.S. 016-2024-JUS, la normativa de videovigilancia y la normativa sectorial de salud vigentes.
- Las referencias normativas son orientativas y deben verificarse contra los textos oficiales vigentes (Ley 29733, Reglamento D.S. 016-2024-JUS e ISO/IEC 27701 en la versión aplicable).
- No se calculan multas. Como referencia general, la ley clasifica las infracciones en leves (0,5 a 5 UIT), graves (más de 5 hasta 50 UIT) y muy graves (más de 50 hasta 100 UIT); la graduación corresponde a la ANPD.

## 8. Próximos pasos sugeridos
- Ejecutar las acciones inmediatas de la hoja de ruta (cámara del vestidor, cifrado, accesos, formulario y consentimiento).
- Recopilar las evidencias de los 54 controles SE y repetir la evaluación para subir la confianza a Media o Alta.
- Consultar con un abogado especialista el tratamiento del incidente de marzo de 2026 y la situación del flujo a EE. UU.
- Elaborar las EIPD de historias clínicas y videovigilancia.
- Inscribir el banco "Trabajadores" y confirmar la situación de "Postulantes" y "Videovigilancia".
