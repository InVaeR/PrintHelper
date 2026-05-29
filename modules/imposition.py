def get_centered_layout(total_pages):
    """
    Раскладка: 1 страница А5 по центру 1 листа А4 (Книжная).
    """
    sheets = []
    for i in range(total_pages):
        sheets.append({
            "is_front": (i % 2 == 0),
            "orientation": "portrait",
            "slots": [{
                "queue_index": i,
                "center_x_factor": 0.5, # Центр по X (50%)
                "center_y_factor": 0.5  # Центр по Y (50%)
            }]
        })
    return sheets


def get_booklet_layout(total_pages):
    """
    Раскладка Брошюры: 2 страницы А5 на 1 листе А4 (Альбомная).
    Складывается пополам в одну тетрадь.
    """
    # Добиваем количество страниц до кратности 4
    padded_total = total_pages
    if padded_total % 4 != 0:
        padded_total += 4 - (padded_total % 4)
        
    sheets = []
    # Каждая итерация — это одна сторона листа А4 (i = 0, 1, 2...)
    for i in range(padded_total // 2): 
        is_front = (i % 2 == 0)
        
        # Математика классической брошюры
        if is_front:
            left_idx = padded_total - 1 - i
            right_idx = i
        else:
            left_idx = i
            right_idx = padded_total - 1 - i
            
        sheets.append({
            "is_front": is_front,
            "orientation": "landscape",
            "slots": [
                {
                    "queue_index": left_idx,
                    "center_x_factor": 0.25, # Левая половина (25% ширины альбомного листа)
                    "center_y_factor": 0.5
                },
                {
                    "queue_index": right_idx,
                    "center_x_factor": 0.75, # Правая половина (75% ширины альбомного листа)
                    "center_y_factor": 0.5
                }
            ]
        })
        
    return sheets