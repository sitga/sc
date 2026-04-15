from PySide6.QtWidgets import (QWidget, QHBoxLayout, QLineEdit, QPushButton, 
                               QComboBox, QFileDialog, QToolButton, QMenu, QFrame)
from PySide6.QtCore import Signal, Qt
from PySide6.QtGui import QIcon, QAction

class TopToolbar(QWidget):
    """顶部工具栏"""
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
        
        # ========== 左侧：标题区域 ==========
        title_label = QPushButton("📁 素材库工作台")
        title_label.setStyleSheet("""
            QPushButton {
                font-size: 20px;
                font-weight: 700;
                color: #1e40af;
                border: none;
                padding: 0 8px 0 0;
                text-align: left;
            }
        """)
        layout.addWidget(title_label)
        
        # 分隔线
        line1 = QFrame()
        line1.setFrameShape(QFrame.VLine)
        line1.setStyleSheet("background: #e2e8f0;")
        line1.setFixedWidth(1)
        layout.addWidget(line1)
        
        layout.addSpacing(8)
        
        # ========== 中间：搜索筛选排序区域 ==========
        # 搜索框 - 更突出
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("🔍 搜索素材名称、标签...")
        self.search_input.setFixedWidth(320)
        self.search_input.textChanged.connect(self.on_search)
        self.search_input.returnPressed.connect(self.on_search_enter)
        layout.addWidget(self.search_input)
        
        layout.addSpacing(8)
        
        # 筛选按钮组容器
        filter_group = QWidget()
        filter_layout = QHBoxLayout(filter_group)
        filter_layout.setContentsMargins(0, 0, 0, 0)
        filter_layout.setSpacing(8)
        
        # 筛选按钮
        self.filter_btn = QToolButton()
        self.filter_btn.setText(" 筛选")
        self.filter_btn.setIcon(QIcon.fromTheme("filter"))
        self.filter_btn.setPopupMode(QToolButton.InstantPopup)
        self.filter_btn.setToolButtonStyle(Qt.ToolButtonTextBesideIcon)
        self.filter_btn.setStyleSheet("""
            QToolButton {
                padding: 10px 18px;
                background: #eff6ff;
                color: #1d4ed8;
                border: 1px solid #bfdbfe;
                border-radius: 8px;
                font-size: 13px;
                font-weight: 500;
            }
            QToolButton:hover {
                background: #dbeafe;
            }
        """)
        self.create_filter_menu()
        filter_layout.addWidget(self.filter_btn)
        
        # 排序按钮
        self.sort_btn = QToolButton()
        self.sort_btn.setText(" 排序")
        self.sort_btn.setIcon(QIcon.fromTheme("view-sort"))
        self.sort_btn.setPopupMode(QToolButton.InstantPopup)
        self.sort_btn.setToolButtonStyle(Qt.ToolButtonTextBesideIcon)
        self.sort_btn.setStyleSheet("""
            QToolButton {
                padding: 10px 18px;
                background: #f0fdf4;
                color: #15803d;
                border: 1px solid #bbf7d0;
                border-radius: 8px;
                font-size: 13px;
                font-weight: 500;
            }
            QToolButton:hover {
                background: #dcfce7;
            }
        """)
        self.create_sort_menu()
        filter_layout.addWidget(self.sort_btn)
        
        layout.addWidget(filter_group)
        
        layout.addSpacing(8)
        
        # 视图切换按钮
        view_group = QWidget()
        view_group.setStyleSheet("""
            QWidget {
                background: #f8fafc;
                border-radius: 8px;
                border: 1px solid #e2e8f0;
            }
        """)
        view_layout = QHBoxLayout(view_group)
        view_layout.setContentsMargins(4, 4, 4, 4)
        view_layout.setSpacing(2)
        
        self.grid_view_btn = QPushButton("▦ 网格")
        self.grid_view_btn.setCheckable(True)
        self.grid_view_btn.setChecked(True)
        self.grid_view_btn.setFixedSize(64, 32)
        self.grid_view_btn.setStyleSheet("""
            QPushButton {
                background: #3b82f6;
                color: white;
                border: none;
                border-radius: 6px;
                font-size: 12px;
                font-weight: 500;
            }
            QPushButton:checked {
                background: #2563eb;
            }
        """)
        view_layout.addWidget(self.grid_view_btn)
        
        self.list_view_btn = QPushButton("☰ 列表")
        self.list_view_btn.setCheckable(True)
        self.list_view_btn.setFixedSize(64, 32)
        self.list_view_btn.setStyleSheet("""
            QPushButton {
                background: transparent;
                color: #64748b;
                border: none;
                border-radius: 6px;
                font-size: 12px;
                font-weight: 500;
            }
            QPushButton:checked {
                background: #2563eb;
                color: white;
            }
        """)
        view_layout.addWidget(self.list_view_btn)
        
        layout.addWidget(view_group)
        
        # 连接视图切换按钮
        self.grid_view_btn.clicked.connect(lambda: self.on_view_changed('grid'))
        self.list_view_btn.clicked.connect(lambda: self.on_view_changed('list'))
        
        layout.addStretch()
        
        # 分隔线
        line2 = QFrame()
        line2.setFrameShape(QFrame.VLine)
        line2.setStyleSheet("background: #e2e8f0;")
        line2.setFixedWidth(1)
        layout.addWidget(line2)
        
        layout.addSpacing(8)
        
        # ========== 右侧：操作区域 ==========
        # 导入按钮 - 更突出
        self.import_btn = QPushButton("📂 导入文件夹")
        self.import_btn.setStyleSheet("""
            QPushButton {
                padding: 10px 24px;
                background: linear-gradient(135deg, #3b82f6 0%, #1d4ed8 100%);
                color: white;
                border: none;
                border-radius: 8px;
                font-size: 13px;
                font-weight: 600;
            }
            QPushButton:hover {
                background: linear-gradient(135deg, #2563eb 0%, #1e40af 100%);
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
            QLineEdit {
                padding: 8px 12px;
                border: 1px solid #d1d5db;
                border-radius: 6px;
                font-size: 13px;
                background: #f9fafb;
            }
            QLineEdit:focus {
                border-color: #3b82f6;
                background: white;
                outline: none;
            }
        """)
    
    def create_filter_menu(self):
        """创建筛选菜单"""
        menu = QMenu(self)
        
        all_action = QAction("全部类型", self)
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
        
        date_action = QAction("按添加时间", self)
        date_action.triggered.connect(lambda: self.sort_triggered.emit('date'))
        menu.addAction(date_action)
        
        name_action = QAction("按文件名", self)
        name_action.triggered.connect(lambda: self.sort_triggered.emit('name'))
        menu.addAction(name_action)
        
        size_action = QAction("按文件大小", self)
        size_action.triggered.connect(lambda: self.sort_triggered.emit('size'))
        menu.addAction(size_action)
        
        type_action = QAction("按类型", self)
        type_action.triggered.connect(lambda: self.sort_triggered.emit('type'))
        menu.addAction(type_action)
        
        rating_action = QAction("按评分", self)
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
            self.grid_view_btn.setStyleSheet("""
                QPushButton {
                    background: #3b82f6;
                    color: white;
                    border: none;
                    border-radius: 6px;
                    font-size: 16px;
                }
                QPushButton:checked {
                    background: #2563eb;
                }
            """)
            self.list_view_btn.setStyleSheet("""
                QPushButton {
                    background: #f3f4f6;
                    color: #374151;
                    border: none;
                    border-radius: 6px;
                    font-size: 16px;
                }
                QPushButton:checked {
                    background: #2563eb;
                    color: white;
                }
            """)
        else:
            self.grid_view_btn.setChecked(False)
            self.list_view_btn.setChecked(True)
            self.grid_view_btn.setStyleSheet("""
                QPushButton {
                    background: #f3f4f6;
                    color: #374151;
                    border: none;
                    border-radius: 6px;
                    font-size: 16px;
                }
                QPushButton:checked {
                    background: #2563eb;
                    color: white;
                }
            """)
            self.list_view_btn.setStyleSheet("""
                QPushButton {
                    background: #3b82f6;
                    color: white;
                    border: none;
                    border-radius: 6px;
                    font-size: 16px;
                }
                QPushButton:checked {
                    background: #2563eb;
                }
            """)
        
        self.view_changed.emit(view_mode)
