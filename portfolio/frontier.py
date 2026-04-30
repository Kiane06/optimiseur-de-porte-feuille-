import numpy as np
from scipy.optimize import minimize
from .metrics import portfolio_performance
from .optimization import min_variance_portfolio


def efficient_frontier(mean_returns: np.ndarray,
                       cov_matrix: np.ndarray,
                       n_points: int = 100) -> tuple[np.ndarray, np.ndarray]:
    """
    Trace la frontière efficiente en résolvant n_points problèmes d'optimisation.

    Pour chaque niveau de rendement cible r* :
      → on minimise la volatilité sous contrainte R_p = r*

    C'est la définition originale de Markowitz (1952) :
    "Pour un rendement donné, quel est le portefeuille le moins risqué ?"

    Returns:
        (target_returns, efficient_vols) : deux arrays de taille n_points
    """
    n = len(mean_returns)
    constraints_base = {"type": "eq", "fun": lambda w: np.sum(w) - 1}
    bounds = tuple((0.0, 1.0) for _ in range(n))
    w0 = np.ones(n) / n

    mvp   = min_variance_portfolio(mean_returns, cov_matrix)
    r_min = mvp["return"]
    r_max = mean_returns.max() * 1.05

    target_returns = np.linspace(r_min, r_max, n_points)
    efficient_vols = []

    for r_target in target_returns:
        constraints = [
            constraints_base,
            {"type": "eq", "fun": lambda w, r=r_target: portfolio_performance(w, mean_returns, cov_matrix)[0] - r},
        ]
        res = minimize(
            fun=lambda w: portfolio_performance(w, mean_returns, cov_matrix)[1],
            x0=w0,
            method="SLSQP",
            bounds=bounds,
            constraints=constraints,
        )
        efficient_vols.append(res.fun if res.success else np.nan)

    return target_returns, np.array(efficient_vols)
