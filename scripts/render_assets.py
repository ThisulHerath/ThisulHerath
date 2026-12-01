"""Browser QA, still-image editions and optimized GIF animation alternatives.

Install scripts/requirements-preview.txt first. Uses local Chrome when present,
otherwise Playwright Chromium (python -m playwright install chromium).
"""
from pathlib import Path
from io import BytesIO
import argparse
from PIL import Image
from playwright.sync_api import sync_playwright
from north_pole import ROOT


def main(gifs=True):
    static=ROOT/'assets/static';static.mkdir(exist_ok=True,parents=True)
    chrome=Path(r'C:\Program Files\Google\Chrome\Application\chrome.exe')
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=str(chrome) if chrome.exists() else None,headless=True)
        page=browser.new_page(viewport={'width':1200,'height':800},device_scale_factor=1)
        selected=[]
        for folder in ['christmas','projects','characters','stats']:
            selected += list((ROOT/'assets'/folder).glob('*.svg'))
        for src in selected:
            page.goto(src.as_uri())
            page.evaluate('''() => {document.querySelectorAll('svg style').forEach(s=>s.textContent+='*{animation-play-state:paused!important}');for(const a of document.getAnimations()){a.pause();a.currentTime=2000}}''')
            page.locator('svg').screenshot(path=str(static/(src.stem+'.png')))
        if gifs:
            for name,folder,seconds in [('hero','christmas',32),('hero-day','christmas',32),('crew','christmas',12),('crew-day','christmas',12)]:
                page.goto((ROOT/'assets'/folder/(name+'.svg')).as_uri())
                frames=[]
                for i in range(seconds*3):
                    page.evaluate('(ms)=>{for(const a of document.getAnimations()){a.pause();a.currentTime=ms}}',i*1000/3)
                    frame=Image.open(BytesIO(page.locator('svg').screenshot())).convert('RGB')
                    frame=frame.resize((720,round(frame.height*720/frame.width)),Image.Resampling.LANCZOS)
                    frames.append(frame)
                # One shared palette avoids flicker between frames.
                palette=frames[0].quantize(colors=128)
                # Blend the final second back to frame zero for a soft loop seam.
                for j in range(3):
                    frames[-3+j]=Image.blend(frames[-3+j],frames[0],(j+1)/3)
                indexed=[f.quantize(palette=palette,dither=Image.Dither.NONE) for f in frames]
                dest=ROOT/'assets'/('characters' if name.startswith('crew') else 'christmas')/(name+'.gif')
                indexed[0].save(dest,save_all=True,append_images=indexed[1:],duration=[330,330,340]*(seconds),loop=0,optimize=True,disposal=1)
                print(dest.relative_to(ROOT),dest.stat().st_size,'bytes')
        browser.close()
    print('Rendered',len(selected),'still images.')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--stills-only',action='store_true')
    main(not p.parse_args().stills_only)
