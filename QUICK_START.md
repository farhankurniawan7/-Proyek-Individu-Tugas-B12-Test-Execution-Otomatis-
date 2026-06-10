# Installation & Quick Start Guide

## Backend Setup

### 1. Install Dependencies
```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
```

### 2. Setup Environment
```bash
cd backend
copy .env.example .env  # Windows
cp .env.example .env   # macOS/Linux
```

### 3. Seed Database (Optional)
```bash
# From backend directory with venv activated
python seed_data.py
```

**Test Credentials after seeding:**
- Username: `johndoe` | Password: `password123`
- Username: `janedoe` | Password: `password456`

### 4. Run Backend
```bash
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

✅ Backend running at: `http://localhost:8000`
📚 API Docs at: `http://localhost:8000/docs`

---

## Frontend Setup

### 1. Install Dependencies
```bash
cd frontend
npm install
```

### 2. Setup Environment
```bash
cd frontend
copy .env.example .env  # Windows
cp .env.example .env   # macOS/Linux
```

### 3. Run Frontend
```bash
npm run dev
```

✅ Frontend running at: `http://localhost:5173`

---

## Docker Setup (Alternative)

### Run with Docker Compose
```bash
# From project root
docker-compose up -d

# View logs
docker-compose logs -f

# Stop containers
docker-compose down
```

---

## First Time Usage

1. **Start Backend**: `cd backend && python -m uvicorn app.main:app --reload`
2. **Start Frontend**: `cd frontend && npm run dev`
3. **Access App**: Open `http://localhost:5173`
4. **Register**: Create new account or use seeded credentials
5. **Explore**: Try creating tasks, updating profile, etc.

---

## Troubleshooting

### Backend Issues
- **Port 8000 in use**: Change port in uvicorn command
- **Module not found**: Activate venv and reinstall requirements
- **Database error**: Delete `task_manager.db` and restart

### Frontend Issues
- **Port 5173 in use**: Run on different port with `npm run dev -- --port 3000`
- **API connection error**: Check backend is running on port 8000
- **npm not found**: Install Node.js from nodejs.org

---

For detailed documentation, see README.md and API_DOCUMENTATION.md
