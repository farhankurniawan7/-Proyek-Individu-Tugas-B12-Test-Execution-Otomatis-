# Testing Guide for Student Task Manager

## 🧪 Testing Overview

This guide covers manual testing procedures for the Student Task Manager application.

## ✅ Prerequisites

- Backend running at `http://localhost:8000`
- Frontend running at `http://localhost:5173`
- Database initialized with seed data

## 🔍 Unit Testing (Backend)

### Run Unit Tests

```bash
cd backend
pip install pytest pytest-cov
pytest -v
pytest --cov=app tests/
```

### Test Files Structure

```
backend/tests/
├── test_auth.py          # Authentication tests
├── test_users.py         # User management tests
├── test_tasks.py         # Task management tests
└── conftest.py           # Pytest fixtures
```

## 🎯 Integration Testing

### Test Database Connection

```python
from app.database import SessionLocal
from app.models import User

db = SessionLocal()
users = db.query(User).all()
print(f"Total users: {len(users)}")
```

### Test API Endpoints

```bash
# Health check
curl http://localhost:8000/health

# Swagger UI
Open: http://localhost:8000/docs
```

## 🔐 Authentication Testing

### 1. Registration Flow
- [ ] Register with valid credentials
- [ ] Register with duplicate username (should fail)
- [ ] Register with duplicate email (should fail)
- [ ] Register with invalid email format (should fail)
- [ ] Register with weak password (should fail)

### 2. Login Flow
- [ ] Login with correct credentials
- [ ] Login with wrong password (should fail)
- [ ] Login with non-existent user (should fail)
- [ ] Token is returned in response
- [ ] Token is stored in localStorage

### 3. Session Management
- [ ] Token is included in subsequent requests
- [ ] Expired token redirects to login
- [ ] Logout clears token and redirects to login

## 📊 Dashboard Testing

### 1. Statistics Display
- [ ] Total tasks count is correct
- [ ] Active tasks count is correct
- [ ] Completed tasks count is correct
- [ ] Progress bar displays correctly
- [ ] Progress percentage is accurate

### 2. Layout & Responsiveness
- [ ] Dashboard is visible after login
- [ ] Cards display properly on desktop
- [ ] Cards stack on mobile view
- [ ] All statistics are readable

## ✏️ Task Management Testing

### 1. Create Task
- [ ] Can add new task with title
- [ ] Can add task with description
- [ ] Form validation works (title required)
- [ ] Task appears in list immediately
- [ ] Task count updates in dashboard
- [ ] Task creation date is set correctly

### 2. View Tasks
- [ ] All tasks display in list
- [ ] Tasks ordered by newest first
- [ ] Task title and description visible
- [ ] Task status displayed correctly
- [ ] Empty state shown when no tasks

### 3. Update Task
- [ ] Can edit task title
- [ ] Can edit task description
- [ ] Can mark task as complete
- [ ] Can mark completed task as pending
- [ ] Updated date changes correctly
- [ ] Changes persist after page reload

### 4. Delete Task
- [ ] Delete confirmation appears
- [ ] Canceling keeps task
- [ ] Confirming removes task
- [ ] Task count updates in dashboard
- [ ] Changes persist after page reload

### 5. Filter Tasks
- [ ] "All" filter shows all tasks
- [ ] "Active" filter shows only pending
- [ ] "Completed" filter shows completed
- [ ] Filter counts are accurate
- [ ] Switching filters updates display

## 👤 User Profile Testing

### 1. View Profile
- [ ] Profile page loads correctly
- [ ] Username displays
- [ ] Email displays
- [ ] Member since date displays
- [ ] User avatar initial shows correctly

### 2. Update Profile
- [ ] Can change username
- [ ] Can change email
- [ ] New username unique validation works
- [ ] New email unique validation works
- [ ] Changes persist after page reload
- [ ] Cannot use existing username (should fail)
- [ ] Cannot use existing email (should fail)

