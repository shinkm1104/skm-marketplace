"""Wrap a note body into a full page.

python make_page.py body.html out/index.html --title "3단계 DQN 노트" --search "2~4문장 설명" [--header "#0a5cff"]

The body holds <header>, <nav>, <div class="route"> with <section>s, and <footer> (see assets/example-body.html).
Every <pre> gets a Copy button. Images are referenced by relative path (img/x.jpg) and published as files next to it.
"""
import argparse
import html
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"

ap = argparse.ArgumentParser()
ap.add_argument("body")
ap.add_argument("out")
ap.add_argument("--title", required=True)
ap.add_argument("--search", required=True, help="claude:search meta: 2~4 plain sentences, under 600 chars")
ap.add_argument("--header", default="var(--blue)", help="header band colour: var(--blue) var(--red) var(--green) #14171c ...")
a = ap.parse_args()

style = (ASSETS / "style.css").read_text(encoding="utf-8")
body = Path(a.body).read_text(encoding="utf-8")
page = f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(a.title)}</title>
<meta name="claude:search" content="{html.escape(a.search)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;600;800&display=swap" rel="stylesheet">
<link href="https://cdn.jsdelivr.net/npm/pretendard@1.3.9/dist/web/static/pretendard.min.css" rel="stylesheet">
<style>
{style}
header{{background:{a.header}}}
</style>
</head>
<body>
{body}
<script>
{{
for(const pre of document.querySelectorAll('pre')){{
 const w=document.createElement('div');w.className='code';pre.before(w);w.append(pre);
 const b=document.createElement('button');b.type='button';b.textContent='Copy';w.append(b);
 b.addEventListener('click',async()=>{{try{{await navigator.clipboard.writeText(pre.textContent);b.textContent='복사됨'}}catch(e){{b.textContent='복사 안 됨'}}setTimeout(()=>b.textContent='Copy',1500)}});
}}
}}
</script>
</body>
</html>
"""
out = Path(a.out)
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(page, encoding="utf-8")
print(out)
