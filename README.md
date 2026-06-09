# AI-Powered Intelligent API Assistant

## Overview

AI-Powered Intelligent API Assistant is a full-stack application that enables users to interact with API documentation using natural language. The system leverages Retrieval-Augmented Generation (RAG), Semantic Search, and Google Gemini AI to provide intelligent responses based on API documentation.

Users can ask questions such as:

* How do I create a user?
* How can I delete a user?
* Show all products.
* Get details of a specific user.

The assistant retrieves relevant API documentation and generates contextual responses to improve developer productivity.

---

## Features

* Natural Language API Querying
* Retrieval-Augmented Generation (RAG)
* Semantic Search using Sentence Transformers
* Google Gemini AI Integration
* FastAPI Backend
* React Frontend
* ChatGPT-style Interface
* REST API Architecture
* API Documentation Retrieval
* Cross-Origin Support (CORS)

---

## Tech Stack

### Frontend

* React.js
* Axios
* Vite

### Backend

* FastAPI
* Python

### AI & NLP

* Google Gemini AI
* Sentence Transformers
* Semantic Search

### Tools

* VS Code
* Git
* GitHub

---

## Project Structure

AI-API-Assistant/

├── backend/

│   ├── app.py

│   ├── rag.py

│   ├── gemini_service.py

│   ├── api_docs.txt

│   ├── .env

│   └── requirements.txt

│

├── frontend/

│   ├── src/

│   │   ├── App.jsx

│   │   └── main.jsx

│   ├── package.json

│   └── vite.config.js

│

└── README.md

---

## Installation

### Clone Repository

git clone https://github.com/yourusername/AI-API-Assistant.git

cd AI-API-Assistant

---

## Backend Setup

Navigate to backend folder:

cd backend

Create virtual environment:

python -m venv venv

Activate virtual environment:

Windows:

venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

Create .env file:

GEMINI_API_KEY=YOUR_GEMINI_API_KEY

Run backend:

uvicorn app:app --reload

Backend runs at:

http://127.0.0.1:8000

---

## Frontend Setup

Open a new terminal:

cd frontend

Install dependencies:

npm install

Run frontend:

npm run dev

Frontend runs at:

http://localhost:5173

---

## Example Queries

How do I create a user?

How can I delete a user?

Show all users.

Create a product.

Get product information.

---

## Future Improvements

* Chat History Storage
* SQLite Database Integration
* Analytics Dashboard
* User Authentication
* Multi-Documentation Support
* Docker Deployment
* Vector Database Integration (FAISS)
* Cloud Deployment

---

## Resume Description

Developed an AI-powered API Assistant using FastAPI, React.js, Sentence Transformers, and Google Gemini AI. Implemented Retrieval-Augmented Generation (RAG) and Semantic Search to enable natural language interaction with API documentation. Built a full-stack architecture capable of retrieving relevant API information and generating contextual responses, improving documentation accessibility and developer productivity.

---

## Skills Demonstrated

* Python
* FastAPI
* React.js
* REST APIs
* Gemini AI
* NLP
* Semantic Search
* Retrieval-Augmented Generation (RAG)
* Full Stack Development
* Git & GitHub

---



## How It Works

The AI-Powered Intelligent API Assistant follows a Retrieval-Augmented Generation (RAG) workflow to answer user queries about API documentation.

### Step 1: User Query

The user enters a natural language question through the React frontend.

Example:

```text
How do I create a user?
```

---

### Step 2: Frontend Request

The frontend sends the question to the FastAPI backend using an HTTP POST request.

```json
{
  "question": "How do I create a user?"
}
```

---

### Step 3: Semantic Search

The backend uses Sentence Transformers to convert both the API documentation and the user's query into vector embeddings.

These embeddings capture the semantic meaning of the text rather than relying on simple keyword matching.

---

### Step 4: Document Retrieval (RAG)

Cosine Similarity is used to compare the user query embedding against stored API documentation embeddings.

The most relevant API documentation section is retrieved.

Example retrieved context:

```text
POST /users
Creates a new user
```

---

### Step 5: Gemini AI Processing

The retrieved documentation is sent to Google Gemini AI along with the original user query.

Prompt Example:

```text
Context:
POST /users
Creates a new user

Question:
How do I create a user?
```

Gemini then generates a structured and human-readable response.

---

### Step 6: Response Generation

Gemini returns an explanation such as:

```text
Endpoint:
POST /users

Purpose:
Creates a new user account.

Explanation:
Use this endpoint when registering a new user in the system.
```

---

### Step 7: Frontend Display

The generated response is sent back to the React frontend and displayed in the chat interface.

---

## System Architecture

```text
User
 │
 ▼
React Frontend
 │
 ▼
FastAPI Backend
 │
 ▼
Semantic Search Engine
(Sentence Transformers)
 │
 ▼
Relevant API Documentation
(RAG Retrieval)
 │
 ▼
Google Gemini AI
 │
 ▼
Generated Response
 │
 ▼
Frontend Chat Interface
```

---

## Workflow Summary

1. User asks a question.
2. Frontend sends request to backend.
3. Backend converts query into embeddings.
4. Semantic search retrieves relevant API documentation.
5. Retrieved context is passed to Gemini AI.
6. Gemini generates an intelligent answer.
7. Response is displayed in the chat interface.

This architecture combines Retrieval-Augmented Generation (RAG), Semantic Search, and Large Language Models (LLMs) to provide accurate and context-aware API assistance.



## Supported Questions

The assistant supports natural language questions related to API documentation. Users do not need to remember exact endpoint names.

### User Management Queries

* How do I create a user?
* How can I register a new user?
* Create a user account.
* Add a new user.
* Show all users.
* Get all users.
* Fetch user details.
* Get a specific user.
* How do I update a user?
* Modify user information.
* Delete a user.
* Remove a user account.

### Product Management Queries

* How do I create a product?
* Add a new product.
* Show all products.
* Get all products.
* Fetch product information.
* Create a product entry.
* How can I delete a product?
* Update product details.

### General API Queries

* What endpoints are available?
* Which API should I use to create a user?
* Which endpoint returns all users?
* Which endpoint updates user information?
* What is the purpose of POST /users?
* Explain the GET /users endpoint.
* Explain the DELETE endpoint.
* What does this API do?

### Semantic Search Examples

The system uses semantic search, so similar questions can also be understood:

Instead of:

```text
How do I create a user?
```

Users can ask:

```text
Add a new account
```

```text
Register someone in the system
```

```text
Create a user profile
```

The assistant will still retrieve the correct endpoint and documentation.

---

## Sample Questions for Demonstration

These are useful during project demonstrations, GitHub videos, interviews, and presentations:

1. How do I create a user?
2. Show all users.
3. Get details of a specific user.
4. How can I update a user?
5. Delete a user account.
6. How do I create a product?
7. Show all products.
8. What endpoints are available?
9. Explain the POST /users endpoint.
10. Which API should I use to remove a user?

---

## Expected Output Example

### Input

```text
How do I create a user?
```

### Output

```text
Endpoint:
POST /users

Purpose:
Creates a new user account.

Explanation:
Use this endpoint when registering a new user in the system.
```


