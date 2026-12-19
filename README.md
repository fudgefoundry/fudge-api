# Fudge Foundry Product API

A lightweight REST API built with **FastAPI** to provide product catalogue data and product images for the Fudge Foundry demonstration shop.

The API is part of the Quality Intelligence for Frontend Testing (QI for FE Testing) project. It provides a backend data source for the frontend demonstration shop, which is used to explore and demonstrate different frontend quality assessment techniques.

## What it does

The API provides:

- Product catalogue data.
- Product stock information, combined with the product data.
- Product images and responsive image variants.
- Interactive API documentation through FastAPI's Swagger UI.

Product and stock information are stored in JSON files rather than a database.

## Technology

- Python
- FastAPI
- Uvicorn

## Live API

The API is deployed using [Render](https://render.com).

**Base URL:**  
https://fudge-api.onrender.com

**Interactive API documentation:**  
https://fudge-api.onrender.com/docs

## API endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/products` | Retrieves the product catalogue and associated stock information. |
| GET | `/images/{image_path}` | Serves product images and responsive image variants. |

The `/docs` endpoint provides interactive documentation and allows available API operations to be explored.

## Running locally

### Prerequisites

- Python installed.
- Git, if cloning the repository.

### 1. Clone the repository

```bash
git clone <repository-url>
cd fudge-api
```

### 2. Create a virtual environment

**Windows:**

```bash
py -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Start the API

```bash
uvicorn main:app --reload
```

The API will be available at:

http://127.0.0.1:8000

Interactive documentation:

http://127.0.0.1:8000/docs

Product catalogue:

http://127.0.0.1:8000/api/products

## Data files

The API reads its data from files within the repository.

- Product data is stored in JSON.
- Stock information is stored separately in JSON.
- Product images are served from the repository's image directory.

File paths are resolved relative to the API application, allowing the API to access its data files independently of the directory from which it is started.

## Deployment

The API is deployed as a Render Web Service connected to this GitHub repository.

The service uses the following commands:

**Build command**

```bash
pip install -r requirements.txt
```

**Start command**

```bash
uvicorn main:app --host 0.0.0.0 --port $PORT
```

Render handles the deployment when changes are pushed to the connected repository.

## CORS configuration

The API permits requests from the local Vite development server at:

- `http://localhost:5173`
- `http://127.0.0.1:5173`

The configuration currently permits GET requests, with the required request headers.

## Project context

Fudge Foundry is a fictional artisan fudge retailer created as a demonstration application for the QI for Frontend Testing project.

This API is intended to support the demonstration shop. It is not designed as a production ecommerce backend.

It does not provide:

- Customer accounts or authentication.
- Database-backed product management.
- Real inventory management.
- Payment processing or order management.

Checkout and demonstration payment handling are provided by a separate local API.

---

**Note:** This is a demonstration project. Product, stock and retailer information are fictional. No real orders or payments are processed.