from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR
import sys
P='/tmp/claude-0/s/378135735719/scratchpad/pptx/'
OUT=sys.argv[1]
px=lambda v: Emu(int(v*9525))
BLUE,GREEN,DTEAL,GREY,DARK,LTEAL='0060A9','008B7B','507D80','555555','444444','71ACB2'
prs=Presentation(); prs.slide_width=px(1280); prs.slide_height=px(720)
blank=prs.slide_layouts[6]

def tb(s,x,y,w,h,runs_lines,anchor=MSO_ANCHOR.TOP,name=None):
    """runs_lines: list of lines; each line list of (text,size_px,bold,italic,color,weight)"""
    t=s.shapes.add_textbox(px(x),px(y),px(w),px(h))
    if name: t.name=name
    tf=t.text_frame; tf.word_wrap=True; tf.vertical_anchor=anchor
    for m in ('margin_left','margin_right','margin_top','margin_bottom'): setattr(tf,m,0)
    for i,line in enumerate(runs_lines):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph()
        for text,size,bold,ital,col,*rest in line:
            r=p.add_run(); r.text=text; f=r.font
            f.name=rest[0] if rest else 'Raleway'; f.size=Pt(size*0.75); f.bold=bold; f.italic=ital
            f.color.rgb=RGBColor.from_string(col)
    return t

def pic(s,path,x,y,w,h=None,name=None):
    p=s.shapes.add_picture(P+path,px(x),px(y),px(w),px(h) if h else None)
    if name: p.name=name
    return p

def rule(s,x,y,w):
    for k,c in enumerate([LTEAL,BLUE,GREEN]):
        r=s.shapes.add_shape(1,px(x+k*w/3),px(y),px(w/3),px(3)); r.fill.solid(); r.fill.fore_color.rgb=RGBColor.from_string(c); r.line.fill.background()

def organized(s,right=48,top=36,lw=179,fs=17):
    lh=lw*239/1200
    pic(s,'dk.png',1280-right-lw,top,lw,name='D&K Working Group logo')
    tb(s,1280-right-lw-14-110,top+lh/2-fs*0.7,110,fs*1.4,[[('organized by',fs,False,False,GREY)]]).text_frame.paragraphs[0].alignment=3

def key(s,bg,title_note):
    pic(s,bg,0,0,1280,720,name='Graphic – '+title_note)
    organized(s)
    pic(s,'geo.png',64,72,231,110,name='GEO wordmark')
    tb(s,325,78,620,110,[[('Data and Knowledge',44,True,False,BLUE)],[('Dialogue Series',44,False,True,GREEN),(' 2027',44,False,False,BLUE,'Raleway Light')]],name='Series name')
    tb(s,64,208,900,32,[[('Advancing Data and Knowledge Management for Earth Intelligence',24,True,False,BLUE)]],name='Series line')
    tb(s,64,246,900,26,[[('From principles and strategies to future-ready practices',18,True,True,DARK)]],name='Subtitle')
    rule(s,64,282,240)
    tb(s,64,296,600,22,[[('Online dialogues · January – April 2027',15,False,False,GREY)]],name='Dates')

s=prs.slides.add_slide(blank); key(s,'wide.png','Earth and data sources')
s=prs.slides.add_slide(blank); key(s,'generic.png','generic')

D=[('01','21 January 2027','5A979D',DTEAL,LTEAL,'From project to legacy','Synergies between EU projects, EuroGEO, GEO and Copernicus for in-situ data and knowledge – the example of the DEAL cluster','Is your data AI-ready? Can AI identify, understand, access and reuse existing datasets?','d1.png'),
('02','11 February 2027',BLUE,BLUE,BLUE,'Making in-situ data FAIR, CARE and machine-ready','The in-situ profile of the GEO Data Management Principles','What do AI and ML users need from in-situ data: labels, uncertainty, provenance, licences?','d2.png'),
('03','2 March 2027',GREEN,'00705F',GREEN,'Sustaining the GEO infrastructure backbone','Governance, partnerships, commitments and new sources','Who is accountable when AI products rely on networks that are not sustained?','d3.png'),
('04','15 April 2027',BLUE,'00705F',BLUE,'Is the in-situ ecosystem ready for AI?','Synthesis of the 2027 dialogues: testing the legacy checklist, DMP annex and governance messages against AI readiness','In-situ data as fuel for AI models, an AI-readiness test, and who gets the credit','d4.png')]
for n,date,numc,dark,linec,title,sub,ai,img in D:
    s=prs.slides.add_slide(blank)
    pic(s,img,0,352,1280,368,name=f'Graphic – dialogue {n}')
    pic(s,'geo.png',64,44,76,36,name='GEO wordmark')
    tb(s,154,51,520,24,[[('Data and Knowledge',17,True,False,BLUE),(' Dialogue Series',17,False,True,GREEN),(' 2027',17,False,False,BLUE,'Raleway Light')]],name='Series name')
    organized(s,right=64,top=44,lw=148,fs=14)
    ln=s.shapes.add_connector(1,px(64),px(92),px(1216),px(92)); ln.line.color.rgb=RGBColor.from_string('D5E5E7'); ln.line.width=Pt(0.75)
    tb(s,64,124,760,24,[[(f'Dialogue {n} · {date}',19,True,False,dark)]],name='Dialogue and date')
    tb(s,64,160,760,110,[[(title,46,True,False,BLUE)]],name='Title')
    sub_y=170+(56 if len(title)<36 else 110)
    tb(s,64,sub_y,760,60,[[(sub,19,False,False,DARK)]],name='Subtitle')
    tb(s,904,104,312,130,[[(n,132,False,False,numc,'Raleway Light')]],name='Number')
    l2=s.shapes.add_connector(1,px(904),px(250),px(1216),px(250)); l2.line.color.rgb=RGBColor.from_string(linec); l2.line.width=Pt(1.5)
    tb(s,904,262,312,18,[[('AI THREAD',12,True,False,dark)]],name='AI thread label')
    tb(s,904,282,312,70,[[(ai,15,True,True,'333333')]],name='AI thread question')
prs.save(OUT)
