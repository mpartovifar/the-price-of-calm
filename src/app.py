"""
app.py
======
Business dashboard for "The Price of Calm" (Inditex/Zara vs Temu's owner, PDD).

It answers three questions a business team asks, in this order:
  1. What is the answer, and how far can it be trusted?
  2. Is Inditex really calmer? (live controls: years, crash threshold, real sessions)
  3. Is there a wedding-season edge? (no, and how much the data could detect)

Everything except the "Calm" tab is read from the committed tables in reports/tables/, so
the dashboard can only show numbers the pipeline has published. It downloads nothing.

    streamlit run src/app.py        # needs: python src/main.py --offline (once)
"""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

SRC_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SRC_DIR))

from utils import analysis, config as cfg, viz  # noqa: E402

viz.apply_style()
C = cfg.COLORS

st.set_page_config(page_title="The Price of Calm | Inditex vs Temu", page_icon="👗", layout="wide")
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


QUESTIONS = {
    "H1a": "Did Inditex beat the Spanish market in April to June?",
    "H1b": "Did Inditex beat Temu's owner in April to June?",
    "H2": "Is Temu's owner more volatile than Inditex?",
    "H3": "Does Inditex trade more heavily in April to June, net of dividend and results dates?",
}


def plain_holdout(holdout: pd.DataFrame) -> pd.DataFrame:
    """The pre-registered holdout in plain language: the question, what was found, the verdict."""
    rows = []
    for _, r in holdout.iterrows():
        est = float(r["Estimate"])
        found = f"{est:.1f}x volatility ratio" if r["Unit"] == "vol ratio" else f"{est:+.1f} {r['Unit']}"
        verdict = str(r["Holdout verdict"])
        if verdict.startswith("CONFIRMED"):
            plain = "Yes, confirmed"
        elif "wrong direction" in verdict:
            plain = "No (the wrong way round)"
        else:
            plain = "Not proven (right direction, not significant)"
        rows.append({"Question": QUESTIONS.get(r["ID"], r["Test"]), "What the data show": found, "Answer": plain})
    return pd.DataFrame(rows)


def card(kind: str, title: str, body: str) -> None:
    st.markdown(f'<div class="card {kind}"><h4>{title}</h4><p>{body}</p></div>', unsafe_allow_html=True)


if not (cfg.PROCESSED_DIR / "tidy_panel.csv").exists():
    st.error("No processed data yet. Run the pipeline once, then reload this page.")
    st.code("python src/main.py --offline", language="bash")
    st.stop()

PANEL = load_panel()
RETURNS = PANEL.pivot(index="Date", columns="Ticker", values="Return")[cfg.TICKERS]
GENUINE = PANEL.pivot(index="Date", columns="Ticker", values="GenuineSession").astype(bool)[cfg.TICKERS]
NAMES = cfg.LABELS

# --- sidebar: the controls -----------------------------------------------------------------
with st.sidebar:
    st.markdown("## The Price of Calm")
    st.caption("An ongoing project: four rounds done, the open work is in KANBAN.md.")
    years = sorted(RETURNS.index.year.unique())
    year_range = st.select_slider("Years in the Calm tab", options=years, value=(years[0], years[-1]),
                                  help="Recomputes the Calm tab for this period.")
    threshold = st.slider("Crash day = a daily fall of at least (%)", -12.0, -2.0, 100 * cfg.CRASH_THRESHOLD, 0.5,
                          help="Counts one-session shocks.")
    real_only = st.checkbox("Real trading sessions only", value=False,
                            help="Drops days filled forward when the other market was closed.")
    st.caption(f"{len(RETURNS)} sessions, {RETURNS.index.min():%d %b %Y} to {RETURNS.index.max():%d %b %Y}. "
               "Source: Yahoo Finance, adjusted close.")

mask = (RETURNS.index.year >= year_range[0]) & (RETURNS.index.year <= year_range[1])
returns = RETURNS.loc[mask]
genuine = GENUINE.loc[mask]
panel = PANEL[PANEL["Date"].dt.year.between(*year_range)]

