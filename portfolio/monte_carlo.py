import numpy as np
import pandas as pd
from .metrics import portfolio_performance


def simulate_portfolios(mean_returns: np.ndarray,
                        cov_matrix: np.ndarray,
                        n_simulations: int = 10_000,
                        risk_free_rate: float = 0.02) -> dict:
    """
    Génère n_simulations portefeuilles aléatoires et calcule leurs métriques.

    Pour chaque portefeuille :
      1. On tire des poids aléatoires via Dirichlet (uniforme sur le simplex)
      2. On calcule rendement, volatilité et Sharpe

    C'est la méthode Monte Carlo : explorer l'espace des portefeuilles possibles
    par échantillonnage aléatoire massif, sans résoudre d'équation.

    Returns:
        dict avec "returns", "volatilities", "sharpes", "weights"
    """
    n_assets = len(mean_returns)

    all_returns = np.zeros(n_simulations)
    all_vols    = np.zeros(n_simulations)
    all_sharpes = np.zeros(n_simulations)
    all_weights = np.zeros((n_simulations, n_assets))

    for i in range(n_simulations):
        w = np.random.dirichlet(np.ones(n_assets))
        ret, vol = portfolio_performance(w, mean_returns, cov_matrix)

        all_returns[i]   = ret
        all_vols[i]      = vol
        all_sharpes[i]   = (ret - risk_free_rate) / vol
        all_weights[i]   = w

    return {
        "returns":      all_returns,
        "volatilities": all_vols,
        "sharpes":      all_sharpes,
        "weights":      all_weights,
    }


def simulate_portfolio_value(prices: pd.DataFrame,
                              weights: np.ndarray,
                              initial_investment: float = 1000.0) -> pd.Series:
    """
    Simule l'évolution d'un investissement initial avec des poids fixes (buy & hold).

    Méthode :
      V_t = V_0 * sum(w_i * P_i_t / P_i_0)

    Args:
        prices             : DataFrame des prix de clôture
        weights            : array des poids (somme = 1)
        initial_investment : capital investi au départ (défaut : 1000€)

    Returns:
        pd.Series de la valeur du portefeuille jour par jour
    """
    normalized = prices / prices.iloc[0]
    portfolio_value = (normalized * weights).sum(axis=1) * initial_investment
    return portfolio_value
