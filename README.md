# 📈 Portfolio Optimizer — Frontière Efficiente de Markowitz

Application Python d'optimisation de portefeuille boursier basée sur la **théorie moderne du portefeuille** (Harry Markowitz, 1952). Elle permet de construire le portefeuille optimal en maximisant le rendement pour un niveau de risque donné, à partir de données réelles récupérées via Yahoo Finance.

---

## 🎯 Fonctionnalités

- **Frontière efficiente** — Simulation Monte Carlo (10 000 portefeuilles) + optimisation SLSQP
- **Portefeuille Max Sharpe** — Meilleur rendement par unité de risque
- **Portefeuille Min Variance** — Portefeuille le moins risqué possible
- **Évolution de 1 000 €** — Simulation buy & hold sur données historiques réelles
- **Contraintes personnalisées** — Poids maximum par actif
- **Matrice de corrélation** — Visualisation des dépendances entre actifs
- **Interface web interactive** — Streamlit + Plotly

---

## 🧮 Méthodes mathématiques

| Formule | Description |
|---|---|
| `rₜ = ln(Pₜ / Pₜ₋₁)` | Rendements logarithmiques journaliers |
| `Rₚ = wᵀ · μ` | Rendement annualisé du portefeuille |
| `σₚ = √(wᵀ · Σ · w)` | Volatilité annualisée (risque) |
| `S = (Rₚ - Rƒ) / σₚ` | Ratio de Sharpe |

---

## 🗂️ Architecture

```
portfolio_optimizer/
│
├── app/                    # Interface Streamlit
│   ├── main.py             # Orchestrateur principal
│   ├── config.py           # Configuration page & CSS
│   ├── sidebar.py          # Widgets sidebar
│   ├── charts.py           # Graphiques Plotly
│   ├── sections.py         # Sections d'affichage
│   └── style.py            # Thème CSS bleu marine
│
├── data/                   # Données
│   ├── loader.py           # Téléchargement Yahoo Finance
│   └── processing.py       # Calcul rendements & statistiques
│
├── portfolio/              # Calculs mathématiques
│   ├── metrics.py          # Formules de base Markowitz
│   ├── monte_carlo.py      # Simulation Monte Carlo
│   ├── optimization.py     # Optimisation SLSQP (Max Sharpe, Min Variance)
│   └── frontier.py         # Frontière efficiente
│
└── requirements.txt
```

---

## ⚙️ Installation

**1. Cloner le repo**
```bash
git clone https://github.com/Kiane06/optimiseur-de-porte-feuille-.git
cd optimiseur-de-porte-feuille-
```

**2. Installer les dépendances**
```bash
pip install -r requirements.txt
```

**3. Lancer l'application**
```bash
python -m streamlit run app/main.py
```

L'interface s'ouvre automatiquement sur `http://localhost:8501`

---

## 🚀 Utilisation

1. Entrer les **tickers** boursiers dans la sidebar (ex: `AAPL, MSFT, GOOGL, AMZN, NVDA`)
2. Choisir la **période** d'analyse (par défaut : 3 ans)
3. Ajuster le **taux sans risque** (par défaut : 2%)
4. Cliquer sur **Lancer l'optimisation**
5. Explorer les résultats : frontière efficiente, poids optimaux, évolution du portefeuille

---

## 🛠️ Stack technique

| Outil | Rôle |
|---|---|
| `Python 3.11+` | Langage principal |
| `yfinance` | Données boursières Yahoo Finance |
| `numpy` | Calculs matriciels (Σ, μ) |
| `scipy` | Optimisation SLSQP |
| `streamlit` | Interface web |
| `plotly` | Graphiques interactifs |
| `pandas` | Manipulation des données |

---

## 📚 Références

- Markowitz, H. (1952). *Portfolio Selection*. Journal of Finance, 7(1), 77–91.
- Sharpe, W. F. (1966). *Mutual Fund Performance*. Journal of Business, 39(1), 119–138.

---

## 👤 Auteur

**LACHKAR Kiane** — CY Tech  
Encadrants : Bruno Iksil · Julien Savry  
Prog Finance 2026
