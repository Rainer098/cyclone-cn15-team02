from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parent

DIRS = [
    "report/sections",
    "report/figures",
    "data/raw",
    "data/processed",
    "analysis/spreadsheets",
    "analysis/figures",
    "software/src",
    "media/photos",
]

for d in DIRS:
    (ROOT / d).mkdir(parents=True, exist_ok=True)


def write_if_missing(rel_path: str, content: str) -> None:
    target = ROOT / rel_path
    if not target.exists():
        target.write_text(content.strip() + "\n", encoding="utf-8")


def move_if_exists(src_name: str, dst_rel: str, copy_only: bool = False) -> None:
    src = ROOT / src_name
    dst = ROOT / dst_rel
    if src.exists() and src.is_file():
        dst.parent.mkdir(parents=True, exist_ok=True)
        if dst.exists():
            return
        if copy_only:
            shutil.copy2(src, dst)
        else:
            shutil.move(str(src), str(dst))


if (ROOT / "main-1.tex").exists() and not (ROOT / "report/main.tex").exists():
    shutil.move(str(ROOT / "main-1.tex"), str(ROOT / "report/main.tex"))
move_if_exists("main.tex", "report/main.tex")
move_if_exists("report.pdf", "report/report.pdf")
move_if_exists("cyclone_math_model_revised.pdf", "report/cyclone_math_model_revised.pdf")

for csv_file in sorted(ROOT.glob("exp-0*.csv")):
    move_if_exists(csv_file.name, f"data/raw/{csv_file.name}")

for calc_name in ["calculate.py", "calculate (1).py"]:
    if (ROOT / calc_name).exists() and not (ROOT / "software/src/calculate.py").exists():
        shutil.move(str(ROOT / calc_name), str(ROOT / "software/src/calculate.py"))

move_if_exists("summary.csv", "data/processed/summary.csv")
move_if_exists("summary (1).csv", "data/processed/summary.csv")

for img_name in ["theory.png", "empirical.png", "comparison.png"]:
    move_if_exists(img_name, f"analysis/figures/{img_name}", copy_only=True)
    move_if_exists(img_name, f"report/figures/{img_name}")

write_if_missing(
    ".gitignore",
    """
# ОС
.DS_Store
Thumbs.db

# Python
__pycache__/
*.py[cod]
.venv/
venv/
.ipynb_checkpoints/

# Секреты
.env
.env.local

# Промежуточные файлы LaTeX
*.aux
*.log
*.out
*.toc
*.lof
*.lot
*.fls
*.fdb_latexmk
*.synctex.gz
*.bbl
*.blg
*.bcf
*.run.xml
""",
)

write_if_missing(
    "requirements.txt",
    """
numpy>=1.26.0
pandas>=2.0.0
matplotlib>=3.8.0
scipy>=1.11.0
""",
)

write_if_missing(
    "README.md",
    """
# Математическая модель циклона ЦН-15

Задание: [укажите точное название задания]  
Команда: [название и идентификатор команды]  
Участники и образовательная организация: [заполните по инструкции организаторов]

## Краткое описание
Сопоставление теоретической модели сепарации частиц в циклоне ЦН-15 с табличными данными `exp-01`--`exp-05` и оценка применимости допущений.

## Основные материалы
- Итоговый отчёт (PDF): `report/report.pdf`
- Исходник отчёта: `report/main.tex` (инструкция по сборке: `report/README.md`)
- Данные и реестр экспериментов: `data/README.md`, `data/experiments.csv`, `data/raw/`
- Обработка и графики: `analysis/README.md`, `analysis/figures/`
- Программы и расчёты: `software/README.md`, `software/src/calculate.py`
- Видео и медиа: `media/video_registry.md`
- Декларация использования ИИ: `AI_USAGE.md`

## Отсутствующие компоненты
- Каталог `hardware/` не создавался, так как разработка собственной физической установки/3D-моделей в рамках данного оформления не прикладывалась.

## Сторонние материалы
- Материалы кейса и исходные наборы данных `exp-01.csv`--`exp-05.csv` / `cyclone_math_model_D41.pdf` (уточните точные источники и ссылки в отчёте и `AI_USAGE.md`).
""",
)

