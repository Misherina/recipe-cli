# Recipe CLI

CLI-утилита для обработки списка ингредиентов.

Проект создан на основе лабораторной работы №8.

## Возможности

- slice — нарезка ингредиентов;
- marinate — маринование;
- heat — нагрев.

## Используемые технологии

- Python
- argparse
- pathlib
- unittest
## Установка и запуск

Для запуска проекта необходимо установить Python.

Перейдите в корневую папку проекта и выполните команды:

```powershell
python main.py --input data/ingredients.txt --mode slice
Доступные режимы
Нарезка ингредиентов:
python main.py --input data/ingredients.txt --mode slice


Маринование:
python main.py --input data/ingredients.txt --mode marinate


Нагрев:
python main.py --input data/ingredients.txt --mode heat


Тестирование
Для запуска всех тестов выполните:
python -m unittest discover tests -v
Результаты работы
Обработанные ингредиенты сохраняются в файл:

output/result.txt

Журнал работы программы находится в:

data/app.log