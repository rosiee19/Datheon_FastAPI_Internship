<div align="center">

# 🚀 Datheon FastAPI Internship Projects

**Three FastAPI backend tasks: 📚 a CRUD REST API, 🔐 JWT authentication with RBAC, and 🐳 a Dockerized notification microservice.**

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Pydantic](https://img.shields.io/badge/Pydantic-E92063?logo=pydantic&logoColor=white)
![JWT](https://img.shields.io/badge/JWT-000000?logo=jsonwebtokens&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

</div>

---

## 📑 Table of Contents

1. [Overview & Objectives](#overview)
2. [Tasks at a Glance](#tasks)
3. [Task Details](#details)
4. [Workflow](#workflow)
5. [Key Features](#features)
6. [Tech Stack](#tech)
7. [Folder Structure](#structure)
8. [Setup & Run](#run)
9. [API Documentation](#api-docs)
10. [Screenshots & Outputs](#outputs)
11. [Results & Deliverables](#results)
12. [Real-World Applications](#applications)
13. [Future Enhancements](#future)
14. [Conclusion](#conclusion)
15. [Internship & Author](#author)

---

<a id="overview"></a>
## 📖 Overview & Objectives

This repository holds my work for the **Datheon FastAPI Internship**. The program lists a 4-week catalogue of backend tasks, and I completed **Task 1, Task 2 and Task 4**. Each task is a separate, runnable FastAPI project with its own `requirements.txt` and automatic Swagger docs.

**🎯 Objectives**

- ✅ Build clean REST APIs with **FastAPI** and validate data with **Pydantic**
- ✅ Secure endpoints with **JWT**, **bcrypt** and **role-based access control**
- ✅ Run background jobs, add **rate limiting** and ship with **Docker**

> Task numbers follow the original internship task list (1, 2 and 4).

---

<a id="tasks"></a>
## 📋 Tasks at a Glance

| Task | Title | What it covers | Folder |
|---|---|---|---|
| 🟢 **1** | BookStore REST API with Pydantic Validation | Async CRUD, validation, query filtering, Swagger docs | [`bookstore-api`](./bookstore-api) |
| 🔐 **2** | User Authentication & RBAC with JWT | Register, login, JWT, bcrypt, protected and admin routes | [`auth_project`](./auth_project) |
| 🐳 **4** | Microservice with Background Tasks & Docker | BackgroundTasks, rate limiting, Dockerfile | [`task4/notify-service`](./task4/notify-service) |

---

<a id="details"></a>
## 📚 Task Details

### 🟢 Task 1: BookStore REST API

An **async CRUD API** for books with Pydantic schemas (`Book`, `BookCreate`, `BookUpdate`). Data lives in an in-memory dictionary, so it resets when the server restarts.

| Method | Endpoint | Description | Success |
|---|---|---|---|
| `POST` | `/books` | ➕ Create a book | `201` |
| `GET` | `/books` | 📃 List books (filters + pagination) | `200` |
| `GET` | `/books/{book_id}` | 🔍 Get one book | `200` |
| `PUT` | `/books/{book_id}` | ✏️ Update a book | `200` |
| `DELETE` | `/books/{book_id}` | 🗑️ Delete a book | `204` |
| `GET` | `/` | ❤️ Root / health | `200` |

- 🔎 **Filters on `GET /books`:** `author` (partial match), `genre` (exact, case-insensitive), `min_price`, `max_price`, `in_stock`, `search` (in title)
- 📄 **Pagination:** `skip` and `limit` (default `10`, max `100`)
- ⚠️ **Errors:** `404` for a missing book, `409` for a duplicate ISBN, `422` for invalid input

---

### 🔐 Task 2: User Authentication & RBAC with JWT

A secured API with **registration, login, signed JWT tokens, bcrypt password hashing and role-based access control**.

| Method | Endpoint | Access |
|---|---|---|
| `POST` | `/auth/register` | 🌐 Public (new users get the `user` role) |
| `POST` | `/auth/login` | 🌐 Public, returns a JWT access token |
| `GET` | `/users/me` | 🔑 Any authenticated user |
| `GET` | `/users/` | 👑 Admin only |
| `PUT` | `/users/{username}/role` | 👑 Admin only (promote or change a role) |
| `GET` | `/` | ❤️ Root / health |

- 🔒 Passwords are hashed with **bcrypt** and never stored in plain text
- 🎟️ Login uses the **OAuth2 password flow**; Swagger's **Authorize** button works out of the box
- 🛡️ Protected routes use an authentication dependency; no token returns `401 Not authenticated`
- 🚫 A non-admin user calling an admin route is denied with `403 Forbidden`
- 👤 An admin account is **seeded at startup** (`seed_admin()`)
- ✔️ Validation: duplicate username → `409`, password shorter than 8 characters → `422`
- 🧪 `tests/test_auth.py` covers the flows, including *admin can list users* and *admin can promote a user*

---

### 🐳 Task 4: Microservice with Background Tasks & Docker

A **Notification Service** that accepts a request, queues the job and answers immediately with `202 Accepted`.

| Method | Endpoint | Description | Success |
|---|---|---|---|
| `GET` | `/health` | ❤️ Health check | `200` |
| `POST` | `/notify/email` | 📧 Queue an email notification | `202` |
| `POST` | `/notify/webhook` | 🔗 Queue a webhook dispatch | `202` |

- ⚙️ Jobs run in the background with **FastAPI `BackgroundTasks`**, so the client never waits
- 🚦 **Rate limit: 5 requests per minute per IP** (`slowapi`); extra requests get `429 Too Many Requests`
- 📨 Webhook jobs send a real `POST` with `httpx` (10 s timeout) and log success or failure
- ✉️ Email jobs are **simulated**: the job logs the message and waits 5 seconds (`time.sleep(5)`) to mimic a slow SMTP call; no real email is sent
- ✅ Pydantic models: `EmailRequest` (`to`, `subject`, `body`) and `WebhookRequest` (`url`, `payload`)
- 🐳 **Dockerfile** + `.dockerignore`: exposes port `8000`, runs **Uvicorn** on `0.0.0.0`, and has a `HEALTHCHECK` on `/health`

---

<a id="workflow"></a>
## 🔄 Workflow

| Task | Flow |
|---|---|
| 🟢 **1** | 1️⃣ Define schemas → 2️⃣ Build CRUD endpoints → 3️⃣ Add filters → 4️⃣ Test in Swagger |
| 🔐 **2** | 1️⃣ Register → 2️⃣ Hash password → 3️⃣ Login and get JWT → 4️⃣ Call protected routes → 5️⃣ Role check |
| 🐳 **4** | 1️⃣ Request → 2️⃣ Rate-limit check → 3️⃣ Queue job → 4️⃣ Return `202` → 5️⃣ Job runs in background → 6️⃣ Run in Docker |

---

<a id="features"></a>
## ⚙️ Key Features

- ✅ Async CRUD with correct status codes (`201`, `204`, `404`, `409`)
- ✅ Pydantic request validation (`422`)
- ✅ Combinable filters and pagination
- ✅ JWT authentication with bcrypt hashing
- ✅ Role-based access control (`user` and `admin`)
- ✅ Background jobs with `BackgroundTasks`
- ✅ Per-IP rate limiting with `429` responses
- ✅ Dockerized service with a health check
- ✅ Swagger UI for every service

---

<a id="tech"></a>
## 🧰 Tech Stack

| Category | Tools |
|---|---|
| 🐍 Language | Python |
| ⚡ Framework | FastAPI, Uvicorn |
| ✅ Validation | Pydantic |
| 🔐 Security | JWT, OAuth2 password flow, bcrypt |
| 🚦 Rate limiting | slowapi |
| 🌐 HTTP client | httpx |
| 🐳 Container | Docker |
| 📑 Docs | Swagger UI / OpenAPI |
| 🛠️ Editor | Visual Studio Code |

---

<a id="structure"></a>
## 📂 Folder Structure

```text
Datheon_FastAPI_Internship/
├── bookstore-api/                 # 🟢 Task 1
│   ├── main.py
│   ├── schemas.py
│   └── requirements.txt
├── auth_project/                  # 🔐 Task 2
│   ├── app/
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── dependencies.py
│   │   ├── schemas.py
│   │   ├── security.py
│   │   └── routers/
│   │       ├── auth.py
│   │       └── users.py
│   ├── tests/
│   │   └── test_auth.py
│   ├── requirements.txt
│   └── .gitignore
├── task4/
│   └── notify-service/            # 🐳 Task 4
│       ├── app/
│       │   └── main.py
│       ├── Dockerfile
│       ├── .dockerignore
│       └── requirements.txt
├── screenshots/                   # 📸 Output screenshots
└── README.md
```

---

<a id="run"></a>
## 💻 Setup & Run

**Prerequisites:** Python 3.10+, Git, and Docker Desktop (for Task 4).

```bash
git clone https://github.com/rosiee19/Datheon_FastAPI_Internship.git
cd Datheon_FastAPI_Internship
```

Set up each task inside its own folder:

```bash
cd bookstore-api          # or: auth_project  /  task4/notify-service
python -m venv venv
venv\Scripts\activate     # Windows   (macOS/Linux: source venv/bin/activate)
pip install -r requirements.txt
```

### ▶️ Run

| Task | Command | Swagger UI |
|---|---|---|
| 🟢 **1** | `uvicorn main:app --reload` | http://127.0.0.1:8000/docs |
| 🔐 **2** | `uvicorn app.main:app --reload --port 8001` | http://127.0.0.1:8001/docs |
| 🐳 **4** | see Docker commands below | http://localhost:8000/docs |

**🐳 Task 4 with Docker**

```bash
cd task4/notify-service
docker build -t notify-service .
docker run -d --name notify -p 8000:8000 notify-service
docker ps        # STATUS should show (healthy)
```

Without Docker: `uvicorn app.main:app --reload`

**🧪 Task 2 tests**

```bash
cd auth_project
pytest
```

---

<a id="api-docs"></a>
## 📑 API Documentation

FastAPI generates **Swagger UI** (`/docs`) and the **OpenAPI schema** (`/openapi.json`) for every service. Try endpoints directly from the browser.

**Example: create a book (Task 1)**

```json
POST /books
{
  "title": "Atomic Habits",
  "author": "James Clear",
  "genre": "Self-help",
  "price": 499,
  "published_year": 2018,
  "isbn": "9781847941831",
  "in_stock": true
}
```

**Example: queue an email (Task 4)**

```bash
curl -X POST http://localhost:8000/notify/email \
  -H "Content-Type: application/json" \
  -d '{"to": "user@example.com", "subject": "hello", "body": "test"}'
# 202 -> {"message": "Email queued", "to": "user@example.com"}
```

---

<a id="outputs"></a>
## 📸 Screenshots & Outputs

<details open>
<summary><b>🟢 Task 1: BookStore API</b></summary>

**Server running with Uvicorn**
![Task 1 server running](screenshots/task1-server-running.png)

**Create a book → `201 Created`**
![Task 1 create book](screenshots/task1-create-book-201.png)

**List books → `200 OK`**
![Task 1 list books](screenshots/task1-list-books-200.png)

**Filter by genre**
![Task 1 filter by genre](screenshots/task1-filter-by-genre.png)

**Combine filters (`genre` + `max_price`)**
![Task 1 combined filters](screenshots/task1-combined-filters.png)

**Deleted book → `404 Not Found`**
![Task 1 deleted book 404](screenshots/task1-deleted-book-404.png)

**Server log: `201`, `200`, `204`, `404`**
![Task 1 server log](screenshots/task1-server-log.png)

</details>

<details open>
<summary><b>🔐 Task 2: Authentication & RBAC</b></summary>

**Endpoints: public, protected and role management**
![Task 2 endpoints](screenshots/task2-endpoints-rbac.png)

**Register → `201 Created` with role `user`**
![Task 2 register](screenshots/task2-register-201.png)

**Duplicate username → `409 Conflict`**
![Task 2 duplicate user](screenshots/task2-duplicate-user-409.png)

**Short password → `422 Unprocessable Entity`**
![Task 2 short password](screenshots/task2-short-password-422.png)

**No token → `401 Unauthorized`**
![Task 2 unauthorized](screenshots/task2-unauthorized-401.png)

**Tests for admin-only access (list users, promote user)**
![Task 2 admin tests](screenshots/task2-admin-rbac-tests.png)

</details>

<details open>
<summary><b>🐳 Task 4: Notification Service</b></summary>

**Routes with background tasks and the `5/minute` rate limit**
![Task 4 routes](screenshots/task4-routes-rate-limit-code.png)

**Email request → `202 Accepted`**
![Task 4 email 202](screenshots/task4-email-202.png)

**Dockerfile with `HEALTHCHECK`**
![Task 4 Dockerfile](screenshots/task4-dockerfile-healthcheck.png)

**Container running and `healthy`**
![Task 4 docker healthy](screenshots/task4-docker-healthy.png)

</details>

---

<a id="results"></a>
## 📊 Results & Deliverables

| Task | Expected deliverable | Status |
|---|---|---|
| 🟢 **1** | Running API with Swagger UI testing all CRUD operations | ✅ Done |
| 🔐 **2** | Secured endpoints that reject unauthorized calls and return protected data to authenticated users | ✅ Done |
| 🐳 **4** | Containerized microservice with functioning async background jobs | ✅ Done |

---

<a id="applications"></a>
## 🌍 Real-World Applications

- 📚 **Task 1:** catalogue and inventory services for stores and libraries
- 🔐 **Task 2:** login and permission systems for dashboards, admin panels and SaaS apps
- 🐳 **Task 4:** notification and integration services that respond fast while work continues in the background

---

<a id="future"></a>
## 🔮 Future Enhancements

> Ideas only, not part of the current implementation.

- 🗄️ Replace the in-memory book store with a database
- ♻️ Add refresh tokens to the authentication flow
- 📬 Send real emails through an SMTP provider
- 🔁 Add retries for failed webhooks
- 🧪 Add automated tests for Task 1 and Task 4

---

<a id="conclusion"></a>
## 🏁 Conclusion

These three tasks cover the core of FastAPI backend development: validation, CRUD design, secure authentication with role-based access, background processing, rate limiting and containerization. Each project is small, focused and runnable.

---

<a id="author"></a>
## 🎓 Internship & Author

- 🏢 **Organization:** Datheon
- 📘 **Program:** FastAPI Internship
- ✅ **Tasks completed:** Task 1, Task 2, Task 4
<!-- Add your Internship ID here if you have one, for example: - 🆔 **Internship ID:** YOUR-ID -->

**👩‍💻 Created by Roshini J** · [GitHub: rosiee19](https://github.com/rosiee19)
