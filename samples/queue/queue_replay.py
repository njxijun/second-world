"""Offline fictional pilot. Python 3.8+. Run python3 queue_replay.py"""
import json
from pathlib import Path

def parse(raw):
    rows = json.loads(raw)['tickets']
    if not isinstance(rows,list): raise ValueError()
    result = {}
    for item in rows:
        k,v = item['id'],item['status']
        if type(k) is not int or k in result or v not in ('open','blocked','closed'):
            raise ValueError()
        result[k] = v
    return result

def replay(initial, exports):
    good,failed = parse(initial),False
    for raw in exports:
        try:
            current = parse(raw)
        except (ValueError, KeyError, TypeError):
            yield 'alert' if not failed else 'still unavailable',[]
            failed = True
            continue
        changes = [k for k in sorted(current.keys() | good.keys()) if current.get(k)!=good.get(k)]
        event = 'recovered' if failed else 'ok'
        good,failed = current,False
        yield event,changes

def sample(time,status,extra=False):
    rows=[dict(id=17,status=status)]
    if extra: rows.append(dict(id=18,status='open'))
    return json.dumps(dict(exported=time,tickets=rows))

if __name__=='__main__':
    initial=sample('08:00','open')
    blocked=sample('08:10','blocked')
    exports=[sample('08:05','open'),blocked,blocked,'{',sample('08:25','blocked',True)]
    results=list(replay(initial,exports))
    assert results==[('ok',[]),('ok',[17]),('ok',[]),('alert',[]),('recovered',[18])]
    assert list(replay(initial,['{','{',initial]))==[('alert',[]),('still unavailable',[]),('recovered',[])]
    assert list(replay(initial,['{"tickets":[]}']))==[('ok',[17])]
    assert list(replay(initial,['{"tickets":[{"id":17,"status":"open"},{"id":17,"status":"closed"}]}']))==[('alert',[])]
    before=[]
    for index, raw in enumerate(exports,1):
        try: parse(raw)
        except (ValueError,KeyError,TypeError): continue
        before.append(index)
    after=[i for i,(_,ids) in enumerate(results,1) if ids]
    assert before==[1,2,3,5] and after==[2,5]
    print('Review runs before:',before,'after:',after)
    print('PASS | 4 replay tests | no network or model calls')
    for i,(state,ids) in enumerate(results,1):
        print(i,state,'review '+str(ids) if ids else 'skip review')
