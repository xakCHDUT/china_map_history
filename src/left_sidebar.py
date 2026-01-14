"""
左侧边栏组件
"""

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QLineEdit, QListWidget,
    QPushButton, QLabel, QComboBox
)
from PyQt5.QtCore import Qt


class LeftSidebar(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.init_ui()
        self.data_manager = None

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(10)

        # 标题
        title = QLabel("省份列表")
        title.setStyleSheet("font-size: 16px; font-weight: bold;")
        layout.addWidget(title)

        # 搜索框
        search_label = QLabel("搜索：")
        layout.addWidget(search_label)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("输入省份名称、简称或历史...")
        self.search_input.textChanged.connect(self.on_search)
        layout.addWidget(self.search_input)

        # 区域筛选
        filter_label = QLabel("区域筛选：")
        layout.addWidget(filter_label)

        self.region_filter = QComboBox()
        self.region_filter.addItem("全部区域")
        self.region_filter.currentTextChanged.connect(self.on_region_filter)
        layout.addWidget(self.region_filter)

        # 省份列表
        self.province_list = QListWidget()
        self.province_list.itemClicked.connect(self.on_province_selected)
        layout.addWidget(self.province_list)

        # 刷新按钮
        refresh_button = QPushButton("刷新列表")
        refresh_button.clicked.connect(self.refresh_list)
        layout.addWidget(refresh_button)

    def set_data_manager(self, data_manager):
        """设置数据管理器"""
        self.data_manager = data_manager
        self.refresh_regions()
        self.refresh_list()

    def refresh_regions(self):
        """刷新区域下拉列表"""
        if not self.data_manager:
            return

        self.region_filter.clear()
        self.region_filter.addItem("全部区域")
        regions = self.data_manager.get_regions()
        for region in regions:
            self.region_filter.addItem(region)

    def refresh_list(self, filtered_provinces=None):
        """刷新省份列表"""
        self.province_list.clear()

        if not self.data_manager:
            return

        provinces = filtered_provinces or self.data_manager.get_all_provinces()
        for province in provinces:
            item_text = f"{province['name']} ({province['abbreviation']})"
            self.province_list.addItem(item_text)

    def on_search(self, text):
        """搜索处理"""
        if not self.data_manager:
            return

        if not text:
            self.refresh_list()
            return

        results = self.data_manager.search_provinces(text)
        self.refresh_list(results)

    def on_region_filter(self, region):
        """区域筛选处理"""
        if not self.data_manager:
            return

        if region == "全部区域":
            self.refresh_list()
        else:
            provinces = self.data_manager.get_provinces_by_region(region)
            self.refresh_list(provinces)

    def on_province_selected(self, item):
        """省份选择处理"""
        if self.parent():
            # 获取省份名称
            text = item.text()
            province_name = text.split('(')[0].strip()

            # 查找省份数据
            province_data = self.data_manager.get_province_by_name(province_name)

            if province_data and self.parent().right_panel:
                # 显示省份信息
                self.parent().right_panel.show_province_info(province_data)
                self.parent().statusBar().showMessage(f"已选中：{province_name}")
