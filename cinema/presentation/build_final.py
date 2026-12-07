from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.dml import MSO_THEME_COLOR
from pathlib import Path

r=Presentation(); r.slide_width=Inches(13.333);r.slide_height=Inches(7.5)
O=Path(__file__).parent
DARK='#111B2C'; BLUE='#1C3553'; TEAL='#078E9B'; SKY='#2D9FB9'; WHITE='#FFFFFF'; INK='#12263C'; GRAY='#4B6279'; PALE='#F3F7FB'; MINT='#E2F5F4'; LINE='#D7E3EC'; GOLD='#F6C46B'
def rgb(h): return RGBColor.from_string(h.lstrip('#'))
def box(s,x,y,w,h,color,stroke=None,radius=True):
    o=s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    o.fill.solid();o.fill.fore_color.rgb=rgb(color)
    if stroke:o.line.color.rgb=rgb(stroke);o.line.width=Pt(1)
    else:o.line.fill.background()
    if radius:
        try:o.adjustments[0]=.11
        except:pass
    return o
def tx(s,t,x,y,w,h,size=19,color=INK,bold=False,align=None):
    o=s.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h))
    tf=o.text_frame;tf.clear();tf.word_wrap=True
    tf.margin_left=Inches(.015);tf.margin_right=Inches(.015)
    tf.margin_top=Inches(.01);tf.margin_bottom=Inches(.01)
    tf.vertical_anchor=MSO_ANCHOR.MIDDLE
    for i,line in enumerate(str(t).split('\n')):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph()
        p.text=line;p.space_after=Pt(0);p.space_before=Pt(0)
        if align:p.alignment=align
        for run in p.runs:
            run.font.name='Arial';run.font.size=Pt(size);run.font.bold=bold;run.font.color.rgb=rgb(color)
    return o
def ln(s,x1,y1,x2,y2,col=TEAL,width=2.2):
    q=s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    q.line.color.rgb=rgb(col);q.line.width=Pt(width)
def slide(title,num,dark=False):
    s=r.slides.add_slide(r.slide_layouts[6])
    s.background.fill.solid();s.background.fill.fore_color.rgb=rgb(DARK if dark else WHITE)
    box(s,.55,.56,.075,.62,TEAL,radius=False)
    tx(s,title,.83,.49,11.75,.80,30,WHITE if dark else INK,True)
    tx(s,f'{num:02d} / 15',11.95,7.09,.85,.20,10,'#A8BDCB' if dark else '#8498A8')
    return s
def label(s,text,x,y,w=2.7,color=MINT):
    box(s,x,y,w,.42,color)
    tx(s,text,x+.12,y+.05,w-.24,.30,12,TEAL,True)
def rowtext(s,lines,x,y,size=19,step=.63,color=INK):
    for i,l in enumerate(lines):tx(s,l,x,y+i*step,10,.42,size,color)
def pic(s,path,x,y,w,h):
    if Path(path).exists():
        from PIL import Image
        im=Image.open(path); iw,ih=im.size; target=w/h; aspect=iw/ih
        if aspect>target:
            # preserve full photo, pad sides instead of cropping application UI
            actual=h*aspect
            if actual<=w: xx=x+(w-actual)/2;s.shapes.add_picture(str(path),Inches(xx),Inches(y),width=Inches(actual),height=Inches(h))
            else: s.shapes.add_picture(str(path),Inches(x),Inches(y+(h-w/aspect)/2),width=Inches(w),height=Inches(w/aspect))
        else:s.shapes.add_picture(str(path),Inches(x+(w-h*aspect)/2),Inches(y),height=Inches(h))
def tile(s,x,y,w,h,heading,desc,fill=PALE):
    box(s,x,y,w,h,fill,LINE)
    tx(s,heading,x+.22,y+.21,w-.44,.43,21,INK,True)
    tx(s,desc,x+.22,y+.78,w-.42,h-.91,16,GRAY)
def flow(s,labels,y=3.2,x=.60,width=2.02,gap=.19):
    for i,l in enumerate(labels):
        x0=x+i*(width+gap)
        box(s,x0,y,width,1.17,MINT if i%2==0 else PALE,LINE)
        tx(s,f'{i+1:02d}',x0+.16,y+.10,.49,.29,13,TEAL,True)
        tx(s,l,x0+.17,y+.47,width-.33,.53,17,INK,True)
        if i+1<len(labels):tx(s,'›',x0+width+.01,y+.45,.20,.38,20,TEAL,True)
