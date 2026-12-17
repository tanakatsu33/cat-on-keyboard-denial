"""An original, deterministic Pillow picture-book illustration. No external assets."""
import argparse
import io
import math
from pathlib import Path
from PIL import Image, ImageDraw

SIZE = 960
S = 3
INK = '#26313e'
im = Image.new('RGB', (SIZE*S, SIZE*S), '#eee4d1')
d = ImageDraw.Draw(im)

def box(b):
    return tuple(round(v*S) for v in b)

def line(points, fill=INK, width=5):
    d.line([(round(x*S), round(y*S)) for x,y in points], fill=fill, width=round(width*S), joint='curve')

def ellipse(b, fill, outline=None, width=5):
    d.ellipse(box(b), fill, outline, round(width*S))

def rect(b, fill, radius=15, outline=None, width=5):
    d.rounded_rectangle(box(b), radius*S, fill, outline, width*S)

def poly(points, fill, outline=None, width=5):
    p = [(round(x*S),round(y*S)) for x,y in points]
    d.polygon(p, fill)
    if outline:
        d.line(p+[p[0]], outline, width*S, joint='curve')

def path(start, segments, fill=None, stroke=INK, width=5, close=False):
    pts=[start]
    p=start
    for a,b,c in segments:
        for i in range(1,31):
            t=i/30
            u=1-t
            pts.append((u**3*p[0]+3*u*u*t*a[0]+3*u*t*t*b[0]+t**3*c[0],
                        u**3*p[1]+3*u*u*t*a[1]+3*u*t*t*b[1]+t**3*c[1]))
        p=c
    if fill:
        poly(pts,fill)
    if stroke:
        line(pts+([pts[0]] if close else []),stroke,width)

# Quiet warm room and desk; no incidental objects compete with the gag.
ellipse((-170,-150,1090,840),'#e3dece')
rect((0,744,960,960),'#b57859',0)
line([(0,756),(960,756)],'#87583f',7)
# Monitor silhouette and luminous screen.
rect((37,69,846,598),'#ccc4b3',35)
rect((28,49,837,580),INK,31)
rect((48,69,817,550),'#467e85',19)
rect((61,82,804,535),'#102f40',12)
rect((77,99,786,514),'#184655',9)
# Hand-built letter-like keysmash: the only text-like marks in the picture.
# Each glyph is a little stroke drawing, so no font files are needed.
glyphs = [
    [[(0,9),(5,3),(15,3),(17,20),(8,23),(1,19),(3,13),(17,12)]],
    [[(16,3),(3,3),(1,10),(15,15),(15,22),(0,22)]],
    [[(16,0),(6,0),(6,26)],[(0,9),(14,9)]],
    [[(0,0),(0,23),(13,23),(17,16),(14,8),(0,8)]],
    [[(0,9),(0,24)],[(0,14),(9,6),(17,10),(17,24)]],
    [[(3,3),(3,23)],[(17,3),(17,23)],[(3,15),(17,9)]],
    [[(14,1),(14,24),(8,29),(1,25)]],
    [[(3,0),(3,23),(17,23)]],
    [[(6,5),(6,8)],[(6,19),(6,23),(2,28)]]
]
for row, count in enumerate((15,14,12,9)):
    for col in range(count):
        idx=(col*col*3+col*5+row*7+row*col)%len(glyphs)
        x=96+col*39
        y=123+row*72
        for stroke in glyphs[idx]:
            points=[(x+a*1.5,y+b*1.5) for a,b in stroke]
            line(points,'#287581',10)
            line(points,'#a0f5d8',4)
rect((97,433,115,475),'#c8ffdf',2)
# Stand visible behind keyboard.
poly([(365,580),(467,580),(489,688),(338,688)],'#444652',INK)
ellipse((282,667,548,700),'#444652',INK)
# Broad foreground keyboard, with unlabelled sculpted keycaps.
poly([(98,692),(826,692),(937,888),(884,932),(47,932),(23,891)],'#354250',INK,7)
poly([(98,682),(826,682),(927,883),(37,883)],'#8aabb1',INK,7)
for row in range(4):
    y=701+row*42
    left=97-row*12
    for col in range(13):
        x=left+col*(55+row*1.0)
        poly([(x,y),(x+43,y),(x+52,y+29),(x-4,y+29)],'#d8e5df',INK,3)
        line([(x+3,y+5),(x+38,y+5)],'#f5f7e9',3)
