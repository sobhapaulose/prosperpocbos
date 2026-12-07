# ERP BOS Backend

## Overview

BOS (Business Operating System) is the AI-enabled backend application within the ERP architecture.

It is developed using Python and FastAPI and provides APIs for AI-related operations and business assistance.

It operates independently from the BMS and Accounting backends.

## Technology Stack

- Python
- FastAPI
- Uvicorn
- REST APIs

## Application Configuration

Default local development URL:

http://localhost:8000

FastAPI Swagger documentation:

http://localhost:8000/docs

Configure the application using environment variables.

Refer to `.env.example` for the required configuration.

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd erp-bos-api
```

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate the virtual environment on macOS/Linux:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run Locally

```bash
uvicorn app.main:app --reload --port 8000
```

## API Documentation

FastAPI automatically generates interactive API documentation.

Open:

http://localhost:8000/docs

## Backend Integrations

BOS exposes REST APIs that can be consumed by:

- ERP React Frontend
- BMS Backend

BMS can communicate with BOS to invoke AI-related functionality.

## Architecture

BOS is maintained as an independent Python backend repository.

It can be developed, tested, and deployed independently and communicates with other ERP services through REST APIs.

## Repository

`erp-bos-api`
