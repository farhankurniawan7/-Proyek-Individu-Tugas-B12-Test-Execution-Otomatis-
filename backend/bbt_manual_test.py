"""
Black Box Testing (BBT) - Manual API Testing Script
Tests all API endpoints as a black box without knowledge of internal implementation.
"""
import requests
import json

BASE = 'http://localhost:8000'
results = []

def test(name, condition):
    results.append((name, condition))
    status = 'PASS' if condition else 'FAIL'
    print(f'  [{status}] {name}')

print('='*60)
print('  BLACK BOX TESTING (BBT) - Student Task Manager API')
print('='*60)

# ============ AUTH TESTS ============
print('\n--- AUTH TESTS ---\n')

# 1. Register new user
print('TEST 1: Register new user')
r = requests.post(f'{BASE}/api/auth/register', json={'email': 'bbtuser@example.com', 'username': 'bbtuser', 'password': 'password123'})
print(f'  Status: {r.status_code} | Body: {r.json()}')
test('Register new user', r.status_code == 200)

# 2. Register duplicate email
print('\nTEST 2: Register duplicate email')
r = requests.post(f'{BASE}/api/auth/register', json={'email': 'bbtuser@example.com', 'username': 'bbtuser2', 'password': 'password123'})
print(f'  Status: {r.status_code} | Body: {r.json()}')
test('Register duplicate email blocked', r.status_code == 400)

# 3. Register empty data
print('\nTEST 3: Register with empty data')
r = requests.post(f'{BASE}/api/auth/register', json={'email': '', 'username': '', 'password': ''})
print(f'  Status: {r.status_code}')
test('Register empty data rejected', r.status_code == 422)

# 4. Login success
print('\nTEST 4: Login with valid credentials')
r = requests.post(f'{BASE}/api/auth/login', json={'username': 'bbtuser', 'password': 'password123'})
print(f'  Status: {r.status_code} | Body: {r.json()}')
login_data = r.json()
token = login_data.get('access_token', '')
test('Login success', r.status_code == 200 and 'access_token' in login_data)

# 5. Login wrong password
print('\nTEST 5: Login with wrong password')
r = requests.post(f'{BASE}/api/auth/login', json={'username': 'bbtuser', 'password': 'wrongpassword'})
print(f'  Status: {r.status_code} | Body: {r.json()}')
test('Login wrong password rejected', r.status_code == 401)

# 6. Login unregistered user
print('\nTEST 6: Login with unregistered user')
r = requests.post(f'{BASE}/api/auth/login', json={'username': 'nonexistent', 'password': 'password123'})
print(f'  Status: {r.status_code} | Body: {r.json()}')
test('Login unregistered user rejected', r.status_code == 401)

# 7. Login seed user johndoe
print('\nTEST 7: Login seed user johndoe')
r = requests.post(f'{BASE}/api/auth/login', json={'username': 'johndoe', 'password': 'password123'})
print(f'  Status: {r.status_code} | Body: {r.json()}')
test('Login johndoe', r.status_code == 200 and 'access_token' in r.json())

# 8. Login seed user janedoe
print('\nTEST 8: Login seed user janedoe')
r = requests.post(f'{BASE}/api/auth/login', json={'username': 'janedoe', 'password': 'password456'})
print(f'  Status: {r.status_code} | Body: {r.json()}')
test('Login janedoe', r.status_code == 200 and 'access_token' in r.json())

headers = {'Authorization': f'Bearer {token}'}

# ============ TASK TESTS ============
print('\n--- TASK CRUD TESTS ---\n')

# 9. Add task
print('TEST 9: Create new task')
r = requests.post(f'{BASE}/api/tasks', json={'title': 'BBT Task 1', 'description': 'Created by BBT'}, headers=headers)
print(f'  Status: {r.status_code} | Body: {r.json()}')
task_id = r.json().get('id')
test('Create task', r.status_code == 200 and r.json().get('title') == 'BBT Task 1')

# 10. Get all tasks
print('\nTEST 10: Get all tasks')
r = requests.get(f'{BASE}/api/tasks', headers=headers)
print(f'  Status: {r.status_code} | Count: {len(r.json())}')
test('Get all tasks', r.status_code == 200 and len(r.json()) >= 1)

# 11. Get single task
print('\nTEST 11: Get single task by ID')
r = requests.get(f'{BASE}/api/tasks/{task_id}', headers=headers)
print(f'  Status: {r.status_code} | Body: {r.json()}')
test('Get single task', r.status_code == 200 and r.json().get('title') == 'BBT Task 1')

