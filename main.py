"""
中国历史地图 - 省份简称由来应用
"""

import sys
from PyQt5.QtWidgets import QApplication
from src.main_window import MainWindow


def main():
    app = QApplication(sys.argv)
    app.setApplicationName("中国历史地图")
    app.setOrganizationName("HistoryMap")

    window = MainWindow()
    window.show()

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
