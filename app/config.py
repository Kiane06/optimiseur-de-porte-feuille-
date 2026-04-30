import streamlit as st
from app.style import CUSTOM_CSS


def setup_page() -> None:
    """Configure la page Streamlit, injecte le CSS et affiche le header."""
    st.set_page_config(
        page_title="Portfolio Optimizer",
        page_icon="📊",
        layout="wide",
    )
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

    st.markdown("""
    <h1 style="font-size:2rem;font-weight:700;color:#1A2340;letter-spacing:-0.5px;
    margin-bottom:0.3rem;">Portfolio Optimizer</h1>
    <p style="font-size:0.95rem;color:#64748B;margin-bottom:1.5rem;">
    Théorie Moderne du Portefeuille — Markowitz (1952) &nbsp;·&nbsp; Données temps réel Yahoo Finance</p>
    <hr style="border:none;border-top:2px solid #2E3F6F;margin-bottom:1.5rem;">
    """, unsafe_allow_html=True)


def show_theory_expander() -> None:
    """Affiche l'encart pédagogique sur la théorie de Markowitz."""
    with st.expander("Théorie — Comment fonctionne l'optimisation ?"):
        st.markdown(r"""
        **Objectif :** pour un rendement cible donné, trouver la combinaison d'actifs qui minimise le risque.

        | Formule | Description |
        |---|---|
        | $R_p = w^T \cdot \mu$ | Rendement du portefeuille |
        | $\sigma_p = \sqrt{w^T \cdot \Sigma \cdot w}$ | Volatilité (risque) |
        | $S = \frac{R_p - R_f}{\sigma_p}$ | Ratio de Sharpe |

        - $w$ = vecteur des poids · $\mu$ = rendements moyens · $\Sigma$ = matrice de covariance
        - La **frontière efficiente** relie tous les portefeuilles optimaux — tout point en dessous est sous-optimal.
        - **Cas réel :** utilisé par les robo-advisors (Yomoni, Nalo) et banques d'investissement pour l'allocation de capital.
        """)