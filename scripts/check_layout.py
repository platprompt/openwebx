"""Measure visible text against overlapping foreground elements in the demo gallery."""
import argparse
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1] / 'docs' / 'demos'
MEASURE = """async () => {
  await document.fonts.ready;
  await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)));
  const issues = new Set(), tree = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const overlap = (a,b) => a.right > b.left+2 && a.left < b.right-2 && a.bottom > b.top+2 && a.top < b.bottom-2;
  const pictures = [...document.querySelectorAll('img,video,canvas')].map(img=>[img,img.getBoundingClientRect()]);
  const range = document.createRange();
  if (document.documentElement.scrollWidth > innerWidth+1) issues.add('overflow ' + document.documentElement.scrollWidth);
  for(let node; node=tree.nextNode();){
    const el=node.parentElement, text=node.textContent.trim();
    if (!text || el.closest('script,style,svg,option,[aria-hidden=true]') || !el.checkVisibility({opacityProperty:true,visibilityProperty:true})) continue;
    range.selectNodeContents(node);
    for (const rect of range.getClientRects()){
      if(rect.width<5 || rect.height<6) continue;
      for(const [img,box] of pictures){
        if (!overlap(rect,box) || !img.checkVisibility({opacityProperty:true,visibilityProperty:true})) continue;
        const x=(Math.max(rect.left,box.left)+Math.min(rect.right,box.right))/2;
        const y=(Math.max(rect.top,box.top)+Math.min(rect.bottom,box.bottom))/2;
        const before=scrollY;
        if (y<0 || y>=innerHeight) window.scrollTo({top:y+before-innerHeight/2,behavior:'instant'});
        const hits=document.elementsFromPoint(x,y+before-scrollY);
        window.scrollTo({top:before,behavior:'instant'});
        if(!hits.includes(img) || hits.indexOf(el)<hits.indexOf(img)) continue;
        issues.add(text.slice(0,30)+' / '+(img.getAttribute('alt')||img.className||img.tagName).slice(0,36));
      }
    }
  }
  for(const link of document.querySelectorAll('.catalog a')){
    const next=link.closest('.catalog').querySelectorAll('img');
    const meta=link.querySelector('small');
    if(!meta) continue;
    for(const pic of next){
    if(link.contains(pic) || !(link.compareDocumentPosition(pic)&4)) continue;
    const a=meta.getBoundingClientRect(),b=pic.getBoundingClientRect();
    if(b.left<a.right && b.right>a.left && b.top>a.top-32 && b.top-a.bottom<12) issues.add('caption gap '+link.innerText);
    }
  }
  return [...issues];
}"""

def audit(names, widths, live):
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel=os.environ.get("BROWSER_CHANNEL"))
        page = browser.new_page(reduced_motion="reduce")
        page.set_default_timeout(20000)
        page.route('**/*', lambda r: r.continue_() if r.request.url.startswith(('file:', 'data:', 'https://platprompt.github.io/')) else r.abort())
        page.on('pageerror', lambda e: print('ERROR',page.url,str(e)[:100],flush=True))
        failures = total = 0
        for name in names:
            base = f'https://platprompt.github.io/openwebx/demos/{name}/' if live else (ROOT/name/'index.html').as_uri()
            page.goto(base, wait_until='domcontentloaded')
            routes = page.evaluate("""() => [...new Set([...document.querySelectorAll('a[href^=\"#\"]')]
              .filter(a=>a.getAttribute('href')?.startsWith('#') && a.hash && !document.getElementById(a.hash.slice(1)))
              .map(a=>a.hash))]""")
            for route in ['']+routes:
                if route:
                    page.evaluate('(h)=>location.hash=h',route)
                    page.wait_for_timeout(55)
                for width in widths:
                    page.set_viewport_size(dict(width=width,height=960))
                    issues = page.evaluate(MEASURE)
                    total += 1
                    if issues:
                        failures += 1
                        print(name,route,width,issues[:4],flush=True)
        browser.close()
    print(len(names),'documents',total,'views',failures,'flagged')
    return int(bool(failures))

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('names', nargs='*')
    parser.add_argument('--live', action='store_true')
    args = parser.parse_args()
    names = args.names or sorted(f.parent.relative_to(ROOT).as_posix() for f in ROOT.rglob('index.html'))
    raise SystemExit(audit(names,[1920,1280,841,768,390,320],args.live))
