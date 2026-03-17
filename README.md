# Text Analysis Service

## Overview

This project implements a small backend service that analyzes a piece of text using a Large Language Model (LLM) and stores both the input text and the generated insights in a database.

The service is built using **FastAPI** and **PostgreSQL**. It exposes two API endpoints that allow users to submit text for analysis and retrieve previously analyzed records.

The system integrates with the **Google Gemini API** to extract structured insights such as sentiment, category, and a short summary.

---

## Features

* Accept text input and analyze it using an LLM
* Extract structured insights from text:

  * sentiment
  * category
  * summary
* Store both the input text and generated insights in PostgreSQL
* Retrieve stored analyses through an API endpoint
* Clean and modular project structure

---

## Technology Stack

* **FastAPI** – Web framework for building the API
* **Python** – Application language
* **PostgreSQL** – Database for storing analysis results
* **SQLAlchemy** – ORM for database interaction
* **Google Gemini API** – LLM used for text analysis
* **Poetry** – Dependency and environment management

---

## Project Structure

```
app/
├── main.py
├── database.py
├── models.py
├── schemas.py
├── services.py
├── gemini_client.py
└── routes.py
```

### File Responsibilities

**main.py**
Initializes the FastAPI application and registers API routes.

**database.py**
Configures the PostgreSQL connection and database session.

**models.py**
Defines the SQLAlchemy database models.

**schemas.py**
Contains Pydantic schemas used for request validation and response serialization.

**services.py**
Implements the business logic of the application.

**gemini_client.py**
Handles communication with the Google Gemini API.

**routes.py**
Defines the API endpoints.

---

## API Endpoints

### POST /analyse

Analyzes a piece of text using the LLM and stores the result.

**Request**

```
POST /analyse
```

Example request body:

```json
{
  "text": "Customer is unhappy with the delayed delivery."
}
```

Example response:

```json
{
  "id": 1,
  "text": "Customer is unhappy with the delayed delivery.",
  "sentiment": "negative",
  "category": "shipping",
  "summary": "Customer expressed dissatisfaction due to a delay in their delivery."
}
```

---

### GET /analyses/{id}

Retrieves a previously stored analysis.

```
GET /analyses/{id}
```

Example response:

```json
{
  "id": 1,
  "text": "Customer is unhappy with the delayed delivery.",
  "sentiment": "negative",
  "category": "shipping",
  "summary": "Customer expressed dissatisfaction due to a delay in their delivery."
}
```

---

## Setup Instructions

### 1. Clone the repository

```
git clone <repository-url>
cd text-analysis-service
```

### 2. Install dependencies

Using Poetry:

```
poetry install
```

### 3. Configure environment variables

Create a `.env` file and add the following:

```
GEMINI_API_KEY=your_api_key
DATABASE_URL=postgresql://username:password@localhost:5432/analysis_db
```

### 4. Start the application

```
poetry run uvicorn app.main:app --reload
```

or

```
fastapi dev
```


The API will be available at:

```
http://localhost:8000
```

Swagger documentation:

```
http://localhost:8000/docs
```

---

## Design Approach

The application follows a modular structure where each layer has a clear responsibility:

* **Routes layer** – handles HTTP requests and responses
* **Service layer** – contains business logic
* **LLM client layer** – communicates with the external AI service
* **Database layer** – manages persistence using SQLAlchemy

This separation improves readability, maintainability, and testability.

---

## Why a Synchronous Approach Was Used

This project was implemented using a **synchronous architecture** rather than an asynchronous one.

While FastAPI supports both synchronous and asynchronous execution, the synchronous approach was chosen for the following reasons:

### Simplicity

The application performs a straightforward workflow:

1. Receive a request
2. Call an external LLM API
3. Store the result in the database
4. Return the response

This workflow does not involve high concurrency or multiple parallel operations, so asynchronous complexity was not necessary.

### Maintainability

A synchronous implementation reduces the amount of boilerplate code and configuration required, making the codebase easier to understand and maintain.

### Suitability for the Scope of the Task

The service handles only a small number of operations per request and is intended as a demonstration or prototype. In this context, the performance benefits of asynchronous processing would be minimal.

### Clearer Code Structure

Using synchronous functions keeps the code easier to read and debug, which is beneficial for small services or learning environments.

---

## Possible Future Improvements

* Introduce **asynchronous database access** for improved scalability
* Add **database migrations using Alembic**
* Implement **structured logging**
* Add **unit and integration tests**
* Support additional LLM providers
* Add request validation and rate limiting

---

## Summary

This project demonstrates how a backend service can integrate a Large Language Model with a traditional API architecture. The service accepts user input, generates insights using an LLM, and persists the results in a relational database, providing a simple example of an AI-powered microservice.
