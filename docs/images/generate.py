# Writes the SVGs next to this file. Needs fonttools and Cascadia Mono (text becomes outlines).
import os
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
out=os.path.dirname(os.path.abspath(__file__))
def font(w): return instantiateVariableFont(TTFont('C:/Windows/Fonts/CascadiaMono.ttf'),{'wght':w})
B,R=font(700),font(400)
def text(f,s,x,y,size,fill,track=0,anchor='start'):
    k=size/f['head'].unitsPerEm; gs=f.getGlyphSet(); cm=f.getBestCmap()
    w=sum(gs[cm[ord(c)]].width*k+track for c in s)-track
    if anchor=='middle': x-=w/2
    p=SVGPathPen(gs,ntos=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'))
    for c in s:
        g=gs[cm[ord(c)]]; g.draw(TransformPen(p,(k,0,0,-k,x,y))); x+=g.width*k+track
    return f'<path fill="{fill}" d="{p.getCommands()}"/>'
INK,MINT='#071a12','#3ddc84'
def r(x,y,w,h,rx,fill): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"/>'
def mark(c,k):
    # padlock whose body is a keyboard, on a 512 grid
    s=f'<path d="M166 250V188a90 90 0 0 1 180 0v62" fill="none" stroke="{c}" stroke-width="38"/>'
    s+=r(92,226,328,212,40,c)
    for j in range(2):
        for i in range(3): s+=r(122+i*94,256+j*56,80,40,12,k)
    return s+r(122,368,268,40,12,k)
def svg(n,w,h,title,body):
    open(f'{out}/{n}.svg','w',encoding='utf-8').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title}"><title>{title}</title>{body}</svg>\n')
T='Roste Keyboard'
svg('logo',512,512,T,r(0,0,512,512,112,INK)+mark(MINT,INK))
# transparent: keys are real holes, so it works on any background
hole='<mask id="m"><rect width="512" height="512" fill="#000"/>'+mark('#fff','#000')+'</mask>'
svg('logo-transparent',512,512,T,hole+'<rect width="512" height="512" fill="#1fae62" mask="url(#m)"/>')
b=r(0,0,1280,640,0,INK)
b+=f'<g transform="translate(26 22) scale(.42)">{mark(MINT,INK)}</g>'
b+=text(B,T,226,142,88,'#f2fbf6',-3)
b+=text(R,'Types everything. Sends nothing.',230,200,34,'#8fc7aa')
lit=set('ROSTE')
rows=[('QWERTYUIOPÅ',-24),('ASDFGHJKLØÆ',6),('ZXCVBNM',124)]
KW,P,H=104,118,104
def key(x,y,c,w=KW):
    on=c in lit
    return r(x,y+8,w,H,20,'#1c8a50' if on else '#04100b')+r(x,y,w,H,20,MINT if on else '#12382a')+(text(B,c,x+w/2,y+67,44,INK if on else '#6fa58a',0,'middle') if c else '')
for j,(row,x0) in enumerate(rows):
    y=272+j*124
    for i,c in enumerate(row): b+=key(x0+i*P+6,y,c)
    if j==1: b+=key(x0-P+6,y,'')
    if j==2: b+=key(-40,y,'',156)+key(x0+7*P+6,y,'',156)+key(x0+7*P+176,y,'',260)
svg('banner',1280,640,T+' - Types everything. Sends nothing.',b)
