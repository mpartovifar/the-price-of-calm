"""
test_project.py
===============
Suite de verificación completa del proyecto "Zara vs Temu - La Temporada de BBC".

Comprueba, en este orden:

    1. ESTRUCTURA      que estén todos los ficheros que pide el enunciado
    2. INGESTA         que los datos crudos cargan y tienen la forma esperada
    3. HIGIENE         que la limpieza no pierde filas en silencio
    4. FEATURES        que retornos, base 100 y máscara BBC son correctos
    5. ANÁLISIS        que los tests estadísticos devuelven lo que prometen
    6. HIPÓTESIS       que los veredictos H1/H2/H3 son los que reporta la memoria
    7. GRÁFICOS        que los 4 gráficos se construyen, también con filtros
    8. APP             que el dashboard de Streamlit arranca sin excepciones
    9. NOTEBOOKS       que memoria y sandbox están ejecutados y sin errores
   10. DOCUMENTACIÓN   que los enlaces entre documentos no están rotos
   11. ROBUSTEZ        que la ventana BBC se contrasta contra ventanas placebo

Cómo se ejecuta
---------------
    python -m pytest tests/ -v          # con detalle
    python -m pytest tests/ -q          # resumen
    python tests/test_project.py        # sin pytest instalado (modo básico)

No necesita conexión a internet: todo corre en modo `--offline` sobre la caché
de `src/data/raw/`.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")   # backend sin ventana: obligatorio en CI y en tests

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import pytest  # noqa: E402

# --- Hacer importable el paquete del proyecto --------------------------------
PROJECT_DIR = Path(__file__).resolve().parent.parent
SRC_DIR = PROJECT_DIR / "src"
sys.path.insert(0, str(SRC_DIR))

import main as pipeline  # noqa: E402
from utils import (  # noqa: E402
    analysis,
    config as cfg,
    external,
    factors as ff,
    holdout,
    inference,
    ingestion,
    panel,
    panel_tests as pt,
    peers,
    robustness,
    sourcing,
    viz,
)

TOLERANCIA = 1e-9


# =============================================================================
# FIXTURES
# =============================================================================
def _exige_datos_yahoo(ruta):
    """Los precios de Yahoo Finance no se redistribuyen en el repositorio (DATA_NOTICE.md):
    sin ellos, los tests que los necesitan se omiten. `make download` los recrea."""
    if not ruta.exists():
        pytest.skip(f"falta {ruta.name}: los precios de Yahoo no estan en el repositorio (make download)")


@pytest.fixture(scope="session")
def resultados():
    """
    Ejecuta el pipeline COMPLETO una sola vez para toda la sesión de tests.

    `charts=False` mantiene los tests rápidos y, sobre todo, evita
    sobrescribir los PNG a 300 DPI que van a la presentación. Los gráficos se
    prueban aparte, construyéndolos en memoria.
    """
    _exige_datos_yahoo(cfg.RAW_DIR / "adj_close_raw.csv")
    return pipeline.run(offline=True, charts=False)


@pytest.fixture(scope="session")
def resultados_holdout(resultados):
    """La prueba fuera de muestra pre-registrada, desde los CSV congelados."""
    return holdout.run_holdout(explore_per_season=resultados["per_season"])


@pytest.fixture(scope="session")
def resultados_panel(tmp_path_factory):
    """El estudio de panel pre-registrado, recalculado desde los CSV congelados."""
    _exige_datos_yahoo(panel.PANEL_DIR / "panel_prices.csv")
    return pt.run_panel(tables_dir=tmp_path_factory.mktemp("panel_tablas"))


@pytest.fixture(scope="session")
def datos_procesados():
    """Los CSV que consume el dashboard, leídos tal cual desde disco."""
    _exige_datos_yahoo(cfg.PROCESSED_DIR / "tidy_panel.csv")
    panel = pd.read_csv(
        cfg.PROCESSED_DIR / "tidy_panel.csv", parse_dates=["Date"]
    )
    returns = panel.pivot(index="Date", columns="Ticker", values="Return")
    volume = panel.pivot(index="Date", columns="Ticker", values="Volume")
    return {
        "panel": panel,
        "returns": returns[cfg.TICKERS],
        "volume": volume[cfg.TICKERS],
    }


# =============================================================================
# 1. ESTRUCTURA DEL PROYECTO
# =============================================================================
class TestEstructura:
    """El enunciado exige una estructura de carpetas concreta."""

    @pytest.mark.parametrize(
        "ruta",
        [
            "README.md", "README.es.md", "README.de.md",
            "thesis/README.md", "thesis/README.es.md", "thesis/README.de.md",
            "src/data/sourcing/README.md", "src/data/sourcing/README.es.md",
            "src/data/sourcing/README.de.md",
            "presentation/content.py", "presentation/build.py",
            "presentation/infographic.en.png", "presentation/infographic.es.png",
            "presentation/infographic.de.png",
            "requirements.txt", ".gitignore",
            "src/main.py", "src/app.py", "src/memoria.ipynb",
            "src/notebooks/01_sandbox.ipynb",
            "src/utils/__init__.py", "src/utils/config.py",
            "src/utils/audit.py", "src/utils/ingestion.py",
            "src/utils/features.py", "src/utils/analysis.py",
            "src/utils/viz.py", "src/utils/robustness.py",
        ],
    )
    def test_fichero_obligatorio_existe(self, ruta):
        assert (PROJECT_DIR / ruta).is_file(), f"Falta {ruta}"

    @pytest.mark.parametrize(
        "carpeta",
        ["src/data/raw", "src/data/processed", "src/notebooks", "src/utils",
         "reports/figures", "reports/tables"],
    )
    def test_carpeta_obligatoria_existe(self, carpeta):
        assert (PROJECT_DIR / carpeta).is_dir(), f"Falta la carpeta {carpeta}"

    def test_el_venv_no_se_sube_al_repositorio(self):
        gitignore = (PROJECT_DIR / ".gitignore").read_text(encoding="utf-8")
        assert ".venv" in gitignore, "El entorno virtual debe estar ignorado"

    def test_requirements_cubre_todo_lo_que_se_importa(self):
        texto = (PROJECT_DIR / "requirements.txt").read_text(encoding="utf-8")
        for libreria in ("pandas", "numpy", "matplotlib", "seaborn",
                         "yfinance", "scipy", "tabulate", "streamlit"):
            assert libreria in texto, f"{libreria} no está en requirements.txt"


# =============================================================================
# 2. INGESTA
# =============================================================================
class TestIngesta:

    def test_la_cache_cruda_existe_y_carga(self):
        _exige_datos_yahoo(cfg.RAW_DIR / "adj_close_raw.csv")
        precios, volumen = ingestion.load_cached()
        assert not precios.empty and not volumen.empty
        assert list(precios.columns) == cfg.TICKERS

    def test_el_extractor_soporta_ambas_orientaciones_del_multiindex(self):
        """
        yfinance cambia el orden del MultiIndex entre versiones. El extractor
        tiene que funcionar con (campo, ticker) y con (ticker, campo).
        """
        fechas = pd.date_range("2024-01-01", periods=5)
        valores = np.arange(15.0).reshape(5, 3)

        campo_ticker = pd.DataFrame(
            valores, index=fechas,
            columns=pd.MultiIndex.from_product([["Adj Close"], cfg.TICKERS]),
        )
        ticker_campo = pd.DataFrame(
            valores, index=fechas,
            columns=pd.MultiIndex.from_product([cfg.TICKERS, ["Adj Close"]]),
        )

        a = ingestion._extract_field(campo_ticker, "Adj Close", cfg.TICKERS)
        b = ingestion._extract_field(ticker_campo, "Adj Close", cfg.TICKERS)
        assert list(a.columns) == cfg.TICKERS
        assert list(b.columns) == cfg.TICKERS

    def test_falla_ruidosamente_si_falta_un_ticker(self):
        """
        El fallo silencioso más peligroso: yfinance devuelve una columna vacía
        y el análisis continúa con un universo incompleto. Debe lanzar error.
        """
        fechas = pd.date_range("2024-01-01", periods=5)
        incompleto = pd.DataFrame(
            np.ones((5, 2)), index=fechas,
            columns=pd.MultiIndex.from_product(
                [["Adj Close"], [cfg.TARGET, cfg.BENCHMARK]]
            ),
        )
        with pytest.raises(RuntimeError, match="PDD"):
            ingestion._extract_field(incompleto, "Adj Close", cfg.TICKERS)


# =============================================================================
# 3. HIGIENE DE DATOS  (el corazón de la evaluación)
# =============================================================================
class TestHigiene:

    @pytest.mark.parametrize("carpeta", [cfg.RAW_DIR, cfg.DATA_DIR / "holdout", panel.PANEL_DIR],
                             ids=["raw", "holdout", "panel"])
    def test_los_csv_crudos_coinciden_con_sus_checksums(self, carpeta):
        """
        Los CSV de src/data/raw (exploración) y src/data/holdout son
        instantáneas congeladas. Yahoo puede revisar datos históricos; si
        alguien refresca la descarga, este test lo detecta antes de que cambien
        las cifras del informe. Tras un refresco intencionado: `make checksums`.
        """
        sumas = carpeta / "SHA256SUMS"
        esperadas = dict(
            reversed(linea.split()) for linea in sumas.read_text().splitlines()
        )
        presentes = {p.name for p in carpeta.glob("*.csv")}
        assert presentes <= set(esperadas), "hay CSV sin suma registrada"
        for nombre in presentes:                    # los precios de Yahoo pueden faltar: se comprueba lo que hay
            real = hashlib.sha256((carpeta / nombre).read_bytes()).hexdigest()
            assert real == esperadas[nombre], f"{nombre} no coincide con SHA256SUMS"

    def test_leer_una_tabla_markdown_devuelve_lo_que_se_escribio(self, tmp_path, monkeypatch):
        """La app lee las tablas con `from_markdown`: ida y vuelta sin pérdidas."""
        monkeypatch.setattr(cfg, "TABLES_DIR", tmp_path)
        original = pd.DataFrame(
            {"Volumen": [2570435.8824, 6235050.8846], "Veredicto": ["a b", "(n.s.)"]},
            index=pd.Index(["Ene", "Abr"], name="Mes"),
        )
        analysis.to_markdown(original, "t.md", "titulo")
        leida = analysis.from_markdown("t.md")
        assert list(leida.index) == ["Ene", "Abr"]
        assert leida["Volumen"].dtype == float
        assert abs(leida.loc["Abr", "Volumen"] - 6235050.8846) < 1e-3
        assert list(leida["Veredicto"]) == ["a b", "(n.s.)"]
        assert analysis.from_markdown("no_existe.md") is None

    def test_el_panel_alineado_no_tiene_nans(self, resultados):
        assert resultados["prices"].isna().sum().sum() == 0

    def test_no_se_pierde_ninguna_fila_al_alinear_calendarios(self, resultados):
        """Forward-fill conserva TODAS las sesiones; dropna habría borrado 35."""
        ledger = resultados["ledger"]
        crudas = int(ledger.loc[ledger["step"].str.startswith("A1"), "rows"].iloc[0])
        rellenadas = int(ledger.loc[ledger["step"].str.startswith("A4"), "rows"].iloc[0])
        assert crudas == rellenadas, "El ffill ha perdido filas"

    def test_un_dropna_habria_destruido_muestra(self, resultados):
        """Justifica la decisión: el coste del dropna debe ser > 0 y conocido."""
        precios_crudos, _ = ingestion.load_cached()
        perdidas = len(precios_crudos) - len(precios_crudos.dropna())
        assert perdidas > 0
        assert perdidas / len(precios_crudos) < 0.10, "Más de un 10%: revisar"

    def test_el_volumen_nunca_se_rellena(self, resultados):
        """
        Un mercado cerrado negoció CERO acciones. Si el volumen estuviera
        rellenado, H3 estaría midiendo liquidez inventada.
        """
        volumen = resultados["volume"]
        assert volumen.isna().sum().sum() > 0, (
            "El volumen no tiene NaN: se ha rellenado festivos, lo que "
            "inventaría liquidez y corrompería H3"
        )

    def test_el_ledger_registra_cada_transformacion(self, resultados):
        ledger = resultados["ledger"]
        assert len(ledger) >= 8
        for columna in ("step", "rows", "cols", "row_delta"):
            assert columna in ledger.columns

    def test_las_unicas_perdidas_de_filas_estan_justificadas(self, resultados):
        """
        Solo se admite -1 fila (el primer día no tiene t-1). Cualquier otra
        pérdida sería silenciosa y descalificaría el análisis.
        """
        ledger = resultados["ledger"]
        perdidas = ledger[ledger["row_delta"].fillna(0) < 0]
        for _, fila in perdidas.iterrows():
            assert fila["row_delta"] == -1, (
                f"Pérdida no justificada en '{fila['step']}': "
                f"{fila['row_delta']} filas"
            )

    def test_el_panel_procede_de_la_columna_ajustada(self, resultados):
        """
        Los precios analizados tienen que ser los de `adj_close_raw.csv`
        (la columna `Adj Close`), no un cierre sin ajustar.
        """
        crudos, _ = ingestion.load_cached()
        precios = resultados["prices"]
        comunes = precios.index.intersection(crudos.index)
        esperado = crudos.loc[comunes, cfg.TARGET].dropna()
        obtenido = precios.loc[esperado.index, cfg.TARGET]
        pd.testing.assert_series_equal(obtenido, esperado, check_names=False)

    def test_el_ajuste_por_dividendos_cambia_los_precios_de_verdad(self):
        """
        Comprueba sobre el payload original que `Adj Close` y `Close` NO son
        la misma serie: Inditex reparte dividendo ordinario + extraordinario,
        así que el cierre bruto va claramente por encima del ajustado.

        Si usáramos `Close`, cada fecha ex-dividendo aparecería como un falso
        desplome del ~3% y el riesgo medido de Inditex quedaría inflado - que
        es justo la magnitud que contrasta H2.
        """
        payload = cfg.RAW_DIR / "yfinance_full_payload.csv"
        if not payload.exists():
            pytest.skip(
                "El payload completo está en .gitignore (es regenerable); "
                "ejecuta `python src/main.py` para recrearlo."
            )

        crudo = pd.read_csv(payload, header=[0, 1], index_col=0, parse_dates=True)
        ajustado = crudo[("Adj Close", cfg.TARGET)]
        cierre = crudo[("Close", cfg.TARGET)]
        ratio = (cierre / ajustado).dropna()

        assert (ratio - 1).abs().max() > 0.02, (
            "'Adj Close' y 'Close' son casi idénticos: el ajuste por "
            "dividendos no se está aplicando"
        )
        assert (ratio >= 0.999).all(), (
            "El cierre bruto debería ser >= al ajustado para un valor que "
            "reparte dividendos"
        )


# =============================================================================
# 4. FEATURE ENGINEERING
# =============================================================================
class TestFeatures:

    def test_los_retornos_diarios_son_correctos(self, resultados):
        precios, retornos = resultados["prices"], resultados["returns"]
        esperado = precios[cfg.TARGET].pct_change().iloc[1:]
        pd.testing.assert_series_equal(
            retornos[cfg.TARGET], esperado, check_names=False
        )

    def test_solo_se_pierde_la_primera_fila(self, resultados):
        assert len(resultados["returns"]) == len(resultados["prices"]) - 1

    def test_el_acumulado_empieza_en_100(self, resultados):
        primera = resultados["cumulative"].iloc[0]
        assert np.allclose(primera.values, 100.0)

    def test_el_acumulado_compone_geometricamente(self, resultados):
        """+10% y luego -10% es -1%, no 0%. Suma acumulada sería un error."""
        retornos, acumulado = resultados["returns"], resultados["cumulative"]
        esperado = 100 * (1 + retornos[cfg.TARGET]).prod()
        assert abs(acumulado[cfg.TARGET].iloc[-1] - esperado) < 1e-6

    def test_la_mascara_bbc_marca_exactamente_abril_mayo_junio(self, resultados):
        featured = resultados["returns_featured"]
        meses_marcados = set(featured.loc[featured["BBC_Season"] == 1, "Month"])
        assert meses_marcados == set(cfg.BBC_MONTHS)

        meses_sin_marcar = set(featured.loc[featured["BBC_Season"] == 0, "Month"])
        assert meses_sin_marcar.isdisjoint(cfg.BBC_MONTHS)

    def test_la_mascara_bbc_es_binaria(self, resultados):
        valores = set(resultados["returns_featured"]["BBC_Season"].unique())
        assert valores <= {0, 1}

    def test_el_panel_largo_no_duplica_ni_pierde_observaciones(self, resultados):
        retornos, panel = resultados["returns"], resultados["panel"]
        assert len(panel) == retornos.shape[0] * retornos.shape[1]
        assert not panel.duplicated(subset=["Date", "Ticker"]).any()

    def test_la_mascara_de_sesiones_reales_excluye_los_dias_imputados(
        self, resultados
    ):
        genuinas = resultados["genuine"]
        assert genuinas.dtypes.eq(bool).all()
        # PDD (Nasdaq) tiene más festivos ajenos que ITX (BME).
        assert (~genuinas[cfg.COMPETITOR]).sum() > (~genuinas[cfg.TARGET]).sum()


# =============================================================================
# 5. ANÁLISIS ESTADÍSTICO
# =============================================================================
class TestAnalisis:

    def test_la_volatilidad_anualizada_usa_la_convencion_de_252_dias(
        self, resultados
    ):
        retornos = resultados["returns"][cfg.TARGET]
        esperado = 100 * retornos.std(ddof=1) * np.sqrt(252)
        obtenido = float(
            resultados["h2_risk"].loc[(cfg.TARGET, "Full period"),
                                      "Ann_volatility_%"]
        )
        assert abs(obtenido - esperado) < 1e-6

    def test_los_percentiles_de_var_son_negativos(self, resultados):
        var = resultados["h2_risk"]["VaR_5pct_daily_%"]
        assert (var < 0).all(), "El percentil 5 de los retornos debe ser negativo"

    def test_las_matrices_de_correlacion_son_validas(self, resultados):
        for clave in ("corr_season", "corr_off"):
            matriz = resultados[clave]
            assert np.allclose(np.diag(matriz), 1.0)
            assert np.allclose(matriz.values, matriz.values.T)
            assert matriz.values.min() >= -1 and matriz.values.max() <= 1

    def test_la_diferencia_de_correlaciones_es_consistente(self, resultados):
        delta = resultados["corr_season"] - resultados["corr_off"]
        pd.testing.assert_frame_equal(delta, resultados["corr_delta"])

    def test_los_p_valores_estan_en_rango(self, resultados):
        for tabla, columnas in (
            (resultados["h1_alpha"], ["p_one_sided", "Wilcoxon_p"]),
            (resultados["h2_tests"], ["Levene_p", "F_test_p_one_sided"]),
            (resultados["h3_tests"], ["Welch_p", "MannWhitney_p"]),
        ):
            for columna in columnas:
                valores = tabla[columna].dropna()
                assert ((valores >= 0) & (valores <= 1)).all(), (
                    f"p-valores fuera de [0,1] en {columna}"
                )

    def test_los_dos_regimenes_suman_la_muestra_completa(self, resultados):
        rendimiento = resultados["h1_performance"]
        total = rendimiento.xs(cfg.TARGET, level="Ticker")["N_days"].sum()
        assert total == len(resultados["returns"])

    def test_el_benchmark_se_excluye_del_analisis_de_volumen(self, resultados):
        """El 'volumen' de un índice es un agregado sintético, no acciones."""
        assert cfg.BENCHMARK not in resultados["h3_tests"].index


# =============================================================================
# 6. LOS VEREDICTOS DE LAS HIPÓTESIS
# =============================================================================
class TestHipotesis:
    """
    Blinda las conclusiones que aparecen en la memoria, el README y la
    presentación. Si alguna cambiara, estos tests avisan ANTES de la defensa.
    """

    def test_h1_no_se_cumple_porque_zara_no_bate_a_temu(self, resultados):
        alpha = resultados["h1_alpha"]
        vs_ibex = alpha.loc[(f"{cfg.TARGET} - {cfg.BENCHMARK}", cfg.BBC_LABEL)]
        vs_pdd = alpha.loc[(f"{cfg.TARGET} - {cfg.COMPETITOR}", cfg.BBC_LABEL)]

        assert vs_ibex["Mean_daily_excess_bps"] > 0, "Zara debería batir al IBEX"
        assert vs_ibex["p_one_sided"] < 0.05, "y de forma significativa"
        assert vs_pdd["Mean_daily_excess_bps"] < 0, (
            "El hallazgo clave es que Zara NO bate a Temu en temporada BBC"
        )

    def test_h2_se_cumple_zara_es_mucho_menos_volatil(self, resultados):
        completo = resultados["h2_tests"].loc["Full period"]
        assert completo["Ann_vol_ITX_%"] < completo["Ann_vol_PDD_%"]
        assert completo["Vol_ratio_PDD_over_ITX"] > 2.5
        assert completo["Levene_p"] < 0.01

    def test_h2_zara_no_tuvo_desplomes_en_temporada_bbc(self, resultados):
        fila = resultados["h2_risk"].loc[(cfg.TARGET, cfg.BBC_LABEL)]
        columna = f"Days_below_{int(100 * cfg.CRASH_THRESHOLD)}pct"
        assert fila[columna] == 0, (
            "El dato estrella de la presentación: cero sesiones por debajo "
            "del -5% durante la temporada de bodas"
        )

    def test_h2_aguanta_sin_los_dias_imputados(self, resultados):
        """La robustez es lo que responde a '¿y si tu limpieza crea el resultado?'"""
        completo = resultados["h2_tests"].loc["Full period"]
        reales = resultados["h2_tests_genuine"].loc["Full period"]
        assert reales["Ann_vol_ITX_%"] < reales["Ann_vol_PDD_%"]
        assert abs(
            completo["Vol_ratio_PDD_over_ITX"] - reales["Vol_ratio_PDD_over_ITX"]
        ) < 0.5, "La conclusión cambia al quitar los días imputados"

    def test_h3_se_cumple_el_volumen_sube_en_q2(self, resultados):
        fila = resultados["h3_tests"].loc[cfg.TARGET]
        assert fila["Uplift_%"] > 0
        assert fila["Welch_p"] < 0.05
        ganados, total = fila["Years_Q2_higher"].split("/")
        assert ganados == total, "El patrón debe repetirse todos los años"

    def test_h3_el_patron_no_aparece_en_temu(self, resultados):
        """El contraste es la prueba de que es cultural, no genérico."""
        fila = resultados["h3_tests"].loc[cfg.COMPETITOR]
        assert fila["Welch_p"] > 0.05, (
            "PDD no debería mostrar estacionalidad significativa en Q2"
        )

    def test_h3_la_subida_esta_concentrada_en_abril(self, resultados):
        """El matiz honesto que se cuenta en la memoria: junio queda por debajo."""
        mensual = resultados["h3_monthly"]
        indice = mensual[f"{cfg.TARGET}_seasonal_index"]
        assert indice.loc[4] > 1.0, "Abril debe estar por encima de la media"
        assert indice.idxmax() == 4, "Abril debe ser el máximo del año"

    def test_el_marcador_cubre_las_tres_hipotesis(self, resultados):
        veredictos = resultados["verdicts"]
        assert len(veredictos) == 3
        assert "Verdict" in veredictos.columns
        texto = " ".join(veredictos["Verdict"])
        assert "NOT SUPPORTED" in texto, "H1 debe aparecer como no cumplida"
        assert "SUPPORTED" in texto


# =============================================================================
# 7. VISUALIZACIÓN
# =============================================================================
class TestGraficos:

    def test_los_cuatro_png_existen_y_no_estan_vacios(self):
        esperados = [
            "01_H1_cumulative_returns.png",
            "02_H2_return_distributions.png",
            "03_H3_volume_seasonality.png",
            "04_SYNTHESIS_correlation_regimes.png",
        ]
        for nombre in esperados:
            ruta = cfg.FIGURES_DIR / nombre
            assert ruta.is_file(), f"Falta el gráfico {nombre}"
            assert ruta.stat().st_size > 50_000, (
                f"{nombre} pesa muy poco: ¿se ha guardado a baja resolución?"
            )

    def test_la_resolucion_de_salida_es_de_presentacion(self):
        assert cfg.FIG_DPI >= 300

    def test_cada_grafico_devuelve_una_figura_sin_escribir_en_disco(
        self, resultados
    ):
        """
        `filename=None` es lo que permite que el dashboard dibuje en vivo sin
        pisar los PNG que van al PowerPoint.
        """
        viz.apply_style()
        antes = {
            p.name: p.stat().st_mtime for p in cfg.FIGURES_DIR.glob("*.png")
        }

        constructores = [
            lambda: viz.chart1_cumulative_returns(
                resultados["cumulative"], filename=None),
            lambda: viz.chart2_return_distributions(
                resultados["panel"], filename=None),
            lambda: viz.chart3_volume_seasonality(
                resultados["h3_monthly"], filename=None),
            lambda: viz.chart4_correlation_heatmaps(
                resultados["corr_season"], resultados["corr_off"],
                resultados["corr_delta"], filename=None),
        ]
        for construir in constructores:
            figura = construir()
            assert isinstance(figura, plt.Figure)
            plt.close(figura)

        despues = {
            p.name: p.stat().st_mtime for p in cfg.FIGURES_DIR.glob("*.png")
        }
        assert antes == despues, "Dibujar en vivo ha sobrescrito los PNG"

    def test_los_graficos_funcionan_con_datos_filtrados(self, resultados):
        """Caso límite del dashboard: un solo año seleccionado."""
        viz.apply_style()
        retornos = resultados["returns"]
        un_anio = retornos[retornos.index.year == 2023]
        assert not un_anio.empty

        acumulado = (1 + un_anio).cumprod() * 100
        figura = viz.chart1_cumulative_returns(acumulado, filename=None)
        assert isinstance(figura, plt.Figure)
        plt.close(figura)

        corr_bbc, corr_off, delta = analysis.correlation_by_regime(un_anio)
        figura = viz.chart4_correlation_heatmaps(
            corr_bbc, corr_off, delta, filename=None
        )
        assert isinstance(figura, plt.Figure)
        plt.close(figura)

    def test_las_barras_de_volumen_arrancan_en_cero(self, resultados):
        """Una barra con base truncada exagera visualmente la diferencia."""
        viz.apply_style()
        figura = viz.chart3_volume_seasonality(
            resultados["h3_monthly"], filename=None
        )
        eje = figura.axes[0]
        assert eje.get_ylim()[0] == 0, "El eje Y de un gráfico de barras debe partir de 0"
        plt.close(figura)

    def test_cada_ticker_tiene_siempre_el_mismo_color(self):
        """El color sigue a la entidad, no a su posición en la leyenda."""
        assert cfg.TICKER_COLORS[cfg.TARGET] == cfg.COLORS["itx"]
        assert cfg.TICKER_COLORS[cfg.COMPETITOR] == cfg.COLORS["pdd"]
        assert len(set(cfg.TICKER_COLORS.values())) == len(cfg.TICKERS)


# =============================================================================
# 8. DASHBOARD DE STREAMLIT
# =============================================================================
class TestApp:
    """El dashboard es de negocio, en ingles, y cuenta la conclusion final."""

    def test_sin_datos_procesados_ofrece_un_boton_en_vez_de_romperse(self, monkeypatch, tmp_path):
        pytest.importorskip("streamlit")
        from streamlit.testing.v1 import AppTest
        monkeypatch.setattr(cfg, "PROCESSED_DIR", tmp_path)          # carpeta vacia: no hay tidy_panel.csv
        app = AppTest.from_file(str(SRC_DIR / "app.py"), default_timeout=60).run()
        assert not app.exception
        assert [b.label for b in app.button] == ["Download the data and run the pipeline"]
        assert "No processed data yet" in app.error[0].value

    @pytest.fixture(scope="class")
    @classmethod
    def app_module(cls):
        pytest.importorskip("streamlit")
        _exige_datos_yahoo(cfg.PROCESSED_DIR / "tidy_panel.csv")     # la app lee los CSV procesados
        from streamlit.testing.v1 import AppTest
        return AppTest

    @staticmethod
    def _correr(app_module):
        return app_module.from_file(str(SRC_DIR / "app.py"), default_timeout=300).run()

    def test_la_app_arranca_con_las_cinco_pestanas(self, app_module):
        at = self._correr(app_module)
        assert not at.exception, [e.value for e in at.exception]
        assert [t.label for t in at.tabs] == [
            "The answer", "Calm", "Seasonality", "Evidence trail", "Limits and next steps"]

    def test_las_cifras_clave_coinciden_con_el_readme_y_las_tablas(self, app_module):
        at = self._correr(app_module)
        valores = {m.label: m.value for m in at.metric}
        assert valores["Volatility, Temu's owner vs Inditex"] == "3.0x"
        assert valores["Same ratio on unseen data"] == "1.5x"
        assert valores["Idiosyncratic risk, Inditex vs peers"] == "39% lower"
        assert valores["Smallest seasonal edge detectable against the IBEX"] == "10.5% per season"

    def test_dice_que_es_un_proyecto_en_curso_y_no_promete_causalidad(self, app_module):
        at = self._correr(app_module)
        texto = " ".join(m.value for m in at.markdown) + " " + " ".join(c.value for c in at.caption)
        assert "ongoing project" in texto
        assert "Cannot be tested: that near-shoring is the reason" in texto
        assert "Does not hold: a wedding-season edge" in texto

    def test_no_queda_texto_en_espanol_en_la_interfaz(self, app_module):
        at = self._correr(app_module)
        texto = " ".join(m.value for m in at.markdown) + " " + " ".join(c.value for c in at.caption)
        for palabra in ("Resumen", "Temporada", "Riesgo", "Síntesis", "sesiones reales", "Higiene"):
            assert palabra not in texto, palabra

    def test_la_estacionalidad_se_explica_en_lenguaje_llano(self, app_module):
        at = self._correr(app_module)
        tablas = [d.value for d in at.dataframe]
        llanas = [d for d in tablas if "Question" in d.columns]
        assert llanas, "falta la tabla en lenguaje llano"
        preguntas = " ".join(llanas[0]["Question"])
        assert "Did Inditex beat the Spanish market in April to June?" in preguntas
        assert set(llanas[0]["Answer"]) == {"No (the wrong way round)", "Yes, confirmed",
                                            "Not proven (right direction, not significant)"}

    def test_la_trayectoria_de_evidencia_resume_cada_afirmacion_por_ronda(self, app_module):
        at = self._correr(app_module)
        matrices = [d.value for d in at.dataframe if "Claim" in d.value.columns]
        assert matrices and len(matrices[0]) == 3
        assert "Not established" in set(matrices[0]["Final"])

    def test_el_grafico_de_riesgo_no_atribuye_causa_al_near_shoring(self):
        texto = (SRC_DIR / "utils" / "viz.py").read_text(encoding="utf-8")
        assert "Near-shoring compresses" not in texto
        assert "Inditex has a thinner downside tail" in texto

    @pytest.mark.parametrize("idioma,pestana,cifra", [
        ("es", "La respuesta", "39% menos"), ("de", "Die Antwort", "39% niedriger"), ("nl", "Het antwoord", "39% lager"),
    ])
    def test_el_boton_de_idioma_traduce_la_app_sin_cambiar_las_cifras(self, app_module, idioma, pestana, cifra):
        at = self._correr(app_module)
        at.radio[0].set_value(idioma)
        at.run()
        assert not at.exception, [e.value for e in at.exception]
        assert at.tabs[0].label == pestana
        valores = [m.value for m in at.metric]
        assert valores[:3] == ["3.0x", "1.5x", cifra]
        assert len(at.tabs) == 5

    def test_los_cuatro_idiomas_estan_completos(self):
        import importlib.util

        spec = importlib.util.spec_from_file_location("i18n_mod", SRC_DIR / "utils" / "i18n.py")
        modulo = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(modulo)
        assert list(modulo.LANGUAGES) == ["en", "es", "de", "nl"]
        for clave, entrada in modulo.TEXT.items():
            assert len(entrada) == 4 and all(t.strip() for t in entrada), clave
            # los marcadores {x} y las barras | deben coincidir en los cuatro idiomas
            marcas = {tuple(sorted(re.findall(r"\{(\w+)\}", t))) for t in entrada}
            assert len(marcas) == 1, clave
            assert len({t.count("|") for t in entrada}) == 1, clave
            assert len({t.count("\n") for t in entrada}) == 1, clave

    def test_el_idioma_desconocido_cae_en_ingles(self):
        import importlib.util

        spec = importlib.util.spec_from_file_location("i18n_mod2", SRC_DIR / "utils" / "i18n.py")
        modulo = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(modulo)
        assert modulo.tr("tab_calm", "fr") == "Calm"

    def test_el_filtro_de_anios_recalcula_las_metricas(self, app_module):
        completo = self._correr(app_module)
        filtrado = self._correr(app_module)
        filtrado.select_slider[0].set_value((2022, 2023))
        filtrado.run()
        assert not filtrado.exception, [e.value for e in filtrado.exception]
        antes = {m.label: m.value for m in completo.metric}
        despues = {m.label: m.value for m in filtrado.metric}
        assert antes["Inditex: annual volatility"] != despues["Inditex: annual volatility"]

    def test_el_umbral_de_desplome_recalcula_los_recuentos(self, app_module):
        at = self._correr(app_module)
        antes = {m.label: m.value for m in at.metric}
        at.slider[0].set_value(-10.0)
        at.run()
        assert not at.exception
        despues = {m.label: m.value for m in at.metric}
        assert despues["PDD (Temu): crash days"] != antes["PDD (Temu): crash days"]

    def test_el_control_de_sesiones_reales_funciona(self, app_module):
        at = self._correr(app_module)
        at.checkbox[0].set_value(True)
        at.run()
        assert not at.exception, [e.value for e in at.exception]


# =============================================================================
# 9. NOTEBOOKS
# =============================================================================
class TestNotebooks:

    @pytest.mark.parametrize(
        "ruta", ["src/memoria.ipynb", "src/notebooks/01_sandbox.ipynb"]
    )
    def test_el_notebook_es_json_valido(self, ruta):
        contenido = json.loads(
            (PROJECT_DIR / ruta).read_text(encoding="utf-8")
        )
        assert contenido["cells"], f"{ruta} no tiene celdas"

    @pytest.mark.parametrize(
        "ruta", ["src/memoria.ipynb", "src/notebooks/01_sandbox.ipynb"]
    )
    def test_el_notebook_esta_ejecutado_y_sin_errores(self, ruta):
        contenido = json.loads(
            (PROJECT_DIR / ruta).read_text(encoding="utf-8")
        )
        celdas_codigo = [
            c for c in contenido["cells"] if c["cell_type"] == "code"
        ]
        assert celdas_codigo, f"{ruta} no tiene celdas de código"

        # Señal de "esta celda se ha ejecutado". NO sirve `execution_count`:
        # algunas versiones de nbconvert lo dejan a None aunque la celda haya
        # corrido. Lo fiable es que nbclient haya dejado sus marcas de tiempo
        # en metadata['execution'], o que la celda tenga salidas.
        def ejecutada(celda: dict) -> bool:
            return bool(
                celda.get("execution_count") is not None
                or "execution" in celda.get("metadata", {})
                or celda.get("outputs")
            )

        sin_ejecutar = [c for c in celdas_codigo if not ejecutada(c)]
        assert not sin_ejecutar, (
            f"{ruta}: {len(sin_ejecutar)} celdas sin ejecutar. "
            "La memoria debe entregarse con los resultados visibles."
        )

        errores = [
            salida.get("ename")
            for celda in celdas_codigo
            for salida in celda.get("outputs", [])
            if salida.get("output_type") == "error"
        ]
        assert not errores, f"{ruta} contiene celdas con error: {errores}"

    def test_la_memoria_documenta_las_tres_hipotesis(self):
        contenido = json.loads(
            (PROJECT_DIR / "src/memoria.ipynb").read_text(encoding="utf-8")
        )
        texto = " ".join(
            "".join(c["source"])
            for c in contenido["cells"] if c["cell_type"] == "markdown"
        )
        for marca in ("H1", "H2", "H3", "Conclusiones", "Limitaciones"):
            assert marca in texto, f"La memoria no menciona '{marca}'"


# =============================================================================
# 10. DOCUMENTACIÓN
# =============================================================================
class TestDocumentacion:

    DOCS = ["README.md", "README.es.md", "README.de.md", "thesis/README.md",
            "thesis/README.es.md", "thesis/README.de.md", "src/data/sourcing/README.md",
            "src/data/sourcing/README.es.md", "src/data/sourcing/README.de.md",
            "DEFENSE.md", "PREREGISTRATION.md", "KANBAN.md"]

    @pytest.mark.parametrize("doc", DOCS)
    def test_no_hay_enlaces_internos_rotos(self, doc):
        texto = (PROJECT_DIR / doc).read_text(encoding="utf-8")
        rotos = []
        for _, destino in re.findall(r"\[([^\]]+)\]\(([^)]+)\)", texto):
            if destino.startswith(("http", "#", "<")):
                continue
            if not ((PROJECT_DIR / doc).parent / destino.split("#")[0]).exists():
                rotos.append(destino)
        assert not rotos, f"{doc} tiene enlaces rotos: {rotos}"

    @pytest.mark.parametrize("doc", DOCS)
    def test_las_imagenes_referenciadas_existen(self, doc):
        texto = (PROJECT_DIR / doc).read_text(encoding="utf-8")
        base = (PROJECT_DIR / doc).parent
        for src in re.findall(r'<img src="([^"]+)"|!\[[^\]]*\]\(([^)]+)\)', texto):
            ruta = src[0] or src[1]
            if ruta.startswith("http"):
                continue
            assert (base / ruta).exists(), f"{doc}: falta la imagen {ruta}"

    @pytest.mark.parametrize("doc", ["README.md", "README.es.md", "README.de.md"])
    def test_el_readme_explica_la_activacion_en_git_bash(self, doc):
        """Windows + Git Bash es el caso que mas falla y no es obvio."""
        texto = (PROJECT_DIR / doc).read_text(encoding="utf-8")
        assert "source .venv/Scripts/activate" in texto, doc

    def test_los_tres_readme_reflejan_las_conclusiones_reales(self, resultados):
        """
        Blindaje contra el error mas caro: que el README prometa algo que los
        datos ya no dicen. Los tres idiomas deben decir que no hay prima
        estacional y que el near-shoring no se puede aislar.
        """
        frases = {
            "README.md": ("no seasonal return premium", "cannot say that near-shoring is the reason"),
            "README.es.md": ("No hay prima de rentabilidad estacional", "no pueden decir que el near-shoring sea la causa"),
            "README.de.md": ("keine saisonale Renditeprämie", "nicht sagen, dass Near-Shoring der Grund ist"),
        }
        for doc, (premio, causa) in frases.items():
            texto = " ".join((PROJECT_DIR / doc).read_text(encoding="utf-8").split())
            assert premio in texto and causa in texto, doc


class TestEstadoDelProyecto:
    """Los README dicen que el proyecto sigue en curso y enlazan lo necesario."""

    @pytest.mark.parametrize("doc,frase", [
        ("README.md", "An ongoing project"),
        ("README.es.md", "Un proyecto en curso"),
        ("README.de.md", "Ein laufendes Projekt"),
    ])
    def test_el_readme_avisa_de_que_no_esta_terminado(self, doc, frase):
        assert frase in (PROJECT_DIR / doc).read_text(encoding="utf-8")

    @pytest.mark.parametrize("doc", ["README.md", "README.es.md", "README.de.md"])
    def test_el_readme_enlaza_los_ficheros_clave(self, doc):
        texto = (PROJECT_DIR / doc).read_text(encoding="utf-8")
        for destino in ("KANBAN.md", "DEFENSE.md", "PREREGISTRATION_V4.md", "PREREGISTRATION_EXTENSION.md",
                        "thesis/The_Price_of_Calm_thesis.pdf", "Makefile", "requirements.txt", "tests/",
                        "reports/tables/verdicts.md", "CHANGELOG.md"):
            assert destino in texto, f"{doc} no enlaza {destino}"

    def test_el_pdf_de_la_tesis_existe_y_no_esta_vacio(self):
        pdf = PROJECT_DIR / "thesis" / "The_Price_of_Calm_thesis.pdf"
        assert pdf.is_file() and pdf.stat().st_size > 100_000


class TestConclusionesDelReadme:
    """Cada README termina con las conclusiones del autor, el enlace a la tesis completa y la licencia."""

    @pytest.mark.parametrize("doc,titulo,central,licencia", [
        ("README.md", "## Conclusions", "Inditex has been calmer than Temu's owner in this data, but whether near-shoring makes it calmer remains an open empirical question", "MIT licence"),
        ("README.es.md", "## Conclusiones", "Inditex ha sido más estable que el dueño de Temu en estos datos, pero si el near-shoring la hace más estable sigue siendo una cuestión empírica abierta", "Licencia MIT"),
        ("README.de.md", "## Schlussfolgerungen", "Inditex war in diesen Daten ruhiger als der Eigentümer von Temu, ob Near-Shoring es ruhiger macht, bleibt jedoch eine offene empirische Frage", "MIT-Lizenz"),
    ])
    def test_la_seccion_de_conclusiones_es_la_ultima_y_enlaza_la_tesis(self, doc, titulo, central, licencia):
        texto = (PROJECT_DIR / doc).read_text(encoding="utf-8")
        assert texto.count(titulo) == 1
        cola = " ".join(texto[texto.index(titulo):].split())
        assert central in cola and licencia in cola and "\n## " not in texto[texto.index(titulo):]
        assert "thesis/The_Price_of_Calm_thesis.pdf" in cola
        for cifra in ("48%", "40%", "16"):
            assert cifra in cola

    def test_el_capitulo_8_de_la_tesis_lleva_la_misma_conclusion_central(self):
        texto = " ".join((PROJECT_DIR / "thesis" / "08_conclusion.md").read_text(encoding="utf-8").split())
        assert "Inditex has been calmer than Temu's owner in this data, but whether near-shoring makes it calmer remains an open empirical question" in texto


class TestLicencias:
    """Codigo MIT, documentos CC BY 4.0, credito visible dentro de los ficheros que viajan."""

    def test_la_licencia_del_codigo_es_mit_a_nombre_del_autor(self):
        texto = (PROJECT_DIR / "LICENSE").read_text(encoding="utf-8")
        assert texto.startswith("MIT License")
        assert "Copyright (c) 2026 Michael Arman Partovifar" in texto
        assert "PolyForm" not in texto

    def test_los_documentos_son_cc_by_y_los_datos_son_de_terceros(self):
        docs = (PROJECT_DIR / "LICENSE-DOCS.md").read_text(encoding="utf-8")
        assert "CC BY 4.0" in docs and "licenses/by/4.0" in docs and "NonCommercial" not in docs
        datos = (PROJECT_DIR / "DATA_NOTICE.md").read_text(encoding="utf-8")
        assert "Yahoo" in datos and "not legal advice" in datos

    def test_contact_md_pide_credito_y_contacto_sin_imponerlo(self):
        texto = " ".join((PROJECT_DIR / "CONTACT.md").read_text(encoding="utf-8").split())
        assert "credit" in texto and "github.com/mpartovifar" in texto
        assert "This is a request, not a condition" in texto

    def test_el_fichero_de_citacion_nombra_al_autor_y_la_licencia(self):
        texto = (PROJECT_DIR / "CITATION.cff").read_text(encoding="utf-8")
        assert "cff-version: 1.2.0" in texto and "license: MIT" in texto
        assert 'given-names: "Michael Arman"' in texto and 'family-names: "Partovifar"' in texto
        assert "https://github.com/mpartovifar/the-price-of-calm" in texto

    def test_la_linea_de_credito_viaja_en_la_infografia_la_presentacion_y_el_pdf(self):
        presentacion = (PROJECT_DIR / "presentation" / "build.py").read_text(encoding="utf-8")
        assert "CC BY 4.0" in presentacion and presentacion.count("CREDIT") >= 3
        pdf = (PROJECT_DIR / "thesis" / "build_pdf.py").read_text(encoding="utf-8")
        assert "Licensed under CC BY 4.0" in pdf and "Michael Arman Partovifar" in pdf

    @pytest.mark.parametrize("readme", ["README.md", "README.es.md", "README.de.md"])
    def test_cada_readme_enlaza_las_licencias_y_el_contacto(self, readme):
        texto = (PROJECT_DIR / readme).read_text(encoding="utf-8")
        for destino in ("LICENSE)", "LICENSE-DOCS.md", "CONTACT.md", "DATA_NOTICE.md", "CITATION.cff"):
            assert destino in texto, f"{readme} no enlaza {destino}"
        assert "PolyForm" not in texto and "COMMERCIAL" not in texto


class TestZenodo:
    """Los metadatos de archivo son validos y coinciden con la citacion y la licencia."""

    def test_los_metadatos_de_zenodo_son_validos_y_coherentes(self):
        meta = json.loads((PROJECT_DIR / ".zenodo.json").read_text(encoding="utf-8"))
        assert meta["creators"][0]["name"] == "Partovifar, Michael Arman"
        assert meta["license"] == "mit" and meta["access_right"] == "open"
        assert meta["upload_type"] == "software" and meta["version"].endswith("preprint")
        cff = (PROJECT_DIR / "CITATION.cff").read_text(encoding="utf-8")
        assert meta["title"].split(":")[0] in cff
        assert "DATA_NOTICE.md" in meta["description"]
        assert "calmer than Temu's owner" in meta["description"]


class TestIndiceDelReadme:
    """Todo fichero versionado se alcanza desde cada README (directamente, por su carpeta
    o a traves de otro documento enlazado)."""

    @staticmethod
    def _alcanzables(readme):
        import subprocess

        versionados = set(subprocess.run(["git", "ls-files"], cwd=PROJECT_DIR, capture_output=True,
                                         text=True, check=True).stdout.split("\n")) - {""}
        vistos, pendientes, alcanzados = set(), [readme], {readme}
        while pendientes:
            doc = pendientes.pop()
            if doc in vistos or not (PROJECT_DIR / doc).is_file():
                continue
            vistos.add(doc)
            texto = (PROJECT_DIR / doc).read_text(encoding="utf-8")
            for _, destino in re.findall(r"\[([^\]]*)\]\(([^)]+)\)", texto):
                destino = destino.split("#")[0].split(" ")[0]
                if not destino or destino.startswith(("http", "mailto")):
                    continue
                ruta = os.path.normpath(os.path.join(os.path.dirname(doc), destino))
                if ruta in versionados:
                    alcanzados.add(ruta)
                    # las traducciones del README cuentan como alcanzadas pero no se recorren:
                    # cada README debe bastarse por si solo
                    if ruta.endswith(".md") and ruta not in ("README.md", "README.es.md", "README.de.md"):
                        pendientes.append(ruta)
                else:
                    prefijo = ruta.rstrip("/") + "/"
                    alcanzados.update(f for f in versionados if f.startswith(prefijo))
        return versionados, alcanzados

    @pytest.mark.parametrize("readme", ["README.md", "README.es.md", "README.de.md"])
    def test_ningun_fichero_versionado_queda_huerfano(self, readme):
        versionados, alcanzados = self._alcanzables(readme)
        huerfanos = sorted(versionados - alcanzados)
        assert not huerfanos, f"{readme} no llega a: {huerfanos[:15]}"


class TestAmpliacion:
    """La ampliacion 2027-2028 queda fijada antes de que existan sus datos."""

    def test_la_ampliacion_empieza_donde_acaba_la_muestra_reservada(self):
        texto = (PROJECT_DIR / "PREREGISTRATION_EXTENSION.md").read_text(encoding="utf-8")
        assert "2026-11-01 to 2028-10-31" in texto
        assert cfg.HOLDOUT_END == "2026-11-01"
        for ticker in ("ITX.MC", "PDD", "^IBEX", "HM-B.ST", "^OMX"):
            assert ticker in texto

    def test_las_cifras_de_potencia_coinciden_con_las_tablas(self):
        tabla = (PROJECT_DIR / "reports" / "tables" / "holdout_pooled.md").read_text(encoding="utf-8")
        assert "10.5073" in tabla and "35.8312" in tabla
        for doc in ("README.md", "README.es.md", "README.de.md", "PREREGISTRATION_EXTENSION.md"):
            texto = (PROJECT_DIR / doc).read_text(encoding="utf-8")
            assert "10,5" in texto or "10.5" in texto, doc


class TestPresentacion:
    """Los tres idiomas de la presentacion tienen exactamente las mismas diapositivas."""

    @staticmethod
    def _contenido():
        import importlib.util

        spec = importlib.util.spec_from_file_location("deck_content", PROJECT_DIR / "presentation" / "content.py")
        modulo = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(modulo)
        return modulo

    @staticmethod
    def _cadenas(objeto):
        if isinstance(objeto, dict):
            if set(objeto) == {"en", "es", "de"}:
                yield objeto
            else:
                for v in objeto.values():
                    yield from TestPresentacion._cadenas(v)
        elif isinstance(objeto, (list, tuple)):
            for v in objeto:
                yield from TestPresentacion._cadenas(v)

    def test_todo_texto_tiene_los_tres_idiomas_y_ninguno_vacio(self):
        modulo = self._contenido()
        assert modulo.LANGS == ("en", "es", "de")
        textos = list(self._cadenas(modulo.SLIDES))
        assert len(textos) > 50
        for t in textos:
            assert all(t[lang].strip() for lang in modulo.LANGS), t
            # una traduccion identica al ingles solo es valida para nombres propios o cifras
            if len(t["en"]) > 40:
                assert t["es"] != t["en"] and t["de"] != t["en"], t["en"]

    def test_las_imagenes_de_las_diapositivas_existen(self):
        for spec in self._contenido().SLIDES:
            if spec["kind"] == "image":
                assert (PROJECT_DIR / spec["image"]).is_file(), spec["image"]

    def test_las_cifras_clave_de_la_presentacion_aparecen_en_el_readme(self):
        texto = " ".join((PROJECT_DIR / "README.md").read_text(encoding="utf-8").split())
        for grande, _ in self._contenido().SLIDES[0]["stats"]:
            assert grande.replace("~", "") in texto, grande


# =============================================================================
# 11. ROBUSTEZ DE LA VENTANA BBC
# =============================================================================
class TestRobustez:
    """
    Responde a la crítica del tribunal: "la temporada BBC no es un mecanismo de
    mercado demostrado". Aquí se comprueba que la ventana se contrasta contra
    las otras 11 ventanas de tres meses, temporada a temporada y por era Temu.
    """

    def test_las_ventanas_placebo_envuelven_el_calendario(self):
        assert robustness.window_months(4) == (4, 5, 6)
        assert robustness.window_months(11) == (11, 12, 1)
        assert robustness.window_label((4, 5, 6)) == "Apr-Jun"

    def test_hay_doce_ventanas_y_solo_una_es_la_bbc(self, resultados):
        placebo = resultados["placebo"]
        assert len(placebo) == 12
        assert placebo["Is_BBC_window"].sum() == 1
        assert placebo.loc["Apr-Jun", "Is_BBC_window"] == 1

    def test_la_ventana_bbc_reproduce_el_alpha_de_h1(self, resultados):
        """La ventana placebo Apr-Jun debe dar exactamente el número de H1."""
        placebo = resultados["placebo"].loc["Apr-Jun"]
        alpha = resultados["h1_alpha"]
        for rival, columna in ((cfg.BENCHMARK, "Excess_vs_IBEX_bps"),
                               (cfg.COMPETITOR, "Excess_vs_PDD_bps")):
            esperado = alpha.loc[(f"{cfg.TARGET} - {rival}", cfg.BBC_LABEL),
                                 "Mean_daily_excess_bps"]
            assert abs(placebo[columna] - esperado) < 1e-6

    def test_los_rangos_son_validos(self, resultados):
        placebo = resultados["placebo"]
        for columna in [c for c in placebo.columns if c.startswith("Rank_")]:
            assert placebo[columna].between(1, 12).all()
        resumen = resultados["placebo_summary"]
        assert resumen["Placebo_p"].between(1 / 12, 1.0).all()

    def test_abril_junio_es_la_mejor_ventana_frente_al_ibex(self, resultados):
        """Hallazgo: vs IBEX, Apr-Jun es la mejor de las 12 ventanas (p=1/12)."""
        fila = resultados["placebo_summary"].loc["H1: ITX alpha over IBEX"]
        assert fila["BBC_rank"] == "1/12"

    def test_el_pico_de_volumen_no_es_abril_junio(self, resultados):
        """
        Matiz honesto: el mayor aumento de volumen cae en Mar-May, no en la
        ventana BBC. Compatible con resultados anuales (marzo), no solo bodas.
        """
        fila = resultados["placebo_summary"].loc["H3: ITX volume uplift"]
        assert fila["Best_window"] == "Mar-May"
        assert fila["BBC_rank"] != "1/12"

    def test_una_fila_por_temporada_y_era_correcta(self, resultados):
        por_temporada = resultados["per_season"]
        anios = sorted(set(pd.DatetimeIndex(resultados["returns"].index).year))
        assert list(por_temporada.index) == anios
        assert (por_temporada.loc[por_temporada.index <= 2022, "Era"] == "Pre-Temu").all()
        assert (por_temporada.loc[por_temporada.index >= 2023, "Era"] == "Temu era").all()

    def test_zara_bate_al_ibex_todas_las_temporadas(self, resultados):
        assert (resultados["per_season"]["ITX_minus_IBEX_%"] > 0).all()

    def test_frente_a_pdd_el_resultado_no_es_consistente(self, resultados):
        """Ni siquiera la mitad 'buena' es robusta: solo 2 de 4 temporadas."""
        era = resultados["era"].loc["All seasons"]
        ganadas, total = era["Seasons_ITX_beat_PDD"].split("/")
        assert int(ganadas) < int(total)

    def test_el_bootstrap_es_reproducible_y_contiene_la_media(self, resultados):
        ic = resultados["alpha_ci"]
        assert (ic["CI95_low_bps"] <= ic["Mean_bps"]).all()
        assert (ic["Mean_bps"] <= ic["CI95_high_bps"]).all()
        otra = robustness.bootstrap_alpha_ci(resultados["returns"])
        pd.testing.assert_frame_equal(ic, otra)

    def test_frente_a_pdd_el_intervalo_incluye_el_cero(self, resultados):
        fila = resultados["alpha_ci"].loc[f"{cfg.TARGET} - {cfg.COMPETITOR}"]
        assert not fila["CI_excludes_zero"]


# =============================================================================
# 12. INFERENCIA v2: HAC, CALENDARIO CORPORATIVO, POTENCIA Y HOLM
# =============================================================================
class TestInferencia:
    """
    Las pruebas v1 tratan cada día como una observación independiente. Aquí se
    comprueba la maquinaria de la v2 y se fijan sus hallazgos, incluidos los
    que debilitan las conclusiones originales.
    """

    def test_regla_de_newey_west(self):
        assert inference.newey_west_lags(100) == 4
        assert inference.newey_west_lags(257) == 4
        assert inference.newey_west_lags(990) == 6

    def test_hac_coincide_con_la_media_y_el_iid_en_ruido_blanco(self):
        rng = np.random.default_rng(0)
        x = rng.normal(0.001, 0.01, 5000)
        res = inference.hac_mean_test(x)
        assert abs(res["Estimate"] - x.mean()) < TOLERANCIA
        assert abs(res["p_HAC"] - res["p_iid"]) < 0.02

    def test_las_ventanas_de_eventos_cuentan_sesiones(self):
        sesiones = pd.bdate_range("2023-01-02", "2023-12-29")
        calendario = pd.DataFrame(
            {"Date": pd.to_datetime(["2023-04-27", "2023-06-07"]),
             "Event": ["ex_dividend", "results"]}
        )
        flags = inference.corporate_event_flags(sesiones, calendario)
        assert flags["Dividend_window"].sum() == 21          # -10..+10
        assert flags["Results_window"].sum() == 3            # 0..+2
        expiraciones = sesiones[flags["Index_expiry"].to_numpy()]
        assert list(expiraciones.strftime("%Y-%m-%d")) == [
            "2023-03-17", "2023-06-16", "2023-09-15", "2023-12-15"
        ]

    def test_los_ex_dividendos_coinciden_con_los_saltos_del_adj_close(self):
        """
        Verificación cruzada con datos independientes: el ex-dividendo es el
        día en que el cociente Adj Close / Close de Yahoo salta.
        """
        _exige_datos_yahoo(cfg.RAW_DIR / "yfinance_full_payload.csv")
        bruto = pd.read_csv(cfg.RAW_DIR / "yfinance_full_payload.csv",
                            header=[0, 1], index_col=0, parse_dates=True)
        cociente = bruto[("Adj Close", cfg.TARGET)] / bruto[("Close", cfg.TARGET)]
        saltos = set(cociente.index[cociente.pct_change().abs() > 0.003])
        cal = ingestion.load_corporate_calendar()
        ventana = (cal["Date"] >= cfg.START_DATE) & (cal["Date"] < cfg.END_DATE)
        exdiv = set(cal.loc[ventana & (cal["Event"] == "ex_dividend"), "Date"])
        assert len(exdiv) == 8
        assert exdiv == saltos

    def test_hay_cuatro_resultados_al_anio(self):
        cal = ingestion.load_corporate_calendar()
        res = cal[(cal["Event"] == "results")
                  & (cal["Date"] >= cfg.START_DATE) & (cal["Date"] < cfg.END_DATE)]
        assert len(res) == 15                    # Mar 2021 .. Sep 2024
        assert set(res["Date"].dt.month) == {3, 6, 9, 12}

    def test_h1_hac_reproduce_la_media_v1(self, resultados):
        hac = resultados["h1_hac"]
        v1 = resultados["h1_alpha"]
        for rival in (cfg.BENCHMARK, cfg.COMPETITOR):
            nuevo = hac.loc[(f"{cfg.TARGET} vs {rival}", "BBC mean spread"), "Estimate_bps"]
            viejo = v1.loc[(f"{cfg.TARGET} - {rival}", cfg.BBC_LABEL), "Mean_daily_excess_bps"]
            assert abs(nuevo - viejo) < 1e-6

    def test_la_beta_de_inditex_no_es_uno_exacto(self, resultados):
        nota = resultados["h1_hac"].loc[
            (f"{cfg.TARGET} vs {cfg.BENCHMARK}", "Market-model BBC alpha"), "Note"
        ]
        beta = float(nota.split("=")[1])
        assert 0.8 < beta < 1.4 and abs(beta - 1.0) > 0.02

    def test_h2_sobrevive_a_hac_y_a_rendimientos_semanales(self, resultados):
        h2 = resultados["h2_hac"]
        assert h2.loc[("Full period", "daily"), "p_HAC_one_sided"] < 1e-3
        assert h2.loc[("Full period", "weekly"), "p_HAC_one_sided"] < 1e-3

    def test_el_dividendo_explica_la_mayor_parte_del_volumen_de_q2(self, resultados):
        """Hallazgo v2: con controles, el aumento de Q2 cae de ~29% a ~10%."""
        m = resultados["h3_models"]
        bruto = m.loc["M0: BBC + year effects", "BBC_uplift_%"]
        neto = m.loc["M2: + ex-dividend window", "BBC_uplift_%"]
        assert neto < bruto / 2
        assert m.loc["M2: + ex-dividend window", "Dividend_window_uplift_%"] > 50
        assert m.loc["M2: + ex-dividend window", "CI95_low_%"] < 0

    def test_la_sensibilidad_incluye_la_ventana_por_defecto(self, resultados):
        sens = resultados["h3_div_sens"]
        lo, hi = cfg.DIVIDEND_WINDOW
        fila = sens.loc[f"-{-lo}..+{hi}", "BBC_uplift_%"]
        assert abs(fila - resultados["h3_models"].loc[
            "M2: + ex-dividend window", "BBC_uplift_%"]) < 1e-9
        # Cuanto más ancha la ventana del dividendo, menos queda para la BBC.
        assert sens["BBC_uplift_%"].is_monotonic_decreasing

    def test_el_ancho_de_banda_hac_esta_justificado(self, resultados):
        banda = resultados["h3_bandwidth"]
        fila = banda.loc[cfg.HAC_LAGS_VOLUME]
        assert fila["Is_default"] == 1
        assert abs(fila["Residual_autocorr_at_lag"]) < 0.1

    def test_con_controles_abril_junio_no_es_la_mejor_ventana(self, resultados):
        placebo = resultados["h3_placebo_ctl"]
        assert len(placebo) == 12
        assert placebo.loc["Apr-Jun", "Rank_controlled"] > 1

    def test_cuatro_temporadas_no_bastan_para_el_efecto_observado(self, resultados):
        pot = resultados["season_power"].loc[f"{cfg.TARGET} vs {cfg.BENCHMARK}"]
        assert pot["Seasons"] == 4
        assert pot["MDE_%"] > pot["Mean_season_excess_%"]
        assert pot["Seasons_needed_for_observed_mean"] > 4

    def test_holm_nunca_reduce_un_p_valor(self, resultados):
        fam = resultados["family"]
        assert list(fam.index) == ["H1a", "H1b", "H2", "H3"]
        assert (fam["p_Holm"] >= fam["p_HAC_one_sided"] - TOLERANCIA).all()
        assert fam.loc["H2", "Significant_after_Holm"]
        assert not fam.loc["H1a", "Significant_after_Holm"]
        assert not fam.loc["H3", "Significant_after_Holm"]

    def test_marcador_v2(self, resultados):
        v2 = resultados["verdicts_v2"]
        assert len(v2) == 3
        assert v2.iloc[0]["v2 verdict"].startswith("NOT SUPPORTED")
        assert v2.iloc[1]["v2 verdict"].startswith("SUPPORTED")
        assert v2.iloc[2]["v2 verdict"].startswith("NOT ESTABLISHED")
        assert (cfg.TABLES_DIR / "verdicts_v2.md").exists()


# =============================================================================
# 13. CONTROL PAR: H&M, MISMO MODELO, SIN TEMPORADA BBC
# =============================================================================
class TestControlPar:
    """
    Si el patrón abril-junio de Zara fuera de verdad la temporada española de
    bodas y comuniones, H&M (mismo modelo, sin temporada BBC) no debería
    mostrarlo. Lo muestra: el patrón es estacionalidad del sector.
    """

    def test_los_datos_del_par_estan_completos(self, resultados):
        r = resultados["peer_returns"]
        assert list(r.columns) == [cfg.PEER, cfg.PEER_BENCHMARK]
        assert r.isna().sum().sum() == 0
        assert len(r) > 900

    def test_el_did_es_la_resta_de_los_dos_diferenciales(self, resultados):
        r, g, pr = resultados["returns"], resultados["genuine"], resultados["peer_returns"]
        did = peers.did_spread(r, g, pr)
        dia = did.index[100]
        esperado = ((r.loc[dia, cfg.TARGET] - r.loc[dia, cfg.BENCHMARK])
                    - (pr.loc[dia, cfg.PEER] - pr.loc[dia, cfg.PEER_BENCHMARK]))
        assert abs(did.loc[dia] - esperado) < TOLERANCIA
        assert did.index.isin(pr.index).all()

    def test_abril_junio_tambien_es_la_mejor_ventana_de_hm(self, resultados):
        """Hallazgo: H&M gana a su índice en abril-junio casi igual que Zara."""
        ventanas = resultados["peer_windows"]
        assert ventanas.loc["Apr-Jun", "Rank_HM"] == 1
        assert ventanas.loc["Apr-Jun", "Rank_ITX"] == 1
        diferencia = (ventanas.loc["Apr-Jun", "ITX_vs_IBEX_bps"]
                      - ventanas.loc["Apr-Jun", "HM_vs_OMX_bps"])
        assert abs(diferencia) < 5

    def test_no_hay_componente_especifico_de_espana(self, resultados):
        fila = resultados["peer_tests"].loc[
            ("Spain-specific DiD: (ITX-IBEX) - (HM-OMX)", "BBC mean")
        ]
        assert fila["p_HAC_one_sided"] > 0.10

    def test_hm_no_tiene_ni_subida_de_q2_ni_pico_de_dividendo(self, resultados):
        """El pico de volumen ex-dividendo es propio de Inditex, no general."""
        m = resultados["peer_volume_fit"]
        assert m.loc["M0: BBC + year effects", "p_HAC_one_sided"] > 0.10
        assert m.loc["M2: + ex-dividend window", "Dividend_window_uplift_%"] < 25
        itx = resultados["h3_models"].loc["M2: + ex-dividend window", "Dividend_window_uplift_%"]
        assert itx > 3 * m.loc["M2: + ex-dividend window", "Dividend_window_uplift_%"]


# =============================================================================
# 14. EVIDENCIA EXTERNA: ¿HAY TEMPORADA BBC EN LA ECONOMÍA REAL? (INE)
# =============================================================================
class TestEvidenciaExterna:
    """
    La ventana abril-junio se fijó por conocimiento cultural. Las series del
    INE de bodas y de ventas de ropa dicen cuándo ocurre de verdad la temporada.
    """

    def test_las_series_del_ine_estan_completas(self):
        bodas, ropa = external.load_external()
        anual = bodas.groupby("Year")["Value"].agg(["count", "sum"])
        assert (anual.loc[2014:2025, "count"] == 12).all()
        assert (anual.loc[[2018, 2019, 2023], "sum"] > 150_000).all()
        assert ropa["Month"].between(1, 12).all() and ropa["Value"].gt(0).all()

    def test_el_perfil_suma_cien_y_excluye_la_pandemia(self, resultados):
        perfil = resultados["season_monthly"]
        for columna in ("Marriages_share_%", "Clothing_sales_share_%"):
            assert abs(perfil[columna].sum() - 100) < 1e-6
        for anios in perfil.attrs["years"].values():
            assert not set(anios) & set(cfg.EXTERNAL_EXCLUDE_YEARS)

    def test_las_bodas_no_alcanzan_su_pico_en_abril_junio(self, resultados):
        """Hallazgo: las bodas españolas se concentran en mayo-julio y septiembre."""
        resumen = resultados["season_summary"]
        fila = resumen.loc["Marriages_share_%"]
        assert fila["Best_window"] == "May-Jul"
        assert fila["Apr_Jun_rank"] != "1/12"
        perfil = resultados["season_monthly"]
        assert perfil["Marriages_share_%"].idxmax() in (6, 9)

    def test_las_ventas_de_ropa_alcanzan_su_pico_en_invierno(self, resultados):
        fila = resultados["season_summary"].loc["Clothing_sales_share_%"]
        assert fila["Best_window"] in ("Nov-Jan", "Oct-Dec", "Dec-Feb")
        assert fila["Apr_Jun_rank"] != "1/12"

    def test_las_columnas_de_mercado_son_las_del_control_par(self, resultados):
        ventanas = resultados["season_windows"]
        pd.testing.assert_series_equal(
            ventanas["HM_vs_OMX_bps"], resultados["peer_windows"]["HM_vs_OMX_bps"]
        )


# =============================================================================
# 15. PRUEBA FUERA DE MUESTRA PRE-REGISTRADA
# =============================================================================
class TestPreregistro:
    """
    El pre-registro debe existir, fijar las mismas pruebas que ejecuta el
    código, y la muestra de holdout no puede solaparse con la de exploración.
    """

    def test_el_holdout_empieza_donde_acaba_la_exploracion(self):
        assert cfg.HOLDOUT_START == cfg.END_DATE
        assert pd.Timestamp(cfg.HOLDOUT_END) > pd.Timestamp(cfg.HOLDOUT_START)

    def test_el_holdout_vive_en_su_propia_carpeta(self):
        assert holdout.HOLDOUT_DIR != cfg.RAW_DIR
        assert holdout.HOLDOUT_DIR.parent == cfg.DATA_DIR

    def test_el_preregistro_fija_las_pruebas_del_codigo(self):
        texto = (PROJECT_DIR / "PREREGISTRATION.md").read_text(encoding="utf-8")
        for marca in ("H1a", "H1b", "H2", "H3", "S1", "S2", "S3", "Holm",
                      cfg.HOLDOUT_START, "v2-preregistered"):
            assert marca in texto, f"PREREGISTRATION.md no menciona {marca}"

    def test_la_ventana_secundaria_es_el_pico_de_bodas_del_ine(self, resultados):
        resumen = resultados["season_summary"].loc["Marriages_share_%"]
        nombres = external.MONTH_NAMES
        etiqueta = f"{nombres[cfg.SECONDARY_WINDOW[0] - 1]}-{nombres[cfg.SECONDARY_WINDOW[-1] - 1]}"
        assert resumen["Best_window"] == etiqueta

    def test_la_regla_de_decision(self):
        familia = pd.DataFrame(
            {"Test": ["a", "b", "c"], "Estimate": [1.0, 1.0, -1.0],
             "Unit": ["bps/day"] * 3, "p_Holm": [0.01, 0.2, 0.01],
             "Significant_after_Holm": [True, False, True]},
            index=["H1a", "H1b", "H3"],
        )
        v = holdout.holdout_verdicts(familia)["Holdout verdict"]
        assert v["H1a"].startswith("CONFIRMED")
        assert "not significant" in v["H1b"]
        assert "wrong direction" in v["H3"]


    def test_el_holdout_no_solapa_con_la_exploracion(self, resultados_holdout):
        muestra = resultados_holdout["n_sessions"].iloc[0]
        assert muestra["First"] >= pd.Timestamp(cfg.HOLDOUT_START)
        assert muestra["Last"] < pd.Timestamp(cfg.HOLDOUT_END)
        assert list(resultados_holdout["per_season"].index) == [2025, 2026]
        assert (resultados_holdout["per_season"]["Era"] == "Temu era").all()

    def test_resultado_fuera_de_muestra(self, resultados_holdout):
        """
        Hallazgo pre-registrado: solo H2 se confirma. La pata IBEX de H1, la
        única que parecía buena en exploración, sale con el signo contrario.
        """
        v = resultados_holdout["verdicts"]["Holdout verdict"]
        assert v["H2"] == "CONFIRMED out of sample"
        assert v["H1a"] == "NOT CONFIRMED (wrong direction)"
        assert v["H1b"].startswith("NOT CONFIRMED")
        assert v["H3"].startswith("NOT CONFIRMED")

    def test_ningun_efecto_especifico_de_espana_fuera_de_muestra(self, resultados_holdout):
        sec = resultados_holdout["secondary"]
        assert (sec["p_HAC_one_sided"] > 0.10).all()

    def test_seis_temporadas_tampoco_bastan(self, resultados_holdout):
        pooled = resultados_holdout["pooled"]
        fila = pooled.loc[(pooled.index.get_level_values(0).str.startswith("All seasons"))
                          & (pooled.index.get_level_values(1) == f"{cfg.TARGET} vs {cfg.BENCHMARK}")]
        assert int(fila["Seasons"].iloc[0]) == 6
        assert float(fila["p_seasons_one_sided"].iloc[0]) > 0.05


# =============================================================================
# 16. ESTUDIO DE PANEL (PREREGISTRATION_PANEL.md): MAQUINARIA SOBRE DATOS SIMULADOS
# =============================================================================
def _mercado_simulado(g_pares=0.0, g_itx=0.0, k_gscpi=0.0, escala_itx=1.0, escala_pdd=1.0,
                      semilla=7, fin="2020-12-31"):
    """
    Un mercado sintético con efectos conocidos: factores, cinco pares, ITX,
    PDD y tres ADR chinos. `g_*` es la prima abril-junio diaria; `k_gscpi` la
    sensibilidad mensual de ITX al cambio del GSCPI; las escalas multiplican
    la volatilidad idiosincrática.
    """
    rng = np.random.default_rng(semilla)
    dias = pd.bdate_range("2010-01-04", fin)
    n = len(dias)
    fac = pd.DataFrame(
        {"Mkt-RF": rng.normal(3e-4, 0.010, n), "SMB": rng.normal(0, 0.004, n),
         "HML": rng.normal(0, 0.004, n), "WML": rng.normal(0, 0.005, n), "RF": 5e-5},
        index=dias,
    )
    ajd = pd.Series(dias.month.isin([4, 5, 6]).astype(float), index=dias)
    meses = pd.PeriodIndex(dias, freq="M")
    gscpi = pd.Series(rng.normal(0, 1, meses.nunique()).cumsum() * 0.3,
                      index=pd.period_range(meses.min(), meses.max(), freq="M"))
    dg = gscpi.diff().fillna(0.0)
    dg_diario = pd.Series(dg.reindex(meses).to_numpy() / pd.Series(meses, index=dias).map(
        pd.Series(meses).value_counts()).to_numpy(), index=dias)

    def firma(escala, prima, sens=0.0):
        eps = rng.normal(0, 0.012 * escala, n)
        return fac["RF"] + fac["Mkt-RF"] + prima * ajd + sens * dg_diario + eps

    ret = pd.DataFrame(index=dias)
    for tk in cfg.PANEL_PEERS:
        ret[tk] = firma(1.0, g_pares)
    ret[cfg.PANEL_TARGET] = firma(escala_itx, g_itx, k_gscpi)
    ret[cfg.PANEL_PDD] = firma(escala_pdd * 1.0, 0.0)
    for tk in cfg.PANEL_CHINA_ADRS:
        ret[tk] = firma(1.0, 0.0)
    precios = 100 * (1 + ret).cumprod()
    return ret, fac, precios, gscpi


class TestPanel:

    def test_el_parser_de_french_lee_la_tabla_diaria(self):
        texto = ("This file was created using the 202609 Bloomberg database.\n\n"
                 ",Mkt-RF,SMB,HML,RF\n"
                 "19900702    ,0.99    ,0.06   ,-0.56    ,0.03\n"
                 "19900703    ,-99.99  ,0.10   ,0.20     ,0.03\n"
                 "\nCopyright 2026 Kenneth R. French\n")
        out = ff.parse_french_csv(texto)
        assert list(out.columns) == ["Mkt-RF", "SMB", "HML", "RF"]
        assert list(out.index) == [pd.Timestamp("1990-07-02"), pd.Timestamp("1990-07-03")]
        assert out.loc["1990-07-02", "HML"] == -0.56
        assert np.isnan(out.loc["1990-07-03", "Mkt-RF"])

    def test_la_regla_de_dias_sincronos_descarta_los_retornos_que_cruzan_un_festivo(self):
        cal_factores = pd.DatetimeIndex(pd.bdate_range("2024-01-01", "2024-01-10"))
        # el mercado local cierra el 4 de enero: el retorno del 5 abarca dos pasos del calendario
        precios = pd.Series(100.0, index=cal_factores.delete(cal_factores.get_loc(pd.Timestamp("2024-01-04"))))
        precios[:] = np.arange(len(precios)) + 100.0
        r = panel.synchronous_returns(precios, cal_factores)
        assert pd.Timestamp("2024-01-05") not in r.index
        assert pd.Timestamp("2024-01-04") not in r.index
        assert pd.Timestamp("2024-01-03") in r.index and pd.Timestamp("2024-01-08") in r.index

    def test_a1_detecta_una_prima_de_abril_junio_en_los_pares(self):
        ret, fac, _, _ = _mercado_simulado(g_pares=0.0015)
        a = pt.study_a(ret, fac, cfg.PANEL_TARGET, cfg.PANEL_PEERS)
        assert abs(a.loc["A1", "Estimate"] - 15) < 3 * a.loc["A1", "SE_HAC"]   # dentro de 3 errores estandar
        assert a.loc["A1", "p_one_sided"] < 0.01

    def test_a1_y_a2_no_detectan_nada_si_no_hay_efecto(self):
        ret, fac, _, _ = _mercado_simulado()
        a = pt.study_a(ret, fac, cfg.PANEL_TARGET, cfg.PANEL_PEERS)
        assert (a["p_one_sided"] > 0.05).all()

    def test_a2_detecta_una_prima_exclusiva_de_inditex(self):
        ret, fac, _, _ = _mercado_simulado(g_itx=0.0020)
        a = pt.study_a(ret, fac, cfg.PANEL_TARGET, cfg.PANEL_PEERS)
        assert abs(a.loc["A2", "Estimate"] - 20) < 3 * a.loc["A2", "SE_HAC"]
        assert a.loc["A2", "p_one_sided"] < 0.01
        assert a.loc["A2", "MDE"] == pytest.approx(cfg.MDE_MULTIPLIER * a.loc["A2", "SE_HAC"])

    def test_las_doce_ventanas_senalan_abril_junio_cuando_hay_prima(self):
        ret, fac, _, _ = _mercado_simulado(g_itx=0.0025)
        w = pt.study_a_windows(ret, fac, cfg.PANEL_TARGET, cfg.PANEL_PEERS)
        assert len(w) == 12 and w["Is_Apr_Jun"].sum() == 1
        assert w.loc["Apr-Jun", "Rank_Target_minus_peers"] == 1

    def test_b1_recupera_la_sensibilidad_al_gscpi(self):
        ret, fac, precios, gscpi = _mercado_simulado(k_gscpi=0.12)
        b = pt.study_b(precios, fac, gscpi, cfg.PANEL_TARGET, cfg.PANEL_PEERS)
        assert abs(b.loc["B1", "Estimate"] - 1200) < 3 * b.loc["B1", "SE_HAC"]   # 0.12 = 1200 pb
        assert b.loc["B1", "p_one_sided"] < 0.01

    def test_b1_es_nulo_sin_sensibilidad_y_su_rango_es_valido(self):
        ret, fac, precios, gscpi = _mercado_simulado()
        assert pt.study_b(precios, fac, gscpi, cfg.PANEL_TARGET, cfg.PANEL_PEERS).loc["B1", "p_one_sided"] > 0.05
        firmas = pt.study_b_firms(precios, fac, gscpi, [cfg.PANEL_TARGET, *cfg.PANEL_PEERS], cfg.PANEL_TARGET)
        assert len(firmas) == 6 and firmas["Rank_of_Estimate"].between(1, 6).all()
        assert 1 / 6 <= firmas.attrs["target_rank_p"] <= 1.0

    def test_un_mes_con_pocos_datos_se_descarta(self):
        dias = pd.bdate_range("2020-01-01", "2020-04-30")
        precios = pd.DataFrame({"X": np.arange(len(dias)) + 100.0}, index=dias)
        precios.loc["2020-03-01":"2020-03-31", "X"] = np.nan
        precios.loc["2020-03-02", "X"] = 150.0          # solo 1 dato en marzo
        r = pt.monthly_returns(precios)
        assert np.isnan(r.loc[pd.Period("2020-03", "M"), "X"])
        assert np.isnan(r.loc[pd.Period("2020-04", "M"), "X"])   # el mes previo no es valido

    def test_c2_detecta_que_inditex_es_mas_calmada_que_sus_pares(self):
        ret, fac, _, _ = _mercado_simulado(escala_itx=0.7)
        c, vols = pt.study_c(ret, fac, ret, fac, reps=400)
        assert c.loc["C2", "CI_low"] - 0.05 < 0.7 < c.loc["C2", "CI_high"] + 0.05
        assert c.loc["C2", "CI_high"] < 1.0
        assert c.loc["C2", "Decision"] == "Calmer than its peer group"
        assert set(vols.index.get_level_values(0)) == {"C1", "C2"}

    def test_c1_dice_que_la_region_explica_la_brecha_si_pdd_es_como_sus_pares(self):
        ret, fac, _, _ = _mercado_simulado(escala_pdd=1.1)
        c, _ = pt.study_c(ret, fac, ret, fac, reps=400)
        lo, hi = cfg.C1_EQUIVALENCE_BAND
        assert lo < c.loc["C1", "CI_low"] and c.loc["C1", "CI_high"] < hi
        assert c.loc["C1", "Decision"] == "Region explains the gap"

    def test_la_descomposicion_de_la_brecha_suma_el_total_y_recupera_las_escalas(self):
        ret, fac, _, _ = _mercado_simulado(escala_itx=0.7, escala_pdd=1.5)
        d = pt.volatility_decomposition(ret[[cfg.PANEL_TARGET, *cfg.PANEL_PEERS]], fac,
                                        ret[[cfg.PANEL_PDD, *cfg.PANEL_CHINA_ADRS]], fac)
        partes, total = d.iloc[:3], d.iloc[3]
        assert partes["Log_gap"].sum() == pytest.approx(total["Log_gap"], abs=1e-9)
        assert partes["Share_of_total_%"].sum() == pytest.approx(100.0, abs=1e-9)
        assert d.loc["PDD-specific (vs Chinese e-commerce ADRs)", "Ratio"] == pytest.approx(1.5, abs=0.08)
        assert d.loc["Inditex-specific (vs European peers)", "Ratio"] == pytest.approx(1 / 0.7, abs=0.1)
        assert abs(d.loc["Region / sector (Chinese ADRs vs European peers)", "Log_gap"]) < 0.06

    def test_c1_distingue_una_volatilidad_especifica_de_pdd(self):
        ret, fac, _, _ = _mercado_simulado(escala_pdd=2.2)
        c, _ = pt.study_c(ret, fac, ret, fac, reps=400)
        assert c.loc["C1", "Decision"] == "Temu's owner is specifically more volatile"

    def test_el_bootstrap_de_c_es_reproducible(self):
        ret, fac, _, _ = _mercado_simulado(escala_itx=0.8)
        a, _ = pt.study_c(ret, fac, ret, fac, reps=200)
        b, _ = pt.study_c(ret, fac, ret, fac, reps=200)
        pd.testing.assert_frame_equal(a, b)

    def test_holm_y_la_regla_de_confirmacion_por_eras(self):
        filas = {i: pd.Series({"Test": i, "Estimate": e, "p_one_sided": p, "MDE": 1.0})
                 for i, e, p in (("A1", 12.0, 0.001), ("A2", 5.0, 0.2), ("B1", -3.0, 0.9))}
        fam = pt.holm_family(filas)
        assert (fam["p_Holm"] >= fam["p_one_sided"] - 1e-12).all()
        v = pt.confirm(fam, {"A1": 4.0, "A2": 1.0, "B1": 1.0}, {"A1": 9.0, "A2": 2.0, "B1": -1.0})
        assert v.loc["A1", "Verdict"] == "CONFIRMED"
        assert "right direction" in v.loc["A2", "Verdict"]
        assert "wrong direction" in v.loc["B1", "Verdict"]
        # el mismo A1 con signo distinto en una era ya no se confirma
        v2 = pt.confirm(fam, {"A1": -4.0, "A2": 1.0, "B1": 1.0}, {"A1": 9.0, "A2": 2.0, "B1": -1.0})
        assert v2.loc["A1", "Verdict"].startswith("NOT CONFIRMED")

    def test_las_eras_no_se_solapan(self):
        (s1, e1), (s2, e2) = pt.eras()
        assert s1 == cfg.PANEL_START and s2 == cfg.ERA_SPLIT
        assert pd.Timestamp(e1) < pd.Timestamp(s2)
        assert e2 == cfg.PANEL_END

    def test_el_pipeline_completo_funciona_de_extremo_a_extremo(self, tmp_path):
        """Escribe un panel simulado a disco, con el formato real, y ejecuta run_panel."""
        ret, fac, precios, gscpi = _mercado_simulado(g_itx=0.0020, k_gscpi=0.12, fin="2026-09-30")
        ancho = precios.copy()
        # tres pares con historia mas corta, como ZAL / BABA / JD en la realidad
        ancho.loc[:"2013-12-31", "ZAL.DE"] = np.nan
        tidy = (ancho.stack().rename("Adj_Close").rename_axis(["Date", "Ticker"]).reset_index())
        tidy["Volume"] = 1.0
        tidy.to_csv(tmp_path / panel.PRICES_CSV, index=False)
        # el mismo calendario de factores para las dos regiones, en porcentaje como los publica French
        fr = (fac * 100.0)
        fr["WML"] = fr["WML"]
        for region in ("Europe", "North_America"):
            fr.to_csv(tmp_path / f"ff_{region}_daily.csv", index_label="Date")
        gscpi.rename("GSCPI").rename_axis("Date").reset_index().assign(
            Date=lambda d: d["Date"].dt.to_timestamp("M")).to_csv(
            tmp_path / "gscpi_monthly.csv", index=False)
        tablas = tmp_path / "tables"
        out = pt.run_panel(tmp_path, tablas, reps=100)
        assert list(out["verdicts"].index) == ["A1", "A2", "B1"]
        assert out["verdicts"].loc["A2", "Verdict"] == "CONFIRMED"
        assert out["verdicts"].loc["B1", "Verdict"] == "CONFIRMED"
        assert out["verdicts"].loc["A1", "Verdict"].startswith("NOT CONFIRMED")
        assert set(out["c"].index) == {"C1", "C2"}
        for nombre in ("verdicts", "by_era", "c", "a_windows", "b_firms", "coverage"):
            assert (tablas / f"panel_{nombre}.md").exists()

    # ---- los hallazgos con datos reales -------------------------------------
    def test_los_diez_tickers_cubren_la_ventana_registrada(self, resultados_panel):
        cob = resultados_panel["coverage"]
        assert set(cob.index) == set(panel.panel_tickers())
        assert str(cob.loc[cfg.PANEL_TARGET, "First"]) == "2010-01-04"
        assert str(cob.loc[cfg.PANEL_PDD, "First"]) >= "2018-07-01"          # salida a bolsa de PDD
        assert max(str(d) for d in cob["Last"]) <= cfg.PANEL_END

    def test_nada_de_la_familia_confirmatoria_se_confirma(self, resultados_panel):
        """Hallazgo pre-registrado: ni A1, ni A2, ni B1 sobreviven a Holm."""
        v = resultados_panel["verdicts"]
        assert list(v.index) == ["A1", "A2", "B1"]
        assert not v["Significant_after_Holm"].any()
        assert v["Verdict"].str.startswith("NOT CONFIRMED").all()

    def test_no_hay_prima_de_abril_junio_y_los_signos_cambian_entre_eras(self, resultados_panel):
        v = resultados_panel["verdicts"]
        assert abs(v.loc["A1", "Estimate"]) < v.loc["A1", "MDE"]
        assert abs(v.loc["A2", "Estimate"]) < v.loc["A2", "MDE"]
        assert np.sign(v.loc["A1", "Era1_estimate"]) != np.sign(v.loc["A1", "Era2_estimate"])
        assert np.sign(v.loc["A2", "Era1_estimate"]) != np.sign(v.loc["A2", "Era2_estimate"])

    def test_inditex_es_la_menos_afectada_por_la_presion_logistica_pero_sin_significacion(self, resultados_panel):
        b = resultados_panel["b_firms"]
        assert b.loc[cfg.PANEL_TARGET, "Rank_of_Estimate"] == 1
        assert b.attrs["target_rank_p"] == pytest.approx(1 / 6)
        v = resultados_panel["verdicts"].loc["B1"]
        assert v["Estimate"] > 0 and 0.03 < v["p_one_sided"] < 0.10 and v["p_Holm"] > 0.05
        assert v["Era1_estimate"] > 0 and v["Era2_estimate"] > 0           # mismo signo en las dos eras
        assert v["Estimate"] < v["MDE"]                                    # el contraste no tiene potencia
        assert (resultados_panel["b_robustness"]["Estimate"] > 0).all()    # robusto a quitar cada par

    def test_inditex_es_mas_calmada_que_sus_pares_europeos_c2(self, resultados_panel):
        c2 = resultados_panel["c"].loc["C2"]
        assert c2["CI_high"] < 1.0 and 0.5 < c2["Value"] < 0.7
        assert c2["Decision"] == "Calmer than its peer group"

    def test_c1_no_sale_como_se_esperaba_y_queda_inconcluso(self, resultados_panel):
        """El resultado que el autor esperaba mal: la region NO explica toda la brecha."""
        c1 = resultados_panel["c"].loc["C1"]
        lo, hi = cfg.C1_EQUIVALENCE_BAND
        assert c1["Value"] > hi                    # el punto central esta fuera de la banda
        assert c1["CI_low"] < hi < c1["CI_high"]   # pero el intervalo la cruza
        assert c1["Decision"] == "Inconclusive"

    def test_la_descomposicion_exploratoria_reparte_el_100_por_cien(self, resultados_panel):
        d = resultados_panel["c_decomposition"]
        assert d.iloc[:3]["Share_of_total_%"].sum() == pytest.approx(100.0)
        mayor = d.iloc[:3]["Share_of_total_%"].idxmax()
        assert mayor == "Inditex-specific (vs European peers)"

    def test_las_tablas_publicadas_se_reproducen_desde_los_datos_congelados(self, resultados_panel):
        publicada = analysis.from_markdown("panel_verdicts.md")
        nueva = resultados_panel["verdicts"]
        for i in ("A1", "A2", "B1"):
            assert nueva.loc[i, "Estimate"] == pytest.approx(publicada.loc[i, "Estimate"], abs=1e-3)
            assert nueva.loc[i, "p_Holm"] == pytest.approx(publicada.loc[i, "p_Holm"], abs=1e-3)
        c = analysis.from_markdown("panel_c.md")
        assert resultados_panel["c"].loc["C1", "Value"] == pytest.approx(c.loc["C1", "Value"], abs=1e-3)
        assert resultados_panel["c"].loc["C2", "CI_high"] == pytest.approx(c.loc["C2", "CI_high"], abs=1e-3)

    def test_el_manuscrito_existe_y_sus_cifras_coinciden_con_las_tablas(self, resultados_panel):
        """El borrador de tesis no puede contradecir lo que producen las tablas congeladas."""
        carpeta = PROJECT_DIR / "thesis"
        capitulos = sorted(carpeta.glob("0*.md"))
        assert [c.name[:2] for c in capitulos] == ["00", "01", "02", "03", "04", "05", "06", "07", "08", "09"]
        refs = (carpeta / "references.md").read_text(encoding="utf-8")
        assert "Verify every entry" in refs                       # el aviso de verificar no se puede borrar
        cap2 = (carpeta / "02_literature_review.md").read_text(encoding="utf-8")
        assert "citation needed" not in cap2                      # toda afirmación del capítulo 2 tiene fuente o se retiró
        cap6 = (carpeta / "06_results_panel.md").read_text(encoding="utf-8")
        v, c, d = resultados_panel["verdicts"], resultados_panel["c"], resultados_panel["c_decomposition"]
        assert f"{v.loc['A1', 'Estimate']:+.1f} bps/day" in cap6
        assert f"{v.loc['A2', 'Estimate']:+.1f} bps/day" in cap6
        assert f"{c.loc['C1', 'Value']:.2f}" in cap6 and f"{c.loc['C2', 'Value']:.2f}" in cap6
        for i in range(3):
            assert f"{d['Share_of_total_%'].iloc[i]:.1f}%" in cap6
        assert "+173" in cap6 and "287" in cap6

    def test_la_lista_de_referencias_tiene_estado_y_los_doi_coinciden(self):
        """Cada referencia declara cómo se verificó; las verificadas en Crossref llevan DOI y salen en el listado."""
        carpeta = PROJECT_DIR / "thesis"
        bib = (carpeta / "references.bib").read_text(encoding="utf-8")
        md = (carpeta / "references.md").read_text(encoding="utf-8")
        entradas = re.findall(r"@\w+\{(\w+),(.*?)\n\}", bib, re.S)
        assert len(entradas) == 32                                # 23 originales + 9 de la sección 2.4
        estados = {}
        for clave, cuerpo in entradas:
            estado = re.search(r"verification\s*=\s*\{([\w-]+)", cuerpo).group(1)
            assert estado in {"crossref", "publisher-page", "manual", "working-paper"}, clave
            estados[clave] = estado
            doi = re.search(r"doi\s*=\s*\{([^}]+)\}", cuerpo)
            if estado == "crossref":
                assert doi, f"{clave} verificada en Crossref pero sin DOI"
            if doi:
                assert doi.group(1).lower() in md.lower(), f"El DOI de {clave} no aparece en references.md"
            if estado == "manual" and clave != "frenchdatalibrary":
                assert "UNVERIFIED" in cuerpo, f"{clave} es manual y debe avisar de lo no verificado"
        assert sum(e == "crossref" for e in estados.values()) == 23
        assert sum(e == "manual" for e in estados.values()) == 4
        assert sum(e == "working-paper" for e in estados.values()) == 2   # Liu et al. y Smirnyagin-Tsyvinski: sin DOI

    def test_el_universo_cumple_lo_fijado_en_el_preregistro(self):
        texto = (PROJECT_DIR / "PREREGISTRATION_PANEL.md").read_text(encoding="utf-8")
        for tk in panel.panel_tickers():
            assert tk in texto, f"{tk} no aparece en PREREGISTRATION_PANEL.md"
        for marca in ("A1", "A2", "B1", "C1", "C2", "Holm", "v3-preregistered",
                      cfg.PANEL_START, cfg.PANEL_END, cfg.ERA_SPLIT):
            assert marca in texto
        assert cfg.PANEL_TARGET not in cfg.PANEL_PEERS
        assert set(cfg.PANEL_REGION) == set(panel.panel_tickers())


# =============================================================================
# 17. REGISTRO DE EVIDENCIA SOBRE EL ABASTECIMIENTO (entrada del autor)
# =============================================================================
def _fila_verificada(**cambios):
    """Una fila completa y válida, con datos de PRUEBA que no pertenecen al repositorio."""
    base = {c: "" for c in sourcing.COLUMNS} | {
        "ticker": "ITX.MC", "firm": "Inditex", "claim_type": "proximity_share",
        "claim_to_verify": "q", "current_assumption": "near-shored", "status": "verified",
        "assessed_class": "near-shored", "value": "50", "unit": "%", "period": "FY0",
        "source_type": "annual_report", "source_title": "Documento de prueba",
        "source_url": "https://example.org/doc", "page_or_section": "p. 1",
        "publication_date": "2025-03-01", "access_date": "2025-04-01",
        "quote": "cita de prueba", "reviewer": "revisor de prueba"}
    return base | cambios


def _log(*filas):
    """El log vacío con las filas dadas sustituyendo a las del mismo (ticker, afirmación)."""
    marco = sourcing.template()
    for fila in filas:
        marco = marco[~((marco["ticker"] == fila["ticker"]) & (marco["claim_type"] == fila["claim_type"]))]
        marco = pd.concat([marco, pd.DataFrame([fila])], ignore_index=True)
    return marco


class TestFuentes:

    HOY = pd.Timestamp("2026-11-27").date()

    def test_la_plantilla_esta_vacia_y_el_registro_publicado_es_valido(self):
        # la plantilla generada por el codigo no trae evidencia ni URL inventada
        vacia = sourcing.template()
        assert (vacia[sourcing.EVIDENCE_FIELDS + ["quote", "value"]] == "").all().all()
        assert set(vacia["status"]) == {"todo"}
        # el registro publicado es valido y toda fila con estado distinto de `todo`
        # nombra a quien la reviso (aqui, una revision automatica declarada como tal)
        marco = sourcing.load_evidence()
        assert len(marco) == 12 and list(marco.columns) == sourcing.COLUMNS
        assert set(marco["ticker"]) == set(sourcing.ASSUMPTIONS)
        assert len(sourcing.validate(marco)) == 0
        revisadas = marco[marco["status"] != "todo"]
        assert (revisadas["reviewer"].str.strip() != "").all()
        assert revisadas["reviewer"].str.contains("machine review").all()
        assert revisadas["reviewer"].str.contains("Michael Arman Partovifar").all()

    def test_las_clases_asumidas_coinciden_con_el_preregistro(self):
        texto = (PROJECT_DIR / "PREREGISTRATION_PANEL.md").read_text(encoding="utf-8")
        assert set(sourcing.ASSUMPTIONS) == {cfg.PANEL_TARGET, *cfg.PANEL_PEERS}
        for ticker in sourcing.ASSUMPTIONS:
            assert ticker in texto
        for ticker in cfg.PANEL_PEERS_SOURCING:
            assert sourcing.ASSUMPTIONS[ticker][1] == "asia-dominant"
        assert sourcing.ASSUMPTIONS[cfg.PANEL_TARGET][1] == "near-shored"

    def test_una_fila_completa_pasa(self):
        assert len(sourcing.validate(_log(_fila_verificada()), self.HOY)) == 0

    @pytest.mark.parametrize("campo", ["source_url", "page_or_section", "publication_date",
                                       "access_date", "reviewer", "source_title", "source_type"])
    def test_una_fila_verificada_sin_un_campo_de_evidencia_falla(self, campo):
        problemas = sourcing.validate(_log(_fila_verificada(**{campo: ""})), self.HOY)
        assert any(campo in i for i in problemas["issue"])

    def test_una_fila_verificada_sin_cita_ni_valor_falla(self):
        problemas = sourcing.validate(_log(_fila_verificada(quote="", value="")), self.HOY)
        assert any("quote" in i for i in problemas["issue"])

    @pytest.mark.parametrize("cambio,texto", [
        ({"access_date": "2027-01-01"}, "future"),
        ({"access_date": "2025-01-01"}, "before publication_date"),
        ({"publication_date": "01/03/2025"}, "ISO"),
        ({"source_url": "ftp://x"}, "http"),
        ({"status": "hecho"}, "status"),
        ({"source_type": "blog"}, "source_type"),
        ({"quote": "x" * 301}, "longer"),
        ({"assessed_class": "cerca"}, "assessed_class"),
        ({"current_assumption": "asia-dominant"}, "PREREGISTRATION_PANEL"),
    ])
    def test_los_errores_tipicos_se_detectan(self, cambio, texto):
        problemas = sourcing.validate(_log(_fila_verificada(**cambio)), self.HOY)
        assert any(texto in i for i in problemas["issue"]), problemas

    def test_discrepar_de_la_clase_registrada_exige_marcar_la_fila_como_disputada(self):
        discrepa = _fila_verificada(assessed_class="mixed")
        assert any("disputed" in i for i in sourcing.validate(_log(discrepa), self.HOY)["issue"])
        assert len(sourcing.validate(_log(discrepa | {"status": "disputed"}), self.HOY)) == 0

    def test_falta_de_filas_y_tickers_ajenos_se_detectan(self):
        marco = sourcing.template().iloc[1:]                      # quita la primera afirmación de ITX
        assert any("no row" in i for i in sourcing.validate(marco)["issue"])
        ajeno = pd.concat([sourcing.template(), pd.DataFrame([_fila_verificada(ticker="PDD")])], ignore_index=True)
        assert any("not one of the six" in i for i in sourcing.validate(ajeno)["issue"])

    def test_el_resumen_cuenta_estados_por_empresa(self):
        s = sourcing.summary(_log(_fila_verificada()))
        assert s.loc["ITX.MC", "verified"] == 1 and s.loc["ITX.MC", "todo"] == 1
        assert (s["Rows"] == 2).all() and list(s.index) == list(sourcing.ASSUMPTIONS)

    def test_el_informe_devuelve_el_codigo_de_salida_esperado(self, tmp_path):
        vacio = tmp_path / "e.csv"
        sourcing.template().to_csv(vacio, index=False)
        assert sourcing.report(vacio) == 0                         # estructura sana, filas pendientes
        assert sourcing.report(vacio, strict=True) == 1            # el modo estricto exige todo verificado
        roto = tmp_path / "r.csv"
        _log(_fila_verificada(source_url="")).to_csv(roto, index=False)
        assert sourcing.report(roto) == 1


# =============================================================================
# 18. PROPUESTA PARA EL DIRECTOR DE TESIS
# =============================================================================
class TestPropuesta:

    CARPETA = PROJECT_DIR / "thesis" / "proposal"

    def test_la_propuesta_cabe_en_dos_paginas_y_tiene_sus_secciones(self):
        texto = (self.CARPETA / "PROPOSAL.md").read_text(encoding="utf-8")
        assert 500 <= len(texto.split()) <= 1100
        for encabezado in ("## 1. The problem", "## 2. Where it sits", "## 3. Research questions",
                           "## 4. Design and identification", "## 5. What already exists",
                           "## 6. Risks", "## 7. Timeline", "## 8. Open questions"):
            assert encabezado in texto, encabezado
        assert "NOVELTY_CHECK.md" in texto
        assert "causality" in texto          # no promete identificación causal

    def test_la_busqueda_de_novedad_no_afirma_mas_de_lo_que_encontro(self):
        texto = (self.CARPETA / "NOVELTY_CHECK.md").read_text(encoding="utf-8")
        assert "Absence of results in this search is not evidence of absence" in " ".join(texto.split())
        filas = [f for f in texto.splitlines() if f.startswith("| ") and "http" in f or "| no link |" in f]
        assert len(filas) == 17
        permitidos = ("not read", "read: closer than expected", "read: adjacent", "read: irrelevant")
        for fila in filas:
            assert fila.rstrip(" |").endswith(permitidos), fila[:80]

    def test_los_enlaces_de_la_carpeta_de_propuesta_existen(self):
        for nombre in ("PROPOSAL.md",):
            texto = (self.CARPETA / nombre).read_text(encoding="utf-8")
            for _, destino in re.findall(r"\[([^\]]+)\]\(([^)]+)\)", texto):
                if destino.startswith(("http", "#")):
                    continue
                assert (self.CARPETA / destino).exists(), f"{nombre}: enlace roto {destino}"

    def test_el_capitulo_2_enlaza_la_busqueda_y_conserva_sus_avisos(self):
        cap = (PROJECT_DIR / "thesis" / "02_literature_review.md").read_text(encoding="utf-8")
        assert "NOVELTY_CHECK.md" in cap and "citation needed" not in cap
        # los cinco artículos de pago se declaran no leídos y no respaldan ninguna afirmación
        assert "**Not read.**" in cap and "nothing is claimed about" in cap and "not yet read" not in cap


# =============================================================================
# EJECUCIÓN SIN PYTEST
# =============================================================================
if __name__ == "__main__":
    codigo = pytest.main([__file__, "-v", "--tb=short", "--color=yes"])
    sys.exit(codigo)
