"""
右侧信息面板组件
"""

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QTabWidget,
    QTextEdit, QScrollArea
)
from PyQt5.QtCore import Qt


class RightPanel(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.current_province = None
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(10)

        # 标题
        title = QLabel("省份详细信息")
        title.setStyleSheet("font-size: 16px; font-weight: bold;")
        layout.addWidget(title)

        # 标签页
        self.tab_widget = QTabWidget()
        layout.addWidget(self.tab_widget)

        # 简介标签页
        self.info_tab = self.create_info_tab()
        self.tab_widget.addTab(self.info_tab, "简介")

        # 简称由来标签页
        self.abbreviation_tab = self.create_abbreviation_tab()
        self.tab_widget.addTab(self.abbreviation_tab, "简称由来")

        # 历史典故标签页
        self.stories_tab = self.create_stories_tab()
        self.tab_widget.addTab(self.stories_tab, "历史典故")

    def create_info_tab(self):
        """创建简介标签页"""
        widget = QWidget()
        layout = QVBoxLayout(widget)

        self.info_content = QTextEdit()
        self.info_content.setReadOnly(True)
        layout.addWidget(self.info_content)

        return widget

    def create_abbreviation_tab(self):
        """创建简称由来标签页"""
        widget = QWidget()
        layout = QVBoxLayout(widget)

        self.abbreviation_content = QTextEdit()
        self.abbreviation_content.setReadOnly(True)
        layout.addWidget(self.abbreviation_content)

        return widget

    def create_stories_tab(self):
        """创建历史典故标签页"""
        widget = QWidget()
        layout = QVBoxLayout(widget)

        self.stories_content = QTextEdit()
        self.stories_content.setReadOnly(True)
        layout.addWidget(self.stories_content)

        return widget

    def show_province_info(self, province_data):
        """显示省份信息"""
        self.current_province = province_data

        # 更新简介标签页
        info_text = f"【省份名称】{province_data['name']}\n\n"
        info_text += f"【简称】{province_data['abbreviation']}\n\n"
        info_text += f"【所属区域】{province_data.get('region', '未知')}\n\n"
        info_text += f"【相邻省份】{', '.join(province_data.get('neighboring_provinces', []))}\n\n"
        self.info_content.setText(info_text)

        # 更新简称由来标签页
        origin = province_data['abbreviation_origin']
        abbrev_text = f"【简称来源】\n{origin['source']}\n\n"
        abbrev_text += f"【历史时期】{origin['period']}\n\n"
        abbrev_text += f"【历史背景】\n{origin['historical_context']}\n\n"
        self.abbreviation_content.setText(abbrev_text)

        # 更新历史典故标签页
        stories = province_data.get('related_stories', [])
        stories_text = "【相关历史典故】\n\n"
        if stories:
            for i, story in enumerate(stories, 1):
                stories_text += f"{i}. {story}\n\n"
        else:
            stories_text += "暂无相关历史典故\n\n"
        self.stories_content.setText(stories_text)

    def clear_info(self):
        """清空信息"""
        self.current_province = None
        self.info_content.clear()
        self.abbreviation_content.clear()
        self.stories_content.clear()
