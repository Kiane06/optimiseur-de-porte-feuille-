import yfinance as yf
import pandas as pd


def fetch_prices(tickers: list[str], start: str, end: str) -> pd.DataFrame:
    """
    Télécharge les prix de clôture ajustés depuis Yahoo Finance.

    Args:
        tickers : liste de symboles boursiers, ex: ["AAPL", "MSFT", "GOOGL"]
        start   : date de début au format "YYYY-MM-DD"
        end     : date de fin   au format "YYYY-MM-DD"

    Returns:
        DataFrame dont chaque colonne est un ticker et chaque ligne une date.
        Les lignes contenant des valeurs manquantes sont supprimées.
    """
    raw = yf.download(tickers, start=start, end=end, auto_adjust=True, progress=False)

    # yfinance renvoie un MultiIndex quand plusieurs tickers sont demandés
    if isinstance(raw.columns, pd.MultiIndex):
        prices = raw["Close"]
    else:
        # un seul ticker : la colonne s'appelle directement "Close"
        prices = raw[["Close"]]
        prices.columns = tickers

    prices = prices.dropna()
    return prices