# --- header --------------------------------------------------------------------------------
st.title("Is near-shoring paid for in returns, or in calm?")
st.markdown(
    "Inditex (Zara, made near its markets) against PDD Holdings (Temu, shipped from Chinese factories), "
    "tested in four rounds, each stricter than the last. **This is an ongoing project, not a finished study.**"
)

tabs = st.tabs(["The answer", "Calm", "Seasonality", "Evidence trail", "Limits and next steps"])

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
    cols[0].metric("Temu's owner vs Inditex, volatility", f"{ratio_v1:.1f}x", help="2021-2024, the data the tests were built on.")
    cols[1].metric("Same ratio on unseen data", f"{ratio_holdout:.1f}x", help="2025-2026, pre-registered before download.")
    cols[2].metric("Inditex vs European peers, idiosyncratic risk",
                   f"{100 * (1 - float(c2['Value'])):.0f}% lower" if c2 is not None else "n/a",
                   help="Ten-firm panel, 2010-2026; ratio of idiosyncratic volatilities.")
    card("ok", "Holds: Inditex is calmer", "Far less volatile than Temu's owner, in the data that shaped the tests and in data that did not, "
         "and about 40% less idiosyncratically volatile than comparable European fashion retailers.")
    card("ko", "Does not hold: a wedding-season edge", "No seasonal return premium in 16 seasons. April's volume spike is mostly Inditex's ex-dividend date.")
    card("warn", "Cannot be tested: that near-shoring is the reason",
         "Inditex is the only large near-shored listed retailer, so near-shoring cannot be separated from everything else about the company. "
         "Only about 48% of the Zara-Temu volatility gap is specific to Inditex.")
    st.markdown("#### What this means for a business team")
    st.markdown(
        "- Treat Inditex's lower risk as a **fact about this company**, not as proof that moving production closer lowers risk.\n"
        "- **Do not plan around a wedding-season premium**: the data do not show one.\n"
        "- A 30-50 firm study with a documented sourcing measure would be needed to say more (draft protocol in the repository)."
    )

# --- 2. calm -----------------------------------------------------------------------------
with tabs[1]:
    st.markdown(f"### Risk, {year_range[0]} to {year_range[1]}")
    use = returns.where(genuine) if real_only else returns
    profile = analysis.h2_risk_profile(returns, genuine=genuine if real_only else None)
    cols = st.columns(4)
    for i, tk in enumerate((cfg.TARGET, cfg.COMPETITOR)):
        vol = float(profile.loc[(tk, "Full period"), "Ann_volatility_%"])
        crashes = int((use[tk].dropna() <= threshold / 100).sum())
        cols[2 * i].metric(f"{NAMES[tk]}: annual volatility", f"{vol:.1f}%")
        cols[2 * i + 1].metric(f"{NAMES[tk]}: crash days", f"{crashes}")
    fig = viz.chart2_return_distributions(panel, filename=None)
    st.pyplot(fig, width="stretch")
    plt.close(fig)
    st.caption("Daily returns by regime. Dots are each stock's worst sessions. Chart labels are in English.")
    vols = table("panel_c_vols.md")
    if vols is not None:
        st.markdown("#### Idiosyncratic volatility by firm (annualised %, ten-firm panel)")
        shown = vols.copy()
        shown.columns = ["Group and firm", "Idiosyncratic volatility, %"]
        st.dataframe(shown, hide_index=True, width="stretch")
    decomposition = table("panel_c_decomposition.md")
    if decomposition is not None:
        st.markdown("#### Where the Zara-Temu volatility gap comes from (exploratory)")
        st.dataframe(decomposition[["Component", "Ratio", "Share_of_total_%"]], hide_index=True, width="stretch")