# 12. Edit task
print('\nTEST 12: Update task title')
r = requests.put(f'{BASE}/api/tasks/{task_id}', json={'title': 'BBT Task Updated', 'description': 'Updated by BBT'}, headers=headers)
print(f'  Status: {r.status_code} | Body: {r.json()}')
test('Update task', r.status_code == 200 and r.json().get('title') == 'BBT Task Updated')

# 13. Toggle task completion
print('\nTEST 13: Mark task as completed')
r = requests.put(f'{BASE}/api/tasks/{task_id}', json={'status': True}, headers=headers)
print(f'  Status: {r.status_code} | Body: {r.json()}')
test('Mark task completed', r.status_code == 200 and r.json().get('status') == True)

# 14. Get task not found
print('\nTEST 14: Get non-existent task')
r = requests.get(f'{BASE}/api/tasks/99999', headers=headers)
print(f'  Status: {r.status_code}')
test('Get task not found', r.status_code == 404)

# 15. Edit task not found
print('\nTEST 15: Update non-existent task')
r = requests.put(f'{BASE}/api/tasks/99999', json={'title': 'Ghost'}, headers=headers)
print(f'  Status: {r.status_code}')
test('Update task not found', r.status_code == 404)

# 16. Delete task not found
print('\nTEST 16: Delete non-existent task')
r = requests.delete(f'{BASE}/api/tasks/99999', headers=headers)
print(f'  Status: {r.status_code}')
test('Delete task not found', r.status_code == 404)

# 17. Delete task
print('\nTEST 17: Delete existing task')
r = requests.delete(f'{BASE}/api/tasks/{task_id}', headers=headers)
print(f'  Status: {r.status_code} | Body: {r.json()}')
test('Delete task', r.status_code == 200)

# 18. Verify deleted
print('\nTEST 18: Verify task was deleted')
r = requests.get(f'{BASE}/api/tasks/{task_id}', headers=headers)
print(f'  Status: {r.status_code}')
test('Verify task deleted', r.status_code == 404)

# 19. Dashboard stats
print('\nTEST 19: Get dashboard stats')
r = requests.get(f'{BASE}/api/tasks/dashboard/stats', headers=headers)
print(f'  Status: {r.status_code} | Body: {r.json()}')
test('Get dashboard stats', r.status_code == 200)

# 20. Add task without title
print('\nTEST 20: Create task without title (validation)')
r = requests.post(f'{BASE}/api/tasks', json={'description': 'No title'}, headers=headers)
print(f'  Status: {r.status_code}')
test('Create task without title rejected', r.status_code == 422)

# ============ AUTHORIZATION TESTS ============
print('\n--- AUTHORIZATION TESTS ---\n')

# 21. Access without auth
print('TEST 21: Access tasks without auth token')
r = requests.get(f'{BASE}/api/tasks')
print(f'  Status: {r.status_code}')
test('Access without auth rejected', r.status_code == 401)

# 22. Access with invalid token
print('\nTEST 22: Access tasks with invalid token')
r = requests.get(f'{BASE}/api/tasks', headers={'Authorization': 'Bearer invalid_token'})
print(f'  Status: {r.status_code}')
test('Access with invalid token rejected', r.status_code == 401)

# ============ USER PROFILE TESTS ============
print('\n--- USER PROFILE TESTS ---\n')

# 23. Get profile
print('TEST 23: Get user profile')
r = requests.get(f'{BASE}/api/users/me', headers=headers)
print(f'  Status: {r.status_code} | Body: {r.json()}')
test('Get profile', r.status_code == 200 and r.json().get('username') == 'bbtuser')

# 24. Update profile
print('\nTEST 24: Update user profile')
r = requests.put(f'{BASE}/api/users/me', json={'username': 'bbtuser_updated'}, headers=headers)
print(f'  Status: {r.status_code} | Body: {r.json()}')
test('Update profile', r.status_code == 200 and r.json().get('username') == 'bbtuser_updated')

# ============ SUMMARY ============
print('\n' + '='*60)
print('  BBT RESULTS SUMMARY')
print('='*60)
passed = sum(1 for _, ok in results if ok)
failed = sum(1 for _, ok in results if not ok)
for name, ok in results:
    status = 'PASS' if ok else 'FAIL'
    icon = '✓' if ok else '✗'
    print(f'  {icon} [{status}] {name}')
print()
print(f'  Total: {len(results)} | Passed: {passed} | Failed: {failed}')
print(f'  Pass Rate: {passed/len(results)*100:.1f}%')
print('='*60)
