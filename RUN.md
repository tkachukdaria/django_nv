# django.nV — команди аудиту

Застосунок django.nV (навчальний, навмисно вразливий). Запуск у Docker та команди сканерів, використані під час аудиту.

## Запуск стенда
    docker compose up -d --build
    docker compose ps

Застосунок: http://127.0.0.1:8000/taskManager/
Зупинка: `docker compose down`

## Сканери (звіти пишуться в reports/)
    docker run --rm -v "${PWD}:/src" semgrep/semgrep semgrep --config p/python --config p/django --json -o /src/reports/semgrep.json /src

    docker run --rm -v "${PWD}:/src" python:3.11-slim sh -c "pip install bandit && bandit -r /src/taskManager -f txt -o /src/reports/bandit.txt"

    docker run --rm -v "${PWD}:/src" python:3.11-slim sh -c "pip install pip-audit && pip-audit -r /src/requirements.txt --no-deps -f json -o /src/reports/pip-audit.json"

    docker run --rm -v "${PWD}:/repo" zricethezav/gitleaks detect --source /repo --report-path /repo/reports/gitleaks.json
