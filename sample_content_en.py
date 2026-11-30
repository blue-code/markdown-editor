"""영어판 Mermaid 예제·문서 템플릿.

키는 markdown_editor.py 의 MERMAID_EXAMPLES / EXAMPLE_TEMPLATES 와 같은 한국어 이름을 쓴다.
원본이 이미 영어인 예제(클래스, ER, Git, 사분면 등)는 여기 두지 않는다 — 원본으로 폴백된다.
zh/ja 사용자도 이 영어판을 본다 (i18n 결정 사항, markdown_editor.localized_mermaid 참고).
"""

from datetime import datetime

MERMAID_EXAMPLES_EN = {
    "플로우차트 (Flowchart)": """```mermaid
flowchart TD
    A[Start] --> B{Check condition}
    B -->|Yes| C[Process 1]
    B -->|No| D[Process 2]
    C --> E[Result]
    D --> E
    E --> F((End))

    subgraph Subprocess
    G[Step 1] --> H[Step 2]
    end
```""",

    "플로우차트 (좌→우)": """```mermaid
flowchart LR
    A[Input] --> B[Process]
    B --> C{Validate}
    C -->|Pass| D[Output]
    C -->|Fail| E[Error]
    E --> A
```""",

    "시퀀스 다이어그램": """```mermaid
sequenceDiagram
    autonumber
    participant U as 👤 User
    participant F as 🖥️ Frontend
    participant A as ⚙️ API Server
    participant D as 🗄️ DB

    U->>F: Sign in
    activate F
    F->>A: POST /auth/login
    activate A
    A->>D: Find user
    activate D
    D-->>A: User record
    deactivate D
    A-->>F: JWT token
    deactivate A
    F-->>U: Signed in
    deactivate F

    Note over U,D: Authentication complete
```""",

    "상태 다이어그램": """```mermaid
stateDiagram-v2
    [*] --> Idle: start

    Idle --> Processing: request received
    Processing --> Validating: processing done

    state Validating {
        [*] --> DataCheck
        DataCheck --> PermissionCheck
        PermissionCheck --> [*]
    }

    Validating --> Done: valid
    Validating --> Failed: invalid

    Done --> [*]
    Failed --> Idle: retry
    Failed --> [*]: give up

    note right of Processing: async processing
```""",

    "간트 차트": """```mermaid
gantt
    title Project Schedule
    dateFormat YYYY-MM-DD

    section 📋 Planning
    Requirements      :done, req, 2024-01-01, 7d
    UI design         :done, design, after req, 5d
    DB design         :done, db, after req, 5d

    section 💻 Development
    Backend API       :active, backend, after design, 14d
    Frontend          :frontend, after design, 14d
    Database setup    :database, after db, 7d

    section 🧪 Testing
    Unit tests        :unittest, after backend, 5d
    Integration tests :inttest, after unittest, 5d
    QA                :qa, after inttest, 7d

    section 🚀 Release
    Staging           :staging, after qa, 2d
    Production        :crit, prod, after staging, 1d
```""",

    "파이 차트": """```mermaid
pie showData
    title Browser Market Share 2024
    "Chrome" : 65.7
    "Safari" : 18.5
    "Firefox" : 6.3
    "Edge" : 5.2
    "Other" : 4.3
```""",

    "마인드맵": """```mermaid
mindmap
  root((Project))
    📋 Planning
      Requirements
      User research
      Competitor analysis
    💻 Development
      Frontend
        React
        TypeScript
        Tailwind
      Backend
        Node.js
        PostgreSQL
        Redis
    🎨 Design
      UI/UX
      Prototype
      Design system
    🧪 Quality
      Testing
      Code review
      CI/CD
```""",

    "사용자 여정": """```mermaid
journey
    title Online Shopping Journey
    section Browse
      Visit home page: 5: Customer
      Search products: 4: Customer
      View product page: 5: Customer
    section Purchase
      Add to cart: 4: Customer
      Checkout page: 3: Customer
      Payment complete: 5: Customer
    section Delivery
      Track shipment: 4: Customer
      Receive package: 5: Customer
      Write a review: 3: Customer
```""",

    "타임라인": """```mermaid
timeline
    title Company History
    section 2020
        Jan : Company founded
        Jun : Seed funding
    section 2021
        Mar : Beta launch
        Sep : Series A
        Dec : 100K MAU
    section 2022
        Apr : Official launch
        Aug : Series B
        Nov : 1M MAU
    section 2023
        Feb : Global expansion
        Jul : IPO preparation
        Dec : $10M annual revenue
```""",

    "블록 다이어그램": """```mermaid
block-beta
    columns 3

    Frontend:3
    block:frontend:3
        React Angular Vue
    end

    space:3

    API["API Gateway"]:3

    space:3

    block:backend:3
        columns 3
        Auth["Auth Service"]
        User["User Service"]
        Product["Product Service"]
    end

    space:3

    block:data:3
        columns 2
        PostgreSQL Redis
    end
```""",

    "C4 컨텍스트": """```mermaid
C4Context
    title System Context Diagram

    Person(customer, "Customer", "A user of the service")
    Person(admin, "Administrator", "Staff who manage the system")

    System(ecommerce, "E-commerce System", "Online shopping platform")

    System_Ext(payment, "Payment System", "External payment gateway")
    System_Ext(delivery, "Delivery System", "Courier API")
    System_Ext(email, "Email Service", "Sends notifications")

    Rel(customer, ecommerce, "Searches and buys products")
    Rel(admin, ecommerce, "Manages products and orders")
    Rel(ecommerce, payment, "Processes payments")
    Rel(ecommerce, delivery, "Requests delivery")
    Rel(ecommerce, email, "Sends notifications")
```""",
}

