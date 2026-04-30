import streamlit as st

from app.config import setup_page, show_theory_expander
from app.sidebar import render_sidebar
from app.sections import (
    show_data_summary,
    show_frontier,
    show_optimal_portfolios,
    show_evolution,
    show_constrained,
    show_correlation,
)
from data import fetch_prices, compute_log_returns, get_returns_stats
from portfolio import (
    simulate_portfolios,
    max_sharpe_portfolio,
    min_variance_portfolio,
    efficient_frontier,
)

# ── Configuration page ────────────────────────
setup_page()
show_theory_expander()

# ── Sidebar ───────────────────────────────────
params = render_sidebar()

# ── Traitement principal ──────────────────────
if params["run"]:
    tickers = params["tickers"]

    if len(tickers) < 2:
        st.error("Veuillez entrer au moins 2 tickers.")
        st.stop()

    # 1. Chargement des données
    with st.spinner("📥 Téléchargement des données Yahoo Finance..."):
        try:
            prices = fetch_prices(tickers, str(params["start_date"]), str(params["end_date"]))
        except Exception as e:
            st.error(f"Erreur lors du téléchargement : {e}")
            st.stop()

    # Vérifier les tickers manquants
    missing = [t for t in tickers if t not in prices.columns]
    if missing:
        for t in missing:
            st.error(f"Ticker **{t}** non reconnu ou sans données sur Yahoo Finance. Vérifie l'orthographe.")
        tickers = [t for t in tickers if t in prices.columns]
        prices  = prices[tickers]

    if len(tickers) < 2:
        st.error("Pas assez de tickers valides pour optimiser. Veuillez entrer au moins 2 tickers corrects.")
        st.stop()

    # 2. Calcul des rendements et statistiques
    log_returns              = compute_log_returns(prices)
    mean_returns, cov_matrix = get_returns_stats(log_returns)

    # 3. Simulations et optimisations
    with st.spinner("⚙️ Simulation Monte Carlo en cours..."):
        sim = simulate_portfolios(mean_returns, cov_matrix,
                                  params["n_simul"], params["risk_free"])

    with st.spinner("🎯 Optimisation en cours..."):
        ms              = max_sharpe_portfolio(mean_returns, cov_matrix, params["risk_free"])
        mvp             = min_variance_portfolio(mean_returns, cov_matrix)
        ef_ret, ef_vols = efficient_frontier(mean_returns, cov_matrix, n_points=100)

    # 4. Affichage des sections
    show_data_summary(tickers, prices)
    show_frontier(sim, ms, mvp, ef_ret, ef_vols)
    show_optimal_portfolios(tickers, ms, mvp)
    val_ms, _ = show_evolution(prices, tickers, ms, mvp)

    if params["use_constraints"] and params["max_weights"]:
        show_constrained(
            prices, tickers, ms, val_ms,
            mean_returns, cov_matrix,
            params["max_weights"], params["risk_free"],
        )

    show_correlation(log_returns)

else:
    st.info("👈 Configure les paramètres dans la barre latérale puis clique sur **Lancer l'optimisation**.")