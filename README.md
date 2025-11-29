<<<<<<< HEAD
# ORION AI

**Autonomous Business Operations Engine**

ORION AI is an enterprise-grade system designed to automate business operations through AI decision-making, intelligent process orchestration, and real-time monitoring.

## Components

- **Frontend**: Next.js (React + TypeScript) dashboard for real-time monitoring and control.
- **Backend**: Python FastAPI for AI decision engine and workflow orchestration.
- **Infrastructure**: Docker, PostgreSQL, Redis.

## Getting Started

### Prerequisites

- Node.js 18+
- Python 3.10+
- Docker & Docker Compose

### Running the Project

1. **Start Infrastructure**:
   ```bash
   docker-compose up -d
   ```

2. **Backend**:
   ```bash
   cd apps/api
   pip install -r requirements.txt
   uvicorn app.main:app --reload
   ```

3. **Frontend**:
   ```bash
   cd apps/web
   npm install
   npm run dev
   ```
=======
# Orion-Ai
>>>>>>> 3edbdb04cd0b1f28f0cdcfdd908c793222f83394
