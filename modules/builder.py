import fitz
import os
from geometry import (
    MM_TO_PT, A4_WIDTH_PT, A4_HEIGHT_PT, 
    A5_WIDTH_PT, A5_HEIGHT_PT, draw_crop_marks
)
from paths import ensure_dirs

def build_centered_pdf(input_files, output_path, config):
    """
    Собирает PDF в режиме 'Centered' (1 страница А5 по центру А4).
    """
    ensure_dirs() # Гарантируем, что папки существуют перед работой
    doc_out = fitz.open()
    
    pages_queue = []
    open_docs = []
    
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

    for idx, item in enumerate(pages_queue):
        page_out = doc_out.new_page(width=A4_WIDTH_PT, height=A4_HEIGHT_PT)
        
        is_front = (idx % 2 == 0)
        
        offset_x_mm = config["offset_front_x"] if is_front else config["offset_back_x"]
        offset_y_mm = config["offset_front_y"] if is_front else config["offset_back_y"]
        
        center_x = A4_WIDTH_PT / 2 + (offset_x_mm * MM_TO_PT)
        center_y = A4_HEIGHT_PT / 2 + (offset_y_mm * MM_TO_PT)
        
        x0 = center_x - (A5_WIDTH_PT / 2)
        y0 = center_y - (A5_HEIGHT_PT / 2)
        x1 = center_x + (A5_WIDTH_PT / 2)
        y1 = center_y + (A5_HEIGHT_PT / 2)
        target_rect = fitz.Rect(x0, y0, x1, y1)
        
        if item['type'] == 'pdf':
            page_out.show_pdf_page(target_rect, item['doc'], item['page_num'])
        elif item['type'] == 'image':
            page_out.insert_image(target_rect, filename=item['path'])
            
        if config["show_crop_marks"]:
            shape = page_out.new_shape()
            draw_crop_marks(
                shape, x0, y0, x1, y1,
                offset_pt=config["crop_offset_mm"] * MM_TO_PT,
                length_pt=config["crop_length_mm"] * MM_TO_PT,
                line_width=config["base_line_width"]
            )
            shape.commit()

    doc_out.save(output_path)
    doc_out.close()
    
    for doc in open_docs:
        doc.close()
        
    print(f"Готово! Скомпоновано страниц: {len(pages_queue)}. Файл: {os.path.abspath(output_path)}")

# --- Блок для тестирования ---
if __name__ == "__main__":
    from paths import TEST_FILES_DIR, OUTPUT_DIR
    ensure_dirs()
    
    test_config = {
        "offset_front_x": 0.0,
        "offset_front_y": 0.0,
        "offset_back_x": 10.0,   
        "offset_back_y": 10.0,   
        "show_crop_marks": True,
        "crop_offset_mm": 2.0,
        "crop_length_mm": 8.0,
        "base_line_width": 0.5
    }
    
    files = [
        os.path.join(TEST_FILES_DIR, "Print test A5-1.png"),
        os.path.join(TEST_FILES_DIR, "Print test A5-2.png"),
        os.path.join(TEST_FILES_DIR, "Print test A5-4.pdf"),
    ]
    
    out_file = os.path.join(OUTPUT_DIR, "centered_output.pdf")
    build_centered_pdf(files, out_file, test_config)