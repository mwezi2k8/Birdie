"""Regenerate README's bill of materials from BOM.csv. Python 3.9+, standard library."""
import argparse,csv,io
from decimal import Decimal as D
from pathlib import Path
root=Path(__file__).resolve().parents[1]
source=root/'BOM.csv'
page=root/'README.md'
start,end='<!-- BOM START -->','<!-- BOM END -->'
def amount(x):return f'{x:.2f}'
def money(x):return f'{x:,.2f}'
def run(check):
    with source.open(encoding='utf-8-sig',newline='') as f:
        reader=csv.reader(f)
        head=next(reader)
        rows=[r for r in reader if r and r[0]!='Summary']
    out=[]
    groups=list(dict.fromkeys(row[0] for row in rows))
    totals={}
    pending=set()
    vendors=set()
    shipping=set()
    for group in groups:
        out.extend(['### '+group,'','| Item | Need | Order | Unit ₹ | Line ₹ | Source | Details |','| --- | --- | --- | ---: | ---: | --- | --- |'])
        totals[group]=D(0)
        for row in rows:
            if row[0]!=group: continue
            _,item,need,qty,pack,price,_,vendor,url,note,spec=row
            if any('|' in x or '\n' in x for x in row): raise ValueError(item)
            if price:
                if D(price)<0 or D(qty)<=0: raise ValueError(item)
                row[5]=amount(D(price))
                extended=D(row[5])*D(qty)
                row[6]=amount(extended)
                totals[group]+=extended
                a,b=money(D(row[5])),money(extended)
            else:
                a=b='—'
                row[6]=''
                pending.add(group)
            if group=='Shipping':
                if vendor in shipping: raise ValueError('Duplicate shipping row '+vendor)
                shipping.add(vendor)
            elif url: vendors.add(vendor)
            link=f'[{vendor}]({url})' if url else vendor
            if spec:note+=f' [Specs]({spec})'
            out.append(f'| {item} | {need} | {qty} × {pack} | {a} | {b} | {link} | {note} |')
        out.append('')
    if vendors!=shipping:raise ValueError('Reconcile shipping vendors '+str(vendors^shipping))
    out+=['### Budget summary','','| Scope | INR | Basis |','| --- | ---: | --- |']
    def summary(label,val,note):
        rows.append(['Summary',label,'','','','',amount(val) if val is not None else '','','',note,''])
        value=money(val) if val is not None else 'Open'
        out.append(f'| **{label}** | **{value}** | {note} |')
    for key,val in totals.items():
        summary(key,val,'Published rates only' if key=='Shipping' else 'Priced rows only')
    items=sum(totals.values())-totals['Shipping']
    summary('Priced items',items,'All groups before freight')
    summary('Priced items plus known rates',sum(totals.values()),'Excludes blank amounts and unquoted charges')
    summary('Delivered cost',None if pending else sum(totals.values()),'Open until all missing prices and delivery charges are confirmed.' if pending else 'Based on entered costs.')
    table='\n'.join(out)
    old=page.read_text(encoding='utf8')
    front,rest=old.split(start)
    _,back=rest.split(end)
    new=front+start+'\n\n'+table+'\n\n'+end+back
    buf=io.StringIO(newline='')
    csv.writer(buf).writerows([head]+rows)
    raw=buf.getvalue().encode('utf-8-sig')
    if check:
        if source.read_bytes()!=raw or old!=new:raise SystemExit('Run python tools/sync_bom.py')
    else:
        source.write_bytes(raw)
        page.write_text(new,encoding='utf8')
    print('Matched',len(rows),'rows and',len(shipping),'sellers.')
if __name__=='__main__':
    args=argparse.ArgumentParser(description=__doc__)
    args.add_argument('--check',action='store_true')
    run(args.parse_args().check)
