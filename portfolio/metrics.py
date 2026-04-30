import numpy as np


def portfolio_performance(weights: np.ndarray,
                           mean_returns: np.ndarray,
                           cov_matrix: np.ndarray) -> tuple[float, float]:
    """
    Calcule le rendement et la volatilité annualisés d'un portefeuille.

    Formules de Markowitz :
      - Rendement  : R_p = w^T · μ
      - Variance   : σ²_p = w^T · Σ · w
      - Volatilité : σ_p  = sqrt(σ²_p)

    Args:
        weights      : array des poids (somme = 1)
        mean_returns : rendements annuels moyens par actif
        cov_matrix   : matrice de covariance annualisée

    Returns:
        (rendement, volatilité) tous deux annualisés
    """
    ret = np.dot(weights, mean_returns)
    vol = np.sqrt(weights @ cov_matrix @ weights)
    return ret, vol


def sharpe_ratio(weights: np.ndarray,
                 mean_returns: np.ndarray,
                 cov_matrix: np.ndarray,
                 risk_free_rate: float = 0.02) -> float:
    """
    Calcule le ratio de Sharpe d'un portefeuille.

    Formule : S = (R_p - R_f) / σ_p

    Args:
        weights        : poids du portefeuille
        mean_returns   : rendements annuels moyens
        cov_matrix     : matrice de covariance annualisée
        risk_free_rate : taux sans risque annuel (défaut : 2%)

    Returns:
        Ratio de Sharpe (scalaire)
    """
    ret, vol = portfolio_performance(weights, mean_returns, cov_matrix)
    return (ret - risk_free_rate) / vol
