import sys
from PySide6.QtWidgets import QApplication
from gui.main_window import MainWindow

def main():
    # Создаем экземпляр приложения
    app = QApplication(sys.argv)
    
    # Добавим немного стиля (сделаем приложение чуть более современным)
    app.setStyle("Fusion")

    # Создаем и показываем главное окно
    window = MainWindow()
    window.show()

    # Запускаем бесконечный цикл обработки событий (Event Loop)
    sys.exit(app.exec())

if __name__ == "__main__":
    main()