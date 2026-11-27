# Registro de evidencia de aprovisionamiento

El estudio de panel clasifica a cada empresa europea según dónde fabrica su ropa (`PREREGISTRATION_PANEL.md`, sección 3): Inditex con near-shoring; H&M, Next y la matriz de Primark con predominio asiático; Zalando y ASOS plataformas en línea. Este registro reúne la **evidencia de fuente primaria** de cada clase, para que un lector pueda comprobar una afirmación en un minuto.

**Estado.** Diez de doce filas tienen una cita literal, una página del PDF y fechas de los informes anuales de 2025. Claude las leyó en contexto y después las comprobó el autor (el campo `reviewer` lo indica); nadie fuera del proyecto las ha revisado. ASOS está `disputed` (evaluada `mixed`), y las filas de proximidad de Primark y Zalando siguen en `todo`. Ningún informe da un porcentaje regional.

## Reglas

1. Cite brevemente (máximo 300 caracteres) o dé un número con su unidad y ejercicio fiscal.
2. Anote tipo de fuente, título, URL, página, fecha de publicación y la fecha en que accedió; nombre al revisor.
3. En las filas `proximity_share` fije `assessed_class` en `near-shored` (50% o más de la producción en Europa, Turquía y norte de África), `mixed` (del 20% a menos del 50%), `asia-dominant` (menos del 20%) o `platform-not-applicable`. Si solo hay texto cualitativo, clasifique sin inventar una cifra.
4. Si la evidencia contradice `current_assumption`, marque la fila `disputed`, no edite la hipótesis y registre una desviación en `PREREGISTRATION_PANEL.md`, sección 13.
5. Ejecute `make sourcing`. `make sourcing-strict` falla hasta que todas las filas estén `verified`.

## Columnas

| Columna | Significado |
|---|---|
| `ticker`, `firm`, `claim_type`, `claim_to_verify` | Prerrellenas: una fila por empresa y afirmación |
| `current_assumption` | La clase fijada en el preregistro; no se edita |
| `status` | `todo`, `verified`, `disputed`; se fija tras comprobar la fuente |
| `assessed_class` | Su lectura de la evidencia (solo filas `proximity_share`) |
| `value`, `unit`, `period` | Un número, como una proporción, con unidad y ejercicio |
| `source_type`, `source_title`, `source_url`, `page_or_section` | Dónde está exactamente la evidencia |
| `publication_date`, `access_date` | Fechas ISO; el acceso no puede preceder a la publicación |
| `quote` | Texto literal breve |
| `reviewer`, `notes` | Quién lo comprobó y qué debe saber el siguiente lector |
