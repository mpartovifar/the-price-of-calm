"""
app.py
======
Business dashboard for "The Price of Calm" (Inditex/Zara vs Temu's owner, PDD), in English,
Spanish, German and Dutch (language buttons at the top of the sidebar).

It answers three questions a business team asks, in this order:
  1. What is the answer, and how far can it be trusted?
  2. Is Inditex really calmer? (live controls on the Calm tab: years, crash size, real sessions)
  3. Is there a wedding-season edge? (no, and how much the data could detect)

Everything except the Calm tab is read from the committed tables in reports/tables/, so the
dashboard can only show numbers the pipeline has published. The only download is the optional
button shown when no processed data exists (it runs src/main.py on the user's own computer). All
text lives in src/utils/i18n.py.

    streamlit run src/app.py        # first run: use the button, or python src/main.py (once)
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

SRC_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SRC_DIR))

from utils import analysis, config as cfg, viz  # noqa: E402
from utils.i18n import LANGUAGES, tr, tr_list  # noqa: E402

# must be the first Streamlit call, so the browser-tab title is fixed (English)
st.set_page_config(page_title="The Price of Calm", page_icon="👗", layout="wide")

viz.apply_style()
C = cfg.COLORS

with st.sidebar:
    LANG = st.radio("Language / Idioma / Sprache / Taal", list(LANGUAGES), format_func=LANGUAGES.get, horizontal=True)


def T(key: str, **fmt) -> str:
    return tr(key, LANG, **fmt)


st.markdown(
    f"""
    <style>
      .block-container {{ padding-top: 2rem; max-width: 1300px; }}
      .card {{ border-radius: 10px; padding: .9rem 1.1rem; margin-bottom: .6rem; background: #f6f6f4;
               border-left: 6px solid {C['ink_muted']}; }}
      .ok {{ border-left-color: #0ca30c; }} .ko {{ border-left-color: #d03b3b; }}
      .warn {{ border-left-color: {C['season']}; }}
      .card h4 {{ margin: 0 0 .3rem 0; font-size: 1.02rem; }}
      .card p {{ margin: 0; font-size: .92rem; color: {C['ink_soft']}; }}
    </style>
    """,
    unsafe_allow_html=True,
)


# --- data --------------------------------------------------------------------------------
@st.cache_data(show_spinner=False)
def load_panel() -> pd.DataFrame:
    return pd.read_csv(cfg.PROCESSED_DIR / "tidy_panel.csv", parse_dates=["Date"])


@st.cache_data(show_spinner=False)
def table(name: str) -> pd.DataFrame | None:
    """A table exactly as committed under reports/tables/."""
    frame = analysis.from_markdown(name)
    return None if frame is None else frame.reset_index()


def plain_holdout(holdout: pd.DataFrame) -> pd.DataFrame:
    """The pre-registered holdout in plain language: the question, what was found, the verdict."""
    columns = tr_list("plain_cols", LANG)
    rows = []
    for _, r in holdout.iterrows():
        est = float(r["Estimate"])
        found = T("found_ratio", x=f"{est:.1f}") if r["Unit"] == "vol ratio" else f"{est:+.1f} {r['Unit']}"
        verdict = str(r["Holdout verdict"])
        if verdict.startswith("CONFIRMED"):
            answer = T("ans_yes")
        elif "wrong direction" in verdict:
            answer = T("ans_wrong")
        else:
            answer = T("ans_weak")
        rows.append(dict(zip(columns, (T(f"q_{r['ID']}"), found, answer), strict=True)))
    return pd.DataFrame(rows)


def card(kind: str, title: str, body: str) -> None:
    st.markdown(f'<div class="card {kind}"><h4>{title}</h4><p>{body}</p></div>', unsafe_allow_html=True)


def rows_table(*keys: str, header: str) -> pd.DataFrame:
    return pd.DataFrame([tr_list(k, LANG) for k in keys], columns=tr_list(header, LANG))


if not (cfg.PROCESSED_DIR / "tidy_panel.csv").exists():
    st.error(T("no_data"))
    st.caption(T("run_note"))
    if st.button(T("run_button"), type="primary"):
        with st.spinner(T("run_working")):
            run = subprocess.run([sys.executable, str(SRC_DIR / "main.py"), "--no-charts"],
                                 capture_output=True, text=True, check=False)
        if run.returncode == 0:
            st.cache_data.clear()
            st.rerun()
        st.error(T("run_failed"))
        st.code("\n".join((run.stdout + run.stderr).splitlines()[-15:]), language="text")
    st.code("python src/main.py", language="bash")
    st.stop()

PANEL = load_panel()
RETURNS = PANEL.pivot(index="Date", columns="Ticker", values="Return")[cfg.TICKERS]
GENUINE = PANEL.pivot(index="Date", columns="Ticker", values="GenuineSession").astype(bool)[cfg.TICKERS]
NAMES = {cfg.TARGET: "Inditex", cfg.COMPETITOR: "PDD (Temu)"}

with st.sidebar:
    st.markdown(f"## {T('sidebar_title')}")
    st.caption(T("ongoing"))
    st.caption(T("data_caption", n=len(RETURNS), a=f"{RETURNS.index.min():%d %b %Y}", b=f"{RETURNS.index.max():%d %b %Y}"))

# --- header --------------------------------------------------------------------------------
st.title(T("title"))
st.markdown(T("intro"))
st.markdown(T("one_line"))

tabs = st.tabs([T("tab_answer"), T("tab_calm"), T("tab_season"), T("tab_evidence"), T("tab_limits")])

# --- 1. the answer -------------------------------------------------------------------------
with tabs[0]:
    holdout = table("holdout_verdicts.md")
    panel_c = table("panel_c.md")
    risk_full = analysis.h2_risk_profile(RETURNS)
    ratio_v1 = (risk_full.loc[(cfg.COMPETITOR, "Full period"), "Ann_volatility_%"]
                / risk_full.loc[(cfg.TARGET, "Full period"), "Ann_volatility_%"])
    ratio_holdout = float(holdout.loc[holdout["ID"] == "H2", "Estimate"].iloc[0]) if holdout is not None else float("nan")
    c2 = panel_c.loc[panel_c["ID"] == "C2"].iloc[0] if panel_c is not None else None
    cols = st.columns(3)
    cols[0].metric(T("m_vol"), f"{ratio_v1:.1f}x", help=T("m_vol_help"))
    cols[1].metric(T("m_unseen"), f"{ratio_holdout:.1f}x", help=T("m_unseen_help"))
    cols[2].metric(T("m_idio"), T("m_idio_value", p=f"{100 * (1 - float(c2['Value'])):.0f}") if c2 is not None else "n/a",
                   help=T("m_idio_help"))
    card("ok", T("card_ok_t"), T("card_ok_b"))
    card("ko", T("card_ko_t"), T("card_ko_b"))
    card("warn", T("card_warn_t"), T("card_warn_b"))
    st.markdown(f"#### {T('biz_h')}")
    st.markdown(f"- {T('biz_1')}\n- {T('biz_2')}\n- {T('biz_3')}")

# --- 2. calm -----------------------------------------------------------------------------
with tabs[1]:
    st.markdown(f"##### {T('calm_controls')}")
    ctrl = st.columns(3)
    years = sorted(RETURNS.index.year.unique())
    year_range = ctrl[0].select_slider(T("c_years"), options=years, value=(years[0], years[-1]), help=T("c_years_help"))
    threshold = ctrl[1].slider(T("c_thr"), -12.0, -2.0, 100 * cfg.CRASH_THRESHOLD, 0.5, help=T("c_thr_help"))
    real_only = ctrl[2].checkbox(T("c_real"), value=False, help=T("c_real_help"))
    mask = (RETURNS.index.year >= year_range[0]) & (RETURNS.index.year <= year_range[1])
    returns, genuine = RETURNS.loc[mask], GENUINE.loc[mask]
    panel = PANEL[PANEL["Date"].dt.year.between(*year_range)]

    st.markdown(f"### {T('risk_h', a=year_range[0], b=year_range[1])}")
    use = returns.where(genuine) if real_only else returns
    profile = analysis.h2_risk_profile(returns, genuine=genuine if real_only else None)
    cols = st.columns(4)
    for i, tk in enumerate((cfg.TARGET, cfg.COMPETITOR)):
        vol = float(profile.loc[(tk, "Full period"), "Ann_volatility_%"])
        crashes = int((use[tk].dropna() <= threshold / 100).sum())
        cols[2 * i].metric(T("m_annvol", c=NAMES[tk]), f"{vol:.1f}%")
        cols[2 * i + 1].metric(T("m_crash", c=NAMES[tk]), f"{crashes}")
    fig = viz.chart2_return_distributions(panel, filename=None)
    st.pyplot(fig, width="stretch")
    plt.close(fig)
    st.caption(T("chart_cap"))
    vols = table("panel_c_vols.md")
    if vols is not None:
        st.markdown(f"#### {T('vols_h')}")
        shown = vols.copy()
        shown.columns = tr_list("vols_cols", LANG)
        st.dataframe(shown, hide_index=True, width="stretch")
    decomposition = table("panel_c_decomposition.md")
    if decomposition is not None:
        st.markdown(f"#### {T('decomp_h')}")
        shown = decomposition[["Component", "Ratio", "Share_of_total_%"]].copy()
        shown.columns = tr_list("decomp_cols", LANG)
        st.dataframe(shown, hide_index=True, width="stretch")

# --- 3. seasonality ------------------------------------------------------------------------
with tabs[2]:
    st.markdown(f"### {T('season_h')}")
    holdout = table("holdout_verdicts.md")
    st.markdown(T("season_pre"))
    if holdout is not None:
        st.dataframe(plain_holdout(holdout), hide_index=True, width="stretch")
        with st.expander(T("tech_exp")):
            detail = holdout[["ID", "Test", "Estimate", "Unit", "p_Holm", "Holdout verdict"]].copy()
            detail["p_Holm"] = detail["p_Holm"].map(lambda p: "< 0.001" if p < 0.001 else f"{p:.3f}")
            st.dataframe(detail, hide_index=True, width="stretch")
            st.caption(T("tech_cap"))
    pooled = table("holdout_pooled.md")
    if pooled is not None:
        first = pooled.iloc[0]
        st.markdown(f"**{T('power_h')}**")
        st.metric(T("power_m"), T("power_v", x=f"{float(first['MDE_%']):.1f}"), help=T("power_help"))
        st.caption(T("power_cap", m=f"{float(first['Mean_season_excess_%']):+.1f}",
                     n=int(float(first["Seasons_needed_for_observed_mean"]))))
    st.markdown(f"**{T('vol_h')}**")
    st.markdown(T("vol_t"))

# --- 4. evidence trail ---------------------------------------------------------------------
with tabs[3]:
    st.markdown(f"### {T('narrow_h')}")
    st.dataframe(rows_table("rounds_1", "rounds_2", "rounds_3", "rounds_4", header="rounds_cols"), hide_index=True, width="stretch")
    st.markdown(f"#### {T('matrix_h')}")
    st.dataframe(rows_table("matrix_1", "matrix_2", "matrix_3", header="matrix_cols"), hide_index=True, width="stretch")
    st.caption(T("matrix_cap"))
    with st.expander(T("tech_tables")):
        verdicts = table("verdicts_v2.md")
        if verdicts is not None:
            st.markdown(T("tech_t1"))
            st.dataframe(verdicts, hide_index=True, width="stretch")
        panel_verdicts = table("panel_verdicts.md")
        if panel_verdicts is not None:
            st.markdown(T("tech_t2"))
            st.dataframe(panel_verdicts[["ID", "Test", "Estimate", "p_Holm", "Verdict"]], hide_index=True, width="stretch")

# --- 5. limits and next steps --------------------------------------------------------------
with tabs[4]:
    st.markdown(f"### {T('limits_h')}")
    st.markdown(T("limits_t"))
    st.markdown(f"### {T('next_h')}")
    st.markdown(T("next_t"))
    st.caption(T("next_cap"))
