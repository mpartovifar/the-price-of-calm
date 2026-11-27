# Zara vs Temu: ¿puede un avión chino llegar a tiempo a una boda española?

> 🌍 **Español** · [English](README.md)

## ▶ Resumen rápido

![The Price of Calm: Zara vs Temu, los resultados finales de un vistazo](presentation/Price_of_Calm_infographic.png)

*Los resultados finales en una página. El vídeo y las diapositivas de la
[release v1.0-bootcamp](https://github.com/mpartovifar/the-price-of-calm/releases/tag/v1.0-bootcamp)
muestran la **primera** versión del estudio, antes de la revisión más estricta que sigue.*

**Exploratory Data Analysis — Módulo Data Analysis | Bootcamp Data Science, The Bridge**

Análisis exploratorio del *near-shoring* ágil occidental (Inditex / Zara) frente
al *ultra-fast fashion* chino transfronterizo (PDD Holdings / Temu), usando como
banco de pruebas una ventana cultural que no se puede enviar por avión: **la
Temporada de BBC** — Bodas, Bautizos y Comuniones, de abril a junio en España.

<p align="center">
  <img src="reports/figures/01_H1_cumulative_returns.png" width="820">
</p>

---

## El caso de negocio

De abril a junio, España celebra su temporada de bodas, bautizos y comuniones.
No es una campaña comercial más: es un acontecimiento social con código de
vestimenta, fotografías que duran décadas y tolerancia **cero** a tres cosas
que un envío transfronterizo no puede garantizar — que el paquete llegue antes
del día de la ceremonia, que la talla sea la correcta, y que el tejido no
transparente en las fotos.

Resultado: la clienta acude a la tienda física a por la *colección de invitada*,
se prueba la prenda y la recoge en 24 h, **a precio completo**. Esa es la
ventaja que el near-shoring monetiza. Este proyecto la busca en los datos de
mercado.

| | Ticker | Papel |
|---|---|---|
| **Target** | `ITX.MC` | Inditex — fabricación ágil en España, Portugal, Marruecos y Turquía (~15 días de diseño a percha) |
| **Competidor** | `PDD` | PDD Holdings (Temu) — proxy cotizado del modelo Shein: carga aérea directa de fábrica china |
| **Benchmark** | `^IBEX` | IBEX 35 — referencia del mercado español |

**Datos:** Yahoo Finance vía `yfinance` · 2021-01-01 → 2024-11-01 · 991 sesiones

---

## Hipótesis y resultados

Las tres hipótesis se formularon **antes** de mirar los datos, y las tres son
falsables. Una de ellas no se cumple — y es la más interesante.

| # | Hipótesis | Veredicto | Evidencia |
|---|---|---|---|
| **H1** | Zara genera alpha en temporada BBC frente al IBEX **y** frente a Temu | ❌ **No se cumple** | Bate al IBEX (+13,5 pb/día, p=0,026) pero **no** a PDD (−10,7 pb/día, n.s.) |
| **H2** | Zara tiene menor volatilidad y menos días de desplome que Temu | ✅ **Se cumple** | 24,9% vs 75,6% anualizada (3,0×) · Levene p<0,001 · 5 vs 87 días por debajo de −5% |
| **H3** | El volumen de Zara repunta de forma consistente en Q2 | ✅ **Se cumple, con matiz** | +38,3% vs resto del año · 4/4 años · p<0,001 — pero concentrado en **abril** |

> **Prueba v2:** con errores robustos a la dependencia, el calendario
> corporativo como control y la corrección de Holm, **solo H2 sobrevive**. El
> aumento de volumen de Q2 (H3) es sobre todo la fecha ex-dividendo de
> Inditex, y la pata IBEX de H1 deja de ser significativa. Ver
> [Inferencia v2](#inferencia-v2-la-prueba-más-estricta).
> Una **prueba fuera de muestra pre-registrada** sobre las temporadas 2025 y
> 2026 confirma H2 y nada más — la pata IBEX de H1 cambia de signo. Ver
> [Prueba fuera de muestra](#prueba-fuera-de-muestra-pre-registrada-y-después-ejecutada).
>
> **¿Ante un tribunal?** [`DEFENSE.md`](DEFENSE.md) (en inglés) reúne el
> marcador final v1 → v2 → holdout, las amenazas a la validez y las respuestas
> a las doce preguntas más difíciles, cada una enlazada a su evidencia.

### La conclusión

**El near-shoring no se cobra en rentabilidad, se cobra en ausencia de sustos.**
Zara no batió a Temu durante la temporada de bodas (H1 rechazada), pero entregó
un **+131,8%** de rentabilidad total con un **24,9%** de volatilidad, frente al
**−27,7%** de PDD con un **75,6%**. Y durante la temporada BBC, Inditex no tuvo
**ni una sola** sesión por debajo del −5%; el peor día de PDD en todo el periodo
fue **−28,5%**.

---

## Estructura del proyecto

```
my-eda-project/
├── README.md                    # inglés (principal)
├── README.es.md                 # este documento (español)
├── SETUP.md / SETUP.en.md       # guía de instalación paso a paso (ES / EN)
├── DEFENSE.md                   # marcador final, amenazas a la validez, preguntas difíciles
├── PREREGISTRATION.md           # la prueba fuera de muestra, fijada antes de sus datos
├── PREREGISTRATION_PANEL.md     # el estudio de panel de 10 valores, fijado antes de sus datos
├── PREREGISTRATION_V4.md        # BORRADOR de protocolo para 30-50 empresas; no registrado
├── thesis/                      # borrador del manuscrito, capítulo a capítulo
├── CHANGELOG.md                 # generado desde los mensajes de commit: make changelog
├── requirements.txt             # rangos de versiones flexibles
├── requirements-lock.txt        # versiones exactas de un entorno verificado
├── Makefile                     # tareas habituales: `make help`
├── ruff.toml                    # reglas de lint
├── tests/
│   └── test_project.py          # 197 tests de verificación
├── presentation/                # el entregable de presentación
└── src/
    ├── main.py                  # pipeline end-to-end (CLI)
    ├── app.py                   # demo interactivo (Streamlit)
    ├── memoria.ipynb            # MEMORIA: el desarrollo completo, ejecutado
    ├── data/
    │   ├── raw/                 # payload sin tocar de yfinance (caché)
    │   └── processed/           # tablas listas para análisis
    ├── notebooks/
    │   └── 01_sandbox.ipynb     # pruebas y exploración previa
    └── utils/
        ├── config.py            # parámetros, rutas, paleta
        ├── audit.py             # ledger de formas y guardas de NaN
        ├── ingestion.py         # descarga, caché, alineación de calendarios
        ├── features.py          # retornos, base 100, máscara de evento
        ├── analysis.py          # tablas y tests de H1 / H2 / H3
        ├── robustness.py        # ventanas placebo, por temporada, IC bootstrap
        ├── inference.py         # v2: errores HAC, controles de calendario, potencia, Holm
        ├── peers.py             # H&M como grupo de control del mismo modelo
        ├── external.py          # bodas y ventas de ropa del INE por mes
        ├── holdout.py           # prueba fuera de muestra pre-registrada
        ├── factors.py           # factores de Fama-French y el GSCPI de la Fed de NY
        ├── panel.py             # precios y rentabilidades del panel, regla de días síncronos
        ├── panel_tests.py       # estudios de panel A, B y C, Holm, eras
        └── viz.py               # los 4 gráficos a 300 DPI
└── reports/
    ├── figures/                 # 4 PNG a 300 DPI para la presentación
    └── tables/                  # 55 tablas en markdown + ledger de auditoría
```

---

## Cómo ejecutarlo

> 📖 **¿Primera vez?** [**SETUP.md**](SETUP.md) lo explica todo paso a paso,
> desde instalar Python hasta lanzar la app — sin dar por supuesto nada.

```bash
# 1. Entorno virtual
python -m venv .venv
.\.venv\Scripts\Activate.ps1      # Windows PowerShell
source .venv/Scripts/activate     # Windows Git Bash
source .venv/bin/activate         # macOS / Linux
python -m pip install -r requirements.txt

# 2. Análisis completo
python src/main.py                # descarga datos frescos de Yahoo Finance
python src/main.py --offline      # reejecuta desde la caché en src/data/raw/
python src/main.py --no-charts    # solo tablas (iteración rápida)

# 3. Demo interactivo
streamlit run src/app.py

# 4. Memoria
jupyter lab src/memoria.ipynb

# 5. Verificar que todo funciona (197 tests, ~1 min)
python -m pytest tests/ -v
```

**Reproducibilidad.** En Linux/macOS, `make help` lista los atajos (`make install-locked`, `make analysis`, `make test`, `make lint`). `requirements-lock.txt` fija las versiones exactas con las que se verificaron los resultados, y `src/data/raw/SHA256SUMS` guarda la huella de la instantánea congelada de Yahoo Finance: un test falla si los datos crudos cambian (Yahoo sí revisa el histórico), así que cada cifra de este README se puede rastrear hasta los bytes exactos de los que salió.

La memoria **ya viene ejecutada** (se lee en GitHub sin instalar nada) y se
reejecuta entera sin conexión, porque reutiliza la caché.

---

## Demo interactivo

`streamlit run src/app.py` (o `make app`) levanta un dashboard de 7 pestañas pensado como
apoyo a la presentación: cada hipótesis combina su gráfico definitivo a 300 DPI
con controles que recalculan los números **en directo** delante del público. La
séptima pestaña, **v2 y fuera de muestra**, muestra la prueba más estricta y el
holdout pre-registrado a partir de las tablas del informe.

Dos momentos preparados para la defensa:

* **«¿Y si tu limpieza de datos está creando el resultado?»** → marca *«Solo
  sesiones reales»*: excluye todos los días imputados por forward-fill y la
  conclusión de H2 no se mueve.
* **El umbral de desplome** → llévalo a −10%: Zara se queda en **0 sesiones**,
  Temu en **12**.

---

## Tests

```bash
python -m pytest tests/ -v
```

**197 tests** en [`tests/test_project.py`](tests/test_project.py), sin necesidad
de conexión. Cubren dieciséis bloques: estructura del repositorio, ingesta,
**higiene de datos**, feature engineering, análisis estadístico, **los
veredictos de las tres hipótesis**, gráficos, dashboard, notebooks, enlaces de
la documentación, **robustez de la ventana BBC**, la **inferencia v2**, el
**control par con H&M**, la **evidencia externa del INE**, el
**holdout pre-registrado** y el **estudio de panel** (comprobado sobre mercados
simulados con efectos conocidos).

Los más valiosos son los que blindan las conclusiones: si algún día los datos
dejaran de respaldar lo que dicen la memoria y la presentación, los tests
avisan **antes** de la defensa, no durante.

---

## Robustez: ¿es especial la ventana BBC?

La ventana se fijó en abril–junio por conocimiento cultural, no a partir de
datos de mercado. Es un supuesto, así que se contrasta
([`src/utils/robustness.py`](src/utils/robustness.py), tablas
`reports/tables/robustness_*.md`):

* **Ventanas placebo.** Se repiten los mismos estadísticos en las 12 ventanas
  móviles de tres meses del calendario. Frente al IBEX, abr–jun es la **mejor
  de las 12** (+13,5 pb/día): compatible con un efecto estacional, pero el
  p-valor de permutación honesto es 1/12 ≈ 0,08. Con estructura mensual, la
  elección de la ventana por sí sola no puede ser significativa al 5%. Frente
  a PDD, abr–jun queda **11.ª de 12**.
* **El volumen se adelanta a las bodas.** El mayor aumento de volumen de
  Inditex está en **mar–may** (+52%), no en abr–jun (+39%). En marzo Inditex
  presenta resultados anuales, así que parte del "aumento en Q2" de H3 puede
  ser calendario corporativo y no temporada de bodas.
* **Temporada a temporada.** Zara bate al IBEX en **4 de 4** temporadas, pero a
  PDD solo en **2 de 4**, y el resultado agregado lo domina una sola temporada: PDD
  superó a Zara en ~43 puntos en la primavera de 2022.
* **Era Temu.** Temu se lanzó en septiembre de 2022, así que solo las
  temporadas 2023 y 2024 son un contraste real Zara-vs-Temu, y quedan 1–1.
* **Bootstrap por bloques.** Los retornos dentro de una temporada están
  autocorrelacionados; un bootstrap circular por bloques (bloques de 10 días,
  5.000 réplicas) da un intervalo al 95% más honesto que el t-test.

Después se contrasta la ventana con datos oficiales del INE: ver
[Evidencia externa](#evidencia-externa-cuándo-se-casa-y-compra-ropa-españa-de-verdad).

---

## Inferencia v2: la prueba más estricta

Las pruebas v1 tratan cada sesión como una observación independiente. No lo
son: la volatilidad se agrupa, una semana de mucho volumen sigue siéndolo, y la
unidad real de una afirmación estacional es la **temporada** (hay cuatro). La
nueva prueba en [`src/utils/inference.py`](src/utils/inference.py) conserva las
mismas magnitudes de la v1 y cambia solo lo que atacaría un analista escéptico
(tablas `reports/tables/inference_*.md`, marcador
[`verdicts_v2.md`](reports/tables/verdicts_v2.md)):

| Ataque a la v1 | Corrección v2 | Qué cambió |
|---|---|---|
| Los rendimientos diarios no son independientes | Errores estándar HAC (Newey-West) | H1 vs IBEX p 0,026 → 0,021, prácticamente igual |
| "Exceso sobre el IBEX" supone beta = 1 | Modelo de mercado, beta estimada (1,09) | Alpha BBC +13,4 pb/día, igual |
| Una media BBC positiva podría ser una prima de todo el año | Contraste BBC **menos** fuera de temporada | +10,8 pb/día, p=0,08: **no es claramente estacional** |
| Madrid y Nasdaq cierran con 6 h de diferencia | Rendimientos semanales para PDD | H1 vs PDD sigue negativa; H2 se mantiene (z=6,9) |
| Levene supone días independientes | Prueba HAC sobre el diferencial de rendimientos al cuadrado | H2 sigue siendo abrumadora (z=4,5) |
| **El volumen de Q2 coincide con el dividendo** | Modelo de log-volumen con dummies de ex-dividendo, resultados y vencimientos | **H3 cae de +29% a +10% [−2%, +24%]** |
| ~15 p-valores reportados | Corrección de Holm, una prueba por hipótesis | Solo **H2** sobrevive; H1 vs IBEX → p=0,063, H3 → p=0,10 |
| ~250 "observaciones" | Análisis de potencia por temporada | 4 temporadas solo detectan > 11% por temporada; el 8,8% observado necesita ~6 |

**El factor de confusión de H3.** Inditex cotiza ex-dividendo a finales de
abril y de octubre, y su volumen se multiplica por 2–4 durante unas diez
sesiones a cada lado de cada fecha — el mismo pico aparece en octubre, cuando
no hay temporada de bodas. Al controlar esas ventanas (más los días de
resultados y los vencimientos trimestrales), el aumento de abril–junio deja de
ser significativo y abril–junio cae al 4.º puesto de las 12 ventanas placebo.
La ventana de ±10 sesiones se eligió tras ver el perfil de volumen, por eso
[la tabla de sensibilidad](reports/tables/inference_h3_dividend_window_sensitivity.md)
muestra todos los anchos de 0 a ±15: cuanto más estrecha la ventana, más
aumento queda (+21% con ±5, aún significativo), y por eso el veredicto es "no
demostrada" y no "rechazada".

## Control par: ¿tiene H&M también "temporada BBC"?

H&M tiene el mismo modelo de moda rápida y el mismo ciclo de colección
primavera/verano que Inditex, pero Suecia no tiene temporada de bodas y
comuniones. Si el exceso de Zara en abril–junio fuera de verdad la temporada
BBC, H&M no debería mostrarlo
([`src/utils/peers.py`](src/utils/peers.py), tablas `reports/tables/peer_*.md`):

* **H&M bate al OMX Stockholm 30 en abril–junio por +13,3 pb/día** — casi
  exactamente los +13,5 pb/día de Zara sobre el IBEX — y abril–junio es
  también la mejor de sus 12 ventanas.
* **Sin componente específico de España.** La diferencia en diferencias
  (ITX − IBEX) − (HM − OMX) en abril–junio es −1,5 pb/día (p=0,55). Madrid y
  Estocolmo cierran a la misma hora, así que los dos diferenciales son
  síncronos.
* **El volumen de H&M no repunta en Q2 ni tiene pico ex-dividendo** (+7% en
  su ventana de dividendo frente a +96% en Inditex). El efecto de volumen
  ex-dividendo que explica la mayor parte de H3 es propio de Inditex, no un
  mecanismo general.

**Lectura:** la mejor rentabilidad de primavera es compatible con la
estacionalidad del sector moda, que Zara comparte con su competidor más
cercano. No hay evidencia de que la temporada BBC española añada nada encima.

## Evidencia externa: ¿cuándo se casa y compra ropa España de verdad?

Las pruebas de mercado solo dicen si abril–junio es especial **en precios**.
Dos series oficiales del INE dicen si lo es **en la economía real**
([`src/utils/external.py`](src/utils/external.py), tablas
`reports/tables/external_*.md`; se excluyen los años de pandemia 2020–2021):

| Serie (cada ventana de 3 meses, ordenada de 12) | Puesto de abril–junio | Ventana pico |
|---|---|---|
| Matrimonios por mes de celebración (INE) | **6/12** (29,9% del año) | **mayo–julio** (35,0%) |
| Ventas minoristas de ropa, calzado y textil (INE, CNAE 4751+4771+4772) | **5/12** | **nov–ene** (Navidad + rebajas de enero) |
| Exceso de Inditex sobre el IBEX | 1/12 | abril–junio |
| Exceso de H&M sobre el OMXS30 | 1/12 | abril–junio |

Las bodas en España alcanzan su pico en **junio y septiembre**; abril solo
concentra el 7%. La temporada real de bodas es más amplia y más tardía que la
ventana abril–junio que asumía el estudio, y ninguna serie oficial pone
abril–junio en primer lugar — mientras que la bolsa sí la pone primera para
**las dos** empresas de moda, españolas o no. No existe una serie mensual
oficial de comuniones ni bautizos, así que esa parte de "BBC" sigue siendo un
supuesto cultural. Se descartó Google Trends: no tiene API oficial y sus
muestras cambian en cada petición, así que el resultado no se podría congelar
ni volver a comprobar.

## Prueba fuera de muestra: pre-registrada y después ejecutada

Todas las decisiones de la v2 (ventana del dividendo, ancho de banda HAC, el
competidor de control) se tomaron mirando 2021–2024, así que esos p-valores son
optimistas. La solución es una muestra que no haya intervenido en ninguna
decisión. [`PREREGISTRATION.md`](PREREGISTRATION.md) fijó las pruebas, la regla
de decisión y los resultados esperados, y se confirmó y etiquetó como
`v2-preregistered` **antes** de descargar ningún precio posterior al
2024-10-31 (`git log --oneline -- src/data/holdout/ PREREGISTRATION.md`
muestra el orden). El holdout cubre las **temporadas BBC de 2025 y 2026**, las
dos en la era Temu, y ejecuta las mismas funciones sin ninguna decisión nueva
([`src/utils/holdout.py`](src/utils/holdout.py), `make holdout`).

| Prueba | Esperado | Holdout 2025–2026 | Veredicto |
|---|---|---|---|
| H1a Inditex bate al IBEX en abril–junio | positivo, n.s. | **−6,3 pb/día** (Holm p=0,73) | ❌ No se confirma — signo contrario |
| H1b Inditex bate a PDD en abril–junio | no se confirma | +38,3 pb/día (Holm p=0,17) | ❌ No se confirma |
| H2 PDD más volátil que Inditex | se confirma | 1,5× (Holm p<0,001) | ✅ **Se confirma** |
| H3 Volumen de abril–junio neto de calendario | no se confirma | +12,6% (Holm p=0,067) | ❌ No se confirma |
| Componente específico de España vs H&M (abr–jun / may–jul) | nulo | −2,4 / −12,5 pb/día | sin efecto |

**H2 es la única hipótesis que se confirma fuera de muestra.** La pata IBEX de
H1 — la que parecía buena en 2021–2024 — va en sentido contrario en las dos
temporadas del holdout; sobre las seis temporadas, el exceso medio de Inditex
en abril–junio es de +4,4% por temporada (p=0,14). Con seis temporadas, la
objeción de "muestra corta" queda respondida con datos: no hay un alpha fiable
de abril–junio que explicar.

## Estudio de panel: ¿es cosa de Zara o del sector? (pre-registrado)

Un solo par de empresas durante seis temporadas no sostiene una afirmación
general, así que [`PREREGISTRATION_PANEL.md`](PREREGISTRATION_PANEL.md) amplía el
estudio a **diez valores y hasta 16 temporadas**: Inditex, cinco minoristas de moda
europeos (H&M, Next, Associated British Foods, Zalando, ASOS), la matriz de Temu y
tres ADR chinos de comercio electrónico (Alibaba, JD, Vipshop), con los factores
de Fama-French y el índice de presión logística de la Fed de Nueva York. Las
pruebas, las reglas de decisión y mis resultados esperados se confirmaron y
etiquetaron como `v3-preregistered` **antes** de descargar ningún dato nuevo
(`git log --oneline -- src/data/panel/ PREREGISTRATION_PANEL.md`). La Era 1
(2010-2020) era desconocida para todos los valores; un resultado solo cuenta si su
signo se mantiene en las dos eras. Código:
[`src/utils/panel_tests.py`](src/utils/panel_tests.py), `make panel`.

| Pregunta | Resultado | Veredicto |
|---|---|---|
| **A1** ¿Hay una prima de abril-junio en todo el sector? | +1,6 pb/día (p = 0,37); el signo cambia entre eras | No |
| **A2** ¿Es específica de Inditex? | +3,4 pb/día (p = 0,27) | No |
| **B1** ¿Sufre Inditex menos la presión logística? | +173 por unidad del índice (p = 0,067, Holm 0,20); primera de seis; positivo en las dos eras y al quitar cada par | Sugerente, **no confirmado** |
| **C2** ¿Es Inditex más calmada que sus pares europeos? | 0,61x su volatilidad idiosincrática [0,57; 0,64] | **Sí** |
| **C1** ¿Es la volatilidad de Temu solo un efecto de ADR chino? | 1,36x la de sus pares chinos [1,26; 1,45] | Inconcluso. **No era lo que esperaba** |

Acerté cuatro de los cinco resultados esperados; el fallo es C1. Reparto
exploratorio de la brecha de volatilidad Zara-Temu (2,8x): **48% específico de
Inditex**, 27% de la matriz de Temu, 25% región o sector.

Un borrador del manuscrito con literatura, diseño, resultados y límites está en [`thesis/`](thesis/README.md).

**Qué aporta.** La historia de abril-junio no recibe apoyo en 16 temporadas, ni en
el sector ni en Inditex. La calma es real y va más allá de "Occidente frente a
China": Inditex es más calmada también que minoristas europeos comparables. E
Inditex parece menos expuesta a la presión logística global, pero sin
significación. **Sigue sin poder decir que el near-shoring sea la razón:** Inditex
es el único gran minorista cotizado con producción cercana, así que todo lo propio
de Inditex (integración vertical, modelo de inventario, tamaño) queda confundido
con él.

---

## Higiene de datos: las decisiones que sostienen el análisis

Lo que más puede tumbar un proyecto de datos es perder filas sin darse cuenta.
Aquí cada transformación se audita:

**1. `Adj Close`, no `Close`.** Inditex reparte cada año dividendo ordinario más
extraordinario. Sobre el cierre bruto, cada fecha *ex-dividendo* aparece como un
desplome del ~3% que nunca existió — e inflaría artificialmente el riesgo de
Inditex, que es justo lo que mide H2. Se descarga con `auto_adjust=False` y hay
*fallback* explícito con aviso si una versión futura de `yfinance` retira la
columna.

**2. Forward-fill, nunca `.dropna()`.** Madrid y Nueva York no comparten
festivos. Un `.dropna()` general habría destruido **35 filas (3,5% de la
muestra)**: todos los días en los que *alguno* de los dos mercados cerraba. Y el
sesgo no sería aleatorio — la Semana Santa cae siempre en marzo/abril, justo en
el borde de la ventana estudiada. Se aplica `.ffill()` (un mercado cerrado no
ha publicado información nueva) y solo se eliminan los `NaN` de frontera.

**3. El volumen NO se rellena.** Un mercado cerrado negoció cero acciones.
Arrastrar la sesión anterior a un festivo inventaría liquidez — precisamente la
magnitud que mide H3. Los festivos se dejan como `NaN` y las medias mensuales se
calculan solo sobre sesiones reales.

**4. Control de robustez del forward-fill.** Cada día rellenado produce un
retorno de 0,00%, y los ceros reducen la desviación típica. Como H2 afirma que
Zara es *menos* volátil, H2 se calcula **dos veces**: sobre el panel completo y
solo sobre sesiones reales. La conclusión no cambia — el resultado es una
propiedad de las empresas, no de la limpieza.

**5. Ledger de auditoría.** `reports/tables/audit_ledger.md` registra filas y
columnas en cada paso. Las dos únicas variaciones de tamaño están justificadas:
−1 fila en los retornos (el primer día no tiene `t−1`) y +1 en el acumulado (el
ancla base 100).

---

## Stack técnico

`Python` · `pandas` · `numpy` · `scipy` (Welch, Mann-Whitney, Wilcoxon, Levene /
Brown-Forsythe, test F) · `matplotlib` · `seaborn` · `yfinance` · `Streamlit` ·
`Jupyter`

---

## Limitaciones declaradas

Correlación no es causalidad: medimos que el patrón existe, no que las bodas lo
causen. PDD es un proxy imperfecto de Shein (incluye Pinduoduo, que no compite
con Zara). Las series están en divisa local — convertir a una única divisa
habría mezclado la volatilidad del EUR/USD en el perfil de riesgo de PDD. Solo
hay 4 temporadas BBC en la ventana (solo 2 tras el lanzamiento de Temu), y el periodo incluye la reapertura
post-COVID y el shock inflacionista de 2022. La sección 8.3 de la memoria lo
desarrolla.
