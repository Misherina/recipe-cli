#!/usr/bin/env bash
# Примеры запуска Recipe CLI из корня проекта.
python main.py -i data/input.txt -m process --thickness 3
python main.py -i data/input.txt -m process --sauce pesto --temperature 200 -v
python main.py -i data/input.txt -m analyze --thickness 2
python main.py -i data/input.txt -m stats
