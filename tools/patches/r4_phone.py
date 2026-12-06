import json
from pathlib import Path
p = Path('/workspace/duhoccungcon/site/src/content/articles/vi--khoa-hoc-kinh-doanh-va-phat-trien-chuyen-mon.json')
d = json.loads(p.read_text())
o = '<strong>WhatsApp / Zalo / Viber:</strong> +1-657-263-6754 | +1-714-251-3679 | +84-093-855-3499'
assert o in d['body']
d['body'] = d['body'].replace(o, '<strong>Office:</strong> +1 (470) 760-6398 | <strong>WhatsApp / Zalo / Viber:</strong> +1 (470) 760-6398 | +1 (657) 263-6754')
p.write_text(json.dumps(d, ensure_ascii=False, indent=1)); print('ok')
