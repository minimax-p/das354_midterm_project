# Cloud Computing Midterm Project 2025

Docker Compose project demonstrating multi-container orchestration with Flask backend and Nginx frontend.

## Prerequisites

- Docker

## Project Structure

```
minh_midterm_project/
├── backend/
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/
│   ├── index.html
│   └── nginx.conf
├── logs/
└── docker-compose.yml
```

## Setup and Run

Clone the repository:
```
git clone https://github.com/minimax-p/cloud-computing-midterm-project-2025.git
cd cloud-computing-midterm-project-2025
```

Start the application:
```
docker compose up -d
```

## Usage

Access the frontend:
```
curl http://localhost:8082/
```

Trigger log writing:
```
curl http://localhost:8082/api/log
```

Monitor logs in real-time:
```
tail -f logs/minh_access.log
```

## Cleanup

Stop and remove containers:
```
docker compose down
```

Remove images:
```
docker rmi minh_flask_backend nginx:latest
```

Remove volumes (if needed):
```
docker compose down -v
```

## Author

Minh Pham
