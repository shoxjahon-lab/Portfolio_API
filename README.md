# Portfolio API

Небольшой самостоятельный backend для фронтенда портфолио на Django REST Framework. Пример проектных данных, не готовый публичный сайт.

## Запуск (Windows)

Двойной щелчок по `start.cmd`. Либо в PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py seed_demo
.\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
```

Откройте http://127.0.0.1:8000/docs/ (Swagger UI → Try it out → Execute). OpenAPI: http://127.0.0.1:8000/api/schema/

| GET | Назначение |
|---|---|
| /api/profile/ | Имя, роль, описание, GitHub |
| /api/projects/ | Список опубликованных проектов |
| /api/projects/hayotplus/ | Один проект по slug |
| /api/projects/?search=Django | Поиск по проектам |
| /api/skills/ | Список навыков |
| /api/skills/1/ | Отдельный навык |
| /api/services/ | Список услуг |
| /api/services/1/ | Отдельная услуга |

Пример для frontend:

```javascript
const response = await fetch("http://127.0.0.1:8000/api/projects/");
if (!response.ok) throw new Error("API error");
const projects = await response.json();
console.log(projects);
```

Разрешены локальные origins для Vite :5173 и React :3000. Все публичные API доступны только для чтения. Для изменения содержимого используйте /admin/ после создания локального администратора:

```powershell
.\.venv\Scripts\python.exe manage.py createsuperuser
```

Данные `seed_demo` не перезаписывают ваши изменения. SQLite и секреты не добавляйте в Git. Ключ по умолчанию случайный при запуске; для постоянных админских сессий задайте DJANGO_SECRET_KEY. Для публичного размещения понадобятся отдельные production-настройки (DEBUG=0, секрет, hosts, HTTPS и защищённая инфраструктура).

## Архитектура

`config/` — настройки и корневые маршруты. `portfolio/` — модели, сериализаторы, представления, маршруты, админка, тесты. `seed_demo` добавляет образцы данных. `requirements.txt` фиксирует версии.

Проверка:

```powershell
.\.venv\Scripts\python.exe manage.py test
.\.venv\Scripts\python.exe manage.py spectacular --file schema.yaml --validate
```
