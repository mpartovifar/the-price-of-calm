# El precio de la calma

[English](README.md) · **Español** · [Deutsch](README.de.md)

![El precio de la calma: resultados clave](presentation/infographic.es.png)

> **Un proyecto en curso, no terminado.** Hay cuatro rondas hechas; el trabajo abierto está en
> [`KANBAN.md`](KANBAN.md). Lea los [límites](#estado-y-límites) antes de citar una cifra.
>
> **Citar.** Artículo (preprint, sin revisión por pares): <https://doi.org/10.5281/zenodo.24635861>. Archivo del código y los datos: <https://doi.org/10.5281/zenodo.24642247>. Véase [`CITATION.cff`](CITATION.cff).
>
> **Reseña externa.** [AI Quant Forge](https://aiquantforge.com/articles/the-price-of-calm-supply-chain-proximity-seasonality-and-risk-in-listed-fashion): resumen automático con notas del revisor, no es revisión por pares.
> 
> Esto es investigación, no asesoramiento de inversión. Nada aquí es una recomendación de comprar o vender ningún valor.

Contraste preregistrado de una historia de negocio: *¿el near-shoring (Inditex/Zara) se paga en
rentabilidad o en calma, frente a la moda ultrarrápida transfronteriza (el dueño de Temu, PDD)?*
Proyecto de portafolio de ciencia de decisiones: pipeline de datos, inferencia, preregistro,
pruebas, panel interactivo y borrador de tesis. Proyecto de Análisis Exploratorio de Datos,
Bootcamp de Data Science, The Bridge.

## La respuesta

**Una sola afirmación sobrevive a todas las rondas: Inditex es mucho más estable que el dueño
de Temu (3,0 veces menos volátil en 2021-2024, 1,5 veces con datos 2025-2026 no vistos) y
alrededor de un 40% menos volátil de forma idiosincrática que minoristas de moda europeos
comparables.** No hay prima de rentabilidad estacional (16 temporadas), el pico de volumen de
abril es sobre todo la fecha ex-dividendo de Inditex, e Inditex es el único gran minorista
cotizado con near-shoring, así que los datos **no pueden decir que el near-shoring sea la causa**.

## Cómo se acotó la afirmación

| Ronda | Qué hizo | Resultado |
|---|---|---|
| 1. Primera pasada | Tres hipótesis, 2021-2024, ventanas de evento | La calma y el volumen aguantaron; sin alfa frente a Temu |
| 2. Pruebas más estrictas | Errores HAC, modelo de mercado, controles de calendario, corrección de Holm | El alfa frente al IBEX deja de ser significativo (p = 0,063); el volumen de abril es sobre todo el dividendo |
| 3. Muestra reservada | Temporadas 2025-2026; contrastes y resultados esperados registrados antes de descargar los datos | Solo la volatilidad se confirma (1,5x, p < 0,001) |
| 4. Panel | Diez empresas, 2010-2026, factores Fama-French, dos eras, índice de presión de cadenas de suministro | Sin prima estacional; Inditex un 40% más estable que los pares europeos |

**Lo que no se sostuvo.** La prima de abril a junio frente al IBEX perdió su significación en la ronda 2 (p de Holm = 0,063) y salió con signo contrario en el holdout (-6,3 pb/día); la prima frente al dueño de Temu no se sostuvo; el panel no halla prima ni en el sector ni en Inditex, y los signos cambian entre épocas. La menor sensibilidad a la presión de la cadena de suministro es sugerente (p de Holm = 0,20), no confirmada, y la expectativa de que la región explica la brecha con Temu (C1) era errónea. La tabla completa de veredictos está en [`DEFENSE.md`](DEFENSE.md).

El trabajo abierto está en [`PREREGISTRATION_V4.md`](PREREGISTRATION_V4.md): un protocolo borrador
para una muestra de 30-50 empresas. Su cálculo de potencia muestra que el margen de equivalencia
del 15% propuesto al principio no se puede contrastar con ese tamaño.

## Qué leer después

| Archivo | Contenido |
|---|---|
| [`KANBAN.md`](KANBAN.md) | Qué está hecho y qué sigue (en inglés) |
| [`ARCHITECTURE.md`](ARCHITECTURE.md), [`WORKFLOW.md`](WORKFLOW.md) | Cómo está construido el repositorio y cómo se desarrolla una ronda de investigación (en inglés; CC BY 4.0, con mención de la autoría al reutilizarlo) |
| [`DEFENSE.md`](DEFENSE.md) | Marcador, amenazas a la validez, preguntas difíciles (en inglés) |
| [`thesis/The_Price_of_Calm_thesis.pdf`](thesis/The_Price_of_Calm_thesis.pdf) | El manuscrito hasta ahora, en un solo PDF (en inglés) |
| [`thesis/`](thesis/README.es.md) | Borrador de tesis, notas de literatura, revisión de novedad, decisiones adoptadas |
| [`PREREGISTRATION.md`](PREREGISTRATION.md), [`PREREGISTRATION_PANEL.md`](PREREGISTRATION_PANEL.md), [`PREREGISTRATION_EXTENSION.md`](PREREGISTRATION_EXTENSION.md) | Muestra reservada, panel y la ampliación 2027-2028, fijados antes de sus datos |
| [`reports/`](reports/) | Cada tabla y figura detrás de las cifras anteriores, p. ej. [`verdicts.md`](reports/tables/verdicts.md) |
| [`presentation/`](presentation/) | Presentaciones (inglés, español, alemán), generadas desde `content.py` |
| [`src/data/sourcing/`](src/data/sourcing/README.es.md) | Registro de evidencia del modelo de aprovisionamiento de cada empresa |
| [`CHANGELOG.md`](CHANGELOG.md), [`Makefile`](Makefile), [`requirements.txt`](requirements.txt), [`tests/`](tests/), [`.github/workflows/`](.github/workflows/tests.yml) | Historial, comandos, dependencias, pruebas y CI |

## Mapa del repositorio

Cada archivo y carpeta es accesible desde aquí (datos, informes y capítulos de la tesis a través de sus carpetas).

| Ruta | Contenido |
|---|---|
| [`src/main.py`](src/main.py) | Pipeline (CLI): ingesta, variables, contrastes, gráficos, veredictos |
| [`src/app.py`](src/app.py) | Panel de Streamlit para equipos de negocio (inglés, español, alemán, neerlandés): respuesta, calma, estacionalidad, evidencia, límites |
| [`src/memoria.ipynb`](src/memoria.ipynb) | Cuaderno de la memoria, ya ejecutado |
| [`src/notebooks/01_sandbox.ipynb`](src/notebooks/01_sandbox.ipynb) | Cuaderno sandbox |
| [`src/data/`](src/data/) | CSV con sumas SHA-256: factores, índice de cadena de suministro, INE, calendarios, sourcing. Los precios de Yahoo Finance **no** se incluyen; `make download` los descarga |
| [`tests/`](tests/) | Batería de pruebas; las que necesitan los precios de Yahoo se omiten sin ellos |
| [`reports/`](reports/) | Tablas y figuras generadas |
| [`thesis/`](thesis/) | Capítulos del manuscrito, carpeta de propuesta, referencias, generador del PDF |
| [`thesis/tools/check_references.py`](thesis/tools/check_references.py) | Comprueba las referencias con Crossref |
| [`presentation/`](presentation/) | Generadores de presentación e infografía y las tres infografías |
| [`Makefile`](Makefile) | Atajos: `make help` |
| [`requirements.txt`](requirements.txt) | Rangos de dependencias |
| [`requirements-lock.txt`](requirements-lock.txt) | Versiones exactas verificadas |
| [`ruff.toml`](ruff.toml) | Reglas de lint |
| [`.github/workflows/tests.yml`](.github/workflows/tests.yml) | CI: lint y pruebas en cada push |
| [`.changelog.cjs`](.changelog.cjs) | Ajustes del generador del changelog |
| [`.changelog-package.json`](.changelog-package.json) | Archivo de paquete del generador del changelog |
| [`.gitignore`](.gitignore) | Archivos fuera de git |
| [`CITATION.cff`](CITATION.cff), [`.zenodo.json`](.zenodo.json), [`LICENSE`](LICENSE), [`LICENSE-DOCS.md`](LICENSE-DOCS.md), [`DATA_NOTICE.md`](DATA_NOTICE.md) | MIT para el código, CC BY 4.0 para documentos, aviso sobre datos de terceros; [`CONTACT.md`](CONTACT.md): crédito y cómo contactar al autor |
| **Módulos de `src/utils/`** | [`__init__.py`](src/utils/__init__.py); [`config`](src/utils/config.py) parámetros, rutas, paleta; [`audit`](src/utils/audit.py) registro de formas y control de NaN; [`ingestion`](src/utils/ingestion.py) descarga, caché, alineación de calendarios; [`features`](src/utils/features.py) rendimientos, base 100, máscara de eventos; [`analysis`](src/utils/analysis.py) tablas y contrastes de H1, H2 y H3; [`robustness`](src/utils/robustness.py) ventanas placebo, por temporada, intervalos; [`inference`](src/utils/inference.py) errores HAC, controles de calendario, Holm; [`peers`](src/utils/peers.py) H&M como control del mismo modelo; [`external`](src/utils/external.py) bodas y ventas de ropa del INE; [`holdout`](src/utils/holdout.py) contraste preregistrado fuera de muestra; [`factors`](src/utils/factors.py) factores Fama-French e índice de cadenas de suministro; [`panel`](src/utils/panel.py) precios y rendimientos del panel; [`panel_tests`](src/utils/panel_tests.py) estudios de panel A, B y C; [`sourcing`](src/utils/sourcing.py) validador del registro de aprovisionamiento; [`i18n`](src/utils/i18n.py) textos del panel en cuatro idiomas; [`viz`](src/utils/viz.py) los cuatro gráficos a 300 DPI |

## Reproducir

```bash
python -m venv .venv
source .venv/bin/activate            # Windows Git Bash: source .venv/Scripts/activate
python -m pip install -r requirements.txt     # versiones exactas: requirements-lock.txt
python src/main.py                   # descarga los precios de Yahoo una vez (no están en el repo) y ejecuta
python src/main.py --offline         # ejecuciones posteriores desde los ficheros descargados (sin red)
python -m pytest tests/ -q           # la batería de pruebas, alrededor de un minuto
streamlit run src/app.py             # panel interactivo
python presentation/build.py         # presentaciones e infografías en en, es, de
python thesis/build_pdf.py           # el manuscrito de la tesis en un PDF (requiere LibreOffice)
```

`make help` lista los atajos (`make analysis`, `make panel`, `make holdout`, `make test`,
`make lint`, `make deck`, `make verify-data`). Los precios de Yahoo Finance no se redistribuyen
(véase [`DATA_NOTICE.md`](DATA_NOTICE.md)): `make download` los descarga y `make verify-data` compara los ficheros que tenga con las sumas
registradas. Yahoo revisa su historial, así que una descarga nueva puede diferir algo de las cifras anteriores. Sin los ficheros, las
pruebas que los necesitan se omiten.

## Estado y límites

* Seis temporadas son pocas: frente al IBEX solo se detecta un exceso medio superior a ~10,5% por
  temporada (~36% frente a PDD), y el +4,4% observado necesitaría unas 26 temporadas. Un resultado nulo
  solo descarta efectos mayores. PDD es un proxy imperfecto de Temu.
* Con una sola empresa con near-shoring no se puede aislar su efecto. El registro de aprovisionamiento
  se apoya en afirmaciones cualitativas de informes anuales de 2025 y lo revisaron el autor y Claude;
  nadie fuera del proyecto ha revisado la afirmación de novedad.
* Un asistente de IA ayudó a redactar textos y a leer documentos fuente; el autor tomó las decisiones y declara haber comprobado las citas.
* La tesis es un borrador de trabajo, no un doctorado terminado. Véase [`thesis/`](thesis/README.es.md).

## Conclusiones

Este estudio encuentra que Inditex presenta una volatilidad de la rentabilidad bursátil sustancialmente menor que PDD Holdings, el dueño de Temu. La diferencia es de aproximadamente el triple durante 2021–2024 y sigue en torno a 1,5 veces, en los datos 2025–2026 no vistos. Inditex muestra además una volatilidad idiosincrática aproximadamente un 40% menor que la de minoristas de moda europeos comparables. La persistencia de estos resultados a lo largo de cuatro rondas de pruebas cada vez más exigentes es coherente con que la menor volatilidad de Inditex sea un patrón descriptivo real y no un artefacto de una sola especificación. No explica el porqué.

Sin embargo, los hallazgos no establecen que el near-shoring cause esta mayor estabilidad. En una descomposición exploratoria hecha tras ver los datos (no es una de las pruebas registradas), solo aproximadamente el 48% de la diferencia de volatilidad entre Inditex y PDD parece específico de Inditex, lo que sugiere que las diferencias entre los dos tipos de negocio explican una parte sustancial de la brecha observada. Además, Inditex es la única empresa de la comparación clasificada como principalmente de near-shoring, lo que impide aislar el efecto independiente de la geografía del aprovisionamiento.

El estudio tampoco encuentra evidencia de una prima de rentabilidad estacional asociada a la temporada de bodas española en las 16 temporadas examinadas. El aumento observado del volumen de negociación en abril se explica en gran medida por la fecha ex-dividendo de Inditex y no por un efecto estacional del negocio. No obstante, la potencia estadística de los contrastes estacionales es limitada, por lo que la ausencia de una prima detectada no debe interpretarse como prueba definitiva de que ese efecto no exista.

En conjunto, la evidencia sugiere que el perfil de Inditex en el mercado financiero se caracteriza más claramente por una estabilidad relativa que por rentabilidades superiores o una ventaja estacional detectable. Esto ofrece un punto de partida útil para examinar si un aprovisionamiento geográficamente más cercano se asocia con resiliencia financiera, pero no demuestra que el near-shoring en sí mismo cree valor para el accionista.

Una prueba más concluyente exigiría un estudio transversal preregistrado de aproximadamente 30–50 minoristas cotizados, con una medida documentada y comparable de proximidad de aprovisionamiento. Esa investigación ayudaría a distinguir los efectos de la estrategia de aprovisionamiento de las características propias de cada empresa y las diferencias entre sectores.

La conclusión central es, por tanto, que Inditex ha sido más estable que el dueño de Temu en estos datos, pero si el near-shoring la hace más estable sigue siendo una cuestión empírica abierta.

**Cuánto vale.** Como conocimiento nuevo, poco: el resultado principal es descriptivo, y el trabajo publicado más próximo (Jain y Wu, 2023) ya vincula medidas de aprovisionamiento basadas en importaciones con la rentabilidad. Como demostración de método es cuidadoso: dos de las cuatro rondas preregistradas, acotado ronda a ronda, con los fallos declarados. La primera ronda no se preregistró.

El estado completo actual de la tesis está en [`thesis/The_Price_of_Calm_thesis.pdf`](thesis/The_Price_of_Calm_thesis.pdf) (en inglés, se regenera con `make thesis-pdf`); el trabajo abierto está en [`KANBAN.md`](KANBAN.md).

Licencia MIT para el código ([`LICENSE`](LICENSE)), CC BY 4.0 para documentos, presentaciones y figuras ([`LICENSE-DOCS.md`](LICENSE-DOCS.md)); cite al autor y salude ([`CONTACT.md`](CONTACT.md)); los datos de terceros siguen los términos de sus proveedores ([`DATA_NOTICE.md`](DATA_NOTICE.md)) · Autor: Michael Arman Partovifar
