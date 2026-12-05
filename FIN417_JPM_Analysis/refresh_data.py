"""Optional network refresh. Default notebooks use committed snapshots, not live APIs."""
import argparse
from io import StringIO
import requests
from config import *

def prices():
    import yfinance as yf
    result=[]
    for ticker, file, cols in [('JPM','jpm_prices.csv',['Close','Adj Close','Volume']),('^GSPC','sp500_prices.csv',['Close'])]:
        x=yf.download(ticker,start=START.date().isoformat(),end=(END+pd.Timedelta(days=1)).date().isoformat(),auto_adjust=False,progress=False,threads=False)
        if isinstance(x.columns,pd.MultiIndex): x.columns=x.columns.get_level_values(0)
        x=x[cols].dropna(); x.index=pd.to_datetime(x.index).tz_localize(None); x.index.name='Date'
        if len(x)<230 or x.index[-1]!=END or ENTRY not in x.index: raise RuntimeError(f'Incomplete download for {ticker}; committed snapshots preserved')
        result.append((file,x))
    for file,x in result: x.to_csv(DATA/file)

def macro():
    # Latest vintage; use dated releases for information actually available during competition.
    frames=[]
    for series in ['DFF','DGS2','DGS10','T10Y2Y','CPIAUCSL','UNRATE']:
        r=requests.get('https://fred.stlouisfed.org/graph/fredgraph.csv',params={'id':series,'cosd':(START-pd.DateOffset(years=1)).date().isoformat(),'coed':END.date().isoformat()},timeout=30); r.raise_for_status()
        x=pd.read_csv(StringIO(r.text),na_values=['.']); x=x.rename(columns={x.columns[0]:'Date'}); x.Date=pd.to_datetime(x.Date); x=x.set_index('Date')
        if series not in x or x[series].dropna().empty: raise RuntimeError(f'Missing FRED data: {series}')
        frames.append(x[[series]])
    x=pd.concat(frames,axis=1).sort_index(); x['CPI_MoM_pct']=x.CPIAUCSL.dropna().pct_change(fill_method=None)*100; x['CPI_YoY_pct']=x.CPIAUCSL.dropna().pct_change(12,fill_method=None)*100
    x.loc[START:END].to_csv(DATA/'economic_indicators.csv',index_label='Date')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('dataset',choices=['prices','macro','all']); a=p.parse_args()
    if a.dataset in ('prices','all'): prices()
    if a.dataset in ('macro','all'): macro()
    print('Refresh finished. Review source changes before committing new outputs.')
