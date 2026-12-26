import json, os, time, sys, importlib, pkgutil, logging
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone, timedelta
import requests
import sources

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'web/public/data'
CACHE = ROOT / '.cache'
CACHE.mkdir(exist_ok=True)
(DATA/'digest').mkdir(parents=True, exist_ok=True)
sys.stdout.reconfigure(encoding='utf-8')
logging.basicConfig(level=logging.INFO, stream=sys.stdout, format='%(message)s')
env = ROOT/'.env'
if env.exists():
    for line in env.read_text('utf-8-sig').splitlines():
        if '=' in line and not line.startswith('#'):
            key, value = line.split('=',1)
            os.environ.setdefault(key.strip(), value.strip())


def read(path, default):
    try:
        return json.loads(path.read_text('utf-8'))
    except (ValueError, OSError):
        return default


def write(path, obj):
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding='utf-8')
    tmp.replace(path)


def get(url):
    response = requests.get(url, timeout=8, headers={'User-Agent':'NewsRadar/1.0 RSS reader'})
    response.raise_for_status()
    return response


def collect(key):
    versions = {'kuaishou':'-v5','xiaohongshu':'-v5','juejin':'-v3','xueqiu':'-v2','jiemian':'-v2'}
    path = CACHE/(key+versions.get(key,'')+'.json')
    state = read(path,{})
    fallback = state.get('board') or previous.get(key) or seed.get(key)
    now = time.time()
    try:
        module = importlib.import_module('sources.'+key)
        if state.get('next',0) > now and state.get('board'):
            return dict(fallback,status='fallback' if state.get('errors') else 'cached')
        result = module.fetch(get)
        records, updated = result[:2] if isinstance(result, tuple) else (result, stamp)
        rows = [r for r in records if r][:15]
        if not rows:
            raise ValueError('empty feed')
        if key in ('xiaohongshu','xueqiu') and fallback:
            if datetime.fromisoformat(updated) < datetime.fromisoformat(fallback['updated_at']):
                raise ValueError('older than saved ranking')
        board = dict(key=key,name=module.NAME,updated_at=updated,status='live',items=rows)
        if key in ('juejin','kuaishou'):
            board['origin'] = 'hub' if isinstance(result,tuple) else 'direct'
        if isinstance(result,tuple) and len(result)==3:
            board['origin']=result[2]
        write(path,dict(board=board,next=now+900))
        return board
    except Exception as exc:
        logging.warning('%s %s',key,exc)
        n = state.get('errors',0)+1
        write(path,dict(errors=n,next=now+min(21600,300*2**min(n,7)),board=fallback))
        return dict(fallback,status='fallback') if fallback else None


if __name__ == '__main__':
    stamp = datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds')
    previous = {b['key']:b for b in read(DATA/'hot.json',{}).get('boards',[])}
    seed = read(ROOT/'pipeline/seed.json',{})
    keys = [m.name for m in pkgutil.iter_modules(sources.__path__)
            if m.name not in os.getenv('DISABLED_SOURCES','').split(',')]
    with ThreadPoolExecutor(6) as pool:
        boards = list(filter(None,pool.map(collect,keys)))
    if not boards:
        sys.exit('No enabled feeds with data')
    for b in boards:
        print(b['name'],b['status'],len(b['items']))
    write(DATA/'hot.json',dict(updated_at=stamp,boards=boards))
    if '--hot' not in sys.argv or not (DATA/'digest/latest.json').exists():
        from ai_editor import publish
        publish(boards,stamp,DATA,read,write)

