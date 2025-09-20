#Moussa Mballo
#Mini Project 1
#INF601_A_Advanced Programming with Python


#(5/5 points) Proper import of packages used.
import matplotlib.pyplot as plt
import numpy as np
import yfinance as yf
#(20/20 points) Using an API of your choice
#  (yfinance works), collect the closing price of 5 of your favorite stock tickers for the last 10 trading days.
tickers = ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'TSLA']
data = yf.download(tickers, period='10d', interval='1d')['Close'] #sept 08-19
#(10/10 points) Store this information in a list that you will convert to an array in NumPy.
closing_prices = data.values
#(10/10 points) Plot these 5 graphs. Feel free to add as much information to the graphs as you like exploring the documentation for matplotlib.
#  At minimum it just needs to show 10 data points
plt.figure(figsize=(14, 7))
for i, ticker in enumerate(tickers):
    plt.subplot(2, 3, i + 1)
    plt.plot(closing_prices[:, i], marker='o')
    plt.title(ticker)
    plt.xlabel('Days')
    plt.ylabel('Closing Price')
    plt.xticks(ticks=np.arange(10), labels=data.index.date, rotation=45)
plt.tight_layout()
plt.show()
#(10/10 points) Save these graphs in a folder called charts as PNG files.