# 01
s=slide('Кино театрын тасалбар захиалгын систем',1,True)
tx(s,'БИЕ ДААЛТ 1–5',.82,1.80,5.2,.44,17,'#72D8DF',True)
tx(s,'Процесс модел  •  Шаардлага  •  Шинжилгээ\nДизайн  •  Тест',.82,2.39,9.3,1.44,27,WHITE,False)
ln(s,.84,4.50,9.3,4.50,'#3A6F80',1.5)
tx(s,'B221940055 Ө.Энхжин  ·  B231940157 А.Даваацэнгэл',.84,4.80,10.4,.52,18,'#E5EFF6')
tx(s,'Багш: Ч.Мөнхнасан  |  ШУТИС  |  2026',.84,5.53,9.5,.42,15,'#B5C9D6')
box(s,10.44,2.37,1.57,2.03,TEAL)
tx(s,'C\nI\nN\nE\nM\nA',10.75,2.41,.98,1.94,18,WHITE,True,PP_ALIGN.CENTER)
# 02
s=slide('Төслийн 5 үе шат',2)
phases=[('01','Процесс модел','Unified Process'),('02','Шаардлага','FR-01–FR-10'),('03','Шинжилгээ','AS-IS / TO-BE'),('04','Дизайн','UI / API / DB'),('05','Тест','Тест кейс, үр дүн')]
for i,(n,h,b) in enumerate(phases):
    x=.62+i*2.52
    box(s,x,2.25,2.28,2.50,MINT if i==4 else PALE,LINE)
    tx(s,n,x+.2,2.50,1,.46,27,TEAL,True)
    tx(s,h,x+.2,3.15,1.95,.47,19,INK,True)
    tx(s,b,x+.2,3.92,1.98,.50,14,GRAY)
box(s,1.25,5.49,10.85,.70,DARK)
tx(s,'Үр дүн: Render дээр ажилладаг веб систем + MongoDB Atlas',1.64,5.58,10.22,.48,20,WHITE)
# 03
s=slide('Яагаад Unified Process сонгосон бэ?',3)
for i,(a,b) in enumerate([('Inception','Зорилго, хүрээ'),('Elaboration','Шаардлага, загвар'),('Construction','Хөгжүүлэлт, туршилт'),('Transition','Render нэвтрүүлэлт')]):
    tile(s,.71+i*3.14,2.12,2.90,2.14,a,b,MINT if i==2 else PALE)
