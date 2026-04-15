from PySide6.QtWidgets import (QWidget, QHBoxLayout, QLineEdit, QPushButton, 
                               QComboBox, QFileDialog, QToolButton, QMenu, QLabel, QFrame)
from PySide6.QtCore import Signal, Qt
from PySide6.QtGui import QIcon, QAction

class TopToolbar(QWidget):
    """顶部工具栏 - 负责搜索、筛选、排序"""
    search_triggered = Signal(str)
    filter_triggered = Signal(str)
    sort_triggered = Signal(str)
    import_folder_triggered = Signal(str)
    view_changed = Signal(str)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.init_ui()
    
    def init_ui(self):
        layout = QHBoxLayout(self)
        layout.setContentsMargins(20, 16, 20, 16)
        layout.setSpacing(16)
        
        # 左侧：Logo和标题
        title_layout = QHBoxLayout()
        title_layout.setSpacing(8)
        
        logo_label = QLabel("📦")
        logo_label.setStyleSheet("font-size: 24px;")
        title_layout.addWidget(logo_label)
        
        title_label = QLabel("素材库工作台")
        title_label.setStyleSheet("""
            QLabel {
                font-size: 18px;
                font-weight: 700;
                color: #1f2937;
            }
        """)
        title_layout.addWidget(title_label)
        
        layout.addLayout(title_layout)
        
        # 中间：搜索区域
        search_container = QFrame()
        search_container.setStyleSheet("""
            QFrame {
                background: #f3f4f6;
                border-radius: 10px;
            }
        """)
        search_layout = QHBoxLayout(search_container)
        search_layout.setContentsMargins(12, 6, 12, 6)
        search_layout.setSpacing(8)
        
        search_icon = QLabel("🔍")
        search_icon.setStyleSheet("font-size: 14px;")
        search_layout.addWidget(search_icon)
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("搜索素材名称...")
        self.search_input.setFixedWidth(300)
        self.search_input.setStyleSheet("""
            QLineEdit {
                border: none;
                background: transparent;
                font-size: 14px;
                padding: 4px;
            }
        """)
        self.search_input.textChanged.connect(self.on_search)
        self.search_input.returnPressed.connect(self.on_search_enter)
        search_layout.addWidget(self.search_input)
        
        layout.addWidget(search_container)
        
        layout.addStretch()
        
        # 右侧：功能按钮区域
        # 筛选按钮
        self.filter_btn = QPushButton("🔽 筛选")
        self.filter_btn.setStyleSheet(self._get_button_style())
        self.create_filter_menu()
        layout.addWidget(self.filter_btn)
        
        # 排序按钮
        self.sort_btn = QPushButton("📊 排序")
        self.sort_btn.setStyleSheet(self._get_button_style())
        self.create_sort_menu()
        layout.addWidget(self.sort_btn)
        
        # 分隔线
        separator = QFrame()
        separator.setFrameShape(QFrame.VLine)
        separator.setStyleSheet("color: #e5e7eb;")
        separator.setFixedWidth(1)
        layout.addWidget(separator)
        
        # 视图切换按钮
        view_container = QFrame()
        view_container.setStyleSheet("""
            QFrame {
                background: #f3f4f6;
                border-radius: 8px;
            }
        """)
        view_layout = QHBoxLayout(view_container)
        view_layout.setContentsMargins(4, 4, 4, 4)
        view_layout.setSpacing(4)
        
        self.grid_view_btn = QPushButton("▦ 网格")
        self.grid_view_btn.setCheckable(True)
        self.grid_view_btn.setChecked(True)
        self.grid_view_btn.setStyleSheet(self._get_view_button_style(True))
        self.grid_view_btn.clicked.connect(lambda: self.on_view_changed('grid'))
        view_layout.addWidget(self.grid_view_btn)
        
        self.list_view_btn = QPushButton("☰ 列表")
        self.list_view_btn.setCheckable(True)
        self.list_view_btn.setStyleSheet(self._get_view_button_style(False))
        self.list_view_btn.clicked.connect(lambda: self.on_view_changed('list'))
        view_layout.addWidget(self.list_view_btn)
        
        layout.addWidget(view_container)
        
        # 导入按钮
        self.import_btn = QPushButton("+ 导入文件夹")
        self.import_btn.setStyleSheet("""
            QPushButton {
                padding: 10px 20px;
                background: linear-gradient(135deg, #3b82f6 0%, #1d4ed8 100%);
                color: white;
                border: none;
                border-radius: 8px;
                font-size: 14px;
                font-weight: 600;
            }
            QPushButton:hover {
                background: linear-gradient(135deg, #2563eb 0%, #1e40af 100%);
            }
            QPushButton:pressed {
                background: linear-gradient(135deg, #1d4ed8 0%, #1e3a8a 100%);
            }
        """)
        self.import_btn.clicked.connect(self.on_import_folder)
        layout.addWidget(self.import_btn)
        
        # 设置整体样式
        self.setStyleSheet("""
            QWidget {
                background: white;
                border-bottom: 1px solid #e5e7eb;
            }
        """)
    
    def _get_button_style(self):
        return """
            QPushButton {
                padding: 10px 16px;
                background: #f3f4f6;
                border: none;
                border-radius: 8px;
                font-size: 13px;
                font-weight: 500;
                color: #374151;
            }
            QPushButton:hover {
                background: #e5e7eb;
            }
            QPushButton:pressed {
                background: #d1d5db;
            }
        """
    
    def _get_view_button_style(self, is_active):
        if is_active:
            return """
                QPushButton {
                    padding: 8px 16px;
                    background: #3b82f6;
                    color: white;
                    border: none;
                    border-radius: 6px;
                    font-size: 13px;
                    font-weight: 500;
                }
            """
        else:
            return """
                QPushButton {
                    padding: 8px 16px;
                    background: transparent;
                    color: #6b7280;
                    border: none;
                    border-radius: 6px;
                    font-size: 13px;
                    font-weight: 500;
                }
                QPushButton:hover {
                    background: #e5e7eb;
                    color: #374151;
                }
            """
    
    def create_filter_menu(self):
        """创建筛选菜单"""
        menu = QMenu(self)
        menu.setStyleSheet("""
            QMenu {
                background: white;
                border: 1px solid #e5e7eb;
                border-radius: 8px;
                padding: 8px;
            }
            QMenu::item {
                padding: 10px 16px;
                border-radius: 6px;
            }
            QMenu::item:selected {
                background: #eff6ff;
                color: #1d4ed8;
            }
        """)
        
        all_action = QAction("📁 全部类型", self)
        all_action.triggered.connect(lambda: self.filter_triggered.emit('all'))
        menu.addAction(all_action)
        
        menu.addSeparator()
        
        image_action = QAction("🖼️ 图片", self)
        image_action.triggered.connect(lambda: self.filter_triggered.emit('image'))
        menu.addAction(image_action)
        
        video_action = QAction("🎬 视频", self)
        video_action.triggered.connect(lambda: self.filter_triggered.emit('video'))
        menu.addAction(video_action)
        
        audio_action = QAction("🎵 音频", self)
        audio_action.triggered.connect(lambda: self.filter_triggered.emit('audio'))
        menu.addAction(audio_action)
        
        doc_action = QAction("📄 文档", self)
        doc_action.triggered.connect(lambda: self.filter_triggered.emit('document'))
        menu.addAction(doc_action)
        
        menu.addSeparator()
        
        favorite_action = QAction("⭐ 收藏", self)
        favorite_action.triggered.connect(lambda: self.filter_triggered.emit('favorite'))
        menu.addAction(favorite_action)
        
        self.filter_btn.setMenu(menu)
    
    def create_sort_menu(self):
        """创建排序菜单"""
        menu = QMenu(self)
        menu.setStyleSheet("""
            QMenu {
                background: white;
                border: 1px solid #e5e7eb;
                border-radius: 8px;
                padding: 8px;
            }
            QMenu::item {
                padding: 10px 16px;
                border-radius: 6px;
            }
            QMenu::item:selected {
                background: #eff6ff;
                color: #1d4ed8;
            }
        """)
        
        date_action = QAction("📅 按添加时间", self)
        date_action.triggered.connect(lambda: self.sort_triggered.emit('date'))
        menu.addAction(date_action)
        
        name_action = QAction("🔤 按文件名", self)
        name_action.triggered.connect(lambda: self.sort_triggered.emit('name'))
        menu.addAction(name_action)
        
        size_action = QAction("📦 按文件大小", self)
        size_action.triggered.connect(lambda: self.sort_triggered.emit('size'))
        menu.addAction(size_action)
        
        type_action = QAction("🏷️ 按类型", self)
        type_action.triggered.connect(lambda: self.sort_triggered.emit('type'))
        menu.addAction(type_action)
        
        rating_action = QAction("⭐ 按评分", self)
        rating_action.triggered.connect(lambda: self.sort_triggered.emit('rating'))
        menu.addAction(rating_action)
        
        self.sort_btn.setMenu(menu)
    
    def on_search(self):
        """搜索输入变化"""
        query = self.search_input.text().strip()
        if len(query) >= 2 or len(query) == 0:
            self.search_triggered.emit(query)
    
    def on_search_enter(self):
        """按回车搜索"""
        query = self.search_input.text().strip()
        self.search_triggered.emit(query)
    
    def on_import_folder(self):
        """导入文件夹"""
        folder_path = QFileDialog.getExistingDirectory(
            self, "选择素材文件夹", "", QFileDialog.ShowDirsOnly
        )
        if folder_path:
            self.import_folder_triggered.emit(folder_path)
    
    def on_view_changed(self, view_mode: str):
        """视图切换"""
        if view_mode == 'grid':
            self.grid_view_btn.setChecked(True)
            self.list_view_btn.setChecked(False)
            self.grid_view_btn.setStyleSheet(self._get_view_button_style(True))
            self.list_view_btn.setStyleSheet(self._get_view_button_style(False))
        else:
            self.grid_view_btn.setChecked(False)
            self.list_view_btn.setChecked(True)
            self.grid_view_btn.setStyleSheet(self._get_view_button_style(False))
            self.list_view_btn.setStyleSheet(self._get_view_button_style(True))
        
        self.view_changed.emit(view_mode)
