"""Optional real QtWebEngine integration test, including a generated PDF and DOCX."""
import json
import os
import sys
import tempfile
from pathlib import Path
from PyQt5.QtCore import QUrl, QTimer
from PyQt5.QtWidgets import QApplication
from PyQt5.QtWebEngineWidgets import QWebEnginePage

ROOT=Path(__file__).resolve().parents[1]
app=QApplication([])
class TestPage(QWebEnginePage):
    def javaScriptConsoleMessage(self, level, message, line, source):
        if int(level)>=2: errors.append(f"{line}: {message}")
errors=[]
page=TestPage()
out=Path(tempfile.mkdtemp(prefix="china-map-test-"))
status=1
state={"pdf":False,"docx":False,"loaded":False}
def finish():
    global status
    if all(state.values()):
        assert not errors, errors
        status=0
        print("Real QtWebEngine: selection, combined filters, empty state, timeline, English UI, DOCX+PDF saved",out,flush=True)
        app.quit()
def downloaded(item):
    dest=out/"test.docx"
    item.setPath(str(dest))
    def complete():
        if not dest.exists() or dest.stat().st_size < 100: return
        from zipfile import ZipFile
        with ZipFile(dest) as z:
            assert z.testzip() is None
            assert "江苏" in z.read("word/document.xml").decode()
        state["docx"]=True
        finish()
    item.finished.connect(complete)
    item.accept()
page.profile().downloadRequested.connect(downloaded)
def printed(path, ok):
    assert ok and Path(path).read_bytes().startswith(b"%PDF")
    state["pdf"]=True
    finish()
page.pdfPrintingFinished.connect(printed)
def check(value):
    try:
        assert value==[34,1,0,True,"江苏","timeline","Jiangsu"],value
        state["loaded"]=True
        page.printToPdf(str(out/"test.pdf"))
        page.runJavaScript('document.getElementById("word").click()')
    except Exception as e:
        print("FAILED",repr(e),errors,flush=True); app.quit()
def load(ok):
    if not ok:
        print("FAILED load");app.quit();return
    page.runJavaScript("""(function(){
       const $=i=>document.getElementById(i), n=()=>$("list").children.length;
       let a=[n()]; $("q").value="Jiangsu"; $("q").dispatchEvent(new Event("input")); a.push(n());
       $("region").value="华北";$("region").dispatchEvent(new Event("change"));a.push(n(),$("detail").hidden);
       $("region").value="";$("region").dispatchEvent(new Event("change"));a.push($("province").textContent);
       document.querySelector('[data-tab="timeline"]').click();a.push($("panel").firstElementChild.className);
       $("lang").click();a.push($("province").textContent);return a;
    })()""",check)
page.loadFinished.connect(load)
QTimer.singleShot(25000,app.quit)
page.load(QUrl.fromLocalFile(str(ROOT/"index.html")))
app.exec_()
if status:print("FAILED state",state,"errors",errors)
sys.exit(status)
