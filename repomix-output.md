# Directory Structure
```
.gitignore
assets/fonts/Roboto-Regular.ttf
assets/icons/book.svg
assets/icons/edit.svg
assets/icons/eye.svg
assets/icons/out.svg
assets/icons/picture.svg
assets/icons/png/edit-64px.png
assets/icons/png/out-64px.png
assets/icons/png/print-64px.png
assets/icons/print.svg
assets/icons/trash.svg
docs/DOC.MD
docs/SPEC.MD
modules/builder.py
modules/calibration.py
modules/geometry.py
README.MD
requirements.txt
```

# Files

## File: docs/DOC.MD
````markdown
# Документация кода

## Дерево проекта

```text
PrintHelper/
├─ assets/
│  ├─ fonts/
│  │  └─ Roboto-Regular.ttf
│  └─ icons/
│     ├─ book.svg
│     ├─ edit.svg
│     ├─ eye.svg
│     ├─ out.svg
│     ├─ picture.svg
│     ├─ print.svg
│     └─ trash.svg
├─ docs/
│  ├─ DOC.MD
│  └─ SPEC.MD
├─ modules/
│  ├─ __pycache__/
│  │  └─ geometry.cpython-314.pyc
│  ├─ builder.py
│  ├─ calibration.py
│  └─ geometry.py
├─ temp/
│  ├─ input/
│  ├─ output/
│  │  └─ calibration_test.pdf
│  └─ test_files/
│     ├─ centered_output.pdf
│     ├─ Print test A5-1.png
│     ├─ Print test A5-2.png
│     └─ Print test A5-4.pdf
├─ .gitignore
├─ README.MD
└─ requirements.txt
```

## Описание ключевых модулей
````

## File: docs/SPEC.MD
````markdown
# Техническое задание

**Проект:** Приложение для предпечатной подготовки (Print Helper Tool) для домашних принтеров.
**Цель:** Автоматизация процесса компоновки (спуска полос) страниц формата А5 на листы А4 для двусторонней печати с учетом аппаратных погрешностей непромышленных принтеров.

## 1. Общее описание

Десктопное приложение с графическим интерфейсом (GUI), которое принимает на вход готовые страницы (PDF, PNG), формирует правильную последовательность для печати (одиночные карточки, брошюры, тетради под сшивание) и генерирует готовые PDF-файлы формата А4.
Главная особенность программы — **встроенный инструмент калибровки** и гибкая система компенсации неточностей печати домашнего принтера (сдвиги, перевороты, разделение на лицевую и оборотную стороны), с возможностью сохранения профилей принтеров.

## 2. Входные и выходные данные

### 2.1. Входные данные

- **Форматы:** `.pdf` (многостраничные или одностраничные), `.png`.
- **Ожидаемый размер:** Исходники в формате A5 (или масштабируемые до А5).
- **Обработка ввода:**
  - Естественная сортировка (Natural Sort) при массовой загрузке.
  - Единый список (очередь страниц).
  - Интерактивное изменение порядка страниц методом Drag & Drop.

### 2.2. Выходные данные

- **Формат:** Итоговый файл `.pdf` строго в формате A4.
- **Количество файлов:** Один файл (для авто-дуплекса) или два файла (Лицо и Оборот для ручной двусторонней печати).

## 3. Режимы компоновки (Спуск полос)

### 3.1. Печать по центру (1x A5 на 1x A4)

Одна страница А5 размещается по центру листа А4 (книжная ориентация).

С опциями добавления линий обрезки или рамки.
Учитываются настройки для страниц и принтера.

### 3.2. Брошюра (Booklet)

Две страницы А5 на одном листе А4 (альбомная ориентация). Спуск полос для складывания тетради пополам. Авто-дополнение пустыми страницами до кратности 4.

### 3.3. Тетради для сшивания (Signatures)

Разбивка документа на блоки (тетради) по 4, 8, 12, 16, 20, 24 или 32 страницы. Каждая тетрадь компонуется как отдельная микро-брошюра для последующего сшивания книги нитками.

## 4. Калибровка принтера и Профили (Ключевая особенность)

Для настройки идеального совпадения сторон программа генерирует системный тестовый документ. Который позволяет определить настройки для профиля.

### 4.1. Режим генерации калибровочного теста

При нажатии специальной кнопки программа без участия пользовательских файлов генерирует тестовый PDF на 4 страницы (2 листа А4 для двусторонней печати).
**Дизайн калибровочных страниц содержит:**

