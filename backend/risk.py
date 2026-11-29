from dataclasses import dataclass
from math import floor
from .config import settings
@dataclass(frozen=True)
class Proposal:
    symbol:str; side:str; product:str; entry:float; stop:float; target:float; cash:float
    daily_pnl:float=0; weekly_pnl:float=0; open_positions:int=0; liquid:bool=True; surveillance_flag:bool=False; fundamentals_pass:bool=False
@dataclass(frozen=True)
class Decision:
    paper_eligible:bool; quantity:int; planned_risk:float; reason:str
def evaluate(p:Proposal)->Decision:
    def no(reason): return Decision(False,0,0,reason)
    if settings.trading_mode!='PAPER': return no('Live mode disabled in starter')
    if p.side!='BUY' or p.product not in {'CNC','MIS'}: return no('Only BUY CNC/MIS proposals supported')
    if min(p.entry,p.stop,p.target)<=0: return no('Prices must be positive')
    if not settings.min_stock_price_inr<=p.entry<=settings.max_stock_price_inr: return no('Outside configured scanner price band')
    if p.stop>=p.entry or p.target<=p.entry: return no('Invalid long-entry stop or target')
    if p.daily_pnl<=-settings.daily_loss_limit_inr: return no('Daily loss lock reached')
    if p.weekly_pnl<=-settings.weekly_loss_limit_inr: return no('Weekly loss lock reached')
    if p.open_positions>=settings.max_open_positions: return no('Open-position cap reached')
    if not p.liquid: return no('Liquidity check failed')
    if p.surveillance_flag: return no('ASM/GSM or surveillance restriction')
    if not p.fundamentals_pass: return no('Fundamental checklist not passed')
    risk=p.entry-p.stop
    if (p.target-p.entry)/risk<settings.min_reward_risk: return no('Reward/risk below configured minimum')
    qty=min(floor(settings.max_risk_per_trade_inr/risk),floor(max(0,p.cash-settings.cash_reserve_inr)/p.entry))
    if qty<1: return no('Insufficient cash after reserve/risk sizing')
    return Decision(True,qty,qty*risk,'Eligible for paper simulation only; no broker order sent')
