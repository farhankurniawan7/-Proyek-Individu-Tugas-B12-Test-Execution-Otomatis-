# Student Task Manager

A full-stack web application for managing student tasks with user authentication, dashboard statistics, and task management features.

## 🚀 Features

- **User Authentication**
  - User registration with email validation
  - JWT-based login and session management
  - Password hashing with bcrypt

- **Dashboard**
  - Task statistics (total, active, completed)
  - Progress visualization
  - Quick overview of task status

- **Task Management**
  - Create, read, update, delete tasks
  - Mark tasks as complete/incomplete
  - Task filtering (all, active, completed)
  - Task description support

- **User Profile**
  - View user profile information
  - Edit username and email
  - Account management

- **Modern UI**
  - Responsive design for desktop, tablet, and mobile
  - Clean and intuitive interface
  - Loading indicators and error messages
  - Dark/Light theme compatibility

## 🛠 Tech Stack

### Backend
- **FastAPI** - Modern Python web framework
- **SQLAlchemy** - ORM for database management
- **SQLite** - Lightweight database
- **Pydantic** - Data validation
- **JWT** - Secure authentication
- **bcrypt** - Password hashing

### Frontend
- **React 18** - UI library
- **Vite** - Build tool
- **React Router** - Navigation
- **Axios** - HTTP client
- **Modern CSS** - Responsive styling

## 📋 Prerequisites

- Python 3.8+
- Node.js 16+
- npm or yarn

## 🔧 Installation & Setup

### 1. Clone or Extract the Project

```bash
# If you have a ZIP file, extract it first
unzip StudentTaskManager.zip
cd StudentTaskManager
```

### 2. Setup Backend

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Copy environment file
copy .env.example .env  # Windows
# or
cp .env.example .env   # macOS/Linux

# Run the backend server
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The backend will be available at `http://localhost:8000`

API Documentation available at `http://localhost:8000/docs` (Swagger UI)

### 3. Setup Frontend

```bash
# Navigate to frontend directory (from project root)
cd frontend

# Install dependencies
npm install

# Create environment file
copy .env.example .env  # Windows
# or
cp .env.example .env   # macOS/Linux

# Start development server
npm run dev
```

The frontend will be available at `http://localhost:5173`

## 📚 API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user

### Users
- `GET /api/users/me` - Get current user profile
- `PUT /api/users/me` - Update user profile

### Tasks
- `GET /api/tasks` - Get all user tasks
- `GET /api/tasks/{task_id}` - Get specific task
- `POST /api/tasks` - Create new task
- `PUT /api/tasks/{task_id}` - Update task
- `DELETE /api/tasks/{task_id}` - Delete task
- `GET /api/tasks/dashboard/stats` - Get dashboard statistics

## 🗄 Database Schema

### Users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    username VARCHAR UNIQUE NOT NULL,
    email VARCHAR UNIQUE NOT NULL,
    password_hash VARCHAR NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

### Tasks Table
```sql
CREATE TABLE tasks (
    id INTEGER PRIMARY KEY,
    title VARCHAR NOT NULL,
    description VARCHAR,
    status BOOLEAN DEFAULT FALSE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    user_id INTEGER NOT NULL FOREIGN KEY REFERENCES users(id)
);
```

## 🔐 Security Features

- Password hashing with bcrypt
- JWT authentication with expiration
- CORS configuration for frontend/backend communication
- Input validation using Pydantic
- SQL injection prevention with SQLAlchemy ORM
- Secure session management

## 🧪 Testing

### Manual Testing Steps

1. **Register User**
   - Go to Register page
   - Fill in username, email, and password
   - Submit form

2. **Login**
   - Go to Login page
   - Enter credentials
   - Access dashboard

3. **Dashboard**
   - View task statistics
   - Monitor progress

4. **Task Management**
   - Add new task
   - Edit existing task
   - Mark task as complete
   - Delete task

5. **Profile**
   - View profile information
   - Edit username/email

## 📁 Project Structure

```
StudentTaskManager/
├── backend/
│   ├── app/
│   │   ├── models/          # SQLAlchemy models
│   │   ├── schemas/         # Pydantic schemas
│   │   ├── routers/         # API endpoints
│   │   ├── services/        # Business logic
│   │   ├── database/        # DB configuration
│   │   ├── core/            # Security & config
│   │   └── main.py          # FastAPI app
│   ├── requirements.txt     # Python dependencies
│   └── .env.example         # Environment template
│
├── frontend/
│   ├── src/
│   │   ├── pages/           # Page components
│   │   ├── components/      # Reusable components
│   │   ├── services/        # API calls
│   │   ├── layouts/         # Layout components
│   │   ├── styles/          # CSS files
│   │   ├── App.jsx          # Main app
│   │   └── main.jsx         # Entry point
│   ├── package.json         # Node dependencies
│   ├── vite.config.js       # Vite config
│   ├── index.html           # HTML template
│   └── .env.example         # Environment template
│
├── docker-compose.yml       # Docker configuration
├── README.md               # This file
└── .gitignore             # Git ignore file
```

## 🚢 Docker Deployment

```bash
# Build and start containers
docker-compose up -d

# View logs
docker-compose logs -f

# Stop containers
docker-compose down
```

## 🔄 Environment Variables

### Backend (.env)
```
DATABASE_URL=sqlite:///./task_manager.db
SECRET_KEY=your-super-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
ALLOWED_ORIGINS=["http://localhost:5173", "http://localhost:3000"]
```

### Frontend (.env)
```
VITE_API_URL=http://localhost:8000
```

## 🐛 Troubleshooting

### Backend won't start
- Check Python version (3.8+)
- Verify virtual environment is activated
- Check if port 8000 is available
- Review error messages in console

### Frontend won't start
- Check Node.js version (16+)
- Delete `node_modules` and run `npm install` again
- Check if port 5173 is available
- Clear browser cache

### API connection issues
- Verify backend is running on http://localhost:8000
- Check CORS configuration in backend
- Verify API URL in frontend .env file
- Check browser console for error messages

### Database issues
- Delete `task_manager.db` to reset database
- Check database file permissions
- Verify SQLite installation

## 📝 Development Guidelines

### Code Structure
- Separate concerns: models, schemas, services, routers
- Use meaningful variable and function names
- Add docstrings to functions
- Keep functions small and focused

### Frontend Best Practices
- Use functional components with hooks
- Keep components reusable
- Separate business logic to services
- Use CSS modules or organized CSS files

### Backend Best Practices
- Use services for business logic
- Validate input with Pydantic schemas
- Use proper HTTP status codes
- Handle errors gracefully

## 🤝 Contributing

When testing or extending the application:

1. Follow the project structure
2. Add error handling
3. Validate all inputs
4. Write clear commit messages
5. Test features thoroughly

## 📄 License

This project is open source and available under the MIT License.

## 📧 Support

For issues or questions:
1. Check the troubleshooting section
2. Review API documentation at `/docs`
3. Check console logs for errors

## 🎯 Future Enhancements

- Task categories and tags
- Task due dates and reminders
- Task priority levels
- Search and advanced filtering
- Task sharing with other users
- File attachments
- Comments on tasks
- Email notifications
- Two-factor authentication
- Dark mode theme

---

**Ready to manage your tasks effectively!** 🎉
