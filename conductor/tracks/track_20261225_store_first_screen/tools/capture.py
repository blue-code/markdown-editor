# 실제 앱(1.4.2)을 띄워 언어별 스토어 스크린숏을 만든다.
# 사용: python capture.py <앱 폴더> <출력 폴더> <en|ko|ja|zh>
# 사용자 설정(~/.markdownpro_*)과 섞이지 않게 USERPROFILE/HOME 을 빈 폴더로 돌리고 실행한다.
import os,sys,ctypes,tempfile
from ctypes import wintypes
app_dir,out,lang=os.path.abspath(sys.argv[1]),os.path.abspath(sys.argv[2]),sys.argv[3]
home=tempfile.mkdtemp(prefix='nn_shot_'); os.environ['USERPROFILE']=os.environ['HOME']=home
os.environ['QT_ENABLE_HIGHDPI_SCALING']='1'; os.environ['QT_SCALE_FACTOR']=os.environ.get('SHOT_SCALE','1.2')
os.environ['QTWEBENGINE_CHROMIUM_FLAGS']='--disable-features=CalculateNativeWinOcclusion --disable-backgrounding-occluded-windows --disable-renderer-backgrounding'
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from docs import D
sys.path.insert(0,app_dir); os.chdir(app_dir)
from PyQt6.QtCore import QTimer,Qt,QRectF
from PyQt6.QtGui import QImage,QPainter,QColor,QFont,QLinearGradient,QPainterPath,QPen
from PyQt6.QtWidgets import QApplication
import markdown_editor as me
from i18n import set_language
d=D[lang]; work=os.path.join(home,'Documents','Notes'); os.makedirs(work); os.makedirs(out,exist_ok=True)
for f,t in zip(d['files'],d['docs']+['# Notes\n']): open(os.path.join(work,f),'w',encoding='utf8',newline='\n').write(t)
u,g,dwm=ctypes.windll.user32,ctypes.windll.gdi32,ctypes.windll.dwmapi
for f in ('GetWindowDC','CreateCompatibleDC','CreateCompatibleBitmap','SelectObject'):
    getattr(u if f=='GetWindowDC' else g,f).restype=ctypes.c_void_p
def grab(hwnd):
    # PrintWindow(전체 내용)는 다른 창에 가려져도 앱 창만, 제목 표시줄까지 찍는다
    r=wintypes.RECT(); u.GetWindowRect(wintypes.HWND(hwnd),ctypes.byref(r)); w,h=r.right-r.left,r.bottom-r.top
    e=wintypes.RECT(); dwm.DwmGetWindowAttribute(wintypes.HWND(hwnd),9,ctypes.byref(e),16)
    dc=ctypes.c_void_p(u.GetWindowDC(wintypes.HWND(hwnd))); m=ctypes.c_void_p(g.CreateCompatibleDC(dc)); b=ctypes.c_void_p(g.CreateCompatibleBitmap(dc,w,h)); g.SelectObject(m,b)
    u.PrintWindow(wintypes.HWND(hwnd),m,2)
    class H(ctypes.Structure): _fields_=[('s',wintypes.DWORD),('w',wintypes.LONG),('h',wintypes.LONG),('p',wintypes.WORD),('c',wintypes.WORD)]+[(x,wintypes.DWORD) for x in 'abdefg']
    i=H(40,w,-h,1,32); buf=ctypes.create_string_buffer(w*h*4); g.GetDIBits(m,b,0,h,buf,ctypes.byref(i),0)
    g.DeleteObject(b); g.DeleteDC(m); u.ReleaseDC(wintypes.HWND(hwnd),dc)
    img=QImage(buf.raw,w,h,w*4,QImage.Format.Format_RGB32).copy()
    return img.copy(e.left-r.left,e.top-r.top,e.right-e.left,e.bottom-e.top)
