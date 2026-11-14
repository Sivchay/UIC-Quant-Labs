#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd 
import yfinance as yf


# In[2]:


class Tickers:
    # Initializing class with a list of tickers 
    def __init__(self, ticker_L): 
        self.ticks  = ticker_L 
        self.dfs  = None 

    
    def CsvDownload(self, start=None, end=None): 
        if start: 
            #If dates are passed, download using the dates 
            df  = yf.download(self.ticks, group_by="Ticker", start=start, end=end, interval="1d") 

        else: 
            #If no dates are passed, download past two years
            df  = yf.download(self.ticks, group_by="Ticker", period="2y")  

        # Turns multi-column dataframe into a dictionary of individual dataframes
        df  = df.stack(level=0).rename_axis(["Date", "Ticker"]).reset_index(level=1)
        dfs  = {ticker: group.copy() for ticker, group in df.groupby("Ticker")}
        for i in dfs:
            dfs[i]  = dfs[i].drop(columns=["Ticker"])
            dfs[i].columns  = dfs[i].columns.str.lower()
            dfs[i].columns.name  = None

        self.dfs  = [dfs[ticker] for ticker in self.ticks]
        
        return self.dfs, self.ticks


# In[ ]:




