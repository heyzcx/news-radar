import tempfile
from pathlib import Path
from unittest.mock import patch
import main
import ai_editor

with tempfile.TemporaryDirectory() as tmp:
    main.CACHE = Path(tmp)
    main.seed = main.read(main.ROOT/'pipeline/seed.json',{})
    main.previous = {}
    main.stamp = '2026-01-01T00:00:00+08:00'
    with patch('requests.get',side_effect=TimeoutError):
        boards = [main.collect(key) for key in main.seed]
        assert boards and all(b['status']=='fallback' and b['items'] for b in boards)
        assert main.collect('hn')['status']=='fallback'
    with patch.dict('os.environ',GEMINI_API_KEY='dummy'), patch('requests.post',side_effect=TimeoutError):
        rows = [ai_editor.rule(r,i) for r,i in ai_editor.unique(boards)]
        mode, intro, items = ai_editor.edit(rows)
        assert mode in ('rules','curated') and intro and items
        assert len({r['id'] for r in items})==len(items)
    print('PASS offline',len(boards),len(items))

