from pathlib import Path
from playwright.sync_api import sync_playwright
import sys,base64,subprocess,time,os
def media(s):
    b=s.chromium.launch(executable_path=os.environ.get('CHROMIUM',str(Path('../../bench/chromium').resolve())),args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu'],timeout=20000)
    p=b.new_page(viewport={'width':1280,'height':840})
    p.set_default_timeout(4000)
    errs=[]
    p.on('pageerror',lambda e:errs.append(str(e)))
    p.goto(Path('../Through-Zero.html').resolve().as_uri())
    assert not errs,errs
    p.evaluate("""()=>{window.widths=[];const ft=CanvasRenderingContext2D.prototype.fillText; CanvasRenderingContext2D.prototype.fillText=function(s,x,y){const w=this.measureText(s).width;const a=this.textAlign=='left'?0:this.textAlign=='right'?1:0.5;if(x-w*a<10||x+w*(1-a)>1270)widths.push(s);ft.call(this,s,x,y)}}""")
    def frame(t):
        url=p.evaluate("t=>{window.render(t);return document.querySelector('canvas').toDataURL('image/jpeg',.96).split(',')[1]}",t)
        return base64.b64decode(url)
    if 'video' not in sys.argv:
        for i,t in enumerate([1,8,15,21,27,38,48,65,78,88,102,110,117,123,129,141,146,149,153,156,160]):
            Path(f'f{i:02d}.jpg').write_bytes(frame(t))
        for i in range(9):
            p.locator('select').select_option(str(i));assert p.evaluate('scene')==i
        p.locator('#toggle').click();p.wait_for_timeout(380);p.locator('#toggle').click()
        print(p.locator('time').text_content())
        p.evaluate('()=>{for(let j=0;j<1620;j++)window.render(j/10)}')
        print('overflow',p.evaluate('Array.from(new Set(widths))'))
    else:
        fps=24
        cmd=['ffmpeg','-y','-v','error','-threads','1','-f','image2pipe','-framerate',str(fps),'-vcodec','mjpeg','-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-threads','2','-movflags','+faststart','../Through-Zero.mp4']
        f=subprocess.Popen(cmd,stdin=subprocess.PIPE)
        start=time.monotonic()
        for i in range(162*fps):
            f.stdin.write(frame(i/fps))
            if i%240==0:print(i/fps,round(time.monotonic()-start,1),flush=True)
        f.stdin.close();assert f.wait()==0
    assert not errs,errs
    b.close()
with sync_playwright() as s:media(s)
