import fitz
import os
from geometry import (
    MM_TO_PT, A4_WIDTH_PT, A4_HEIGHT_PT, 
    A5_WIDTH_PT, A5_HEIGHT_PT, draw_crop_marks
)
from paths import ensure_dirs, OUTPUT_DIR, TEST_FILES_DIR
from reader import DocumentReader
from imposition import get_centered_layout, get_booklet_layout

def build_pdf(input_files, output_path, config, mode="centered"):
    """
    Универсальный генератор PDF. Собирает файл на основе выбранного режима (mode).
    Поддерживает: 'centered', 'booklet'.
    """
    ensure_dirs()
    reader = DocumentReader()
    pages_queue = reader.load_files(input_files)
    
    if not pages_queue:
        print("Ошибка: Нет страниц для обработки!")
        return

    # 1. Получаем схему раскладки
    if mode == "centered":
        layout_sheets = get_centered_layout(len(pages_queue))
    elif mode == "booklet":
        layout_sheets = get_booklet_layout(len(pages_queue))
    else:
        print(f"Неизвестный режим: {mode}")
        return

    # 2. Инициализация финального документа
    doc_out = fitz.open()
    
    # 3. Рендеринг по схеме
    for sheet in layout_sheets:
        # Устанавливаем ориентацию листа А4
        if sheet["orientation"] == "landscape":
            page_width, page_height = A4_HEIGHT_PT, A4_WIDTH_PT # Переворачиваем А4
        else:
            page_width, page_height = A4_WIDTH_PT, A4_HEIGHT_PT
            
        page_out = doc_out.new_page(width=page_width, height=page_height)
        is_front = sheet["is_front"]
        
        # Калибровочные смещения принтера
        offset_x_mm = config["offset_front_x"] if is_front else config["offset_back_x"]
        offset_y_mm = config["offset_front_y"] if is_front else config["offset_back_y"]
        
        # Отрисовка каждого слота на листе
        for slot in sheet["slots"]:
            # Базовые координаты центра слота
            base_center_x = page_width * slot["center_x_factor"]
            base_center_y = page_height * slot["center_y_factor"]
            
            # Применяем калибровку
            center_x = base_center_x + (offset_x_mm * MM_TO_PT)
            center_y = base_center_y + (offset_y_mm * MM_TO_PT)
            
            # Рамка для вставки А5
            x0 = center_x - (A5_WIDTH_PT / 2)
            y0 = center_y - (A5_HEIGHT_PT / 2)
            x1 = center_x + (A5_WIDTH_PT / 2)
            y1 = center_y + (A5_HEIGHT_PT / 2)
            target_rect = fitz.Rect(x0, y0, x1, y1)
            
            # Метки реза рисуем ВСЕГДА (даже если слот пустой для пустого оборота)
            if config["show_crop_marks"]:
                shape = page_out.new_shape()
                draw_crop_marks(
                    shape, x0, y0, x1, y1,
                    offset_pt=config["crop_offset_mm"] * MM_TO_PT,
                    length_pt=config["crop_length_mm"] * MM_TO_PT,
                    line_width=config["base_line_width"]
                )
                shape.commit()

            # Проверяем, есть ли контент для этого слота (может быть пустым при кратности 4)
            idx = slot["queue_index"]
            if idx >= len(pages_queue):
                continue # Слот остается пустым
                
            # Вставляем контент
            item = pages_queue[idx]
            if item['type'] == 'pdf':
                page_out.show_pdf_page(target_rect, item['doc'], item['page_num'])
            elif item['type'] == 'image':
                page_out.insert_image(target_rect, filename=item['path'])

    # 4. Сохранение и очистка памяти
    doc_out.save(output_path)
    doc_out.close()
    reader.close_all()
        
    print(f"Готово! Режим: {mode}. Файл: {os.path.abspath(output_path)}")

# --- Блок для тестирования БРОШЮРЫ ---
if __name__ == "__main__":
    test_config = {
        "offset_front_x": 0.0,
        "offset_front_y": 0.0,
        "offset_back_x": 0.0,   
        "offset_back_y": 0.0,   
        "show_crop_marks": True,
        "crop_offset_mm": 2.0,
        "crop_length_mm": 8.0,
        "base_line_width": 0.5
    }
    
    # Берем файлы, которые у тебя есть. 
    # Если загрузить 3 файла, алгоритм должен добить макет до 4 страниц (добавить 1 пустую).
    files = [
        os.path.join(TEST_FILES_DIR, "Print test A5-1.png"),
        os.path.join(TEST_FILES_DIR, "Print test A5-2.png"),
        os.path.join(TEST_FILES_DIR, "Print test A5.pdf")
    ]
    
    out_file = os.path.join(OUTPUT_DIR, "booklet_output.pdf")
    build_pdf(files, out_file, test_config, mode="booklet")