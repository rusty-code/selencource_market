# Тестирование интернет-магазина с поддержкой разных языков

Проект для автоматического тестирования интернет-магазина с поддержкой различных языков интерфейса.

## Описание

Проект содержит автотесты для проверки корректности отображения элементов интерфейса на разных языках. Основной тест проверяет наличие и корректность кнопки добавления товара в корзину.

## Технологии

- Python 3.8+
- pytest
- Selenium WebDriver
- Chrome browser

## Установка

1. Клонируйте репозиторий:
```bash
git clone <your-repo-url>
cd selenium_browser_language
```
2. Установка зависимостей:
```bash
python3 -m venv venv
source ./venv/bin/activate
pip install -r requirements.txt
```
3. Запуск тестов:
```bash
# Запуск с испанским языком
pytest --language=es test_items.py -v

# Запуск с французским языком
pytest --language=fr test_items.py -v

# Запуск с русским языком
pytest --language=ru test_items.py -v
```