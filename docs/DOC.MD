# Документация кода

## Дерево проекта

```text
PrintHelper/
│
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
│
├─ docs/
│  ├─ DOC.MD
│  └─ SPEC.MD
│
├─ modules/
│  ├─ builder.py     # Модуль спуска полос и верстки PDF
│  ├─ calibration.py # Генератор тестовых листов калибровки
│  ├─ geometry.py    # Математика листов и отрисовка меток реза
│  └─ paths.py       # Менеджер динамических путей и рабочих папок
│
├─ temp/
│  ├─ input/
│  ├─ output/
│  │  └─ calibration_test.pdf
│  └─ test_files/
│     ├─ centered_output.pdf
│     ├─ Print test A5-1.png
│     ├─ Print test A5-2.png
│     └─ Print test A5-4.pdf
│
├─ .gitignore
├─ README.MD
└─ requirements.txt
```

## Описание ключевых модулей
