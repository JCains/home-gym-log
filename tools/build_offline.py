"""Build the offline (GitHub Pages) copy of Home gym log from the claude.ai artifact's page.

Usage: python3 tools/build_offline.py path/to/artifact/index.html
Writes index.html in the repository root. The artifact page is the source of truth;
run this after every change to it, then commit and push.
"""
import sys, re, pathlib
src = pathlib.Path(sys.argv[1]).read_text()
root = pathlib.Path(__file__).resolve().parent.parent

head = '''<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="icon" href="icon-192.png">
<meta name="theme-color" content="#1f47d6">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Gym log">
<meta name="robots" content="noindex">
'''
out = re.sub(r'<meta name="claude:search"[^>]*>\n?', '', src)
assert '<title>Home gym log</title>' in out
out = out.replace('<title>Home gym log</title>\n', '<title>Home gym log</title>\n' + head, 1)

old = "local:'Your logs are saved in this browser only. Use Copy backup on the Week plan tab now and then.'"
assert old in out
out = out.replace(old, "local:'Works offline. Your logs are saved on this device only, so use Copy backup on the Week plan tab now and then.'")

sw = "\nif('serviceWorker' in navigator)addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}));\n</script>\n</body>"
i = out.rindex('</script>\n</body>')
out = out[:i] + sw.lstrip('\n').replace('</script>\n</body>', '') + '</script>\n</body>' + out[i + len('</script>\n</body>'):]
(root / 'index.html').write_text(out)
print('wrote', root / 'index.html')
