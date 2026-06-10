"""
API Documentation and Endpoint Reference
Student Task Manager - API v1.0
"""

# ============================================================================
# AUTHENTICATION ENDPOINTS
# ============================================================================

"""
1. REGISTER USER
   Endpoint: POST /api/auth/register
   Description: Register a new user account
   
   Request Body:
   {
       "username": "string (3-50 characters)",
       "email": "string (valid email)",
       "password": "string (minimum 6 characters)"
   }
   
   Response (201):
   {
       "message": "User registered successfully",
       "user_id": 1,
       "username": "johndoe",
       "email": "john@example.com"
   }
   
   Errors:
   - 400: Username already registered
   - 400: Email already registered
   - 422: Validation error
"""

"""
2. LOGIN USER
   Endpoint: POST /api/auth/login
   Description: Login with credentials and receive JWT token
   
   Request Body:
   {
       "username": "string",
       "password": "string"
   }
   
   Response (200):
   {
       "access_token": "eyJhbGc...",
       "token_type": "bearer",
       "user_id": 1,
       "username": "johndoe"
   }
   
   Errors:
   - 401: Invalid username or password
   - 422: Validation error
"""

# ============================================================================
# USER ENDPOINTS
# ============================================================================

"""
3. GET USER PROFILE
   Endpoint: GET /api/users/me
   Description: Get current user's profile information
   Authentication: Required (Bearer token)
   
   Headers:
   {
       "Authorization": "Bearer <access_token>"
   }
   
   Response (200):
   {
       "id": 1,
       "username": "johndoe",
       "email": "john@example.com",
       "created_at": "2024-01-01T12:00:00"
   }
   
   Errors:
   - 401: Unauthorized - Token missing or invalid
   - 404: User not found
"""

"""
4. UPDATE USER PROFILE
   Endpoint: PUT /api/users/me
   Description: Update user's username and/or email
   Authentication: Required (Bearer token)
   
   Headers:
   {
       "Authorization": "Bearer <access_token>"
   }
   
   Request Body:
   {
       "username": "string (optional)",
       "email": "string (optional)"
   }
   
   Response (200):
   {
       "id": 1,
       "username": "newusername",
       "email": "newemail@example.com",
       "created_at": "2024-01-01T12:00:00"
   }
   
   Errors:
   - 400: Username already in use
   - 400: Email already in use
   - 401: Unauthorized
   - 404: User not found
"""

# ============================================================================
# TASK ENDPOINTS
# ============================================================================

"""
5. GET DASHBOARD STATISTICS
   Endpoint: GET /api/tasks/dashboard/stats
   Description: Get task statistics for dashboard
   Authentication: Required (Bearer token)
   
   Headers:
   {
       "Authorization": "Bearer <access_token>"
   }
   
   Response (200):
   {
       "total_tasks": 5,
       "completed_tasks": 2,
       "active_tasks": 3
   }
   
   Errors:
   - 401: Unauthorized
   - 404: User not found
"""

"""
6. GET ALL TASKS
   Endpoint: GET /api/tasks
   Description: Get all tasks for current user
   Authentication: Required (Bearer token)
   
   Headers:
   {
       "Authorization": "Bearer <access_token>"
   }
   
   Query Parameters: (optional)
   - status: "pending" or "completed"
   - limit: number of results (default: all)
   - skip: offset for pagination
   
   Response (200):
   [
       {
           "id": 1,
           "title": "Complete Project",
           "description": "Finish the assignment",
           "status": false,
           "created_at": "2024-01-01T12:00:00",
           "updated_at": "2024-01-01T12:00:00",
           "user_id": 1
       }
   ]
   
   Errors:
   - 401: Unauthorized
   - 404: User not found
"""

"""
7. GET SPECIFIC TASK
   Endpoint: GET /api/tasks/{task_id}
   Description: Get details of a specific task
   Authentication: Required (Bearer token)
   
   Headers:
   {
       "Authorization": "Bearer <access_token>"
   }
   
   Path Parameters:
   - task_id: integer (task ID)
   
   Response (200):
   {
       "id": 1,
       "title": "Complete Project",
       "description": "Finish the assignment",
       "status": false,
       "created_at": "2024-01-01T12:00:00",
       "updated_at": "2024-01-01T12:00:00",
       "user_id": 1
   }
   
   Errors:
   - 401: Unauthorized
   - 404: Task not found
"""

