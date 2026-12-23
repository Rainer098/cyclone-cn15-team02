# cyclone-cn15-team02

Задание: «Циклонный фильтр: от макета к эксперименту».
Команда: cyclone-cn15-team02.
Направление: ИПД, квантовый инжиниринг, ЛаПлаз (МИФИ).

## Краткое описание

Собран бумажный макет циклона ЦН-15 (внутренний диаметр корпуса 41 мм).
Проверяется гипотеза: при увеличении объёмного расхода воздуха доля массы
частиц, собранных в пылесборнике, растёт. Опыты проведены 19.12.2026,
5 режимов × 3 прогона. Выведена собственная экспоненциальная модель
эффективности η = 100(1 − e^(−Kv)) с K = 0,185 с/м; сопоставлена с данными.

## Команда и вклад

| Участник | GitHub | Выполненная работа |
|---|---|---|
| Ерохина Дарья | @dara181-lab | математическая модель, расчёт размеров, гипотеза и методика, чертежи развёрток, обработка результатов, склейка и сборка деталей, участие в проведении опытов |
| Бондарева Дарья | @Rainer098 | склейка и сборка деталей, проведение опытов, ведение репозитория, оформление отчёта, участие в проведении опытов |
| Пачурин Даниил | @pupsilator | раскрой и вырезание деталей, помощь в сборке корпуса, участие в проведении опытов |
| Тюмеров Виталий | @yuoptit | участие в проведении опытов, помощь при сборке и подготовке экспериментальной установки |
| Все участники | — | проведение опытов 19.12.2026 |

## Материалы

| Что | Где | Статус |
|---|---|---|
| Отчёт PDF | [report/report.pdf](report/report.pdf) | готово |
| Исходник LaTeX | [report/main.tex](report/main.tex) | готово |
| Гипотеза | [analysis/hypothesis.md](analysis/hypothesis.md) | готово |
| Прогноз до сборки | [analysis/forecast.md](analysis/forecast.md) | готово |
| Собственная модель | [analysis/model.tex](analysis/model.tex) | готово |
| Порядок обработки и запуск | [analysis/README.md](analysis/README.md) | готово |
| Сводная таблица | [analysis/spreadsheets/summary.csv](analysis/spreadsheets/summary.csv) | готово |
| Графики (4 шт.) | [analysis/figures/](analysis/figures/) | готово |
| Скрипт обработки | [software/src/calculate.py](software/src/calculate.py) | готово |
| Описание данных | [data/README.md](data/README.md) | готово |
| Реестр экспериментов | [data/experiments.csv](data/experiments.csv) | готово |
| Первичные данные | [data/raw/](data/raw/) | готово, 5 × 3 прогона |
| Фото макета | [media/photos/](media/photos/) | готово |
| Видео прогона | [media/video_registry.md](media/video_registry.md) | VID-01, VID-02 |
| Декларация об ИИ | [AI_USAGE.md](AI_USAGE.md) | готово |

## Сборка отчёта

Главный файл: `report/main.tex`. Компилятор: `pdflatex` (Overleaf).
Порядок: `pdflatex main.tex` → `pdflatex main.tex` (для содержания) → PDF.
Фото в `media/photos/`, графики в `analysis/figures/`; пути в `main.tex`
относительные (`../media/photos/...`, `../analysis/figures/...`).

## Запуск обработки

Из корня репозитория:
```bash
pip install -r requirements.txt
python software/src/calculate.py
