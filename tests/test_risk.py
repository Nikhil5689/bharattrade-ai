from backend.risk import Proposal,evaluate
def p(**kw):
 d=dict(symbol='RELIANCE',side='BUY',product='CNC',entry=1000,stop=990,target=1020,cash=50000,fundamentals_pass=True);d.update(kw);return Proposal(**d)
def test_valid_paper():
 d=evaluate(p());assert d.paper_eligible and d.quantity>0 and d.planned_risk<=250
def test_fundamentals_required(): assert not evaluate(p(fundamentals_pass=False)).paper_eligible
def test_daily_lock(): assert not evaluate(p(daily_pnl=-500)).paper_eligible
def test_surveillance_blocks(): assert not evaluate(p(surveillance_flag=True)).paper_eligible
def test_rr_blocks(): assert not evaluate(p(target=1010)).paper_eligible
def test_intraday_supported(): assert evaluate(p(product='MIS')).paper_eligible
