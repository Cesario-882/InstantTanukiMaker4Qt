# Copyright (C) 2026 Cesario-882
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.

"""用于处理刚打开程序还没导入素材的情况"""

from PySide6.QtWidgets import (QWidget, QVBoxLayout, QLabel, QPushButton,
                               QFrame)
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QPixmap, QIcon

class EmptyHintWidget(QWidget):
    """空素材引导提示（固定尺寸，不撑爆布局）"""
    import_clicked = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("EmptyHintWidget")
        # 关键：固定最小尺寸，防止布局被撑开或收缩
        self.setMinimumSize(320, 240)
        self.setMaximumSize(640, 480)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(12)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # 图标（用 Unicode 占位，或替换成 QPixmap 加载 svg）
        icon_label = QLabel("📁")
        icon_label.setStyleSheet("font-size: 48px; color: #888;")
        icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(icon_label)

        # 主标题
        title = QLabel("还没有素材")
        title.setStyleSheet("font-size: 16px; font-weight: bold; color: #ccc;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        # 副标题（说明当前状态 + 推荐操作）
        desc = QLabel(
            "将素材拖放到此处，或使用 .tzst 导入包\n"
            "推荐格式：PNG / SVG，单文件 ≤ 2MB"
        )
        desc.setStyleSheet("font-size: 12px; color: #888; line-height: 1.6;")
        desc.setAlignment(Qt.AlignmentFlag.AlignCenter)
        desc.setWordWrap(True)
        layout.addWidget(desc)

        # 操作按钮（触发导入）
        self.import_btn = QPushButton("导入素材 (.tzst)")
        self.import_btn.setMinimumHeight(32)
        self.import_btn.clicked.connect(self.import_clicked)
        layout.addWidget(self.import_btn)

        # 拖拽支持（可选，若父容器已处理可省略）
        self.setAcceptDrops(True)

    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()

    def dropEvent(self, event):
        # 交给父容器处理实际逻辑，这里只负责转发
        if self.parent():
            self.parent().dropEvent(event)
