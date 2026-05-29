import fitz
import os
from geometry import (
    MM_TO_PT, A4_WIDTH_PT, A4_HEIGHT_PT, 
    A5_WIDTH_PT, A5_HEIGHT_PT, draw_crop_marks
)
from paths import ensure_dirs, get_font_path, OUTPUT_DIR

FONT_FILE = get_font_path()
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

import fitz
import os
from geometry import (
    MM_TO_PT, A4_WIDTH_PT, A4_HEIGHT_PT, 
    A5_WIDTH_PT, A5_HEIGHT_PT, draw_crop_marks
)
from paths import ensure_dirs, get_font_path, OUTPUT_DIR

FONT_FILE = get_font_path()
FONT_NAME = "Roboto"

# ... [Функции draw_centered_text, draw_base_page_elements, draw_calibration_grid, draw_instruction_text ОСТАЮТСЯ БЕЗ ИЗМЕНЕНИЙ] ...

def generate_calibration_pdf(output_path=None, base_line_width=1.0, 
                             show_a5_frame=True, show_crop_marks=True, 
                             crop_offset_mm=2.0, crop_length_mm=8.0):
    
    ensure_dirs() # Создаем папки перед сохранением
    
    if not os.path.exists(FONT_FILE):
        raise FileNotFoundError(f"Файл шрифта '{FONT_FILE}' не найден! Положите его в assets/fonts.")
    
    # Если путь не передан, сохраняем в temp/output/
    if output_path is None:
        output_path = os.path.join(OUTPUT_DIR, "calibration_test.pdf")
    
    config = {
        "base_line_width": base_line_width,
        "show_a5_frame": show_a5_frame,
        "show_crop_marks": show_crop_marks,
        "crop_offset_mm": crop_offset_mm,
        "crop_length_mm": crop_length_mm
    }

    doc = fitz.open()

    p1 = doc.new_page(width=A4_WIDTH_PT, height=A4_HEIGHT_PT)
    p1.insert_font(fontname=FONT_NAME, fontfile=FONT_FILE)
    draw_base_page_elements(p1, "ЛИЦЕВАЯ СТОРОНА", 1, config)
    draw_calibration_grid(p1, True, config)

    p2 = doc.new_page(width=A4_WIDTH_PT, height=A4_HEIGHT_PT)
    p2.insert_font(fontname=FONT_NAME, fontfile=FONT_FILE)
    draw_base_page_elements(p2, "ОБОРОТНАЯ СТОРОНА", 2, config)
    draw_calibration_grid(p2, False, config)

    p3 = doc.new_page(width=A4_WIDTH_PT, height=A4_HEIGHT_PT)
    p3.insert_font(fontname=FONT_NAME, fontfile=FONT_FILE)
    draw_base_page_elements(p3, "ИНСТРУКЦИЯ ПО КАЛИБРОВКЕ", 3, config)
    draw_instruction_text(p3)

    p4 = doc.new_page(width=A4_WIDTH_PT, height=A4_HEIGHT_PT)
    p4.insert_font(fontname=FONT_NAME, fontfile=FONT_FILE)
    draw_base_page_elements(p4, "ПУСТОЙ ОБОРОТ ДЛЯ ДУПЛЕКСА", 4, config)

    doc.save(output_path)
    doc.close()
    print(f"Калибровочный файл успешно создан: {os.path.abspath(output_path)}")

if __name__ == "__main__":
    generate_calibration_pdf()