poly([(254,864),(640,864),(657,894),(242,894)],'#d8e5df',INK,4)
line([(80,913),(882,913)],'#60767d',3)
# Cat's seated rump rests directly on the keyboard.
path((627,471),[((846,441),(884,574),(863,731)),((851,796),(667,810),(572,728)),((532,650),(550,515),(627,471))], '#d88b42',INK,7,True)
# Curled tail on right.
path((817,664),[((957,594),(976,781),(864,808)),((815,819),(786,791),(814,768)),((830,752),(879,766),(878,725))],None,INK,47)
path((817,664),[((957,594),(976,781),(864,808)),((815,819),(786,791),(814,768)),((830,752),(879,766),(878,725))],None,'#e9a34d',34)
line([(890,680),(915,689)],'#9a5839',17)
line([(900,728),(923,736)],'#9a5839',17)
# Cream chest and the long guilty foreleg.
path((590,480),[((670,453),(749,511),(730,631)),((716,708),(677,749),(598,728)),((547,658),(536,548),(590,480))], '#fff1cb',None,close=True)
path((548,519),[((521,572),(501,643),(493,712)),((443,710),(399,723),(398,765)),((409,814),(554,815),(577,775)),((585,696),(609,631),(605,575))], '#f1ae54',INK,7,True)
# Large incriminating paw overlapping keys, with visibly depressed key.
poly([(379,779),(516,779),(527,818),(366,818)],'#244751',INK,4)
line([(378,813),(516,813)],'#8de8d5',5)
path((419,730),[((396,731),(366,752),(370,780)),((375,809),(502,812),(532,785)),((553,750),(509,723),(476,725))], '#ffe4ac',INK,6,True)
path((417,777),[((414,764),(417,755),(422,751))],None,INK,4)
path((456,784),[((452,768),(455,758),(460,753))],None,INK,4)
# Raised forepaw touching the chest: the single extra gag.
path((762,579),[((792,650),(761,696),(716,680)),((686,666),(635,613),(629,579)),((625,555),(649,544),(667,561)),((682,537),(704,545),(710,564)),((730,554),(744,562),(743,584))], '#f1ae54',INK,7,True)
path((665,567),[((668,585),(682,598),(694,602))],None,'#a0643b',4)
# Big, slightly tilted head and sideways ears.
path((451,322),[((416,288),(392,213),(400,193)),((453,194),(505,215),(542,243)),((607,208),(703,222),(745,256)),((788,228),(842,233),(871,254)),((858,290),(832,323),(805,344)),((859,450),(796,535),(672,548)),((552,566),(438,520),(430,431)),((422,389),(434,353),(451,322))], '#f3ad53',INK,8,True)
poly([(417,217),(447,291),(509,257)],'#d77d72')
poly([(775,275),(833,257),(811,313)],'#d77d72')
# Cheek shapes and muzzle.
path((437,405),[((463,462),(503,464),(524,454)),((551,508),(632,522),(676,481)),((724,514),(786,475),(812,407)),((832,487),(759,546),(663,547)),((551,561),(443,514),(437,405))], '#ffd58a',None,close=True)
# Tabby crown: bold enough to survive thumbnail reduction.
poly([(551,239),(568,303),(591,321),(593,241)],'#a9673d')
poly([(618,228),(624,290),(643,306),(659,231)],'#a9673d')
poly([(683,239),(677,301),(699,291),(718,251)],'#a9673d')
poly([(442,351),(491,368),(475,389),(433,376)],'#b47040')
poly([(804,353),(764,376),(780,391),(815,379)],'#b47040')
# Brows raised toward the nose: worried, absurdly innocent.
path((491,326),[((515,326),(544,301),(566,301))],None,INK,7)
path((661,300),[((685,290),(718,307),(739,315))],None,INK,7)
# Huge eyes, deliberately offset pupils glance at the witness.
ellipse((475,337,585,449),'#fffdf0',INK,6)
ellipse((649,327,759,443),'#fffdf0',INK,6)
ellipse((487,359,538,434),'#738969')
ellipse((662,350,713,426),'#738969')
ellipse((496,362,526,431),INK)
ellipse((671,353,701,423),INK)
ellipse((500,366,514,382),'#ffffff')
ellipse((675,357,689,373),'#ffffff')
# Puffy muzzle and tiny denial mouth.
ellipse((540,431,635,493),'#fff2d2')
ellipse((616,427,708,490),'#fff2d2')
path((601,439),[((610,431),(634,431),(642,439)),((637,452),(623,461),(620,459)),((611,457),(605,447),(601,439))], '#a95e61',INK,3,True)
line([(621,459),(621,474)],INK,3)
path((604,476),[((616,484),(633,484),(645,474))],None,INK,4)
# Few decisive whiskers, kept away from eyes.
for points in [[(548,465),(485,451),(451,450)],[(545,480),(487,481),(462,489)],[(699,461),(753,447),(786,446)],[(701,475),(753,477),(787,488)]]:
    line(points,INK,3)
for x,y in [(566,459),(580,470),(680,457),(668,470)]:
    ellipse((x-2,y-2,x+2,y+2),'#b17d59')


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',default='/output/entry.png')
    args=parser.parse_args()
    final=im.resize((SIZE,SIZE),Image.Resampling.LANCZOS)
    payload=io.BytesIO()
    final.save(payload,format='PNG',optimize=True)
    data=payload.getvalue()
    assert final.width<=1024 and final.height<=1024
    assert len(data)<=1048576
    with Image.open(io.BytesIO(data)) as check:
        assert check.format=='PNG'
        check.verify()
    destination=Path(args.output)
    destination.parent.mkdir(parents=True,exist_ok=True)
    destination.write_bytes(data)
    print(f'{destination}: {len(data)} bytes; {SIZE} x {SIZE}; PNG')

if __name__=='__main__':
    main()
