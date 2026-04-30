import numpy as np
from scipy.optimize import minimize
from .metrics import portfolio_performance, sharpe_ratio


def _constraints_and_bounds(n_assets: int) -> tuple:
    """
    Contraintes communes :
      - Somme des poids = 1
      - Chaque poids dans [0, 1] (pas de vente à découvert)
    """
    constraints = {"type": "eq", "fun": lambda w: np.sum(w) - 1}
    bounds = tuple((0.0, 1.0) for _ in range(n_assets))
    return constraints, bounds


def max_sharpe_portfolio(mean_returns: np.ndarray,
                         cov_matrix: np.ndarray,
                         risk_free_rate: float = 0.02) -> dict:
    """
    Trouve le portefeuille qui maximise le ratio de Sharpe.

    On minimise -Sharpe (scipy minimise, donc on négative l'objectif).

    Returns:
        dict avec "weights", "return", "volatility", "sharpe"
    """
    n = len(mean_returns)
    constraints, bounds = _constraints_and_bounds(n)
    w0 = np.ones(n) / n

    result = minimize(
        fun=lambda w: -sharpe_ratio(w, mean_returns, cov_matrix, risk_free_rate),
        x0=w0,
        method="SLSQP",
        bounds=bounds,
        constraints=constraints,
    )

    w_opt = result.x
    ret, vol = portfolio_performance(w_opt, mean_returns, cov_matrix)
    return {
        "weights":    w_opt,
        "return":     ret,
        "volatility": vol,
        "sharpe":     (ret - risk_free_rate) / vol,
    }


def min_variance_portfolio(mean_returns: np.ndarray,
                           cov_matrix: np.ndarray) -> dict:
    """
    Trouve le portefeuille de variance minimale (MVP).

    On minimise directement σ_p = sqrt(w^T · Σ · w).
    C'est le point le plus à gauche sur la frontière efficiente.

    Returns:
        dict avec "weights", "return", "volatility", "sharpe"
    """
    n = len(mean_returns)
    constraints, bounds = _constraints_and_bounds(n)
    w0 = np.ones(n) / n

    result = minimize(
        fun=lambda w: portfolio_performance(w, mean_returns, cov_matrix)[1],
        x0=w0,
        method="SLSQP",
        bounds=bounds,
        constraints=constraints,
    )

    w_opt = result.x
    ret, vol = portfolio_performance(w_opt, mean_returns, cov_matrix)
    return {
        "weights":    w_opt,
        "return":     ret,
        "volatility": vol,
        "sharpe":     ret / vol,
    }


def max_sharpe_portfolio_constrained(mean_returns: np.ndarray,
                                      cov_matrix: np.ndarray,
                                      max_weights: np.ndarray,
                                      risk_free_rate: float = 0.02) -> dict:
    """
    Trouve le portefeuille Max Sharpe avec des poids maximum par actif.

    Les bornes supérieures sont définies par l'utilisateur plutôt que fixées à 1.
    Illustre la programmation sous contraintes.

    Args:
        max_weights : array des poids maximum par actif (entre 0 et 1)

    Returns:
        dict avec "weights", "return", "volatility", "sharpe"
    """
    n = len(mean_returns)
    constraints = {"type": "eq", "fun": lambda w: np.sum(w) - 1}
    bounds = tuple((0.0, float(max_weights[i])) for i in range(n))
    w0 = np.ones(n) / n

    result = minimize(
        fun=lambda w: -sharpe_ratio(w, mean_returns, cov_matrix, risk_free_rate),
        x0=w0,
        method="SLSQP",
        bounds=bounds,
        constraints=constraints,
    )

    w_opt = result.x
    ret, vol = portfolio_performance(w_opt, mean_returns, cov_matrix)
    return {
        "weights":    w_opt,
        "return":     ret,
        "volatility": vol,
        "sharpe":     (ret - risk_free_rate) / vol,
    }