box(s,1.02,5.26,11.16,.95,MINT)
tx(s,'Функцуудыг үе шаттай хөгжүүлж, туршиж, сайжруулах боломжтой.',1.32,5.48,10.68,.44,20,INK,True)
# 04
s=slide('Шаардлагуудыг хэрхэн тодорхойлсон бэ?',4)
data=[('FR-01–02','Кино ба үзвэр','Нэр, төрөл, цаг, танхим'),('FR-03–05','Суудал ба үнэ','Сул суудал, сонголт, нийт үнэ'),('FR-06–08','Төлбөр ба тасалбар','Төлбөрийн төлөв, QR, кодоор хайлт'),('FR-09–10','Администратор','Кино, хуваарь, үнэ, тайлан')]
for i,(code,head,descr) in enumerate(data):
    x=.82+(i%2)*6.18;y=1.68+(i//2)*2.15
    tile(s,x,y,5.79,1.81,head,descr,MINT if i==2 else PALE)
    label(s,code,x+3.96,y+.18,1.53,WHITE)
tx(s,'Функциональ бус шаардлага: давхар суудал олгохгүй, гар утасны дэлгэцэд тохирно.',.90,6.44,11.8,.40,15,GRAY)
# 05
s=slide('Use Case: хэрэглэгч ба администратор',5)
box(s,2.13,1.64,9.04,4.95,'#F7FAFC',LINE)
tx(s,'ҮЙЛЧЛҮҮЛЭГЧ',.31,3.25,1.80,.43,15,TEAL,True)
tx(s,'АДМИН',11.20,3.25,1.75,.43,16,TEAL,True)
ln(s,1.7,3.48,2.3,3.48);ln(s,11.0,3.48,11.56,3.48)
for i,t in enumerate(['Кино, хуваарь харах','Суудал сонгох','Захиалга, QR тасалбар','Кодоор шалгах']):
    box(s,2.52,2.03+i*1.01,4.03,.70,MINT)
    tx(s,t,2.70,2.17+i*1.01,3.64,.39,17,INK,True)
for i,t in enumerate(['Кино удирдах','Хуваарь, үнэ удирдах','Тайлан харах']):
    box(s,7.12,2.43+i*1.14,3.55,.73,'#E6EFF7')
    tx(s,t,7.33,2.59+i*1.14,3.15,.39,16,INK,True)
label(s,'Төлбөр: симуляц',5.23,6.70,2.90,'#FFF0D7')
# 06
s=slide('AS-IS ба TO-BE',6)
tile(s,.76,1.79,5.64,4.44,'Өмнө: касс дээр','Хуваарь лавлах\nАжилтан суудал шалгах\nКасс дээр төлбөр төлөх\nХэвлэмэл тасалбар авах',PALE)
tile(s,6.87,1.79,5.64,4.44,'Одоо: онлайн','Кино, цагийг өөрөө харах\nСул суудлаа сонгох\nТөлбөрийн төлөв шалгах\nQR тасалбар авах',MINT)
tx(s,'→',6.41,3.52,.48,.47,25,TEAL,True)
# 07
s=slide('Захиалгын үндсэн урсгал',7)
flow(s,['Кино сонгох','Цаг сонгох','Суудал сонгох','Түр хадгалах','Төлбөр шалгах','QR тасалбар'],3.04,.45,1.89,.25)
box(s,.89,5.31,11.55,.87,MINT)
tx(s,'Алдаа: суудал эзэлсэн / хугацаа дууссан → дахин сонгох',1.20,5.52,10.93,.43,19,INK,True)
# 08
s=slide('Гурван түвшинт архитектур',8)
for i,(h,sub) in enumerate([('Веб интерфэйс','Render Static Site'),('Node.js / Express','Render Web Service'),('MongoDB Atlas','Өгөгдлийн сан')]):
    x=.95+i*4.13
    box(s,x,2.24,3.47,2.42,MINT if i==1 else PALE,LINE)
    tx(s,h,x+.23,2.69,3.01,.55,23,INK,True)
    tx(s,sub,x+.23,3.53,2.98,.46,16,GRAY)
    if i<2:tx(s,'→',x+3.56,3.10,.38,.55,27,TEAL,True)
label(s,'HTTPS / REST / JSON',4.91,5.38,3.35)
# 09
s=slide('Өгөгдлийн сан: үндсэн 3 объект',9)
for i,(h,v) in enumerate([('movies','Кино\nНэр · төрөл · хугацаа'),('screenings','Үзвэр\nЦаг · танхим · үнэ · суудал'),('bookings','Захиалга\nКод · суудал · дүн · төлөв')]):
    x=.71+i*4.22
    box(s,x,2.05,3.59,3.53,MINT if i==1 else PALE,LINE)
    label(s,h,x+.24,2.35,2.69,WHITE)
    tx(s,v,x+.26,3.20,3.06,1.60,19,INK,True)
    if i<2:tx(s,'→',x+3.65,3.49,.42,.47,23,TEAL,True)
tx(s,'Нэг кино → олон үзвэр; нэг үзвэр → олон захиалга.',1.09,6.11,11.19,.48,20,GRAY)
# 10 real screenshot
s=slide('Бодит веб: киноны жагсаалт',10)
img=O/'../screenshots/live-movies.jpg'
box(s,.68,1.47,8.55,5.32,DARK)
pic(s,img,.72,1.51,8.47,5.24)
tx(s,'Render дээр ажиллаж буй киноны сайт',9.48,2.06,3.10,.80,20,INK,True)
tx(s,'• Киноны жагсаалт\n• Хайлт, төрлийн шүүлт\n• Үзвэрийн цаг руу орох',9.48,3.14,3.05,2.37,16,GRAY)
# 11 real screenshot
s=slide('Бодит веб: суудал сонголт',11)
img=O/'../screenshots/live-seats.jpg'
box(s,.68,1.46,8.55,5.32,DARK)
pic(s,img,.72,1.50,8.47,5.24)
tx(s,'Суудлыг бодитоор шалгана',9.47,2.09,3.16,.80,20,INK,True)
tx(s,'• Сул / хадгалсан / захиалагдсан\n• Нийт үнэ тооцох\n• 5 минут түр хадгалах',9.47,3.16,3.06,2.33,16,GRAY)
# 12 Admin screen
s=slide('Администраторын үйлдлүүд',12)
tile(s,.75,1.75,5.31,1.31,'Кино удирдах','Нэмэх, засах, устгах',MINT)
tile(s,.75,3.26,5.31,1.31,'Үзвэр удирдах','Огноо, танхим, үнэ тохируулах',PALE)
tile(s,.75,4.79,5.31,1.31,'Тайлан','Захиалгын тоо, нийт дүн',PALE)
box(s,6.29,1.78,6.35,4.33,DARK)
pic(s,O/'../screenshots/live-admin-login.jpg',6.36,1.84,6.20,4.18)
tx(s,'Админ нэвтрэх дэлгэц',7.18,6.23,5.0,.32,14,GRAY)
# 13 Test method
s=slide('Тестийг ямар аргаар хийсэн бэ?',13)
for i,(h,v) in enumerate([('Нэгжийн тест','Суудал, хугацаа, валидаци'),('Интеграцийн тест','API + MongoDB'),('Системийн тест','Захиалга → QR тасалбар')]):
    tile(s,.70+i*4.22,2.24,3.74,2.49,h,v,MINT if i==1 else PALE)
tx(s,'Хэрэгсэл: Node.js test runner, GitHub Actions, API smoke test',.95,5.74,11.52,.54,19,GRAY)
# 14 Test case matrix
s=slide('Тест кейс: оролт ба үр дүн',14)
headers=['Оролт / нөхцөл','Хүлээгдэх үр дүн','Шалгалт']
xx=[.79,5.23,10.88];ww=[4.19,5.36,1.47]
box(s,.72,1.59,11.93,.61,DARK)
for h,x,w in zip(headers,xx,ww):tx(s,h,x,1.70,w,.38,16,WHITE,True)
data=[
 ('Суудлын давхар код (A1, A1)','Оролтыг хориглох','PASS'),
 ('Хүчинтэй суудал сонгох','Түр хадгалалт үүсэх','PASS'),
 ('Төлбөр: pending','Тасалбар үүсэхгүй','PASS'),
 ('Төлбөр: approved','Баталгаатай тасалбар үүсэх','PASS'),
 ('Захиалгын кодоор хайх','Мэдээлэл таарч байх','PASS'),
 ('Бодит ачааллын тест','3 секундийн зорилтыг хэмжих','ТӨЛ.') ]
for i,row in enumerate(data):
    y=2.31+i*.68
    box(s,.72,y,11.93,.60,PALE if i%2==0 else WHITE,LINE)
    for j,(v,x,w) in enumerate(zip(row,xx,ww)):
        tx(s,v,x,y+.11,w,.37,14 if j<2 else 13,TEAL if j==2 and v=='PASS' else GRAY if j==2 else INK,j==2)
# 15
s=slide('Дүгнэлт: ажилладаг систем ба нотолгоо',15,True)
tx(s,'Шаардлага → Шинжилгээ → Дизайн → Тест',.85,1.78,11.83,.79,28,WHITE,True)
for i,st in enumerate(['Кино, хуваарь, суудал','Захиалга, QR тасалбар','Админ удирдлага','GitHub Actions тест']):
    x=.86+(i%2)*6.13;y=3.03+(i//2)*1.12
    box(s,x,y,5.69,.88,BLUE)
    tx(s,st,x+.25,y+.21,5.18,.43,18,WHITE,True)
tx(s,'university-cinema-site.onrender.com',.87,5.59,10.56,.52,21,'#89DDE5',True)
tx(s,'Хязгаарлалт: бодит төлбөр биш; төлбөрийн симуляц.',.87,6.28,11.0,.42,15,'#C5D5E0')
out=O/'Cinema_Assignments_1-5_Final.pptx'
r.save(out)
print(f'Created {out}: {len(r.slides)} slides')
