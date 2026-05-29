from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QPushButton, QLabel, QFrame
)
from PySide6.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PDF Imposition Tool (A5 на А4)")
        self.setMinimumSize(900, 600) # Минимальный размер окна

        # Центральный виджет (основа)
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Главный слой (Горизонтальный: слева настройки, справа файлы)
        self.main_layout = QHBoxLayout(central_widget)
        self.main_layout.setContentsMargins(10, 10, 10, 10)
        self.main_layout.setSpacing(10)

        # --- Левая панель (Настройки) ---
        self.left_panel = QFrame()
        self.left_panel.setFrameShape(QFrame.StyledPanel)
        self.left_layout = QVBoxLayout(self.left_panel)
        
        lbl_settings = QLabel("Здесь будут Настройки печати\nи выбор режима (Booklet, etc)")
        lbl_settings.setAlignment(Qt.AlignCenter)
        self.left_layout.addWidget(lbl_settings)
        self.left_layout.addStretch() # Пружина, прижимающая контент вверх

        # --- Правая панель (Очередь файлов) ---
        self.right_panel = QFrame()
        self.right_panel.setFrameShape(QFrame.StyledPanel)
        self.right_layout = QVBoxLayout(self.right_panel)
        
        lbl_files = QLabel("Здесь будет Очередь файлов\nи Drag & Drop")
        lbl_files.setAlignment(Qt.AlignCenter)
        self.right_layout.addWidget(lbl_files)
        self.right_layout.addStretch()

        # Тестовая кнопка внизу правой панели
        self.btn_test = QPushButton("Сгенерировать PDF (Тест)")
        self.btn_test.setMinimumHeight(40)
        self.right_layout.addWidget(self.btn_test)

        # Добавляем панели в главный слой
        # 1 и 2 - это пропорции (stretch). Правая панель будет в 2 раза шире левой.
        self.main_layout.addWidget(self.left_panel, 1) 
        self.main_layout.addWidget(self.right_panel, 2)