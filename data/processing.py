import numpy as np
import pandas as pd


def compute_log_returns(prices: pd.DataFrame) -> pd.DataFrame:
    """
    Calcule les rendements logarithmiques journaliers.

    Formule : r_t = ln(P_t / P_{t-1})

    Les rendements log sont préférés aux rendements simples en finance car :
      - ils sont additifs dans le temps
      - ils suivent mieux une loi normale (hypothèse de Markowitz / Black-Scholes)

    Args:
        prices : DataFrame de prix de clôture

    Returns:
        DataFrame de rendements journaliers (une ligne de moins que prices).
    """
    log_returns = np.log(prices / prices.shift(1)).dropna()
    return log_returns


def get_returns_stats(log_returns: pd.DataFrame) -> tuple[np.ndarray, np.ndarray]:
    """
    Calcule les statistiques annualisées nécessaires à l'optimisation de Markowitz.

    On annualise en supposant 252 jours de bourse par an :
      - rendement annuel   = rendement journalier moyen × 252
      - covariance annuelle = covariance journalière   × 252

    Args:
        log_returns : DataFrame de rendements journaliers

    Returns:
        mean_returns : array 1D des rendements annuels moyens par actif
        cov_matrix   : matrice de covariance annualisée (n_actifs × n_actifs)
    """
    TRADING_DAYS = 252

    mean_returns = log_returns.mean().values * TRADING_DAYS
    cov_matrix   = log_returns.cov().values  * TRADING_DAYS

    return mean_returns, cov_matrix
