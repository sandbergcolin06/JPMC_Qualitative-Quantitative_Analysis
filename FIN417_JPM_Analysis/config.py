from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'data'
FIG = ROOT / 'outputs' / 'figures'
TABLE = ROOT / 'outputs' / 'tables'
for folder in (DATA, FIG, TABLE): folder.mkdir(parents=True, exist_ok=True)
START = pd.Timestamp('2025-12-01')
ENTRY = pd.Timestamp('2026-10-05')
END = pd.Timestamp('2026-11-30')
SHARES, ENTRY_PRICE, ACCOUNT_CASH, COMMISSION, EXPORT_PRICE = 285, 332.75, 100000., 10., 334.49
