import numpy as np
import pandas as pd
import plotly.graph_objects as go
from app.style import PLOTLY_THEME, COLORS


def _base_layout(**kwargs) -> dict:
    """Retourne un layout Plotly de base fusionné avec le thème global."""
    layout = dict(**PLOTLY_THEME)
    layout.update(kwargs)
    return layout


def make_frontier_chart(sim: dict, ms: dict, mvp: dict,
                         ef_returns: np.ndarray, ef_vols: np.ndarray) -> go.Figure:
    """Nuage Monte Carlo + frontière efficiente + portefeuilles optimaux."""
    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=sim["volatilities"] * 100,
        y=sim["returns"]      * 100,
        mode="markers",
        marker=dict(
            size=3,
            color=sim["sharpes"],
            colorscale="Blues",
            colorbar=dict(title="Ratio de Sharpe", tickfont=dict(size=10)),
            opacity=0.6,
        ),
        name="Portefeuilles simulés",
        hovertemplate="Volatilité : %{x:.2f}%<br>Rendement : %{y:.2f}%<extra></extra>",
    ))

    mask = ~np.isnan(ef_vols)
    fig.add_trace(go.Scatter(
        x=ef_vols[mask]    * 100,
        y=ef_returns[mask] * 100,
        mode="lines",
        line=dict(color=COLORS["primary"], width=2.5, dash="dash"),
        name="Frontière efficiente",
    ))

    fig.add_trace(go.Scatter(
        x=[ms["volatility"] * 100],
        y=[ms["return"]     * 100],
        mode="markers",
        marker=dict(size=14, color=COLORS["max_sharpe"], symbol="star",
                    line=dict(color="white", width=1)),
        name=f"Max Sharpe  (S={ms['sharpe']:.2f})",
        hovertemplate=(
            f"<b>Max Sharpe</b><br>"
            f"Rendement : {ms['return']*100:.2f}%<br>"
            f"Volatilité : {ms['volatility']*100:.2f}%<br>"
            f"Sharpe : {ms['sharpe']:.2f}<extra></extra>"
        ),
    ))

    fig.add_trace(go.Scatter(
        x=[mvp["volatility"] * 100],
        y=[mvp["return"]     * 100],
        mode="markers",
        marker=dict(size=14, color=COLORS["min_var"], symbol="diamond",
                    line=dict(color="white", width=1)),
        name="Min Variance",
        hovertemplate=(
            f"<b>Min Variance</b><br>"
            f"Rendement : {mvp['return']*100:.2f}%<br>"
            f"Volatilité : {mvp['volatility']*100:.2f}%<br>"
            f"Sharpe : {mvp['sharpe']:.2f}<extra></extra>"
        ),
    ))

    fig.update_layout(**_base_layout(
        xaxis_title="Volatilité annuelle (%)",
        yaxis_title="Rendement annuel (%)",
        legend=dict(orientation="h", yanchor="bottom", y=1.02,
                    xanchor="right", x=1, bgcolor="rgba(255,255,255,0.9)",
                    font=dict(color="#1A2340", size=12)),
        height=500,
    ))
    return fig


def make_pie_chart(labels: list[str], values: np.ndarray) -> go.Figure:
    """Camembert de répartition des poids."""
    fig = go.Figure(go.Pie(
        labels=labels, values=values, hole=0.45,
        marker=dict(colors=["#1A2340","#2E3F6F","#3B82F6","#0EA5E9","#38BDF8",
                             "#7DD3FC","#BAE6FD","#E0F2FE"]),
        textinfo="label+percent",
        textfont=dict(size=12),
    ))
    fig.update_layout(**_base_layout(height=280, margin=dict(l=10, r=10, t=10, b=10)))
    return fig


