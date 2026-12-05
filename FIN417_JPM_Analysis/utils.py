"""Shared I/O and financial calculations (all returns are decimal fractions)."""
from config import *
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import statsmodels.api as sm

plt.rcParams.update({'figure.dpi':110,'savefig.dpi':300,'font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.alpha':.2,'axes.titleweight':'bold','figure.facecolor':'white','axes.facecolor':'white'})
BROWN, GOLD, BLUE, GREEN, RED, GRAY = '#674329','#B58B48','#315E7A','#28765B','#A74545','#A5A5A5'

def load_csv(name, date='Date'):
    df = pd.read_csv(DATA/name, parse_dates=[date]).set_index(date).sort_index()
    if df.index.has_duplicates: raise ValueError(f'Duplicate dates: {name}')
    return df.loc[:END]

def price_data():
    j=load_csv('jpm_prices.csv').loc[START:END]
    b=load_csv('sp500_prices.csv').loc[START:END]
    for x, cols in [(j,['Close','Adj Close','Volume']),(b,['Close'])]:
        if x.empty or x.index[-1]!=END or ENTRY not in x.index: raise ValueError('Missing entry or endpoint')
        if x[cols].isna().any().any() or (x[cols]<=0).any().any(): raise ValueError('Missing or nonpositive market observations')
    return j,b

def save(fig, name):
    fig.tight_layout(); fig.savefig(FIG/f'{name}.png',bbox_inches='tight',facecolor='white'); plt.show(); plt.close(fig)

def time_axis(ax):
    ax.xaxis.set_major_locator(mdates.AutoDateLocator(minticks=4,maxticks=8)); ax.xaxis.set_major_formatter(mdates.ConciseDateFormatter(ax.xaxis.get_major_locator()))

def hold_shade(ax):
    ax.axvspan(ENTRY, END, color=GOLD, alpha=.12, label='Competition period')

def export(df,name):
    df.to_csv(TABLE/f'{name}.csv',float_format='%.8g')
    return df

def aligned_prices(j,b):
    # Price-return comparison uses like-for-like closes; total-return JPM is separate.
    return pd.concat([j.Close.rename('JPM'), b.Close.rename('SP500')],axis=1,join='inner').dropna()

def returns(prices):
    return prices.pct_change(fill_method=None).dropna()

def fit_market(r):
    if len(r)<10 or r.SP500.var()==0: raise ValueError('Insufficient return variation/sample')
    model=sm.OLS(r.JPM,sm.add_constant(r.SP500)).fit()
    total=r.JPM.var(ddof=1); systematic=model.params['SP500']**2*r.SP500.var(ddof=1); residual=model.resid.var(ddof=1)
    assert np.isclose(total,systematic+residual)
    return model, {'observations':len(r),'first_return':r.index[0].date().isoformat(),'last_return':r.index[-1].date().isoformat(),'daily_mean':r.JPM.mean(),'annualized_arithmetic_mean':252*r.JPM.mean(),'daily_volatility':r.JPM.std(ddof=1),'annualized_volatility':r.JPM.std(ddof=1)*np.sqrt(252),'alpha_daily':model.params['const'],'beta':model.params['SP500'],'r_squared':model.rsquared,'total_variance':total,'systematic_variance':systematic,'residual_variance':residual,'residual_daily_volatility':np.sqrt(residual),'systematic_share':systematic/total,'residual_share':residual/total}

def cumulative(prices):
    return prices/prices.iloc[0]-1

def max_drawdown(prices):
    return (prices/prices.cummax()-1).min()