## 🎨 UI/UX Testing

### 1. Navigation
- [ ] Navbar displays correctly
- [ ] Sidebar menu items work
- [ ] Links navigate to correct pages
- [ ] Active page is highlighted
- [ ] Logo/title visible in navbar

### 2. Loading States
- [ ] Loading spinner appears during API calls
- [ ] Buttons are disabled while loading
- [ ] Loading completes and UI responds

### 3. Error Handling
- [ ] Error messages display clearly
- [ ] Success messages show after actions
- [ ] Error messages clear appropriately
- [ ] User can retry failed actions

### 4. Responsive Design
- [ ] Desktop view (1920x1080)
- [ ] Tablet view (768x1024)
- [ ] Mobile view (375x667)
- [ ] All elements visible and usable
- [ ] No horizontal scrolling on mobile

## 🔄 API Testing

### Using curl:

```bash
# Register
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username":"test","email":"test@test.com","password":"test123"}'

# Login
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"test","password":"test123"}'

# Get Tasks (replace TOKEN)
curl http://localhost:8000/api/tasks \
  -H "Authorization: Bearer TOKEN"

# Create Task
curl -X POST http://localhost:8000/api/tasks \
  -H "Authorization: Bearer TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title":"Test Task","description":"Test Description"}'
```

### Using Swagger UI:
1. Go to `http://localhost:8000/docs`
2. Click "Authorize" button
3. Enter: `Bearer <your_token>`
4. Try out endpoints directly

## 📋 Performance Testing

### 1. Load Times
- [ ] Login page loads in < 2 seconds
- [ ] Dashboard loads in < 3 seconds
- [ ] Tasks page loads in < 3 seconds
- [ ] Task operations respond in < 1 second

### 2. Database Performance
- [ ] Handles 100+ tasks efficiently
- [ ] Queries execute within 100ms
- [ ] No N+1 query problems

## 🐛 Bug Testing

### Common Issues to Test
- [ ] Switching between pages works smoothly
- [ ] Rapid clicking doesn't cause issues
- [ ] Page refresh doesn't lose state (except on auth)
- [ ] Browser back button works
- [ ] Typing special characters works
- [ ] Long task titles handle correctly

## 📱 Cross-Browser Testing

- [ ] Chrome latest
- [ ] Firefox latest
- [ ] Safari latest
- [ ] Edge latest
- [ ] Mobile browsers (Chrome, Safari)

## 🔐 Security Testing

- [ ] Cannot access protected pages without token
- [ ] Token not stored in cookies (uses localStorage)
- [ ] Password not visible while typing
- [ ] Cannot edit other users' tasks
- [ ] API validates user ownership
- [ ] CORS properly configured

## 📊 Test Scenarios

### Scenario 1: New User Flow
1. Register new account
2. Login with new account
3. View empty dashboard
4. Create first task
5. View dashboard with updated stats
6. Mark task complete
7. Verify progress updates
8. Logout and login again
9. Verify data persists

### Scenario 2: Task Management
1. Create 5 tasks
2. Complete 2 tasks
3. Filter by active (should show 3)
4. Filter by completed (should show 2)
5. Edit one task
6. Delete one task
7. Verify counts are correct

### Scenario 3: Profile Management
1. View profile
2. Update username
3. Update email
4. Logout and login with new credentials
5. Verify profile shows updates

## 📝 Test Report Template

```
Test Date: ___________
Tester: ___________
Environment: [Dev/Staging/Production]

Test Summary:
- Total Tests: __
- Passed: __
- Failed: __
- Skipped: __

Critical Issues: 
[]

Major Issues:
[]

Minor Issues:
[]

Notes:

Signature: ___________ Date: ___________
```

## ✨ Next Steps

1. Document any bugs found
2. Create GitHub issues for bugs
3. Fix priority issues
4. Retest after fixes
5. Move to staging/production testing

---

**Good luck with testing!** 🚀
