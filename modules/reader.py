import fitz
import os

class DocumentReader:
    """Отвечает за загрузку исходных файлов и формирование плоской очереди страниц."""
    
    def __init__(self):
        self.open_docs = []
        self.pages_queue = []

    def load_files(self, input_files):
        self.pages_queue = [] 
        
        for path in input_files:
            ext = os.path.splitext(path)[1].lower()
            if ext == '.pdf':
                src_doc = fitz.open(path)
                self.open_docs.append(src_doc)
                for page_num in range(len(src_doc)):
                    self.pages_queue.append({'type': 'pdf', 'doc': src_doc, 'page_num': page_num})
            elif ext in ['.png', '.jpg', '.jpeg']:
                self.pages_queue.append({'type': 'image', 'path': path})
            else:
                print(f"Читатель пропустил неподдерживаемый файл: {path}")
                
        return self.pages_queue

    def close_all(self):
        for doc in self.open_docs:
            doc.close()
        self.open_docs.clear()