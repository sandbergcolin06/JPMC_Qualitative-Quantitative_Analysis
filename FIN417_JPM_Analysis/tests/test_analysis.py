import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from utils import *
from sentiment import prepare_articles, topic

def test_market_data_and_risk():
    j,b=price_data(); p=aligned_prices(j,b); r=returns(p)
    assert ENTRY in p.index and END in p.index and len(p)>=40
    m,d=fit_market(r)
    assert np.isclose(d['systematic_share']+d['residual_share'],1)
    assert np.isclose(d['r_squared'],d['systematic_share'])
    assert np.isclose(d['annualized_volatility'],d['daily_volatility']*np.sqrt(252))
    assert len(returns(p.loc[ENTRY:END]))==len(p.loc[ENTRY:END])-1

def test_performance():
    p=pd.Series([100,110,88,100]); assert np.isclose(max_drawdown(p),-.2)
    assert np.isclose(cumulative(p).iloc[-1],0)
    assert np.isclose(SHARES*ENTRY_PRICE,94833.75)
    assert np.isclose(SHARES*(EXPORT_PRICE-ENTRY_PRICE)-COMMISSION,485.9)

def test_sentiment_and_rates():
    a=pd.read_csv(DATA/'curated_news.csv',parse_dates=['date']); assert a.date.between(ENTRY,END).all()
    assert not a.headline.duplicated().any() and a.url.str.startswith('https://').all()
    assert set(a.sentiment)<= {'positive','negative','neutral'}
    r=load_csv('economic_indicators.csv'); spread=(r.DGS10-r.DGS2).dropna(); assert np.allclose(spread,r.loc[spread.index,'T10Y2Y'],atol=.011)

def test_optional_news_filter(tmp_path):
    p=tmp_path/'news.csv'; p.write_text('date,ticker,headline\n2026-10-05,JPM,JPM reports earnings\n2026-10-05,JPM,JPM reports earnings\n2026-12-01,JPM,JPM later news\n2026-10-05,ABC,Other news\n')
    result=prepare_articles(p); assert len(result)==1 and topic(result.headline.iloc[0])=='Earnings'
