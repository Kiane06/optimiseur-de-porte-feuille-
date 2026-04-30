import numpy as np
import pandas as pd
import streamlit as st

from app.charts import (
    make_frontier_chart,
    make_pie_chart,
    make_evolution_chart,
    make_constrained_evolution_chart,
    make_correlation_chart,
)
from portfolio import simulate_portfolio_value, max_sharpe_portfolio_constrained


def _section_title(text: str) -> None:
    st.markdown(f'<div class="section-title">{text}</div>', unsafe_allow_html=True)


def _divider() -> None:
    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)


def show_data_summary(tickers: list[str], prices: pd.DataFrame) -> None:
    """Affiche les métriques de base sur les données récupérées."""
    _section_title("Données récupérées")

    col_a, col_b, col_c = st.columns(3)
    col_a.metric("Nombre d'actifs",  len(tickers))
    col_b.metric("Jours de données", len(prices))
    col_c.metric("Période", f"{prices.index[0].date()} → {prices.index[-1].date()}")

    with st.expander("Voir les prix de clôture normalisés"):
        st.line_chart(prices / prices.iloc[0] * 100, height=280)
        st.caption("Prix normalisés à 100 à la date de départ — compare les performances relatives.")

    _divider()


def show_frontier(sim: dict, ms: dict, mvp: dict,
                  ef_returns: np.ndarray, ef_vols: np.ndarray) -> None:
    """Affiche le graphique de la frontière efficiente."""
    _section_title("Frontière Efficiente de Markowitz")
    fig = make_frontier_chart(sim, ms, mvp, ef_returns, ef_vols)
    st.plotly_chart(fig, use_container_width=True)
    _divider()