1. **Индикаторы направления:** Большие стрелки "ВЕРХ" (TOP) на каждой странице для проверки необходимости переворота оборота на 180°.
2. **Маркеры порядка:** Крупные цифры 1, 2, 3, 4 для проверки необходимости реверса (Reverse Order).
3. **Мишени смещения (Сетка):** На нечетных страницах (лицо) печатается точное перекрестие по центру и углам. На четных (оборот) — миллиметровая шкала (линейка). Это позволяет на просвет точно определить погрешность захвата бумаги принтером в миллиметрах по осям X и Y.

### 4.2. Сохранение профилей принтеров

После проведения калибровочного теста пользователь вписывает полученные данные в настройки и может сохранить их как "Профиль принтера" (например, "Epson L3150 Duplex", "Canon Manual"). Профиль сохраняет параметры: смещения X/Y, реверс, поворот 180.

## 5. Настройки геометрии и вывода

- **Метки реза (Crop Marks):** Тонкие линии для резака/ножниц по углам границ А5.
- **Смещение Лицевой стороны (Front X/Y):** Сдвиг изображения на лицевой стороне в мм.
- **Смещение Оборотной стороны (Back X/Y):** Сдвиг изображения на оборотной стороне в мм.

### 5.1. Режимы генерации файлов (Экспорт)

- **Авто-дуплекс (1 файл):** Листы идут строго друг за другом.
- **Ручная двусторонняя печать (2 файла):** Генерация `[Имя]_FRONT.pdf` и `[Имя]_BACK.pdf`.
  - _Модификатор Обратный порядок (Reverse Order):_ Файл оборота сохраняется с конца в начало (для принтеров, выдающих бумагу "лицом вверх").
  - _Модификатор Поворот на 180° (Flip 180):_ Страницы в файле оборота переворачиваются "вверх ногами".

## 6. Пользовательский интерфейс (GUI)

Интерфейс разделен на логические блоки:

1. **Верхняя панель:** Выбор профиля принтера, кнопка "Сохранить профиль", кнопка **"Сгенерировать тест калибровки"**.
2. **Левая панель (Ввод):** Кнопки добавления файлов, список страниц (ListWidget с Drag & Drop и нумерацией).
3. **Центральная панель (Настройки):**
    - Режимы: Центр, Брошюра, Тетради (выбор объема).
    - Геометрия: Метки реза (Вкл/Выкл), Смещения X/Y (Лицо и Оборот).
    - Вывод: 1 файл / 2 файла (с галками Реверс и Поворот 180).
4. **Нижняя панель (Управление):** Инфо (страниц А5 -> листов А4), кнопка "Сгенерировать PDF".

## 7. Технологический стек

- **Язык программирования:** Python 3.9+
- **GUI Фреймворк:** PyQt6 (или PySide6).
- **Обработка PDF:** `PyMuPDF` (`fitz`) — для создания холстов, наложения элементов, рисования векторной графики (мишени калибровки, метки реза).
- **Обработка изображений (PNG):** `Pillow` (PIL) — нормализация изображений перед вставкой.
- **Хранение профилей:** Формат `JSON` (сохранение словаря с настройками в локальный файл настроек `settings.json`).

## 8. Этапы разработки

- [x] **Ядро (Core PDF & Geometry):** Создание листов А4, центрирование, рисование меток реза.
- [x] **Модуль Калибровки:** Написание функции генерации 4-страничного тестового PDF с линейками и маркерами.
- [ ] **Модуль спуска полос:** Алгоритмы Брошюры и Тетрадей (кратность 4).
- [ ] **Модуль экспорта:** Разделение на Лицо/Оборот, модификаторы (реверс, 180°).
- [ ] **Модуль GUI и Профили:** Интерфейс на PyQt, связка с ядром, логика сохранения/загрузки JSON с профилями калибровки.
````

## File: modules/builder.py
````python
import fitz
import os
from geometry import (
    MM_TO_PT, A4_WIDTH_PT, A4_HEIGHT_PT, 
    A5_WIDTH_PT, A5_HEIGHT_PT, draw_crop_marks
)

