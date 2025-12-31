# kpihx-status

A simple FastAPI service to monitor and report system health and performance metrics.

[![Python Version](https://img.shields.io/badge/python-3.12-blue.svg)](https://www.python.org/downloads/)

## Overview

`kpihx-status` provides two main endpoints:
-   `/health`: A simple health check to confirm the service is running and to see its uptime.
-   `/metrics`: Reports key performance indicators (KPIs) like CPU and memory usage.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone <your-repo-url>
    cd kpihx-status
    ```

2.  **Install dependencies using `uv`:**
    ```bash
    uv pip install -e ".[dev]"
    ```

## Running the Service

### Locally

You can run the service directly using the entrypoint script defined in `pyproject.toml`:

```bash
kpihx-status
```

The service will be available at `http://0.0.0.0:9000`.

### Using Docker

Build and run the service using Docker Compose:

```bash
docker-compose up --build
```

The service will be available at `http://localhost:9000`.

## API Endpoints

### Health Check
*   **GET `/health`**
    *   **Description:** Checks if the service is operational.
    *   **Success Response (200):** `{"status": "ok", "uptime_seconds": 123}`

### System Metrics
*   **GET `/metrics`**
    *   **Description:** Retrieves current system performance metrics.
    *   **Success Response (200):** `{"cpu_percent": 10.5, "memory_percent": 45.2, "memory_used_mb": 1500, "memory_total_mb": 8192, "uptime_seconds": 123}`

## Running Tests

To run the test suite, use `pytest` from the project root:

```bash
uv run pytest
```