from pathlib import Path
import base64
import hashlib
import re
p=Path(__file__).parent/'web'
h=(p/'index.html').read_text().replace('<link rel="stylesheet" href="style.css">','<style>'+ (p/'style.css').read_text()+'</style>')
for f in ['solar.js','core.js','app.js','uncertainty.js']: h=h.replace(f'<script src="{f}"></script>','<script>'+ (p/f).read_text()+'</script>')

# The single-file release keeps inline scripts usable without permitting arbitrary inline code.
hashes = ['\'sha256-' + base64.b64encode(hashlib.sha256(script.encode('utf-8')).digest()).decode('ascii') + '\'' for script in re.findall(r'<script>(.*?)</script>', h, flags=re.S)]
h = h.replace("script-src 'self'", "script-src 'self' " + ' '.join(hashes), 1)

(p.parent/'RoomClimate.html').write_text(h)

(p.parent/'index.html').write_text(h)
