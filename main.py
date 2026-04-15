import sys
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import Qt
from app import MaterialLibraryApp

def main():
    QApplication.setHighDpiScaleFactorRoundingPolicy(Qt.HighDpiScaleFactorRoundingPolicy.PassThrough)
    
    app = QApplication(sys.argv)
    app.setApplicationName("Material Library")
    app.setOrganizationName("Creative Tools")
    
    window = MaterialLibraryApp()
    window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
