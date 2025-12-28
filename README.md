# Student Performance Analyzer

![Tests](https://github.com/YOUR_USERNAME/student-performance-analyzer/workflows/Tests%20and%20Code%20Quality/badge.svg)
![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

## 📊 Описание

**Student Performance Analyzer** — это инструмент для анализа успеваемости студентов, который помогает преподавателям и администраторам образовательных учреждений выявлять проблемные области, определять лучших студентов и анализировать сложность предметов.

### Основные возможности:
- 📈 Анализ среднего балла по студентам и предметам
- 🎯 Выявление студентов, требующих дополнительной помощи
- 🏆 Определение топ-исполнителей
- 📉 Анализ сложности предметов
- 📊 Визуализация данных с помощью графиков
- 📄 Автоматическая генерация отчетов

## 🚀 Быстрый старт

### Требования

- Python 3.8 или выше
- pip (установщик пакетов Python)

### Установка

1. Клонируйте репозиторий:
```bash
git clone https://github.com/YOUR_USERNAME/student-performance-analyzer.git
cd student-performance-analyzer
```

2. Создайте виртуальное окружение (рекомендуется):
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

3. Установите зависимости:
```bash
pip install -r requirements.txt
```

## 💻 Использование

### Базовый пример

```python
from src.data_loader import DataLoader
from src.analyzer import StudentPerformanceAnalyzer
from src.visualizer import Visualizer

# Загрузить данные
loader = DataLoader("data/sample_student_data.csv")
data = loader.load_data()
loader.validate_data()

# Анализировать
analyzer = StudentPerformanceAnalyzer(data)
report = analyzer.generate_report()

# Визуализировать
visualizer = Visualizer(data)
visualizer.generate_all_plots()
```

### Запуск через командную строку

```bash
python -m src.main
```

**Вывод:**
```
============================================================
               Student Performance Analyzer
============================================================

Loading data from: data/sample_student_data.csv
✓ Data loaded successfully

Data Summary:
  Total Students: 10
  Total Subjects: 4
  Total Records: 40
  Average Score: 76.58

Analyzing student performance...

============================================================
                    Analysis Results
============================================================

Overall Statistics:
  Mean: 76.58
  Median: 79.50
  Std Dev: 14.69
  Min: 45.00
  Max: 95.00
  Q1: 68.00
  Q3: 88.00

Top 5 Performers:
  1. Student S003: 92.75
  2. Student S008: 90.00
  3. Student S006: 87.50
  4. Student S001: 88.75
  5. Student S010: 81.75

Struggling Students (< 60): 1
  Students: S007

Subject Difficulty (easiest to hardest):
  1. Computer Science: 79.50
  2. Physics: 77.90
  3. Mathematics: 76.00
  4. Chemistry: 73.00

Generating visualizations...
✓ Generated 4 visualization(s)
  Saved to: D:\de\student-performance-analyzer\reports\

✓ Full report saved to: D:\de\student-performance-analyzer\reports\analysis_report.json

============================================================
                   Analysis Complete!
============================================================
```

### Использование с собственными данными

```bash
python -m src.main path/to/your/data.csv
```

**Формат CSV файла:**
```csv
student_id,subject,score
S001,Mathematics,85
S001,Physics,90
S002,Mathematics,75
...
```

## 📁 Структура проекта

```
student-performance-analyzer/
├── src/                          # Исходный код
│   ├── __init__.py
│   ├── main.py                   # Точка входа
│   ├── data_loader.py            # Загрузка и валидация данных
│   ├── analyzer.py               # Логика анализа
│   └── visualizer.py             # Создание графиков
├── tests/                        # Юнит-тесты
│   ├── __init__.py
│   ├── test_data_loader.py
│   ├── test_analyzer.py
│   └── test_visualizer.py
├── data/                         # Данные
│   └── sample_student_data.csv   # Пример данных
├── reports/                      # Сгенерированные отчеты
├── docs/                         # Документация
├── .github/
│   └── workflows/                # CI/CD конфигурация
│       ├── tests.yml             # Тесты и линтинг
│       └── generate_reports.yml  # Автоматическая генерация отчетов
├── .gitignore
├── requirements.txt
└── README.md
```

## 🧪 Тестирование

Запустить все тесты:
```bash
pytest
```

Запустить с покрытием кода:
```bash
pytest --cov=src tests/
```

Проверить стиль кода (PEP 8):
```bash
flake8 src tests
```

Форматировать код:
```bash
black src tests
```

## 📊 Примеры визуализаций

Проект автоматически генерирует следующие графики:

### 1. Распределение оценок
![Score Distribution](docs/example_score_distribution.png)

### 2. Средняя успеваемость по предметам
![Subject Performance](docs/example_subject_performance.png)

### 3. Топ студентов
![Top Students](docs/example_top_students.png)

### 4. Boxplot оценок по предметам
![Score Boxplot](docs/example_boxplot.png)

## 🤖 CI/CD и автоматизация

Проект использует GitHub Actions для:

### 1. Автоматическое тестирование (при каждом push)
- Проверка PEP 8 стандартов (flake8)
- Запуск юнит-тестов (pytest)
- Проверка покрытия кода
- Тестирование на Python 3.8, 3.9, 3.10

### 2. Автоматическая генерация отчетов (еженедельно)
- Запускается каждый понедельник в 9:00
- Генерирует отчеты на основе данных
- Сохраняет результаты как artifacts
- Можно запустить вручную через workflow_dispatch

Подробнее см. [.github/workflows/](.github/workflows/)

## 📈 API Документация

### DataLoader

```python
loader = DataLoader("path/to/data.csv")
data = loader.load_data()          # Загрузить данные
loader.validate_data()             # Проверить формат
summary = loader.get_summary()     # Получить сводку
```

### StudentPerformanceAnalyzer

```python
analyzer = StudentPerformanceAnalyzer(data)

# Средний балл по студентам
avg_by_student = analyzer.calculate_average_by_student()

# Средний балл по предметам
avg_by_subject = analyzer.calculate_average_by_subject()

# Студенты с низкими оценками
struggling = analyzer.identify_struggling_students(threshold=60)

# Топ исполнители
top = analyzer.identify_top_performers(top_n=5)

# Полный отчет
report = analyzer.generate_report()
```

### Visualizer

```python
visualizer = Visualizer(data, output_dir="reports")

# Создать все графики
visualizer.generate_all_plots()

# Или по отдельности
visualizer.plot_score_distribution()
visualizer.plot_subject_performance()
visualizer.plot_top_students(top_n=10)
visualizer.plot_score_boxplot()
```

## 🛠️ Зависимости

- **numpy** >= 1.24.0 — численные вычисления
- **pandas** >= 2.0.0 — работа с данными
- **matplotlib** >= 3.7.0 — визуализация
- **seaborn** >= 0.12.0 — статистические графики
- **plotly** >= 5.14.0 — интерактивные графики
- **scipy** >= 1.10.0 — статистический анализ
- **scikit-learn** >= 1.3.0 — машинное обучение
- **pytest** >= 7.4.0 — тестирование
- **flake8** >= 6.0.0 — проверка стиля кода
- **black** >= 23.0.0 — форматирование кода

## 🤝 Вклад в проект

Приветствуются pull requests! Для крупных изменений сначала откройте issue для обсуждения.

## 📝 Лицензия

MIT License - см. файл LICENSE для деталей

## 👤 Автор

Создано студентом УрФУ в рамках творческого задания по программированию.

## 🎯 Применение

Этот проект решает реальные проблемы в образовании:
- Помогает преподавателям выявлять отстающих студентов
- Анализирует эффективность преподавания предметов
- Предоставляет визуальные отчеты для администрации
- Автоматизирует рутинный анализ успеваемости

## 📧 Контакты

Если у вас есть вопросы или предложения, откройте issue в репозитории.

---

**⭐ Если проект оказался полезным, поставьте звездочку!**