# --- 3. seasonality ------------------------------------------------------------------------
with tabs[2]:
    st.markdown("### Is there an April-to-June edge?")
    holdout = table("holdout_verdicts.md")
    st.markdown("**Pre-registered test on unseen 2025-2026 data** (written down before the data were downloaded)")
    if holdout is not None:
        st.dataframe(plain_holdout(holdout), hide_index=True, width="stretch")
        with st.expander("Technical detail: the statistical tests"):
            detail = holdout[["ID", "Test", "Estimate", "Unit", "p_Holm", "Holdout verdict"]].copy()
            detail["p_Holm"] = detail["p_Holm"].map(lambda p: "< 0.001" if p < 0.001 else f"{p:.3f}")
            st.dataframe(detail, hide_index=True, width="stretch")
            st.caption("HAC = standard errors robust to day-to-day dependence. Holm = correction for running several tests.")
    pooled = table("holdout_pooled.md")
    if pooled is not None:
        first = pooled.iloc[0]
        st.markdown("**What six seasons can detect**")
        st.metric("Smallest seasonal edge detectable against the IBEX", f"{float(first['MDE_%']):.1f}% per season",
                  help="One-sided test, 80% power, six seasons.")
        st.caption(f"Observed mean: {float(first['Mean_season_excess_%']):+.1f}% per season, which would need about "
                   f"{int(float(first['Seasons_needed_for_observed_mean']))} seasons to detect. A null result rules out only larger effects.")
    st.markdown("**April's volume spike**")
    st.markdown("Inditex's volume rises about 29% in April to June, but about +10% (not significant) once the ex-dividend date, "
                "results and index-expiry windows are removed. It is mostly a corporate-calendar effect.")

# --- 4. evidence trail ---------------------------------------------------------------------
with tabs[3]:
    st.markdown("### How the claim narrowed")
    rounds = pd.DataFrame(
        [("1. First pass (2021-2024)", "Calm and volume held; no alpha against Temu"),
         ("2. Stricter tests (same data)", "Alpha against the IBEX no longer significant (Holm p = 0.063); April volume mostly the dividend"),
         ("3. Pre-registered holdout (2025-2026)", "Only volatility confirmed (1.5x, p < 0.001)"),
         ("4. Pre-registered panel (10 firms, 2010-2026)", "No seasonal premium; Inditex about 40% calmer than European peers")],
        columns=["Round", "Result"])
    st.dataframe(rounds, hide_index=True, width="stretch")
    st.markdown("#### Each claim, round by round")
    matrix = pd.DataFrame(
        [("Seasonal alpha (April-June)", "Failed vs Temu", "p = 0.063 after correction", "-6.3 bps/day", "Not supported"),
         ("Calm vs Temu's owner", "3.0x", "Confirmed", "1.5x, confirmed", "Supported"),
         ("April volume spike", "+38%", "+10%, not significant", "+12.6%, not significant", "Not established")],
        columns=["Claim", "First pass", "Stricter tests", "Unseen data", "Final"])
    st.dataframe(matrix, hide_index=True, width="stretch")
    st.caption("Zara's calm is the only claim that survived every round.")
    with st.expander("Technical detail: the committed result tables"):
        verdicts = table("verdicts_v2.md")
        if verdicts is not None:
            st.markdown("First pass next to the stricter re-test")
            st.dataframe(verdicts, hide_index=True, width="stretch")
        panel_verdicts = table("panel_verdicts.md")
        if panel_verdicts is not None:
            st.markdown("Panel study: confirmatory tests")
            st.dataframe(panel_verdicts[["ID", "Test", "Estimate", "p_Holm", "Verdict"]], hide_index=True, width="stretch")

# --- 5. limits and next steps --------------------------------------------------------------
with tabs[4]:
    st.markdown("### How far to trust it")
    st.markdown(
        "- **One near-shored firm.** Near-shoring cannot be isolated.\n"
        "- **Six seasons are few.** Nulls are weak evidence.\n"
        "- **PDD is an imperfect Temu proxy.**\n"
        "- **No outside review yet** of the novelty claim, and the sourcing log was checked only by the author and Claude.\n"
        "- Firms appear to choose proximity when risk rises, so a proximity-risk link may be reverse causality."
    )
    st.markdown("### Next")
    st.markdown(
        "1. Push and merge the work; find an outside reader.\n"
        "2. Check the draft 37-firm sample list and collect sourcing evidence.\n"
        "3. Review and register the v4 cross-section protocol, then run it.\n"
        "4. Test the 2027 and 2028 seasons (already pre-registered)."
    )
    st.caption("Full list: KANBAN.md in the repository.")
