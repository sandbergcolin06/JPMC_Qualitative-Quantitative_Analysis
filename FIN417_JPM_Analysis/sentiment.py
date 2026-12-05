"""Optional FinBERT inference on dated professor news or a user-supplied CSV."""
import re
import pandas as pd
from config import *

def prepare_articles(path):
    x=pd.read_csv(path); x.columns=[c.strip().lower() for c in x.columns]
    aliases={'title':'headline','published_at':'date','published':'date','publication_date':'date','datetime':'date','published_date':'date','publishedat':'date','time_published':'date'}
    for a,b in aliases.items():
        if a in x and b not in x: x=x.rename(columns={a:b})
    if not {'date','headline'}.issubset(x.columns): raise ValueError('Need actual publication date and headline; week number alone is insufficient. See data/README.md.')
    x['date']=pd.to_datetime(x.date,errors='coerce',utc=True).dt.tz_localize(None).dt.normalize()
    x=x.dropna(subset=['date','headline']); x=x[x.date.between(ENTRY,END)].copy()
    match=x.headline.astype(str).str.contains(r'\b(?:JPMorgan|JP Morgan|J\.P\. Morgan|JPM|Chase)\b',case=False,regex=True)
    if 'ticker' in x: match |= x.ticker.astype(str).str.strip().str.upper().eq('JPM')
    if 'scope' in x: match |= x.scope.astype(str).str.lower().eq('industry')
    x=x[match].copy(); x['dedupe']=x.headline.str.lower().str.replace(r'\W+',' ',regex=True).str.strip(); x=x.drop_duplicates('dedupe').drop(columns='dedupe')
    if x.empty: raise ValueError('No relevant dated news in holding period.')
    return x

def finbert(x):
    from transformers import pipeline
    model=pipeline('text-classification',model='ProsusAI/finbert',tokenizer='ProsusAI/finbert',device=-1,top_k=None)
    predictions=model(x.headline.astype(str).tolist(),batch_size=16,truncation=True,max_length=512)
    out=x.copy(); probs=pd.DataFrame([{v['label'].lower():v['score'] for v in row} for row in predictions],index=out.index)
    out['sentiment']=probs.idxmax(axis=1)
    for label in ['positive','neutral','negative']: out[f'p_{label}']=probs[label]
    return out

def topic(text):
    for name,regex in [('Earnings',r'earnings|profit|revenue|quarter|expense'),('Monetary policy',r'fed\b|fomc|interest rate|inflation'),('Operational risk',r'fraud|outage|software|cyber|bug'),('Governance',r'chief financial officer|\bcfo\b|leadership'),('Credit and regulation',r'credit|loan loss|capital rule|regulat'),('Strategy',r'expan|invest|initiative|acqui|merger')]:
        if re.search(regex,str(text),re.I): return name
    return 'Other'