write_if_missing(
    "AI_USAGE.md",
    """
# Декларация об использовании инструментов искусственного интеллекта

## Общие сведения
Вспомогательные ИИ-инструменты использовались при подготовке структуры репозитория, оформлении разметки LaTeX, написании/отладке скриптов обработки и структурировании черновых формулировок. ИИ не использовался для генерации экспериментальных измерений или подмены выводов участников.

## Перечень инструментов и задач
- **Сервис / модель:** [укажите сервис и модель или отметьте, что версия модели не отображалась]
- **Период использования:** [укажите период]
- **Задачи:** [структура проекта, LaTeX, Python-скрипт, черновики описаний]
- **Затронутые файлы:** `README.md`, `AI_USAGE.md`, `report/main.tex`, `software/src/calculate.py`
- **Проверка и доработка:** формулы, единицы измерения, параметры расчёта, работа скрипта и итоговый текст проверены и скорректированы участниками команды.
""",
)

write_if_missing(
    "data/README.md",
    """
# Описание экспериментальных данных

Все пути в таблицах и реестрах отсчитываются от корня репозитория.

- `data/experiments.csv` — реестр экспериментов и связка с первичными файлами и видео.
- `data/raw/` — первичные файлы `exp-01.csv`--`exp-05.csv` без изменения исходных строк.
- `data/processed/` — сводные расчётные таблицы (например, `summary.csv`).

Укажите здесь единицы измерения столбцов, десятичный разделитель, обозначение пропусков (если есть) и условия проведения серий.
""",
)

write_if_missing(
    "data/experiments.csv",
    """
experiment_id,started_at,description,raw_data,video_ids
EXP-01,[YYYY-MM-DDTHH:MM:SS+03:00],[описание режима/серии],data/raw/exp-01.csv,[VID-01]
EXP-02,[YYYY-MM-DDTHH:MM:SS+03:00],[описание режима/серии],data/raw/exp-02.csv,[VID-01]
EXP-03,[YYYY-MM-DDTHH:MM:SS+03:00],[описание режима/серии],data/raw/exp-03.csv,[VID-01]
EXP-04,[YYYY-MM-DDTHH:MM:SS+03:00],[описание режима/серии],data/raw/exp-04.csv,[VID-01]
EXP-05,[YYYY-MM-DDTHH:MM:SS+03:00],[описание режима/серии],data/raw/exp-05.csv,[VID-01]
""",
)

write_if_missing(
    "media/video_registry.md",
    """
# Реестр видеоматериалов

## VID-01. [Название ролика / этапа]
- **Эксперименты:** [EXP-01..EXP-05]
- **Начало исходной записи:** [YYYY-MM-DDTHH:MM:SS+03:00 или укажите причину, если точное время неизвестно]
- **Ссылка:** [ссылка на внешний видеохостинг с открытым доступом для экспертов]
- **Содержание:** [что показано на видео]
- **Связанные данные и отчёт:** `data/raw/`, [раздел отчёта]
- **Обработка / ускорение / склейки:** [без сокращений / укажите коэффициент ускорения и переходы]
""",
)

write_if_missing(
    "report/README.md",
    """
# Сборка отчёта

- Главный файл: `report/main.tex`
- Итоговый PDF: `report/report.pdf`
- Компилятор и сборка: например, `pdflatex -interaction=nonstopmode main.tex` (запустите дважды для корректного содержания и ссылок).
""",
)

write_if_missing(
    "analysis/README.md",
    """
# Обработка и расчёты

Скрипт `software/src/calculate.py` считывает файлы `data/raw/exp-0*.csv`, вычисляет средние значения и интервалы, строит графики в `analysis/figures/` и сохраняет сводку в `data/processed/summary.csv`.
""",
)

write_if_missing(
    "software/README.md",
    """
# Программы и среда выполнения

- Язык: Python 3.x (укажите фактическую версию Python)
- Зависимости: `pip install -r requirements.txt`
- Запуск из корня репозитория: `python software/src/calculate.py`
""",
)

print("Структура репозитория и заготовки готовы.")