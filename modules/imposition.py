def get_centered_layout(total_pages):
    """Раскладка: 1 страница А5 по центру 1 листа А4 (Книжная)."""
    sheets = []
    for i in range(total_pages):
        sheets.append({
            "is_front": (i % 2 == 0),
            "orientation": "portrait",
            "slots": [{
                "queue_index": i,
                "center_x_factor": 0.5,
                "center_y_factor": 0.5
            }]
        })
    return sheets

def _create_booklet_for_range(start_idx, end_idx):
    """Вспомогательная функция: собирает брошюру из заданного среза страниц."""
    chunk_length = end_idx - start_idx
    
    # Добиваем размер куска до кратности 4
    padded_length = chunk_length
    if padded_length % 4 != 0:
        padded_length += 4 - (padded_length % 4)
        
    sheets = []
    for i in range(padded_length // 2):
        is_front = (i % 2 == 0)
        
        # Относительные индексы внутри тетради
        if is_front:
            left_rel = padded_length - 1 - i
            right_rel = i
        else:
            left_rel = i
            right_rel = padded_length - 1 - i
            
        # Превращаем в абсолютные индексы очереди для билдера
        sheets.append({
            "is_front": is_front,
            "orientation": "landscape",
            "slots": [
                {
                    "queue_index": start_idx + left_rel,
                    "center_x_factor": 0.25,
                    "center_y_factor": 0.5
                },
                {
                    "queue_index": start_idx + right_rel,
                    "center_x_factor": 0.75,
                    "center_y_factor": 0.5
                }
            ]
        })
    return sheets

def get_booklet_layout(total_pages):
    """Единая брошюра (все страницы в одну тетрадь)."""
    return _create_booklet_for_range(0, total_pages)

def get_signatures_layout(total_pages, sig_size=16):
    """
    Тетради для сшивания. Разбивает документ на блоки по sig_size страниц.
    Последняя тетрадь автоматически подстроится под остаток (будет кратна 4).
    """
    sheets = []
    for start_idx in range(0, total_pages, sig_size):
        end_idx = min(start_idx + sig_size, total_pages)
        sheets.extend(_create_booklet_for_range(start_idx, end_idx))
    return sheets