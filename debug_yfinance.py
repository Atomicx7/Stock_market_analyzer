import yfinance as yf
import pandas as pd

try:
    print("Downloading data for multiple tickers...")
    df1 = yf.download(tickers = 'AAPL', period='1d', interval='1d')
    df2 = yf.download(tickers = 'AMZN', period='1d', interval='1d')
    df3 = yf.download(tickers = 'GOOGL', period='1d', interval='1d')
    df4 = yf.download(tickers = 'UBER', period='1d', interval='1d')
    df5 = yf.download(tickers = 'TSLA', period='1d', interval='1d')
    df6 = yf.download(tickers = 'TWTR', period='1d', interval='1d')

    print("\nInserting Ticker columns...")
    df1.insert(0, "Ticker", "AAPL")
    df2.insert(0, "Ticker", "AMZN")
    df3.insert(0, "Ticker", "GOOGL")
    df4.insert(0, "Ticker", "UBER")
    df5.insert(0, "Ticker", "TSLA")
    df6.insert(0, "Ticker", "TWTR")

    print("\nConcatenating...")
    df = pd.concat([df1, df2, df3, df4, df5, df6], axis=0)
    
    print("\nResetting index...")
    df.reset_index(level=0, inplace=True)
    
    print("Final DataFrame Columns:", df.columns)
    print("Final DataFrame Shape:", df.shape)
    print("Number of columns:", len(df.columns))
    
    print("\nAttempting rename...")
    df.columns = ['Date', 'Ticker', 'Open', 'High', 'Low', 'Close', 'Adj_Close', 'Volume']
    print("Rename successful!")

except Exception as e:
    print("\nERROR:", e)
    if 'df' in locals():
        print("Current columns:", df.columns)