EXAMPLE_TEMPLATES_EN = {
    "기본 문서": """# Title

This is a basic Markdown document.

## Subtitle

Use **bold** or *italic* for emphasis.

### List
- Item 1
- Item 2
- Item 3

### Link
[Link text](https://example.com)
""",

    "README 템플릿": """# Project Name

> One-line project description

[![License](https://img.shields.io/badge/license-MIT-blue.svg)]()
[![Version](https://img.shields.io/badge/version-1.0.0-green.svg)]()

## 📋 Overview

Describe your project in detail.

## ✨ Features

- ✅ Feature 1
- ✅ Feature 2
- 🚧 Feature 3 (in progress)

## 📦 Installation

```bash
npm install project-name
```

## 🚀 Usage

```javascript
const project = require('project-name');
project.init();
```

## 📖 Documentation

[Read the full docs](https://docs.example.com)

## 🤝 Contributing

Contributions are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md).

## 📄 License

MIT License
""",

    "회의록": f"""# 📝 Meeting Notes

| Item | Details |
|------|---------|
| **Date** | {datetime.now().strftime('%B %d, %Y')} |
| **Time** | 10:00 - 11:00 |
| **Location** | Meeting Room A |
| **Attendees** | Alex, Sam, Jordan |
| **Notes by** | Alex |

---

## 📌 Agenda

1. Project status update
2. Next sprint planning
3. Open issues

## 📝 Discussion

### 1. Project status

#### Completed
- [x] User authentication module
- [x] Dashboard UI

#### In progress
- [ ] API optimization
- [ ] Test coverage

### 2. Next sprint

| Owner | Task | Due | Priority |
|-------|------|-----|----------|
| Alex | Backend API | 12/15 | 🔴 High |
| Sam | Frontend | 12/20 | 🟡 Medium |
| Jordan | QA testing | 12/25 | 🟢 Low |

## ✅ Decisions

1. Keep the weekly stand-up
2. Code review is mandatory

## 📅 Next meeting

- **When**: Next Monday 10:00
- **Agenda**: Sprint review
""",

    "기술 문서": """# API Documentation

## 📚 Overview

This document explains how to use the REST API.

**Base URL**: `https://api.example.com/v1`

## 🔐 Authentication

Every request requires an API key:

```
Authorization: Bearer YOUR_API_KEY
```

## 📡 Endpoints

### Get user

```http
GET /users/{id}
```

#### Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| id | string | ✅ | User ID |

#### Response

```json
{
  "id": "123",
  "name": "Alex Kim",
  "email": "alex@example.com",
  "created_at": "2024-01-01T00:00:00Z"
}
```

### Create user

```http
POST /users
```

#### Request body

```json
{
  "name": "Alex Kim",
  "email": "alex@example.com",
  "password": "secure123"
}
```

## ⚠️ Error codes

| Code | Meaning | How to fix |
|------|---------|------------|
| 400 | Bad request | Check request parameters |
| 401 | Unauthorized | Check your API key |
| 404 | Not found | Check the ID |
| 500 | Server error | Contact support |
""",

    "블로그 포스트": f"""---
title: "Your title here"
date: {datetime.now().strftime('%Y-%m-%d')}
author: Author
tags: [tag1, tag2, tag3]
---

# Blog Title

![Cover image](cover.jpg)

## Introduction

Hook your readers with a strong opening. Briefly introduce what this post covers.

> 💡 **Key message**: sum it up in one sentence

## Main content

### First section

Write your content here. Explain with good examples.

```python
# Example code
def hello():
    print("Hello, World!")
```

### Second section

More content goes here.

1. First point
2. Second point
3. Third point

## Wrapping up

Summarize the key points and leave readers with a takeaway.

---

*Thanks for reading! Leave a comment if you have questions.*
""",
}
