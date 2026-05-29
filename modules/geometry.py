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