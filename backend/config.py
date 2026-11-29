from pydantic_settings import BaseSettings, SettingsConfigDict
class Settings(BaseSettings):
    model_config=SettingsConfigDict(env_file='.env',extra='ignore')
    app_env:str='development'; trading_mode:str='PAPER'; initial_capital_inr:float=50000
    max_risk_per_trade_inr:float=250; daily_loss_limit_inr:float=500; weekly_loss_limit_inr:float=1250
    cash_reserve_inr:float=10000; max_open_positions:int=2; min_reward_risk:float=2.0
    min_stock_price_inr:float=20; max_stock_price_inr:float=3000
settings=Settings()