def build_centered_pdf(input_files, output_path, config):
    """
    Собирает PDF в режиме 'Centered' (1 страница А5 по центру А4).
    input_files: список путей к файлам (.png, .jpg, .pdf)
    """
    doc_out = fitz.open()
    
    # 1. Нормализация входных данных (разворачиваем многостраничные PDF в единую очередь)
    pages_queue = []
    open_docs = [] # Храним ссылки на открытые PDF, чтобы закрыть их в конце
    
    for path in input_files:
        ext = os.path.splitext(path)[1].lower()
        if ext == '.pdf':
            src_doc = fitz.open(path)
            open_docs.append(src_doc)
            for page_num in range(len(src_doc)):
                pages_queue.append({'type': 'pdf', 'doc': src_doc, 'page_num': page_num})
        elif ext in ['.png', '.jpg', '.jpeg']:
            pages_queue.append({'type': 'image', 'path': path})
        else:
            print(f"Пропущен неподдерживаемый файл: {path}")

    # 2. Обработка очереди и верстка на А4
    for idx, item in enumerate(pages_queue):
        page_out = doc_out.new_page(width=A4_WIDTH_PT, height=A4_HEIGHT_PT)
        
        # Определяем, лицо это или оборот (idx: 0=Лицо, 1=Оборот, 2=Лицо...)
        is_front = (idx % 2 == 0)
        
        # Берем смещения из конфигурации
        offset_x_mm = config["offset_front_x"] if is_front else config["offset_back_x"]
        offset_y_mm = config["offset_front_y"] if is_front else config["offset_back_y"]
        
        # Вычисляем базовые координаты для центра А4
        center_x = A4_WIDTH_PT / 2
        center_y = A4_HEIGHT_PT / 2
        
        # Добавляем пользовательское смещение калибровки
        center_x += (offset_x_mm * MM_TO_PT)
        center_y += (offset_y_mm * MM_TO_PT)
        
        # Вычисляем финальный прямоугольник (Rect) куда вставим А5
        x0 = center_x - (A5_WIDTH_PT / 2)
        y0 = center_y - (A5_HEIGHT_PT / 2)
        x1 = center_x + (A5_WIDTH_PT / 2)
        y1 = center_y + (A5_HEIGHT_PT / 2)
        target_rect = fitz.Rect(x0, y0, x1, y1)
        
        # Вставка контента (Масштабирование происходит автоматически в рамки target_rect)
        if item['type'] == 'pdf':
            page_out.show_pdf_page(target_rect, item['doc'], item['page_num'])
        elif item['type'] == 'image':
            page_out.insert_image(target_rect, filename=item['path'])
            
        # Отрисовка меток реза
        if config["show_crop_marks"]:
            shape = page_out.new_shape()
            draw_crop_marks(
                shape, x0, y0, x1, y1,
                offset_pt=config["crop_offset_mm"] * MM_TO_PT,
                length_pt=config["crop_length_mm"] * MM_TO_PT,
                line_width=config["base_line_width"]
            )
            shape.commit()

    # Сохраняем результат
    doc_out.save(output_path)
    doc_out.close()
    
    # Очищаем память
    for doc in open_docs:
        doc.close()
        
    print(f"Готово! Скомпоновано страниц: {len(pages_queue)}. Файл: {os.path.abspath(output_path)}")

# --- Блок для тестирования ---
if __name__ == "__main__":
    # Папка с тестовыми исходниками (создадим на лету, если нет)
    test_dir = os.path.join(os.path.dirname(__file__), "..", "temp", "test_files")
    
    test_config = {
        "offset_front_x": 0.0,
        "offset_front_y": 0.0,
        "offset_back_x": 10.0,   # Специально ставим 10 мм, чтобы визуально увидеть смещение
        "offset_back_y": 10.0,   
        "show_crop_marks": True,
        "crop_offset_mm": 2.0,
        "crop_length_mm": 8.0,
        "base_line_width": 0.5
    }
    
    # Укажи тут имя своей картинки, которую кинул в папку! Напишем её два раза для лица и оборота
    files = [
        os.path.join(test_dir, "Print test A5-1.png"),
        os.path.join(test_dir, "Print test A5-2.png"),
        os.path.join(test_dir, "Print test A5-4.pdf"),
    ]
    
    out_file = os.path.join(test_dir, "centered_output.pdf")
    build_centered_pdf(files, out_file, test_config)
````

## File: README.MD
````markdown
# PrintHelper

Инструмент для подготовки PDF и PNG файлов (A5) к печати на домашнем принтере (A4).

## Возможности

- Загрузка PDF и PNG файлов формата A5.
- Три режима раскладки:
  - **Centered** — одна страница A5 по центру A4 с линиями отреза.
  - **Booklet** — единая брошюра (одна тетрадь).
  - **Signatures** — многотетрадная раскладка (книжный блок).
