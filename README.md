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
python main.py
```

## Статус

В разработке.
