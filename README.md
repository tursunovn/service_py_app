# geo



## Getting started

To make it easy for you to get started with GitLab, here's a list of recommended next steps.

Already a pro? Just edit this README.md and make it your own. Want to make it easy? [Use the template at the bottom](#editing-this-readme)!

## Add your files

- [ ] [Create](https://docs.gitlab.com/ee/user/project/repository/web_editor.html#create-a-file) or [upload](https://docs.gitlab.com/ee/user/project/repository/web_editor.html#upload-a-file) files
- [ ] [Add files using the command line](https://docs.gitlab.com/topics/git/add_files/#add-files-to-a-git-repository) or push an existing Git repository with the following command:

```
cd existing_repo
git remote add origin https://gitlab.com/5407/geo.git
git branch -M main
git push -uf origin main
```

## Integrate with your tools

- [ ] [Set up project integrations](https://gitlab.com/5407/geo/-/settings/integrations)

## Collaborate with your team

- [ ] [Invite team members and collaborators](https://docs.gitlab.com/ee/user/project/members/)
- [ ] [Create a new merge request](https://docs.gitlab.com/ee/user/project/merge_requests/creating_merge_requests.html)
- [ ] [Automatically close issues from merge requests](https://docs.gitlab.com/ee/user/project/issues/managing_issues.html#closing-issues-automatically)
- [ ] [Enable merge request approvals](https://docs.gitlab.com/ee/user/project/merge_requests/approvals/)
- [ ] [Set auto-merge](https://docs.gitlab.com/user/project/merge_requests/auto_merge/)

## Test and Deploy

Use the built-in continuous integration in GitLab.

- [ ] [Get started with GitLab CI/CD](https://docs.gitlab.com/ee/ci/quick_start/)
- [ ] [Analyze your code for known vulnerabilities with Static Application Security Testing (SAST)](https://docs.gitlab.com/ee/user/application_security/sast/)
- [ ] [Deploy to Kubernetes, Amazon EC2, or Amazon ECS using Auto Deploy](https://docs.gitlab.com/ee/topics/autodevops/requirements.html)
- [ ] [Use pull-based deployments for improved Kubernetes management](https://docs.gitlab.com/ee/user/clusters/agent/)
- [ ] [Set up protected environments](https://docs.gitlab.com/ee/ci/environments/protected_environments.html)

***

# Editing this README

When you're ready to make this README your own, just edit this file and use the handy template below (or feel free to structure it however you want - this is just a starting point!). Thanks to [makeareadme.com](https://www.makeareadme.com/) for this template.

## Suggestions for a good README

Every project is different, so consider which of these sections apply to yours. The sections used in the template are suggestions for most open source projects. Also keep in mind that while a README can be too long and detailed, too long is better than too short. If you think your README is too long, consider utilizing another form of documentation rather than cutting out information.

## Name
Choose a self-explaining name for your project.

## Description
Let people know what your project can do specifically. Provide context and add a link to any reference visitors might be unfamiliar with. A list of Features or a Background subsection can also be added here. If there are alternatives to your project, this is a good place to list differentiating factors.

## Badges
On some READMEs, you may see small images that convey metadata, such as whether or not all the tests are passing for the project. You can use Shields to add some to your README. Many services also have instructions for adding a badge.

## Visuals
Depending on what you are making, it can be a good idea to include screenshots or even a video (you'll frequently see GIFs rather than actual videos). Tools like ttygif can help, but check out Asciinema for a more sophisticated method.

## Installation
Within a particular ecosystem, there may be a common way of installing things, such as using Yarn, NuGet, or Homebrew. However, consider the possibility that whoever is reading your README is a novice and would like more guidance. Listing specific steps helps remove ambiguity and gets people to using your project as quickly as possible. If it only runs in a specific context like a particular programming language version or operating system or has dependencies that have to be installed manually, also add a Requirements subsection.

## Usage
Use examples liberally, and show the expected output if you can. It's helpful to have inline the smallest example of usage that you can demonstrate, while providing links to more sophisticated examples if they are too long to reasonably include in the README.

## Support
Tell people where they can go to for help. It can be any combination of an issue tracker, a chat room, an email address, etc.

## Roadmap
If you have ideas for releases in the future, it is a good idea to list them in the README.

## Contributing
State if you are open to contributions and what your requirements are for accepting them.

For people who want to make changes to your project, it's helpful to have some documentation on how to get started. Perhaps there is a script that they should run or some environment variables that they need to set. Make these steps explicit. These instructions could also be useful to your future self.

You can also document commands to lint the code or run tests. These steps help to ensure high code quality and reduce the likelihood that the changes inadvertently break something. Having instructions for running tests is especially helpful if it requires external setup, such as starting a Selenium server for testing in a browser.

## Authors and acknowledgment
Show your appreciation to those who have contributed to the project.

## License
For open source projects, say how it is licensed.

## Project status
If you have run out of energy or time for your project, put a note at the top of the README saying that development has slowed down or stopped completely. Someone may choose to fork your project or volunteer to step in as a maintainer or owner, allowing your project to keep going. You can also make an explicit request for maintainers.









Service-Py (Python) – Тестовое задание

Описание проекта:
Проект представляет собой Python-сервис на FastAPI с интеграцией PostgreSQL и Redis.
Сервис реализует:

* REST API /ping
* Метрики Prometheus /metrics

Структура проекта:
.
├── main.py                 # Код FastAPI сервиса
├── Dockerfile              # Dockerfile с non-root пользователем
├── docker-compose.yml      # Compose для сервиса, Postgres и Redis
├── requirements.txt        # Python зависимости
├── wait-for-it.sh          # Скрипт ожидания запуска БД
├── prometheus.yml          # (опционально) конфиг Prometheus
├── ab\_ping\_1k\_50c.txt      # Пример результатов нагрузочного теста
├── service-py-chart/       # Helm chart для Kubernetes
└── README.md

Локальный запуск и проверка:

1. Создание виртуального окружения:

```bash
cd ~/Desktop/service.py
python3.11 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

2. Запуск сервиса без Docker:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 2025
```

Проверка работы:

```bash
curl http://127.0.0.1:2025/ping
curl http://127.0.0.1:2025/metrics
```

Docker Compose:

3. Поднятие Postgres и Redis:

```bash
docker compose up -d service-py-postgres service-py-redis
docker ps
```

4. Поднятие сервиса Python:

```bash
docker compose up -d service-py
docker logs -f service-py
```

Проверка эндпоинтов:

```bash
curl http://127.0.0.1:2023/ping
curl http://127.0.0.1:2023/metrics
```

Нагрузочное тестирование:

GET /ping:

```bash
ab -n 1000 -c 50 http://127.0.0.1:2023/ping > ab_ping_1k_50c.txt
```

POST /users (если есть):

```bash
ab -n 500 -c 20 -p post_user.json -T application/json http://127.0.0.1:2023/users
```

Метрики Prometheus:

Проверка через curl:

```bash
curl http://127.0.0.1:2023/metrics
```

Проверяем метрики:

```text
service_requests_total
service_latency_seconds
service_errors_total
python_gc_objects_collected_total
```

Опционально - Prometheus + Grafana:

```bash
# Prometheus
docker run -d --name prometheus -p 9090:9090 \
  -v $(pwd)/prometheus.yml:/etc/prometheus/prometheus.yml \
  prom/prometheus

# Grafana
docker run -d --name grafana -p 3000:3000 grafana/grafana
```

URL интерфейсов:

```text
Prometheus: http://127.0.0.1:9090
Grafana: http://127.0.0.1:3000
```

Результаты:

* Виртуальное окружение Python работает ✅
* Сервис запускается и отвечает на /ping ✅
* Postgres и Redis подключены ✅
* Метрики Prometheus доступны ✅
* Нагрузочное тестирование прошло успешно ✅
* Контейнеры работают под non-root пользователем ✅

# Шпаргалка: Развёртывание Service-Py через Helm + Kubernetes

## 0️⃣ Подготовка
# Проверяем версии helm и kubectl
helm version
kubectl version --client
kubectl cluster-info

# Проверяем namespaces
kubectl get ns

## 1️⃣ Удаление старых конфликтующих ресурсов (если есть)
# Удаляем старый Helm release
helm uninstall service-py -n service-py
helm uninstall my-service -n service-py

# Удаляем Service и HPA, если они остались
kubectl delete svc service-py -n service-py
kubectl delete hpa service-py-hpa -n service-py
kubectl delete ingress my-service-service-py-ingress -n service-py
kubectl delete deploy my-service-service-py -n service-py

# Если нужно, удаляем namespace полностью
kubectl delete ns service-py
kubectl create ns service-py

## 2️⃣ Проверка Helm Chart
# Переходим в директорию Helm chart
cd service-py-chart

# Линтинг chart
helm lint .

# Превью ресурсов, которые создаст chart
helm template my-service .

## 3️⃣ Развёртывание Helm release
# Устанавливаем или обновляем release
helm upgrade --install my-service . -n service-py --set image.tag=latest

# Проверяем статус release
helm status my-service -n service-py

## 4️⃣ Проверка Deployment и Pods
kubectl get deploy -n service-py
kubectl get pods -n service-py
kubectl describe pod <pod-name> -n service-py

## 5️⃣ Проверка HPA
kubectl get hpa -n service-py
kubectl describe hpa service-py-hpa -n service-py

## 6️⃣ Проверка Service и Ingress
kubectl get svc -n service-py
kubectl get ingress -n service-py
kubectl describe ingress my-service-service-py-ingress -n service-py

## 7️⃣ Проверка доступности сервиса
# Если локально прописан host в /etc/hosts
curl http://service-py.local/ping
curl http://service-py.local/metrics

## 8️⃣ Проверка метрик Prometheus
# Если есть prometheus pod
kubectl port-forward svc/kube-prometheus-stack-prometheus 9090:9090 -n monitoring

# Открываем в браузере: http://localhost:9090 -> Targets / Metrics

## 9️⃣ Проверка логов
kubectl logs <pod-name> -n service-py
kubectl logs -f <pod-name> -n service-py

## 🔄 Полная переустановка при проблемах
kubectl delete ns service-py
kubectl create ns service-py
helm upgrade --install my-service . -n service-py --set image.tag=latest


