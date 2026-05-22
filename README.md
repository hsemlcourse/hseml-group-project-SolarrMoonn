[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/kOqwghv0)
# ML Project — [Название проекта]

**Студент:** Пазынич Алина

**Группа:** БИВ232


## Оглавление

1. [Описание задачи](#описание-задачи)
2. [Структура репозитория](#структура-репозитория)
3. [Запуски](#быстрый-старт)
4. [Данные](#данные)
5. [Результаты](#результаты)
7. [Отчёт](#отчёт)


## Описание задачи

Предсказание рыночной стоимости подержанных люксовых часов на вторичном рынке.

**Задача:** [Регрессия]

**Датасет:** [[Luxury Watch Listings](https://www.kaggle.com/datasets/philmorekoung11/luxury-watch-listings)]

**Целевая метрика:** [MAE]


## Структура репозитория
Опишите структуру проекта, сохранив при этом верхнеуровневые папки. Можно добавить новые при необходимости.
```
.
├── data
│   ├── processed               # Очищенные и обработанные данные
│   └── raw                     # Исходные файлы
├── models                      # Сохранённые модели 
├── notebooks
│   ├── 01_eda.ipynb            # EDA
│   ├── 02_baseline.ipynb       # Baseline-модель
│   └── 03_experiments.ipynb    # Эксперименты и ablation study
├── presentation                # Презентация для защиты
|    ├── slides.pdf
├── report
│   ├── images                  # Изображения для отчёта
│   └── report.md               # Финальный отчёт
├── src
│   ├── preprocessing.py        # Предобработка данных
│   └── modeling.py             # Обучение и оценка моделей
├── tests
│   └── test.py                 # Тесты пайплайна
├── requirements.txt
└── app.py
└── docker-compose.yaml
└── Dockerfile
└── main.py
└── README.md
```

## Запуск

Этот блок замените способом запуска вашего сервиса.
```bash
# 1. Клонировать репозиторий
git clone <https://github.com/hsemlcourse/hseml-group-project-tteam>
cd <repo-name>

# 2. Создать виртуальное окружение
python -m venv .venv
source .venv/bin/activate   # Linux/macOS
# .venv\Scripts\activate    # Windows

# 3. Установить зависимости
pip install -r requirements.txt
```
# 4. Для запуска приложения streamlit

потребуется 2 терминала

Сначала 
```bash
uvicorn main:app --reload
```
В другом терминале 
```bash
 streamlit run app.py
```

## Данные
- `data/raw/` — исходные файлы
- `data/processed/` — предобработанные данные


## Результаты
Здесь коротко выпишите результаты.
| Модель        | MAE  | R²     | Примечание                 |
| ------------- | ---- | ------ | -------------------------- |
| Baseline      | 8278 | 0.5129 | Базовая модель без FE      |
| Лучшая модель | 6535 | 0.5527 | LightGBM tuned + FE + LogY |

## Отчёт

Финальный отчёт: [`report/report.md`](report/report.md)
