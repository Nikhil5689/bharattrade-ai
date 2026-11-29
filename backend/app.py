from pathlib import Path
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel,Field
from .config import settings
from .risk import Proposal,evaluate
ROOT=Path(__file__).resolve().parents[1]
app=FastAPI(title='BharatTrade AI',version='0.1.0',description='Paper-first Indian cash-equity research and risk API')
app.mount('/static',StaticFiles(directory=ROOT/'dashboard'),name='static')
class TradeIn(BaseModel):
 symbol:str=Field(min_length=1,max_length=30); side:str='BUY'; product:str='CNC'
 entry:float=Field(gt=0); stop:float=Field(gt=0); target:float=Field(gt=0); cash:float=Field(ge=0)
 daily_pnl:float=0; weekly_pnl:float=0; open_positions:int=0; liquid:bool=True; surveillance_flag:bool=False; fundamentals_pass:bool=False
@app.get('/')
def home(): return FileResponse(ROOT/'dashboard'/'index.html')
@app.get('/health')
def health(): return {'status':'ok','mode':settings.trading_mode,'broker_connected':False,'live_orders_enabled':False}
@app.get('/config')
def config(): return {'capital_inr':settings.initial_capital_inr,'risk_per_trade_inr':settings.max_risk_per_trade_inr,'daily_loss_limit_inr':settings.daily_loss_limit_inr,'weekly_loss_limit_inr':settings.weekly_loss_limit_inr,'cash_reserve_inr':settings.cash_reserve_inr,'max_open_positions':settings.max_open_positions,'products':['CNC','MIS'],'mode':settings.trading_mode}
@app.post('/risk/evaluate')
def risk_check(x:TradeIn):
 d=evaluate(Proposal(**x.model_dump()))
 return {'symbol':x.symbol.upper(),'paper_eligible':d.paper_eligible,'quantity':d.quantity,'planned_risk_inr':d.planned_risk,'reason':d.reason,'live_order_sent':False}
