"""Desktop entry point. Use --web to open the offline edition in your browser."""
from pathlib import Path
import sys
import webbrowser
from build import build

def main():
    path = build()
    if "--web" in sys.argv:
        webbrowser.open(path.as_uri())
        return 0
    try:
        from PyQt5.QtCore import QUrl
        from PyQt5.QtGui import QDesktopServices
        from PyQt5.QtWidgets import QApplication, QMainWindow
        from PyQt5.QtWebEngineWidgets import QWebEngineView, QWebEnginePage
        from src.geo_loader import install_bridge
    except ImportError:
        print("PyQt5 / QtWebEngine 未安装；打开浏览器版（无需额外依赖）")
        webbrowser.open(path.as_uri())
        return 0
    app = QApplication([arg for arg in sys.argv if arg != "--web"])
    app.setApplicationName("中国历史地图")
    window = QMainWindow()
    window.setWindowTitle("中国历史地图 · 省名与简称")
    window.resize(1440, 900)
    class ReferencePage(QWebEnginePage):
        def acceptNavigationRequest(self, url, kind, is_main_frame):
            if is_main_frame and url.scheme() in ("http", "https"):
                QDesktopServices.openUrl(url)
                return False
            return super().acceptNavigationRequest(url, kind, is_main_frame)

        def createWindow(self, window_type):
            # Handle target=_blank links in the user's default browser.
            child = ReferencePage(self)
            self._reference_pages = getattr(self, "_reference_pages", [])
            self._reference_pages.append(child)
            return child

    view = QWebEngineView(window)
    view.setPage(ReferencePage(view))
    # The native bridge fetches only the public educational endpoint, on click.
    bridge = install_bridge(view.page())
    if bridge is not None:
        app.aboutToQuit.connect(bridge.shutdown)
    window.setCentralWidget(view)
    view.load(QUrl.fromLocalFile(str(path)))
    # Transfer only user-initiated downloads to a selected local path.
    from PyQt5.QtWidgets import QFileDialog
    def download(item):
        dest, _ = QFileDialog.getSaveFileName(window, "保存文件", str(Path.home() / item.suggestedFileName() if hasattr(item, "suggestedFileName") else Path(item.path()).name))
        if dest:
            item.setPath(dest)
            item.accept()
    view.page().profile().downloadRequested.connect(download)
    # Qt's print request uses the same document and print stylesheet.
    def print_pdf():
        dest, _ = QFileDialog.getSaveFileName(window, "导出 PDF", str(Path.home() / "中国历史地图.pdf"), "PDF (*.pdf)")
        if dest:
            view.page().printToPdf(dest if dest.lower().endswith(".pdf") else dest + ".pdf")
    view.page().printRequested.connect(print_pdf)
    window.show()
    return app.exec_()

if __name__ == "__main__":
    sys.exit(main())
