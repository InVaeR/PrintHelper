import os

# Вычисляем корень проекта (на уровень выше директории modules)
_CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(_CURRENT_DIR)

# Ресурсы (статичные)
ASSETS_DIR = os.path.join(PROJECT_ROOT, "assets")
FONTS_DIR = os.path.join(ASSETS_DIR, "fonts")
ICONS_DIR = os.path.join(ASSETS_DIR, "icons")

# Рабочие директории (динамичные, внутри папки temp)
TEMP_DIR = os.path.join(PROJECT_ROOT, "temp")
INPUT_DIR = os.path.join(TEMP_DIR, "input")
OUTPUT_DIR = os.path.join(TEMP_DIR, "output")
TEST_FILES_DIR = os.path.join(TEMP_DIR, "test_files")

def get_font_path(font_name="Roboto-Regular.ttf"):
    """Возвращает абсолютный путь к запрашиваемому шрифту."""
    return os.path.join(FONTS_DIR, font_name)

def ensure_dirs():
    """Проверяет и создает необходимую структуру рабочих папок."""
    for directory in (TEMP_DIR, INPUT_DIR, OUTPUT_DIR, TEST_FILES_DIR):
        os.makedirs(directory, exist_ok=True)