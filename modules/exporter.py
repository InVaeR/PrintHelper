import fitz
import os

def export_for_manual_duplex(source_pdf_path, output_dir, reverse_back=False, flip_back=False):
    """
    Разделяет готовый PDF на два файла: FRONT (нечетные стороны) и BACK (четные стороны).
    Полезно для ручной двусторонней печати.
    """
    doc_in = fitz.open(source_pdf_path)
    
    # Создаем два пустых документа
    doc_front = fitz.open()
    doc_back = fitz.open()
    
    # Списки индексов страниц (0-based)
    front_pages = []
    back_pages = []
    
    for i in range(len(doc_in)):
        if i % 2 == 0:
            front_pages.append(i) # Лицо: 0, 2, 4... (в реальности это стр. 1, 3, 5)
        else:
            back_pages.append(i)  # Оборот: 1, 3, 5... (в реальности это стр. 2, 4, 6)
            
    # Если нужно печатать оборот задом наперед (с последней страницы к первой)
    if reverse_back:
        back_pages.reverse()
        
    # Копируем страницы из исходника
    for idx in front_pages:
        doc_front.insert_pdf(doc_in, from_page=idx, to_page=idx)
        
    for idx in back_pages:
        doc_back.insert_pdf(doc_in, from_page=idx, to_page=idx)
        
    # Если принтер требует переворота оборота вверх ногами (переворот по короткому краю)
    if flip_back:
        for page in doc_back:
            page.set_rotation(180)
            
    # Сохраняем файлы
    base_name = os.path.splitext(os.path.basename(source_pdf_path))[0]
    front_path = os.path.join(output_dir, f"{base_name}_FRONT.pdf")
    back_path = os.path.join(output_dir, f"{base_name}_BACK.pdf")
    
    doc_front.save(front_path)
    doc_back.save(back_path)
    
    doc_front.close()
    doc_back.close()
    doc_in.close()
    
    return front_path, back_path

# --- Тест ---
if __name__ == "__main__":
    from paths import OUTPUT_DIR
    
    # Берем файл, который мы сгенерировали на прошлом этапе
    test_source = os.path.join(OUTPUT_DIR, "booklet_output.pdf")
    
    if os.path.exists(test_source):
        f_path, b_path = export_for_manual_duplex(
            test_source, 
            OUTPUT_DIR, 
            reverse_back=True, # Оборот в обратном порядке
            flip_back=False
        )
        print(f"Успешно разделено!\nЛицо: {f_path}\nОборот: {b_path}")
    else:
        print("Сначала запусти builder.py, чтобы создать booklet_output.pdf")