def make_evolution_chart(val_ms: pd.Series, val_mvp: pd.Series,
                          val_equal: pd.Series) -> go.Figure:
    """Evolution de 1 000 € — 3 stratégies."""
    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=val_ms.index, y=val_ms.values,
        mode="lines", name="Max Sharpe",
        line=dict(color=COLORS["max_sharpe"], width=2.5),
        hovertemplate="%{x|%d/%m/%Y} : %{y:.0f} €<extra>Max Sharpe</extra>",
    ))
    fig.add_trace(go.Scatter(
        x=val_mvp.index, y=val_mvp.values,
        mode="lines", name="Min Variance",
        line=dict(color=COLORS["min_var"], width=2.5),
        hovertemplate="%{x|%d/%m/%Y} : %{y:.0f} €<extra>Min Variance</extra>",
    ))
    fig.add_trace(go.Scatter(
        x=val_equal.index, y=val_equal.values,
        mode="lines", name="Equipondéré",
        line=dict(color=COLORS["equal"], width=2, dash="dot"),
        hovertemplate="%{x|%d/%m/%Y} : %{y:.0f} €<extra>Equipondéré</extra>",
    ))
    fig.add_hline(y=1000, line_dash="dash", line_color="#CBD5E1",
                  annotation_text="Mise initiale 1 000 €",
                  annotation_font=dict(color="#94A3B8", size=11))

    fig.update_layout(**_base_layout(
        xaxis_title="Date",
        yaxis_title="Valeur (€)",
        legend=dict(orientation="h", yanchor="bottom", y=1.02,
                    xanchor="right", x=1, bgcolor="rgba(255,255,255,0.8)"),
        height=380,
    ))
    return fig


def make_constrained_evolution_chart(val_ms: pd.Series,
                                      val_msc: pd.Series) -> go.Figure:
    """Max Sharpe libre vs contraint."""
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=val_ms.index, y=val_ms.values,
        mode="lines", name="Max Sharpe libre",
        line=dict(color=COLORS["max_sharpe"], width=2.5),
    ))
    fig.add_trace(go.Scatter(
        x=val_msc.index, y=val_msc.values,
        mode="lines", name="Max Sharpe contraint",
        line=dict(color=COLORS["constrained"], width=2.5, dash="dash"),
    ))
    fig.add_hline(y=1000, line_dash="dash", line_color="#CBD5E1")
    fig.update_layout(**_base_layout(
        xaxis_title="Date", yaxis_title="Valeur (€)", height=340,
        legend=dict(bgcolor="rgba(255,255,255,0.8)"),
    ))
    return fig


def make_correlation_chart(corr: pd.DataFrame) -> go.Figure:
    """Heatmap de corrélation."""
    fig = go.Figure(go.Heatmap(
        z=corr.values,
        x=corr.columns.tolist(),
        y=corr.index.tolist(),
        colorscale="RdBu",
        zmin=-1, zmax=1,
        text=corr.values.round(2),
        texttemplate="%{text}",
        textfont=dict(size=12),
    ))
    fig.update_layout(**_base_layout(height=380))
    return fig
    """
    Construit le graphique principal : nuage Monte Carlo + frontière efficiente
    + portefeuilles optimaux.

    Args:
        sim        : résultats simulate_portfolios()
        ms         : résultats max_sharpe_portfolio()
        mvp        : résultats min_variance_portfolio()
        ef_returns : rendements de la frontière efficiente
        ef_vols    : volatilités de la frontière efficiente

    Returns:
        Figure Plotly
    """
    fig = go.Figure()

    # Nuage Monte Carlo coloré par Sharpe
    fig.add_trace(go.Scatter(
        x=sim["volatilities"] * 100,
        y=sim["returns"]      * 100,
        mode="markers",
        marker=dict(
            size=3,
            color=sim["sharpes"],
            colorscale="Viridis",
            colorbar=dict(title="Ratio de Sharpe"),
            opacity=0.5,
        ),
        name="Portefeuilles simulés",
        hovertemplate="Volatilité : %{x:.2f}%<br>Rendement : %{y:.2f}%<extra></extra>",
    ))

    # Frontière efficiente
    mask = ~np.isnan(ef_vols)
    fig.add_trace(go.Scatter(
        x=ef_vols[mask]    * 100,
        y=ef_returns[mask] * 100,
        mode="lines",
        line=dict(color="white", width=2, dash="dash"),
        name="Frontière efficiente",
    ))

    # Max Sharpe
    fig.add_trace(go.Scatter(
        x=[ms["volatility"] * 100],
        y=[ms["return"]     * 100],
        mode="markers",
        marker=dict(size=15, color="gold", symbol="star"),
        name=f"⭐ Max Sharpe (S={ms['sharpe']:.2f})",
        hovertemplate=(
            f"<b>Max Sharpe</b><br>"
            f"Rendement : {ms['return']*100:.2f}%<br>"
            f"Volatilité : {ms['volatility']*100:.2f}%<br>"
            f"Sharpe : {ms['sharpe']:.2f}<extra></extra>"
        ),
    ))

    # Min Variance
    fig.add_trace(go.Scatter(
        x=[mvp["volatility"] * 100],
        y=[mvp["return"]     * 100],
        mode="markers",
        marker=dict(size=15, color="cyan", symbol="diamond"),
        name="💎 Min Variance",
        hovertemplate=(
            f"<b>Min Variance</b><br>"
            f"Rendement : {mvp['return']*100:.2f}%<br>"
            f"Volatilité : {mvp['volatility']*100:.2f}%<br>"
            f"Sharpe : {mvp['sharpe']:.2f}<extra></extra>"
        ),
    ))

    fig.update_layout(
        template="plotly_dark",
        xaxis_title="Volatilité annuelle (%)",
        yaxis_title="Rendement annuel (%)",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        height=550,
        margin=dict(l=40, r=40, t=20, b=40),
    )
    return fig