"""
8. CREATE NEW TASK
   Endpoint: POST /api/tasks
   Description: Create a new task
   Authentication: Required (Bearer token)
   
   Headers:
   {
       "Authorization": "Bearer <access_token>"
   }
   
   Request Body:
   {
       "title": "string (1-200 characters)",
       "description": "string (optional, max 1000 characters)"
   }
   
   Response (201):
   {
       "id": 1,
       "title": "Complete Project",
       "description": "Finish the assignment",
       "status": false,
       "created_at": "2024-01-01T12:00:00",
       "updated_at": "2024-01-01T12:00:00",
       "user_id": 1
   }
   
   Errors:
   - 401: Unauthorized
   - 404: User not found
   - 422: Validation error
"""

"""
9. UPDATE TASK
   Endpoint: PUT /api/tasks/{task_id}
   Description: Update task details (title, description, status)
   Authentication: Required (Bearer token)
   
   Headers:
   {
       "Authorization": "Bearer <access_token>"
   }
   
   Path Parameters:
   - task_id: integer (task ID)
   
   Request Body:
   {
       "title": "string (optional)",
       "description": "string (optional)",
       "status": boolean (optional) - true for completed, false for pending
   }
   
   Response (200):
   {
       "id": 1,
       "title": "Updated Title",
       "description": "Updated description",
       "status": true,
       "created_at": "2024-01-01T12:00:00",
       "updated_at": "2024-01-02T15:30:00",
       "user_id": 1
   }
   
   Errors:
   - 401: Unauthorized
   - 404: Task not found
   - 422: Validation error
"""

"""
10. DELETE TASK
    Endpoint: DELETE /api/tasks/{task_id}
    Description: Delete a task
    Authentication: Required (Bearer token)
    
    Headers:
    {
        "Authorization": "Bearer <access_token>"
    }
    
    Path Parameters:
    - task_id: integer (task ID)
    
    Response (200):
    {
        "message": "Task deleted successfully"
    }
    
    Errors:
    - 401: Unauthorized
    - 404: Task not found
"""

# ============================================================================
# GENERAL ENDPOINTS
# ============================================================================

"""
11. HEALTH CHECK
    Endpoint: GET /health
    Description: Check if API is running
    Authentication: Not required
    
    Response (200):
    {
        "status": "healthy"
    }
"""

"""
12. ROOT ENDPOINT
    Endpoint: GET /
    Description: Get API information
    Authentication: Not required
    
    Response (200):
    {
        "message": "Welcome to Student Task Manager API",
        "version": "1.0.0"
    }
"""

# ============================================================================
# AUTHENTICATION
# ============================================================================

"""
Token Usage:
- All protected endpoints require Bearer token in Authorization header
- Token format: "Bearer <access_token>"
- Token expires in 30 minutes (configurable)
- Token obtained from login endpoint

Example Headers:
{
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "Content-Type": "application/json"
}
"""

# ============================================================================
# ERROR RESPONSES
# ============================================================================

"""
HTTP Status Codes:
- 200: OK - Request successful
- 201: Created - Resource created successfully
- 400: Bad Request - Invalid input or duplicate
- 401: Unauthorized - Authentication failed or token invalid
- 404: Not Found - Resource not found
- 422: Unprocessable Entity - Validation error
- 500: Internal Server Error - Server error

Error Response Format:
{
    "detail": "Error message describing what went wrong"
}
"""

# ============================================================================
# USAGE EXAMPLES
# ============================================================================

"""
CURL EXAMPLES:

1. Register User:
   curl -X POST http://localhost:8000/api/auth/register \
     -H "Content-Type: application/json" \
     -d '{
       "username": "johndoe",
       "email": "john@example.com",
       "password": "password123"
     }'

2. Login User:
   curl -X POST http://localhost:8000/api/auth/login \
     -H "Content-Type: application/json" \
     -d '{
       "username": "johndoe",
       "password": "password123"
     }'

3. Get Profile (with token):
   curl -X GET http://localhost:8000/api/users/me \
     -H "Authorization: Bearer YOUR_TOKEN_HERE"

4. Create Task:
   curl -X POST http://localhost:8000/api/tasks \
     -H "Authorization: Bearer YOUR_TOKEN_HERE" \
     -H "Content-Type: application/json" \
     -d '{
       "title": "Complete Project",
       "description": "Finish the assignment"
     }'

5. Get All Tasks:
   curl -X GET http://localhost:8000/api/tasks \
     -H "Authorization: Bearer YOUR_TOKEN_HERE"

6. Update Task:
   curl -X PUT http://localhost:8000/api/tasks/1 \
     -H "Authorization: Bearer YOUR_TOKEN_HERE" \
     -H "Content-Type: application/json" \
     -d '{
       "status": true
     }'

7. Delete Task:
   curl -X DELETE http://localhost:8000/api/tasks/1 \
     -H "Authorization: Bearer YOUR_TOKEN_HERE"
"""