FAM={'en':'Segoe UI','ko':'Malgun Gothic','ja':'Yu Gothic UI','zh':'Microsoft YaHei UI'}[lang]
def compose(img,n,dark):
    c=QImage(1920,1080,QImage.Format.Format_RGB32); p=QPainter(c); p.setRenderHints(QPainter.RenderHint.Antialiasing|QPainter.RenderHint.SmoothPixmapTransform)
    gr=QLinearGradient(0,0,1920,1080); gr.setColorAt(0,QColor('#1b1440' if dark else '#efeaff')); gr.setColorAt(1,QColor('#3b2a86' if dark else '#d9e6ff')); p.fillRect(c.rect(),gr)
    f=QFont(FAM); f.setPixelSize(62); f.setWeight(QFont.Weight.Bold); p.setFont(f); p.setPen(QColor('#ffffff' if dark else '#1d1838'))
    assert p.fontMetrics().horizontalAdvance(d['cap'][n])<1780,d['cap'][n]
    p.drawText(QRectF(0,24,1920,88),Qt.AlignmentFlag.AlignCenter,d['cap'][n])
    f.setPixelSize(32); f.setWeight(QFont.Weight.Normal); p.setFont(f); p.setPen(QColor('#d8d0ff' if dark else '#4a4470')); p.drawText(QRectF(0,112,1920,48),Qt.AlignmentFlag.AlignCenter,d['sub'][n])
    x,y=(1920-img.width())//2,172
    for k in range(16,0,-2): p.setPen(Qt.PenStyle.NoPen); p.setBrush(QColor(30,20,80,7)); p.drawRoundedRect(QRectF(x-k,y-k+6,img.width()+2*k,img.height()+2*k),14+k,14+k)
    path=QPainterPath(); path.addRoundedRect(QRectF(x,y,img.width(),img.height()),12,12); p.setClipPath(path); p.drawImage(x,y,img); p.end()
    q=os.path.join(out,f'{n+1:02d}.png'); c.save(q); print(q,img.width(),img.height(),flush=True)
# 일본어·중국어 화면은 그 나라 Windows 의 기본 글꼴로 보이게 맞춘다(한국어 PC 에서는 엉뚱한 글꼴로 대체된다)
for k in ('LIGHT_STYLE','DARK_STYLE'): setattr(me,k,getattr(me,k).replace("'Consolas', monospace",f"'Consolas', '{FAM}', monospace"))
app=QApplication(sys.argv[:1]); uf=QFont(); uf.setFamilies(['Segoe UI',FAM]); uf.setPointSize(9); app.setFont(uf); set_language(lang); me.install_qt_translator(app,lang)
w=me.MarkdownEditor(); w.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating)
s=float(os.environ['QT_SCALE_FACTOR'])
def place():
    # 테두리를 포함한 창 크기를 물리 픽셀로 맞춘다. 화면 밖에 두어 쓰는 사람을 방해하지 않는다.
    u.SetWindowPos(wintypes.HWND(int(w.winId())),None,-6000,100,1580,1040,0x0014)
from PyQt6.QtGui import QIcon
w.setWindowIcon(QIcon(os.path.join(app_dir,'icon.ico')))
w.file_panel.model.setOption(w.file_panel.model.Option.DontUseCustomDirectoryIcons)
from PyQt6.QtWidgets import QFileIconProvider
class Icons(QFileIconProvider):
    # 이 PC 의 .md 연결 프로그램 로고가 찍히지 않게 기본 파일 아이콘만 쓴다
    def icon(self,x):
        return app.style().standardIcon(app.style().StandardPixmap.SP_FileIcon) if not isinstance(x,QFileIconProvider.IconType) and x.isFile() else super().icon(x)
icons=Icons(); w.file_panel.model.setIconProvider(icons)
w.show(); place()
def side(i): w.side_panel.setCurrentIndex(i)
def load(n,tab,dark=False):
    if w.dark_mode!=dark: w.toggle_dark_mode()
    w.is_modified=False; w.open_file(os.path.join(work,d['files'][n])); side(tab); w.splitter.setSizes([460,640]); w.update_preview(); w.is_modified=False; w.update_title(); place()
steps=[(lambda:load(0,0),6500),(lambda:compose(grab(int(w.winId())),0,False),100),(lambda:load(1,0),6500),(lambda:compose(grab(int(w.winId())),1,False),100),
 (lambda:load(2,1),6500),(lambda:compose(grab(int(w.winId())),2,False),100),(lambda:load(3,1,True),6500),(lambda:compose(grab(int(w.winId())),3,True),100),(lambda:(setattr(w,'is_modified',False),app.quit()),0)]
def run(i=0):
    if i<len(steps): steps[i][0](); QTimer.singleShot(steps[i][1],lambda:run(i+1))
QTimer.singleShot(1500,run); app.exec()
