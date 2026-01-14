"""
主窗口类
"""

from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QHBoxLayout,
    QSplitter, QMenuBar, QStatusBar, QFileDialog
)
from PyQt5.QtCore import Qt
from PyQt5.QtWebEngineWidgets import QWebEngineView

from src.left_sidebar import LeftSidebar
from src.right_panel import RightPanel
from src.data_manager import ProvinceDataManager


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.data_manager = None
        self.init_ui()
        self.init_data()

    def init_ui(self):
        self.setWindowTitle("中国历史地图 - 省份简称由来")
        self.setGeometry(100, 100, 1400, 900)

        # 创建中央部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # 创建主布局
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)

        # 创建分割器
        splitter = QSplitter(Qt.Horizontal)
        main_layout.addWidget(splitter)

        # 左侧边栏
        self.left_sidebar = LeftSidebar(self)
        self.left_sidebar.setMinimumWidth(250)
        self.left_sidebar.setMaximumWidth(350)
        splitter.addWidget(self.left_sidebar)

        # 中间地图区域
        self.map_view = QWebEngineView()
        self.map_view.setMinimumWidth(600)
        splitter.addWidget(self.map_view)

        # 右侧信息面板
        self.right_panel = RightPanel(self)
        self.right_panel.setMinimumWidth(350)
        self.right_panel.setMaximumWidth(450)
        splitter.addWidget(self.right_panel)

        # 设置分割器比例
        splitter.setStretchFactor(0, 1)
        splitter.setStretchFactor(1, 3)
        splitter.setStretchFactor(2, 1)

        # 创建菜单栏
        self.create_menu_bar()

        # 创建状态栏
        self.statusBar().showMessage("欢迎使用中国历史地图应用")

    def init_data(self):
        """初始化数据"""
        data_file = "data/provinces.json"
        self.data_manager = ProvinceDataManager(data_file)
        self.left_sidebar.set_data_manager(self.data_manager)
        self.load_map()

    def create_menu_bar(self):
        menubar = self.menuBar()

        # 文件菜单
        file_menu = menubar.addMenu("文件(&F)")
        file_menu.addAction("导出数据", self.export_data)
        file_menu.addAction("退出", self.close)

        # 视图菜单
        view_menu = menubar.addMenu("视图(&V)")
        view_menu.addAction("刷新地图", self.load_map)

        # 帮助菜单
        help_menu = menubar.addMenu("帮助(&H)")
        help_menu.addAction("关于", self.show_about)

    def load_map(self):
        """加载地图"""
        # 生成简单的 HTML 地图（简化版）
        html_content = """
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="utf-8">
            <title>中国地图</title>
            <style>
                body { margin: 0; padding: 20px; font-family: Arial, sans-serif; }
                h1 { color: #333; text-align: center; }
                .container { text-align: center; padding: 50px; }
                .placeholder {
                    border: 2px dashed #ccc;
                    padding: 40px;
                    background-color: #f9f9f9;
                    margin: 20px;
                }
            </style>
        </head>
        <body>
            <h1>中国地图</h1>
            <div class="container">
                <div class="placeholder">
                    <h2>地图区域</h2>
                    <p>此处将显示交互式中国地图</p>
                    <p>点击省份可查看详细信息</p>
                </div>
            </div>
        </body>
        </html>
        """
        self.map_view.setHtml(html_content)
        self.statusBar().showMessage("地图加载完成")

    def export_data(self):
        """导出数据"""
        file_dialog = QFileDialog(self)
        file_dialog.setAcceptMode(QFileDialog.AcceptSave)
        file_dialog.setNameFilter("JSON 文件 (*.json)")
        if file_dialog.exec_() == QFileDialog.Accepted:
            file_path = file_dialog.selectedFiles()[0]
            self.statusBar().showMessage(f"数据已导出到: {file_path}")

    def show_about(self):
        """显示关于信息"""
        from PyQt5.QtWidgets import QMessageBox
        QMessageBox.about(
            self,
            "关于",
            "中国历史地图 - 省份简称由来\n\n"
            "版本：1.0.0\n\n"
            "这是一个展示中国各省份简称由来的教育应用。"
        )