def show_optimal_portfolios(tickers: list[str], ms: dict, mvp: dict) -> None:
    """Affiche les métriques et poids des deux portefeuilles optimaux."""
    _section_title("Portefeuilles Optimaux")
    col_ms, col_mvp = st.columns(2)

    with col_ms:
        st.markdown('<div class="portfolio-card">', unsafe_allow_html=True)
        st.markdown('<div class="portfolio-card-header">Portefeuille Max Sharpe</div>', unsafe_allow_html=True)
        st.markdown('<div class="portfolio-card-sub">Meilleur rendement par unité de risque</div>', unsafe_allow_html=True)

        c1, c2, c3 = st.columns(3)
        c1.metric("Rendement",  f"{ms['return']*100:.2f} %")
        c2.metric("Volatilité", f"{ms['volatility']*100:.2f} %")
        c3.metric("Sharpe",     f"{ms['sharpe']:.2f}")

        df_ms = pd.DataFrame({
            "Actif":     tickers,
            "Poids (%)": (ms["weights"] * 100).round(2),
        }).sort_values("Poids (%)", ascending=False)
        st.dataframe(df_ms, use_container_width=True, hide_index=True)
        st.plotly_chart(make_pie_chart(df_ms["Actif"].tolist(), df_ms["Poids (%)"]),
                        use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_mvp:
        st.markdown('<div class="portfolio-card">', unsafe_allow_html=True)
        st.markdown('<div class="portfolio-card-header">Portefeuille Min Variance</div>', unsafe_allow_html=True)
        st.markdown('<div class="portfolio-card-sub">Portefeuille le moins risqué possible</div>', unsafe_allow_html=True)

        c1, c2, c3 = st.columns(3)
        c1.metric("Rendement",  f"{mvp['return']*100:.2f} %")
        c2.metric("Volatilité", f"{mvp['volatility']*100:.2f} %")
        c3.metric("Sharpe",     f"{mvp['sharpe']:.2f}")

        df_mvp = pd.DataFrame({
            "Actif":     tickers,
            "Poids (%)": (mvp["weights"] * 100).round(2),
        }).sort_values("Poids (%)", ascending=False)
        st.dataframe(df_mvp, use_container_width=True, hide_index=True)
        st.plotly_chart(make_pie_chart(df_mvp["Actif"].tolist(), df_mvp["Poids (%)"]),
                        use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    _divider()


def show_evolution(prices: pd.DataFrame, tickers: list[str],
                   ms: dict, mvp: dict) -> tuple[pd.Series, pd.Series]:
    """Affiche le graphique d'évolution de 1 000 € et les métriques finales."""
    _section_title("Evolution d'un Investissement de 1 000 €")
    st.caption(
        "Simulation buy & hold — investissement au premier jour avec les poids optimaux, "
        "sans rééquilibrage. Compare les stratégies sur données historiques réelles."
    )

    n_assets  = len(tickers)
    equal_w   = np.ones(n_assets) / n_assets
    val_ms    = simulate_portfolio_value(prices, ms["weights"],  1000)
    val_mvp   = simulate_portfolio_value(prices, mvp["weights"], 1000)
    val_equal = simulate_portfolio_value(prices, equal_w,        1000)

    st.plotly_chart(make_evolution_chart(val_ms, val_mvp, val_equal),
                    use_container_width=True)

    col1, col2, col3 = st.columns(3)
    col1.metric("Max Sharpe",   f"{val_ms.iloc[-1]:.0f} €",
                delta=f"{val_ms.iloc[-1]-1000:.0f} € ({(val_ms.iloc[-1]/1000-1)*100:.1f}%)")
    col2.metric("Min Variance", f"{val_mvp.iloc[-1]:.0f} €",
                delta=f"{val_mvp.iloc[-1]-1000:.0f} € ({(val_mvp.iloc[-1]/1000-1)*100:.1f}%)")
    col3.metric("Equipondéré",  f"{val_equal.iloc[-1]:.0f} €",
                delta=f"{val_equal.iloc[-1]-1000:.0f} € ({(val_equal.iloc[-1]/1000-1)*100:.1f}%)")

    _divider()
    return val_ms, val_equal


def show_constrained(prices: pd.DataFrame, tickers: list[str],
                     ms: dict, val_ms: pd.Series,
                     mean_returns: np.ndarray, cov_matrix: np.ndarray,
                     max_weights_input: dict, risk_free: float) -> None:
    """Affiche la section portefeuille contraint."""
    _section_title("Portefeuille Max Sharpe avec Contraintes")
    st.caption(
        "Contraintes de poids maximum par actif — programmation sous contraintes avec le solveur SLSQP."
    )

    max_w_array = np.array([max_weights_input.get(t, 1.0) for t in tickers])

    if max_w_array.sum() < 1.0:
        st.error("Contraintes trop restrictives : la somme des poids maximum est inférieure à 100%.")
        return

    ms_c = max_sharpe_portfolio_constrained(mean_returns, cov_matrix, max_w_array, risk_free)

    col_c1, col_c2 = st.columns(2)
    with col_c1:
        df_compare = pd.DataFrame({
            "Actif":               tickers,
            "Poids libre (%)":     (ms["weights"]   * 100).round(1),
            "Poids contraint (%)": (ms_c["weights"] * 100).round(1),
            "Limite max (%)":      (max_w_array     * 100).round(0).astype(int),
        }).sort_values("Poids libre (%)", ascending=False)
        st.dataframe(df_compare, use_container_width=True, hide_index=True)

    with col_c2:
        c1, c2, c3 = st.columns(3)
        c1.metric("Rendement",  f"{ms_c['return']*100:.2f} %",
                  delta=f"{(ms_c['return']-ms['return'])*100:.2f} %")
        c2.metric("Volatilité", f"{ms_c['volatility']*100:.2f} %",
                  delta=f"{(ms_c['volatility']-ms['volatility'])*100:.2f} %")
        c3.metric("Sharpe",     f"{ms_c['sharpe']:.2f}",
                  delta=f"{ms_c['sharpe']-ms['sharpe']:.2f}")

    val_msc = simulate_portfolio_value(prices, ms_c["weights"], 1000)
    st.plotly_chart(make_constrained_evolution_chart(val_ms, val_msc),
                    use_container_width=True)
    _divider()


def show_correlation(log_returns: pd.DataFrame) -> None:
    """Affiche la matrice de corrélation et le footer."""
    _section_title("Matrice de Corrélation")
    st.caption(
        "La diversification est efficace quand les actifs sont faiblement corrélés. "
        "Une corrélation proche de -1 signifie que les actifs se compensent mutuellement."
    )
    corr = log_returns.corr()
    st.plotly_chart(make_correlation_chart(corr), use_container_width=True)

    # Footer
    st.markdown("""
    <div class="footer">
        Portfolio Optimizer &nbsp;·&nbsp;
        Markowitz, H. (1952). <i>Portfolio Selection</i>. Journal of Finance &nbsp;·&nbsp;
        Données : Yahoo Finance &nbsp;·&nbsp;
        Optimisation : scipy SLSQP &nbsp;·&nbsp;
        Simulation : Monte Carlo (10 000 portefeuilles)
    </div>
    """, unsafe_allow_html=True)


def show_data_summary(tickers: list[str], prices: pd.DataFrame) -> None:
    """Affiche les métriques de base sur les données récupérées."""
    st.subheader("📊 Données récupérées")

    col_a, col_b, col_c = st.columns(3)
    col_a.metric("Nombre d'actifs",  len(tickers))
    col_b.metric("Jours de données", len(prices))
    col_c.metric("Période", f"{prices.index[0].date()} → {prices.index[-1].date()}")

    with st.expander("Voir les prix de clôture"):
        st.line_chart(prices / prices.iloc[0] * 100, height=300)
        st.caption("Prix normalisés à 100 à la date de départ — permet de comparer les performances relatives.")


def show_frontier(sim: dict, ms: dict, mvp: dict,
                  ef_returns: np.ndarray, ef_vols: np.ndarray) -> None:
    """Affiche le graphique de la frontière efficiente."""
    st.subheader("🗺️ Frontière Efficiente")
    fig = make_frontier_chart(sim, ms, mvp, ef_returns, ef_vols)
    st.plotly_chart(fig, use_container_width=True)


def show_optimal_portfolios(tickers: list[str], ms: dict, mvp: dict) -> None:
    """Affiche les métriques et poids des deux portefeuilles optimaux."""
    st.subheader("🎯 Portefeuilles optimaux")
    col_ms, col_mvp = st.columns(2)

    with col_ms:
        st.markdown("### ⭐ Portefeuille Max Sharpe")
        st.markdown("*Meilleur rendement par unité de risque*")
        st.metric("Rendement annuel",    f"{ms['return']*100:.2f} %")
        st.metric("Volatilité annuelle", f"{ms['volatility']*100:.2f} %")
        st.metric("Ratio de Sharpe",     f"{ms['sharpe']:.2f}")

        df_ms = pd.DataFrame({
            "Actif":     tickers,
            "Poids (%)": (ms["weights"] * 100).round(2),
        }).sort_values("Poids (%)", ascending=False)
        st.dataframe(df_ms, use_container_width=True, hide_index=True)
        st.plotly_chart(make_pie_chart(df_ms["Actif"].tolist(), df_ms["Poids (%)"]),
                        use_container_width=True)

    with col_mvp:
        st.markdown("### 💎 Portefeuille Min Variance")
        st.markdown("*Portefeuille le moins risqué possible*")
        st.metric("Rendement annuel",    f"{mvp['return']*100:.2f} %")
        st.metric("Volatilité annuelle", f"{mvp['volatility']*100:.2f} %")
        st.metric("Ratio de Sharpe",     f"{mvp['sharpe']:.2f}")

        df_mvp = pd.DataFrame({
            "Actif":     tickers,
            "Poids (%)": (mvp["weights"] * 100).round(2),
        }).sort_values("Poids (%)", ascending=False)
        st.dataframe(df_mvp, use_container_width=True, hide_index=True)
        st.plotly_chart(make_pie_chart(df_mvp["Actif"].tolist(), df_mvp["Poids (%)"]),
                        use_container_width=True)


def show_evolution(prices: pd.DataFrame, tickers: list[str],
                   ms: dict, mvp: dict) -> tuple[pd.Series, pd.Series]:
    """
    Affiche le graphique d'évolution de 1 000 € et les métriques finales.

    Returns:
        (val_ms, val_equal) pour réutilisation dans la section contraintes
    """
    st.subheader("📈 Évolution de 1 000 € investis")
    st.markdown(
        "Simulation **buy & hold** : on investit 1 000 € au premier jour avec les poids optimaux "
        "et on ne rééquilibre jamais. Permet de comparer les stratégies sur données réelles."
    )

    n_assets    = len(tickers)
    equal_w     = np.ones(n_assets) / n_assets
    val_ms      = simulate_portfolio_value(prices, ms["weights"],  1000)
    val_mvp     = simulate_portfolio_value(prices, mvp["weights"], 1000)
    val_equal   = simulate_portfolio_value(prices, equal_w,        1000)

    st.plotly_chart(make_evolution_chart(val_ms, val_mvp, val_equal),
                    use_container_width=True)

    col1, col2, col3 = st.columns(3)
    col1.metric("⭐ Max Sharpe",   f"{val_ms.iloc[-1]:.0f} €",
                delta=f"{val_ms.iloc[-1]-1000:.0f} € ({(val_ms.iloc[-1]/1000-1)*100:.1f}%)")
    col2.metric("💎 Min Variance", f"{val_mvp.iloc[-1]:.0f} €",
                delta=f"{val_mvp.iloc[-1]-1000:.0f} € ({(val_mvp.iloc[-1]/1000-1)*100:.1f}%)")
    col3.metric("⚖️ Équipondéré",  f"{val_equal.iloc[-1]:.0f} €",
                delta=f"{val_equal.iloc[-1]-1000:.0f} € ({(val_equal.iloc[-1]/1000-1)*100:.1f}%)")

    return val_ms, val_equal


def show_constrained(prices: pd.DataFrame, tickers: list[str],
                     ms: dict, val_ms: pd.Series,
                     mean_returns: np.ndarray, cov_matrix: np.ndarray,
                     max_weights_input: dict, risk_free: float) -> None:
    """Affiche la section portefeuille contraint si les contraintes sont activées."""
    st.subheader("🔒 Portefeuille Max Sharpe avec contraintes")
    st.markdown(
        "En ajoutant des **contraintes de poids maximum**, on force une meilleure diversification. "
        "C'est de la **programmation sous contraintes** — le solveur SLSQP trouve le meilleur "
        "portefeuille possible dans l'espace restreint défini par tes limites."
    )

    max_w_array = np.array([max_weights_input.get(t, 1.0) for t in tickers])

    if max_w_array.sum() < 1.0:
        st.error("Les contraintes sont trop restrictives : la somme des poids maximum est "
                 "inférieure à 100%. Augmente au moins quelques limites.")
        return

    ms_c = max_sharpe_portfolio_constrained(mean_returns, cov_matrix, max_w_array, risk_free)

    col_c1, col_c2 = st.columns(2)
    with col_c1:
        st.markdown("**Comparaison Max Sharpe libre vs contraint**")
        df_compare = pd.DataFrame({
            "Actif":               tickers,
            "Poids libre (%)":     (ms["weights"]   * 100).round(1),
            "Poids contraint (%)": (ms_c["weights"] * 100).round(1),
            "Limite max (%)":      (max_w_array     * 100).round(0).astype(int),
        }).sort_values("Poids libre (%)", ascending=False)
        st.dataframe(df_compare, use_container_width=True, hide_index=True)

    with col_c2:
        st.markdown("**Métriques**")
        st.metric("Rendement",  f"{ms_c['return']*100:.2f} %",
                  delta=f"{(ms_c['return']-ms['return'])*100:.2f} % vs libre")
        st.metric("Volatilité", f"{ms_c['volatility']*100:.2f} %",
                  delta=f"{(ms_c['volatility']-ms['volatility'])*100:.2f} % vs libre")
        st.metric("Sharpe",     f"{ms_c['sharpe']:.2f}",
                  delta=f"{ms_c['sharpe']-ms['sharpe']:.2f} vs libre")

    val_msc = simulate_portfolio_value(prices, ms_c["weights"], 1000)
    st.plotly_chart(make_constrained_evolution_chart(val_ms, val_msc),
                    use_container_width=True)


def show_correlation(log_returns: pd.DataFrame) -> None:
    """Affiche la matrice de corrélation."""
    st.subheader("🔗 Matrice de corrélation")
    st.markdown(
        "La diversification fonctionne quand les actifs sont **faiblement corrélés** entre eux. "
        "Plus la corrélation est proche de -1, plus les actifs se compensent mutuellement."
    )
    corr = log_returns.corr()
    st.plotly_chart(make_correlation_chart(corr), use_container_width=True)