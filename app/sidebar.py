import streamlit as st
from datetime import date, timedelta


def render_sidebar() -> dict:
    """
    Affiche tous les widgets de la sidebar et retourne les paramètres choisis.

    Returns:
        dict avec les clés :
          tickers        : liste de strings (ex: ["AAPL", "MSFT"])
          start_date     : date de début
          end_date       : date de fin
          risk_free      : taux sans risque (float, ex: 0.02)
          n_simul        : nombre de simulations Monte Carlo
          use_constraints: bool
          max_weights    : dict {ticker: poids_max} ou {}
          run            : bool (True si le bouton est cliqué)
    """
    st.sidebar.header("⚙️ Paramètres")

    # ── Tickers ──────────────────────────────────
    tickers_input = st.sidebar.text_input(
        "Tickers (séparés par des virgules)",
        value="AAPL, MSFT, GOOGL, AMZN, NVDA",
        help="Symboles boursiers Yahoo Finance, ex: AAPL, MSFT, BNP.PA",
    )
    tickers = [t.strip().upper() for t in tickers_input.split(",") if t.strip()]

    # ── Période ───────────────────────────────────
    col1, col2 = st.sidebar.columns(2)
    start_date = col1.date_input("Date début", value=date.today() - timedelta(days=3 * 365))
    end_date   = col2.date_input("Date fin",   value=date.today())

    # ── Paramètres financiers ─────────────────────
    risk_free = st.sidebar.slider("Taux sans risque (%)", 0.0, 10.0, 2.0, 0.1) / 100
    n_simul   = st.sidebar.select_slider(
        "Simulations Monte Carlo",
        options=[1_000, 5_000, 10_000, 20_000],
        value=10_000,
    )

    # ── Contraintes de poids ──────────────────────
    st.sidebar.markdown("---")
    st.sidebar.subheader("🔒 Contraintes de poids max")
    st.sidebar.caption("Limite le poids maximum de chaque actif dans le portefeuille Max Sharpe contraint.")
    use_constraints = st.sidebar.checkbox("Activer les contraintes", value=False)

    if "max_weights_input" not in st.session_state:
        st.session_state.max_weights_input = {}

    max_weights = {}
    if use_constraints:
        for ticker in tickers:
            val = st.sidebar.slider(
                f"Max {ticker} (%)", 10, 100,
                int(st.session_state.max_weights_input.get(ticker, 100)),
                step=5,
            )
            max_weights[ticker] = val / 100
        st.session_state.max_weights_input = max_weights

    # ── Bouton ────────────────────────────────────
    st.sidebar.markdown("---")
    run = st.sidebar.button("🚀 Lancer l'optimisation", use_container_width=True)

    return {
        "tickers":         tickers,
        "start_date":      start_date,
        "end_date":        end_date,
        "risk_free":       risk_free,
        "n_simul":         n_simul,
        "use_constraints": use_constraints,
        "max_weights":     max_weights,
        "run":             run,
    }