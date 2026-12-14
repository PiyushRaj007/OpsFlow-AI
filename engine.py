import math

def plan(rows):
    result=[]
    for r in rows:
        stock=float(r['stock']); daily=float(r['daily_usage']); lead=float(r['lead_days']); safety=float(r['safety_stock']); incoming=float(r.get('incoming',0)); pack=float(r['pack_size'])
        if not all(math.isfinite(x) and x>=0 for x in (stock,daily,lead,safety,incoming,pack)) or pack==0: raise ValueError('Invalid inventory values')
        point=daily*lead+safety; position=stock+incoming
        qty=math.ceil(max(0,daily*(lead+7)+safety-position)/pack)*pack if position<=point else 0
        result.append({**r,'reorder_point':point,'position':position,'reorder_qty':qty,'status':'REORDER' if qty else 'OK'})
    return result