def make_pie_chart(labels: list[str], values: np.ndarray) -> go.Figure:
    """Camembert de répartition des poids d'un portefeuille."""
    fig = go.Figure(go.Pie(labels=labels, values=values, hole=0.4))
    fig.update_layout(height=300, margin=dict(l=0, r=0, t=0, b=0), template="plotly_dark")
    return fig


def make_evolution_chart(val_ms: pd.Series, val_mvp: pd.Series,
                          val_equal: pd.Series) -> go.Figure:
    """
    Graphique d'évolution de 1 000 € investis selon les 3 stratégies.

    Args:
        val_ms    : valeur du portefeuille Max Sharpe jour par jour
        val_mvp   : valeur du portefeuille Min Variance jour par jour
        val_equal : valeur du portefeuille équipondéré jour par jour

    Returns:
        Figure Plotly
    """
    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=val_ms.index, y=val_ms.values,
        mode="lines", name="⭐ Max Sharpe",
        line=dict(color="gold", width=2),
        hovertemplate="%{x|%d/%m/%Y} : %{y:.0f} €<extra>Max Sharpe</extra>",
    ))
    fig.add_trace(go.Scatter(
        x=val_mvp.index, y=val_mvp.values,
        mode="lines", name="💎 Min Variance",
        line=dict(color="cyan", width=2),
        hovertemplate="%{x|%d/%m/%Y} : %{y:.0f} €<extra>Min Variance</extra>",
    ))
    fig.add_trace(go.Scatter(
        x=val_equal.index, y=val_equal.values,
        mode="lines", name="⚖️ Équipondéré",
        line=dict(color="gray", width=2, dash="dot"),
        hovertemplate="%{x|%d/%m/%Y} : %{y:.0f} €<extra>Équipondéré</extra>",
    ))
    fig.add_hline(y=1000, line_dash="dash", line_color="white",
                  opacity=0.3, annotation_text="Mise initiale 1 000 €")

    fig.update_layout(
        template="plotly_dark",
        xaxis_title="Date",
        yaxis_title="Valeur du portefeuille (€)",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        height=400,
        margin=dict(l=40, r=40, t=20, b=40),
    )
    return fig


def make_constrained_evolution_chart(val_ms: pd.Series,
                                      val_msc: pd.Series) -> go.Figure:
    """Graphique comparant Max Sharpe libre vs contraint."""
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=val_ms.index,  y=val_ms.values,
        mode="lines", name="⭐ Max Sharpe libre",
        line=dict(color="gold", width=2),
    ))
    fig.add_trace(go.Scatter(
        x=val_msc.index, y=val_msc.values,
        mode="lines", name="🔒 Max Sharpe contraint",
        line=dict(color="orange", width=2, dash="dash"),
    ))
    fig.add_hline(y=1000, line_dash="dash", line_color="white", opacity=0.3)
    fig.update_layout(
        template="plotly_dark", height=350,
        xaxis_title="Date", yaxis_title="Valeur (€)",
        margin=dict(l=40, r=40, t=20, b=40),
    )
    return fig


def make_correlation_chart(corr: pd.DataFrame) -> go.Figure:
    """Heatmap de la matrice de corrélation."""
    fig = go.Figure(go.Heatmap(
        z=corr.values,
        x=corr.columns.tolist(),
        y=corr.index.tolist(),
        colorscale="RdBu",
        zmin=-1, zmax=1,
        text=corr.values.round(2),
        texttemplate="%{text}",
    ))
    fig.update_layout(
        height=400, template="plotly_dark",
        margin=dict(l=40, r=40, t=20, b=40),
    )
    return fig