from PySide6.QtWidgets import (QWidget, QVBoxLayout, QTreeWidget, QTreeWidgetItem,
                               QPushButton, QScrollArea, QFrame, QHBoxLayout, QLabel, QInputDialog)
from PySide6.QtCore import Signal, Qt
from PySide6.QtGui import QIcon, QFont

class LeftPanel(QWidget):
    """左侧导航面板 - 负责分类、文件夹、标签"""
    category_selected = Signal(str)
    folder_selected = Signal(int)
    tag_selected = Signal(int)
    add_folder_requested = Signal()  # 添加文件夹请求信号
    add_tag_requested = Signal()  # 添加标签请求信号
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.init_ui()
    
    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        # 面板标题
        header = QWidget()
        header.setStyleSheet("background: #f1f5f9; border-bottom: 1px solid #e2e8f0;")
        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(16, 16, 16, 16)
        
        header_title = QLabel("📂 导航")
        header_title.setFont(QFont("", 13, QFont.Bold))
        header_title.setStyleSheet("color: #1e293b;")
        header_layout.addWidget(header_title)
        header_layout.addStretch()
        
        layout.addWidget(header)
        
        # 滚动区域
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        scroll.setFrameShape(QFrame.NoFrame)
        
        scroll_content = QWidget()
        scroll_layout = QVBoxLayout(scroll_content)
        scroll_layout.setContentsMargins(12, 16, 12, 16)
        scroll_layout.setSpacing(24)
        
        # 分类浏览
        scroll_layout.addWidget(self.create_category_section())
        
        # 文件夹
        scroll_layout.addWidget(self.create_folder_section())
        
        # 标签
        scroll_layout.addWidget(self.create_tag_section())
        
        scroll_layout.addStretch()
        
        scroll.setWidget(scroll_content)
        layout.addWidget(scroll)
        
        # 样式
        self.setStyleSheet("""
            QWidget {
                background: #f8fafc;
            }
            QScrollArea {
                border: none;
                background: #f8fafc;
            }
        """)
        
        self.setFixedWidth(220)
    
    def create_category_section(self):
        """创建分类浏览区域"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)
        
        # 标题
        title = QLabel("📑 分类浏览")
        title.setFont(QFont("", 11, QFont.Bold))
        title.setStyleSheet("color: #64748b; padding: 4px 0;")
        layout.addWidget(title)
        
        # 分类按钮
        categories = [
            ('all', '📁 全部素材', '#3b82f6'),
            ('image', '🖼️ 图片', '#10b981'),
            ('video', '🎬 视频', '#f59e0b'),
            ('audio', '🎵 音频', '#8b5cf6'),
            ('document', '📄 文档', '#ec4899'),
            ('favorite', '⭐ 收藏', '#ef4444'),
        ]
        
        self.category_buttons = {}
        for cat_id, label, color in categories:
            btn = QPushButton(label)
            btn.setFixedHeight(38)
            btn.setCheckable(True)
            btn.setStyleSheet(f"""
                QPushButton {{
                    text-align: left;
                    padding: 0 12px;
                    border: none;
                    border-radius: 8px;
                    font-size: 13px;
                    color: #475569;
                    background: transparent;
                }}
                QPushButton:hover {{
                    background: #e2e8f0;
                    color: #1e293b;
                }}
                QPushButton:checked {{
                    background: {color}15;
                    color: {color};
                    font-weight: 600;
                }}
            """)
            btn.clicked.connect(lambda checked, c=cat_id: self.on_category_clicked(c))
            layout.addWidget(btn)
            self.category_buttons[cat_id] = btn
        
        # 默认选中"全部素材"
        self.category_buttons['all'].setChecked(True)
        
        return widget
    
    def create_folder_section(self):
        """创建文件夹区域"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)
        
        # 标题行
        title_layout = QHBoxLayout()
        title_layout.setContentsMargins(0, 0, 0, 0)
        
        title = QLabel("📂 文件夹")
        title.setFont(QFont("", 11, QFont.Bold))
        title.setStyleSheet("color: #64748b; padding: 4px 0;")
        title_layout.addWidget(title)
        
        title_layout.addStretch()
        
        add_btn = QPushButton("+")
        add_btn.setFixedSize(24, 24)
        add_btn.setStyleSheet("""
            QPushButton {
                border: none;
                border-radius: 6px;
                color: #64748b;
                font-size: 16px;
                font-weight: bold;
                background: transparent;
            }
            QPushButton:hover {
                background: #e2e8f0;
                color: #1e293b;
            }
        """)
        add_btn.clicked.connect(self.on_add_folder_clicked)
        title_layout.addWidget(add_btn)
        
        layout.addLayout(title_layout)
        
        # 文件夹树
        self.folder_tree = QTreeWidget()
        self.folder_tree.setHeaderHidden(True)
        self.folder_tree.setRootIsDecorated(False)
        self.folder_tree.setFrameShape(QFrame.NoFrame)
        self.folder_tree.setStyleSheet("""
            QTreeWidget {
                background: transparent;
                border: none;
                font-size: 13px;
            }
            QTreeWidget::item {
                height: 34px;
                padding-left: 8px;
                border-radius: 6px;
            }
            QTreeWidget::item:hover {
                background: #e2e8f0;
            }
            QTreeWidget::item:selected {
                background: #3b82f6;
                color: white;
            }
        """)
        self.folder_tree.itemClicked.connect(self.on_folder_clicked)
        
        layout.addWidget(self.folder_tree)
        
        return widget
    
    def create_tag_section(self):
        """创建标签区域"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)
        
        # 标题行
        title_layout = QHBoxLayout()
        title_layout.setContentsMargins(0, 0, 0, 0)
        
        title = QLabel("🏷️ 标签")
        title.setFont(QFont("", 11, QFont.Bold))
        title.setStyleSheet("color: #64748b; padding: 4px 0;")
        title_layout.addWidget(title)
        
        title_layout.addStretch()
        
        add_btn = QPushButton("+")
        add_btn.setFixedSize(24, 24)
        add_btn.setStyleSheet("""
            QPushButton {
                border: none;
                border-radius: 6px;
                color: #64748b;
                font-size: 16px;
                font-weight: bold;
                background: transparent;
            }
            QPushButton:hover {
                background: #e2e8f0;
                color: #1e293b;
            }
        """)
        add_btn.clicked.connect(self.on_add_tag_clicked)
        title_layout.addWidget(add_btn)
        
        layout.addLayout(title_layout)
        
        # 标签容器
        self.tag_container = QWidget()
        self.tag_layout = QVBoxLayout(self.tag_container)
        self.tag_layout.setContentsMargins(0, 4, 0, 0)
        self.tag_layout.setSpacing(6)
        
        layout.addWidget(self.tag_container)
        
        return widget
    
    def on_category_clicked(self, category_id):
        """分类按钮点击事件"""
        # 取消其他按钮的选中状态
        for cat_id, btn in self.category_buttons.items():
            if cat_id != category_id:
                btn.setChecked(False)
        
        # 确保当前按钮被选中
        self.category_buttons[category_id].setChecked(True)
        
        # 清除文件夹选择
        self.folder_tree.clearSelection()
        
        self.category_selected.emit(category_id)
    
    def on_add_folder_clicked(self):
        """添加文件夹按钮点击"""
        self.add_folder_requested.emit()
    
    def on_add_tag_clicked(self):
        """添加标签按钮点击"""
        self.add_tag_requested.emit()
    
    def set_folders(self, folders: list):
        """设置文件夹列表"""
        self.folder_tree.clear()
        
        for folder in folders:
            item = QTreeWidgetItem(self.folder_tree)
            item.setText(0, f"📂 {folder['name']}")
            item.setData(0, Qt.UserRole, folder['id'])
            self.folder_tree.addTopLevelItem(item)
    
    def set_tags(self, tags: list):
        """设置标签列表"""
        # 清除旧标签
        for i in reversed(range(self.tag_layout.count())):
            self.tag_layout.itemAt(i).widget().setParent(None)
        
        if not tags:
            # 显示空状态
            empty_label = QLabel("暂无标签")
            empty_label.setStyleSheet("color: #94a3b8; font-size: 12px; padding: 8px;")
            self.tag_layout.addWidget(empty_label)
            return
        
        # 添加新标签
        for tag in tags:
            btn = QPushButton(f"● {tag['name']}")
            btn.setFixedHeight(30)
            btn.setStyleSheet(f"""
                QPushButton {{
                    text-align: left;
                    padding: 0 10px;
                    border: none;
                    border-radius: 6px;
                    font-size: 12px;
                    color: {tag['color']};
                    background: {tag['color']}15;
                }}
                QPushButton:hover {{
                    background: {tag['color']}30;
                }}
            """)
            btn.clicked.connect(lambda checked, t=tag['id']: self.tag_selected.emit(t))
            self.tag_layout.addWidget(btn)
    
    def on_folder_clicked(self, item, column):
        """文件夹点击事件"""
        folder_id = item.data(0, Qt.UserRole)
        
        # 取消分类按钮的选中状态
        for btn in self.category_buttons.values():
            btn.setChecked(False)
        
        self.folder_selected.emit(folder_id)