- Поддержка одностороннего и двустороннего вывода (auto-duplex / manual duplex).
- Калибровка принтера: смещения по X/Y для лицевой и оборотной стороны.
- Профили принтеров.

## Требования

- Windows
- Python 3.11+

## Установка

```bash
git clone https://github.com/InVaeR/PrintHelper.git
cd PrintHelper
```

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Запуск

```bash
```

## Статус

В разработке.
````

## File: .gitignore
````
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
dist/
*.egg-info/
.eggs/

# Virtual environments
venv/
.venv/
env/
ENV/

# IDE
.idea/
.vscode/
*.swp
*.swo

# OS
Thumbs.db
desktop.ini

# Project
*.spec
temp/
output/
test_files/
````

## File: modules/calibration.py
````python
import fitz
import os
from geometry import (
    MM_TO_PT, A4_WIDTH_PT, A4_HEIGHT_PT, 
    A5_WIDTH_PT, A5_HEIGHT_PT, draw_crop_marks
)

# Динамическое вычисление пути к проекту
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(CURRENT_DIR)
FONT_FILE = os.path.join(PROJECT_ROOT, "assets", "fonts", "Roboto-Regular.ttf")

FONT_NAME = "Roboto"

def draw_centered_text(page, y_pos, text, fontsize=16, color=(0, 0, 0)):
    """Рисует текст ровно по центру страницы по горизонтали."""
    # Увеличил высоту rect, чтобы текст точно помещался и не обрезался
    rect = fitz.Rect(0, y_pos, A4_WIDTH_PT, y_pos + fontsize * 2.5)
    page.insert_textbox(rect, text, fontsize=fontsize, fontname=FONT_NAME, align=fitz.TEXT_ALIGN_CENTER, color=color)

def draw_base_page_elements(page, title, page_num, config):
    """Рисует базовые элементы: стрелку 'ВЕРХ', заголовок и номер страницы. Вызывается для ВСЕХ страниц."""
    center_x = A4_WIDTH_PT / 2
    
    # 1. Сначала рисуем геометрию стрелки
    shape = page.new_shape()
    shape.draw_line(fitz.Point(center_x, 35 * MM_TO_PT), fitz.Point(center_x, 15 * MM_TO_PT))
    shape.draw_polyline([
        fitz.Point(center_x - 4 * MM_TO_PT, 19 * MM_TO_PT),
        fitz.Point(center_x, 15 * MM_TO_PT),
        fitz.Point(center_x + 4 * MM_TO_PT, 19 * MM_TO_PT)
    ])
    shape.finish(color=(0, 0, 0), width=config["base_line_width"] * 1.5)
    
    # ВАЖНО: сохраняем графику (commit) ПЕРЕД добавлением текста!
    shape.commit() 
    
    # 2. Теперь безопасно добавляем текст
    draw_centered_text(page, 38 * MM_TO_PT, "ВЕРХ", fontsize=14)
    draw_centered_text(page, 55 * MM_TO_PT, f"{title} (СТРАНИЦА {page_num})", fontsize=18)

