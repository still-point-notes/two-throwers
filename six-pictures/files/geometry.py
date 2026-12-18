from draw import *
def dim(x1,y1,x2,y2,w=1.7,c=G):
    a=M.atan2(y2-y1,x2-x1)
    line(x1,y1,x2,y2,c,w)
    for x,y in ((x1,y1),(x2,y2)):
        dx=6*M.sin(a);dy=6*M.cos(a)
        line(x-dx,y+dy,x+dx,y-dy,c,w)
def ar(x,y,theta,c,w=13):
    dx,dy=w*M.cos(theta),w*M.sin(theta)
    path(f'M{x} {y} l{-dx+dy*.44} {-dy-dx*.44} l{-dy*.88} {dx*.88} Z',c,c,1.5)
def formula(x,y,s,c=K,size=33):
    txt(x,y,s,size,c,'middle',500,MATH)
def geom():
    start(4,'The diagonal','EXACT    /    UNIT SQUARE','The diagonal divides one unit square into two halves. Four equal halves meet in the blue diamond. Its area is 2 and each of its sides is the same diagonal.',746)
    cap(274,196,'UNIT SQUARE',anc='middle');cap(856,196,'SQUARE ON THE DIAGONAL',anc='middle')
    rect(166,315,210,210,P,K,2.5);path('M166 315 H376 L166 525 Z',K,BB,2.5)
    line(166,525,376,315,B,5)
    dim(166,555,376,555);formula(271,592,'1',G,26)
    dim(135,315,135,525);formula(109,430,'1',G,26)
    formula(224,379,'½',B,32);formula(317,493,'½',G,32)
    out('<g transform="translate(271 420) rotate(-45)">');rect(-35,-23,70,45,P,'none',1,7);formula(0,10,'√2',B,30);out('</g>')
    line(460,420,539,420,K,2);ar(539,420,0,K,16)
    rect(646,210+10,420,420,'none',L,1.6)
    path('M646 430 L856 220 L1066 430 L856 640 Z',B,BB,3.2)
    line(856,220,856,640,G,1.5,'stroke-dasharray="6 6"');line(646,430,1066,430,G,1.5,'stroke-dasharray="6 6"')
    line(646,430,856,220,B,5)
    for x,y in [(786,360),(926,360),(786,500),(926,500)]:formula(x,y+11,'½',B,34)
    out('<g transform="translate(732 307) rotate(-45)">');formula(0,6,'√2',B,29);out('</g>')
    formula(271,704,'1 × 1 = 1');formula(856,704,'4 × ½ = 2',B);end('Diagonal')
    start(5,'One full turn','EXACT    /    UNIT DIAMETER','A marked point on the rim of a circle of diameter one traces the orange arc as the circle rolls without slipping. The distance between contacts is pi.',745)
    R=126;x0=600-M.pi*R;y0=509
    line(59,y0,1141,y0,K,2.4)
    for j,a in enumerate([0,M.pi,2*M.pi]):
        x=x0+R*a
        circle(x,y0-R,R,'none',B if j!=1 else '#7EA8C4',3)
        line(x,y0-R,x-R*M.sin(a),y0-R+R*M.cos(a),B,3)
        circle(x,y0-R,4,B)
        cap(x,206,['0','½ TURN','1 TURN'][j],anc='middle')
    dim(x0-148,y0,x0-148,y0-2*R)
    rect(x0-164,y0-R-20,32,40);formula(x0-148,y0-R+10,'1',G,26)
    def cycl(t):return (x0+R*(t-M.sin(t)),y0-R*(1-M.cos(t)))
    verts=[cycl(M.pi*i/250) for i in range(501)]
    path('M'+' L'.join(f'{n(x)} {n(y)}' for x,y in verts),O,'none',3.2)
    for t in [M.pi*.61,M.pi*1.39]:ar(*cycl(t),t/2-M.pi/2,O,13)
    line(x0,y0,1200-x0,y0,B,5)
    for t in (0,M.pi,2*M.pi):circle(*cycl(t),9,O,P,2)
    dim(x0,570,1200-x0,570);rect(570,548,60,46,P);formula(600,581,'π',B,37)
    formula(600,687,'π × 1 = π',B,36);end('One-turn')
    start(6,'Equal bands','EXACT    /    SPHERE AND CYLINDER','The side view of a sphere of radius r inside a cylinder, and the cylinder wall cut open to scale. Equal-height bands have equal area at any height. The two end caps are excluded.',746)
    # Equal metric scale in both diagrams. Unit radius 109 pixels.
    r=109;cx=201;cy=401;x=420;wi=2*M.pi*r;yt=cy-r;yb=cy+r
    cap(cx,203,'SPHERE',anc='middle');cap(x+wi/2,203,'CYLINDER WALL',anc='middle')
    rect(cx-r,yt,2*r,2*r,'none',G,1.7)
    out('<defs><clipPath id="ball"><circle cx="201" cy="401" r="109"/></clipPath></defs>')
    circle(cx,cy,r,'#e8f2f7')
    for j in range(10):
        y=yt+j*2*r/10;h=2*r/10
        fill=O if j in [2,3] else ('#dcebf4' if j%2 else '#f1f6f7')
        out('<g clip-path="url(#ball)">');rect(cx-r,y,2*r,h,fill);out('</g>');rect(x,y,wi,h,fill)
        if j>0 and j!=3:
            hw=M.sqrt(r*r-(cy-y)**2)
            line(cx-hw,y,cx+hw,y,'#92adbf',1);line(x,y,x+wi,y,'#92adbf',1)
    circle(cx,cy,r,'none',B,3)
    for j in (2,4):
        y=yt+j*2*r/10;hw=M.sqrt(r*r-(cy-y)**2)
        line(cx+hw,y,x,y,O,1.5,'stroke-dasharray="5 4"')
    dim(365,yt+.4*r,365,yt+.8*r,1.7,O)
    formula(383,cy-.4*r+9,'h',O,23)
    rect(x,yt,wi,2*r,'none',B,2.5)
    dim(x,yt-32,x+wi,yt-32);rect(x+wi/2-45,yt-50,90,40);formula(x+wi/2,yt-25,'2πr',G,25)
    dim(x+wi+28,yt,x+wi+28,yb);rect(x+wi+7,cy-17,43,37);formula(x+wi+28,cy+9,'2r',G,24)
    circle(cx,cy,4,K);line(cx,cy,cx+r,cy,K,2.4);formula(cx+r*.5,cy+26,'r',K,23)
    formula(cx,cy-.4*r+9,'2πrh','white',24);formula(x+wi*.5,cy-.4*r+9,'2πrh','white',24)
    formula(cx,611,'4πr²',B,36);formula(365,611,'=',K,39);formula(x+wi/2,611,'2πr × 2r',B,36)
    cap(cx,659,'SURFACE AREA',anc='middle');cap(x+wi/2,659,'SIDE AREA',anc='middle')
    end('Equal-bands')
if __name__=='__main__':geom()
