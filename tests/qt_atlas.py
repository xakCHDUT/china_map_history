"""Real QtWebEngine UI integration: original source geometry, desktop + phone layout."""
import sys,json
from pathlib import Path
from PyQt5.QtWidgets import QApplication
from PyQt5.QtWebEngineWidgets import QWebEngineView,QWebEnginePage
from PyQt5.QtCore import QUrl,QTimer
ROOT=Path(__file__).resolve().parents[1]
geo=json.loads(Path(sys.argv[1]).read_text())
app=QApplication([])
errors=[]
class Page(QWebEnginePage):
 def javaScriptConsoleMessage(self,level,msg,line,url):
  if int(level)>=2:errors.append((line,msg))
view=QWebEngineView();view.setPage(Page(view));view.resize(1440,1000)
status=1
def second(val):
 global status
 assert val[0] is True and val[1] is True and val[2] is True,val
 assert not [e for e in errors if "Failed to fetch" not in e[1] and "Refused to connect" not in e[1]],errors
 print("Mobile: no horizontal overflow; geography above detail; 34 map groups",val)
 status=0
 if len(sys.argv)>2:view.grab().save(sys.argv[2]+"-mobile.png")
 app.quit()
def mobile():
 view.resize(390,844)
 QTimer.singleShot(550,lambda:view.page().runJavaScript("""[document.documentElement.scrollWidth <= innerWidth+1, document.querySelector('.map-card').getBoundingClientRect().top < document.getElementById('detailCard').getBoundingClientRect().top,document.querySelectorAll('[data-province]').length===34]""",second))
def first(val):
 print("Desktop result:",val,flush=True)
 assert val==[34,35,34,69,"山东",True,"江苏",True,True,"Shandong",True,True],val
 def capture_and_mobile():
  if len(sys.argv)>2:view.grab().save(sys.argv[2]+"-desktop.png")
  mobile()
 QTimer.singleShot(550,capture_and_mobile)
def loaded(ok):
 assert ok
 code="""(function(){
 const m=installGeography(SOURCE,"DataV / AMap · 2021.5");
 const a=[m.provinceCount,m.features.length,document.querySelectorAll('[data-province]').length,EVENTS.length,$('province').textContent,$('panel').textContent.includes('鲁国')];
 $('q').value='Jiangsu';$('q').dispatchEvent(new Event('input'));$('q').oninput({target:$('q')});a.push($('province').textContent,document.querySelector('[data-province="山东"]').getAttribute('data-match')==='false');
 $('resetFilters').click();document.querySelector('[data-province="山东"]').dispatchEvent(new MouseEvent('click',{bubbles:true}));$('geoFocus').click();a.push(GEO.view[2]<GEO.bounds[2]);$('geoReset').click();$('lang').click();a.push($('province').textContent);
 $('lang').click();const buttons=$('eraBar').querySelectorAll('button');buttons[5].click();a.push($('chronicle').children.length>0);
 $('eraBar').querySelectorAll('button')[0].click();a.push($('chronicle').children.length===9);return a;
 })()"""
 view.page().runJavaScript("const SOURCE="+json.dumps(geo,ensure_ascii=False)+";"+code,first)
view.loadFinished.connect(loaded);view.show();view.load(QUrl.fromLocalFile(str(ROOT/"index.html")));QTimer.singleShot(30000,app.quit);app.exec_();sys.exit(status)