def draw_calibration_grid(page, is_front, config):
    """Рисует мишени калибровки, рамку А5 и квадрат."""
    center_x = A4_WIDTH_PT / 2
    center_y = A4_HEIGHT_PT / 2
    shape = page.new_shape()

    # --- РАМКА А5 ---
    a5_x0 = center_x - (A5_WIDTH_PT / 2)
    a5_y0 = center_y - (A5_HEIGHT_PT / 2)
    a5_x1 = center_x + (A5_WIDTH_PT / 2)
    a5_y1 = center_y + (A5_HEIGHT_PT / 2)

    if config["show_a5_frame"]:
        shape.draw_line(fitz.Point(a5_x0, a5_y0), fitz.Point(a5_x1, a5_y0))
        shape.draw_line(fitz.Point(a5_x1, a5_y0), fitz.Point(a5_x1, a5_y1))
        shape.draw_line(fitz.Point(a5_x1, a5_y1), fitz.Point(a5_x0, a5_y1))
        shape.draw_line(fitz.Point(a5_x0, a5_y1), fitz.Point(a5_x0, a5_y0))
        shape.finish(color=(0.7, 0.7, 0.7), width=config["base_line_width"], dashes="[4 4]")

    # --- МЕТКИ РЕЗА ---
    if config["show_crop_marks"]:
        draw_crop_marks(
            shape, a5_x0, a5_y0, a5_x1, a5_y1, 
            offset_pt=config["crop_offset_mm"] * MM_TO_PT, 
            length_pt=config["crop_length_mm"] * MM_TO_PT,
            line_width=config["base_line_width"]
        )

    # --- МИШЕНИ ---
    if is_front:
        # Лицо: Перекрестие
        shape.draw_line(fitz.Point(center_x - 20 * MM_TO_PT, center_y), fitz.Point(center_x + 20 * MM_TO_PT, center_y))
        shape.draw_line(fitz.Point(center_x, center_y - 20 * MM_TO_PT), fitz.Point(center_x, center_y + 20 * MM_TO_PT))
        shape.finish(color=(1, 0, 0), width=config["base_line_width"])
    else:
        # Оборот: Сетка
        shape.draw_line(fitz.Point(center_x - 30 * MM_TO_PT, center_y), fitz.Point(center_x + 30 * MM_TO_PT, center_y))
        shape.draw_line(fitz.Point(center_x, center_y - 30 * MM_TO_PT), fitz.Point(center_x, center_y + 30 * MM_TO_PT))
        
        for mm in range(-25, 26):
            if mm == 0: continue
            tick_len = 3 if mm % 5 == 0 else 1.5
            x_pos = center_x + (mm * MM_TO_PT)
            y_pos = center_y + (mm * MM_TO_PT)
            
            shape.draw_line(fitz.Point(x_pos, center_y - tick_len * MM_TO_PT), fitz.Point(x_pos, center_y + tick_len * MM_TO_PT))
            shape.draw_line(fitz.Point(center_x - tick_len * MM_TO_PT, y_pos), fitz.Point(center_x + tick_len * MM_TO_PT, y_pos))
            
            # Цифры на сетке вставляются прямо в shape
            if mm % 5 == 0:
                shape.insert_text(fitz.Point(x_pos - 2, center_y + 6 * MM_TO_PT), str(abs(mm)), fontsize=6, fontname=FONT_NAME, color=(0, 0, 1))
                shape.insert_text(fitz.Point(center_x + 4 * MM_TO_PT, y_pos + 2), str(abs(mm)), fontsize=6, fontname=FONT_NAME, color=(0, 0, 1))
        shape.finish(color=(0, 0, 1), width=config["base_line_width"])

    # --- КВАДРАТ 1х1 см ---
    sq_y = center_y + 60 * MM_TO_PT
    shape.draw_rect(fitz.Rect(center_x - 5 * MM_TO_PT, sq_y, center_x + 5 * MM_TO_PT, sq_y + 10 * MM_TO_PT))
    shape.finish(color=(0, 0, 0), width=config["base_line_width"])

    # ВАЖНО: Коммитим графику перед текстом!
    shape.commit()

    # Текст под квадратом (после shape.commit)
    draw_centered_text(page, sq_y - 5 * MM_TO_PT, "Контроль масштаба (10x10 мм)", fontsize=8)

def draw_instruction_text(page):
    """Текст инструкции для 3-й страницы."""
    instructions = (
        "1. Распечатайте первые две страницы этого документа с двух сторон (дуплекс).\n"
        "2. Убедитесь, что в настройках принтера выбран масштаб 100% (Реальный размер).\n"
        "3. Измерьте квадрат 'Контроль масштаба' линейкой — он должен быть ровно 10х10 мм.\n"
        "4. Поднесите распечатанный лист к яркому свету (на просвет).\n"
        "5. Посмотрите, на какую отметку синей шкалы (Оборот) попадает красное перекрестие (Лицо).\n"
        "6. Запишите полученные значения смещения (в миллиметрах) по осям X и Y.\n"
        "7. Введите эти значения в программу и сохраните профиль вашего принтера."
    )
    rect = fitz.Rect(30 * MM_TO_PT, 80 * MM_TO_PT, A4_WIDTH_PT - 30 * MM_TO_PT, A4_HEIGHT_PT - 40 * MM_TO_PT)
    page.insert_textbox(rect, instructions, fontsize=14, fontname=FONT_NAME, align=fitz.TEXT_ALIGN_LEFT)

