# Manuscrito de la tesis (borrador de trabajo)

**El precio de la calma: proximidad de la cadena de suministro, estacionalidad y riesgo en el comercio minorista de moda cotizado. Contraste preregistrado de un relato de negocio.**

| Archivo | Capítulo |
|---|---|
| [00_abstract.md](00_abstract.md) | Resumen |
| [01_introduction.md](01_introduction.md) | 1. Introducción |
| [02_literature_review.md](02_literature_review.md) | 2. Literatura y posicionamiento |
| [03_research_design.md](03_research_design.md) | 3. Diseño de investigación e identificación |
| [04_data_and_methods.md](04_data_and_methods.md) | 4. Datos y métodos |
| [05_results_case_study.md](05_results_case_study.md) | 5. Resultados I: el caso Zara-Temu, de v1 a la muestra reservada |
| [06_results_panel.md](06_results_panel.md) | 6. Resultados II: el panel preregistrado |
| [07_discussion.md](07_discussion.md) | 7. Discusión y límites |
| [08_conclusion.md](08_conclusion.md) | 8. Conclusión |
| [09_appendix.md](09_appendix.md) | Apéndice: reproducibilidad y rastro del preregistro |
| [The_Price_of_Calm_thesis.pdf](The_Price_of_Calm_thesis.pdf) | Todos los capítulos en un PDF (`make thesis-pdf`) |
| [references.md](references.md), [references.bib](references.bib) | Referencias, con el estado de verificación de cada una |
| [proposal/](proposal/PROPOSAL.md) | Carpeta de propuesta: [propuesta](proposal/PROPOSAL.md), [revisión de novedad](proposal/NOVELTY_CHECK.md), [notas de literatura](proposal/LITERATURE_NOTES.md), [decisiones adoptadas](proposal/DECISIONS.md), [borrador de lista de muestra](proposal/SAMPLE_LIST_DRAFT.md) (en inglés) |

## Qué es este borrador

Una exposición completa y honesta de lo que el proyecto **encontró**, con cada cifra rastreable hasta una tabla del repositorio. **No** es una tesis doctoral terminada. Lo que solo puede hacer el autor:

1. **Terminar la revisión de referencias.** Todas las entradas se cotejaron con Crossref o el editor, salvo las cuatro marcadas como manuales en `references.md` (Holm, MacKinlay, Politis y Romano, y la biblioteca de datos de French); una cuenta gratuita de JSTOR o un catálogo de biblioteca las resuelve. Después, leer cada artículo citado para confirmar que respalda lo que se afirma. Cinco artículos de pago figuran en la sección 2.4 como no leídos y no respaldan ninguna afirmación.
2. **Que alguien ajeno al proyecto lea la afirmación de novedad** (el capítulo 1 la formula con modestia).
3. **Decidir la ampliación del alcance** (sección 7.4): una muestra de 30-50 empresas, un experimento natural creíble, una teoría de por qué la proximidad importa para el riesgo bursátil. Hay un protocolo borrador en `../PREREGISTRATION_V4.md`.
4. **Completar la evidencia de aprovisionamiento** en `../src/data/sourcing/` (10 de 12 filas rellenas, revisadas por máquina y por el autor; las filas de proximidad de Primark y Zalando siguen abiertas). `make sourcing` la comprueba.

Todo lo demás se regenera desde el repositorio: `make analysis`, `make holdout`, `make panel`, `make test`.
