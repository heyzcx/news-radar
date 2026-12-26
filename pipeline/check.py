from pathlib import Path
import json
import xml.etree.ElementTree as ET

data = Path(__file__).resolve().parents[1]/'web/public/data'
docs = {}
for path in data.rglob('*.json'):
    docs[path.stem] = json.loads(path.read_text(encoding='utf-8'))
    assert docs[path.stem], path
for board in docs['hot']['boards']:
    assert board['items']
    for item in board['items']:
        assert set('id title url source category hot_score published_at summary_raw'.split()) <= item.keys()
        assert item['url'].startswith(('http://','https://'))
for day in docs['index']:
    assert docs[day]['items'] and docs[day]['intro']
    for row in docs[day]['items']:
        assert row['en'] and row['zh'] and row['tags'] and 1 <= row['score'] <= 10
assert docs['latest'] == docs[docs['index'][0]]
assert len(ET.parse(data/'rss.xml').findall('channel/item')) == len(docs['latest']['items'])
print('PASS',len(docs),'JSON + RSS')