def generate_calibration_pdf(output_path="calibration_test.pdf", base_line_width=1.0, 
                             show_a5_frame=True, show_crop_marks=True, 
                             crop_offset_mm=2.0, crop_length_mm=8.0):
    
    if not os.path.exists(FONT_FILE):
        raise FileNotFoundError(f"Файл шрифта '{FONT_FILE}' не найден! Положите его рядом со скриптом.")
    
    config = {
        "base_line_width": base_line_width,
        "show_a5_frame": show_a5_frame,
        "show_crop_marks": show_crop_marks,
        "crop_offset_mm": crop_offset_mm,
        "crop_length_mm": crop_length_mm
    }

    doc = fitz.open()

    # Страница 1
    p1 = doc.new_page(width=A4_WIDTH_PT, height=A4_HEIGHT_PT)
    p1.insert_font(fontname=FONT_NAME, fontfile=FONT_FILE)
    draw_base_page_elements(p1, "ЛИЦЕВАЯ СТОРОНА", 1, config)
    draw_calibration_grid(p1, True, config)

    # Страница 2
    p2 = doc.new_page(width=A4_WIDTH_PT, height=A4_HEIGHT_PT)
    p2.insert_font(fontname=FONT_NAME, fontfile=FONT_FILE)
    draw_base_page_elements(p2, "ОБОРОТНАЯ СТОРОНА", 2, config)
    draw_calibration_grid(p2, False, config)

    # Страница 3
    p3 = doc.new_page(width=A4_WIDTH_PT, height=A4_HEIGHT_PT)
    p3.insert_font(fontname=FONT_NAME, fontfile=FONT_FILE)
    draw_base_page_elements(p3, "ИНСТРУКЦИЯ ПО КАЛИБРОВКЕ", 3, config)
    draw_instruction_text(p3)

    # Страница 4
    p4 = doc.new_page(width=A4_WIDTH_PT, height=A4_HEIGHT_PT)
    p4.insert_font(fontname=FONT_NAME, fontfile=FONT_FILE)
    draw_base_page_elements(p4, "ПУСТОЙ ОБОРОТ ДЛЯ ДУПЛЕКСА", 4, config)

    doc.save(output_path)
    doc.close()
    print(f"Калибровочный файл успешно создан: {os.path.abspath(output_path)}")

if __name__ == "__main__":
    generate_calibration_pdf()
````

## File: modules/geometry.py
````python
import fitz

# --- КОНСТАНТЫ ---
# Перевод миллиметров в пункты (1 дюйм = 25.4 мм, 72 пункта в дюйме)
MM_TO_PT = 72 / 25.4

# Размеры форматов
A4_WIDTH_PT = 210 * MM_TO_PT
A4_HEIGHT_PT = 297 * MM_TO_PT
A5_WIDTH_PT = 148 * MM_TO_PT
A5_HEIGHT_PT = 210 * MM_TO_PT


def draw_crop_marks(shape, x0, y0, x1, y1, offset_pt, length_pt, line_width):
    """
    Рисует метки реза по углам заданного прямоугольника (x0, y0) - (x1, y1).
    shape: объект shape (PyMuPDF)
    offset_pt: отступ метки от угла (в пунктах)
    length_pt: длина самой метки (в пунктах)
    """
    # Левый верхний угол
    shape.draw_line(fitz.Point(x0 - offset_pt - length_pt, y0), fitz.Point(x0 - offset_pt, y0))
    shape.draw_line(fitz.Point(x0, y0 - offset_pt - length_pt), fitz.Point(x0, y0 - offset_pt))
    
    # Правый верхний угол
    shape.draw_line(fitz.Point(x1 + offset_pt, y0), fitz.Point(x1 + offset_pt + length_pt, y0))
    shape.draw_line(fitz.Point(x1, y0 - offset_pt - length_pt), fitz.Point(x1, y0 - offset_pt))
    
    # Левый нижний угол
    shape.draw_line(fitz.Point(x0 - offset_pt - length_pt, y1), fitz.Point(x0 - offset_pt, y1))
    shape.draw_line(fitz.Point(x0, y1 + offset_pt), fitz.Point(x0, y1 + offset_pt + length_pt))
    
    # Правый нижний угол
    shape.draw_line(fitz.Point(x1 + offset_pt, y1), fitz.Point(x1 + offset_pt + length_pt, y1))
    shape.draw_line(fitz.Point(x1, y1 + offset_pt), fitz.Point(x1, y1 + offset_pt + length_pt))
    
    shape.finish(color=(0, 0, 0), width=line_width)
````

## File: requirements.txt
````
PyMuPDF>=1.23.0
Pillow>=10.0.0
````
