# El precio de la calma

[English](README.md) · **Español** · [Deutsch](README.de.md)

![El precio de la calma: resultados clave](presentation/infographic.es.png)

> **Un proyecto en curso, no terminado.** Hay cuatro rondas hechas; el trabajo abierto está en
> [`KANBAN.md`](KANBAN.md). Lea los [límites](#estado-y-límites) antes de citar una cifra.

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

El trabajo abierto está en [`PREREGISTRATION_V4.md`](PREREGISTRATION_V4.md): un protocolo borrador
para una muestra de 30-50 empresas. Su cálculo de potencia muestra que el margen de equivalencia
del 15% propuesto al principio no se puede contrastar con ese tamaño.

## Qué leer después

| Archivo | Contenido |
|---|---|
| [`KANBAN.md`](KANBAN.md) | Qué está hecho y qué sigue (en inglés) |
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
| [`src/app.py`](src/app.py) | Panel de Streamlit para equipos de negocio (en inglés): respuesta, calma, estacionalidad, evidencia, límites |
| [`src/memoria.ipynb`](src/memoria.ipynb) | Cuaderno de la memoria, ya ejecutado |
| [`src/notebooks/01_sandbox.ipynb`](src/notebooks/01_sandbox.ipynb) | Cuaderno sandbox |
| [`src/data/`](src/data/) | CSV congelados con sumas de control: raw, holdout, panel, processed, sourcing |
| [`tests/`](tests/) | Batería de pruebas, sin red |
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
| [`LICENSE`](LICENSE) | Licencia MIT |
| **Módulos de `src/utils/`** | [`__init__.py`](src/utils/__init__.py); [`config`](src/utils/config.py) parámetros, rutas, paleta; [`audit`](src/utils/audit.py) registro de formas y control de NaN; [`ingestion`](src/utils/ingestion.py) descarga, caché, alineación de calendarios; [`features`](src/utils/features.py) rendimientos, base 100, máscara de eventos; [`analysis`](src/utils/analysis.py) tablas y contrastes de H1, H2 y H3; [`robustness`](src/utils/robustness.py) ventanas placebo, por temporada, intervalos; [`inference`](src/utils/inference.py) errores HAC, controles de calendario, Holm; [`peers`](src/utils/peers.py) H&M como control del mismo modelo; [`external`](src/utils/external.py) bodas y ventas de ropa del INE; [`holdout`](src/utils/holdout.py) contraste preregistrado fuera de muestra; [`factors`](src/utils/factors.py) factores Fama-French e índice de cadenas de suministro; [`panel`](src/utils/panel.py) precios y rendimientos del panel; [`panel_tests`](src/utils/panel_tests.py) estudios de panel A, B y C; [`sourcing`](src/utils/sourcing.py) validador del registro de aprovisionamiento; [`viz`](src/utils/viz.py) los cuatro gráficos a 300 DPI |

## Reproducir

```bash
python -m venv .venv
source .venv/bin/activate            # Windows Git Bash: source .venv/Scripts/activate
python -m pip install -r requirements.txt     # versiones exactas: requirements-lock.txt
python src/main.py --offline         # pipeline completo con los datos congelados (sin red)
python -m pytest tests/ -q           # la batería de pruebas, alrededor de un minuto
streamlit run src/app.py             # panel interactivo
python presentation/build.py         # presentaciones e infografías en en, es, de
python thesis/build_pdf.py           # el manuscrito de la tesis en un PDF (requiere LibreOffice)
```

`make help` lista los atajos (`make analysis`, `make panel`, `make holdout`, `make test`,
`make lint`, `make deck`, `make verify-data`). Una prueba falla si cambia algún CSV congelado,
porque Yahoo Finance revisa su historial; las cifras anteriores se rastrean hasta los bytes
exactos del repositorio.

## Estado y límites

* Seis temporadas son pocas: frente al IBEX solo se detecta un exceso medio superior a ~10,5% por
  temporada (~36% frente a PDD), y el +4,4% observado necesitaría unas 26 temporadas. Un resultado nulo
  solo descarta efectos mayores. PDD es un proxy imperfecto de Temu.
* Con una sola empresa con near-shoring no se puede aislar su efecto. El registro de aprovisionamiento
  se apoya en afirmaciones cualitativas de informes anuales de 2025 y lo revisaron el autor y Claude;
  nadie fuera del proyecto ha revisado la afirmación de novedad.
* La tesis es un borrador de trabajo, no un doctorado terminado. Véase [`thesis/`](thesis/README.es.md).

## Conclusiones

1. **Lo que se sostiene.** Inditex es mucho más estable que el dueño de Temu (3,0x en 2021-2024, 1,5x con datos no vistos) y alrededor de un 40% menos volátil de forma idiosincrática que los pares europeos. Superó cuatro rondas de pruebas cada vez más estrictas. Es en gran parte una diferencia entre tipos de empresa: solo un 48% de la brecha Zara-Temu es específico de Inditex.
2. **Lo que no.** La historia de que el near-shoring se premia en la temporada de bodas española falla: no hay prima de rentabilidad estacional en 16 temporadas, y el pico de volumen de abril es sobre todo una fecha de dividendo.
3. **Lo que los datos no pueden decir.** Por qué Inditex es estable. Es el único gran minorista cotizado con near-shoring, así que no se puede separar de todo lo demás de la empresa.
4. **Cuánto fiarse.** Seis temporadas solo detectan efectos superiores a ~10,5% por temporada frente al IBEX, así que los resultados nulos son evidencia débil; el registro de aprovisionamiento y la afirmación de novedad no han tenido revisión externa.
5. **Qué lo resolvería.** Una muestra preregistrada de 30-50 minoristas cotizados con una medida documentada de aprovisionamiento ([`PREREGISTRATION_V4.md`](PREREGISTRATION_V4.md)), tras la lectura de la afirmación por alguien externo. El avance está en [`KANBAN.md`](KANBAN.md).
6. **Cuánto vale.** Como conocimiento nuevo, poco: el resultado principal es descriptivo y cercano a lo esperable, y el trabajo publicado más próximo (Jain y Wu, 2023) ya vincula medidas de aprovisionamiento basadas en importaciones con la rentabilidad. Como demostración de método es sólido: preregistrado, acotado ronda a ronda, con los fallos declarados y dos subproductos útiles: que un estudio de 30-50 empresas no puede contrastar un margen de equivalencia del 15% y que las empresas eligen la proximidad cuando sube el riesgo.

La contribución es un contraste transparente y reproducible de una historia de negocio, no una prueba sobre el near-shoring.

Licencia MIT · Autor: Michael Arman Partovifar
