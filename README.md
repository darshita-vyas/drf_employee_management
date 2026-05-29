# Employee Management API

Create a `.env` file in the project root:

```env
SECRET_KEY=your-secret-key
DEBUG=True
DB_NAME=employee_db
DB_USER=postgres
DB_PASSWORD=your-password
DB_HOST=localhost
DB_PORT=5432
```

Base URL (local): `http://127.0.0.1:8000`

---

## Authentication

All employee endpoints require a JWT access token.

### Obtain token

```http
POST /api/token/
Content-Type: application/json
```

```json
{
  "email": "manager@example.com",
  "password": "your-password"
}
```

Response includes `access` and `refresh` tokens.

### Refresh token

```http
POST /api/token/refresh/
Content-Type: application/json
```

```json
{
  "refresh": "<refresh_token>"
}
```

### Use token on requests

```http
Authorization: Bearer <access_token>
```

### Register user

```http
POST /users/register/
Content-Type: application/json
```

```json
{
  "email": "user@example.com",
  "password": "your-password",
  "role": "Manager"
}
```

---

## Role-based access (employee APIs)

| Endpoint | Manager | Employee |
|----------|---------|----------|
| List employees | Yes | Yes |
| Get employee detail | Yes | Yes |
| Create employee | Yes | No |
| Update employee | Yes | No |
| Delete employee | Yes | No |

---

## Employee API endpoints

### List employees

```http
GET /api/employees/
Authorization: Bearer <access_token>
```

---

### Get employee detail

```http
GET /api/employees/<emp_id>/
Authorization: Bearer <access_token>
```

Example: `GET /api/employees/101/`

---

### Create employee (Manager only)

```http
POST /api/employees/create/
Authorization: Bearer <access_token>
Content-Type: application/json
```

```json
{
  "emp_id": "101",
  "name": "Jane Doe",
  "email": "jane@example.com",
  "department": "HR",
  "salary": 50000,
  "password": "SecurePass123!"
}
```

`password` is required on create. `role` is set to `Employee` on the server.

---

### Update employee (Manager only)

```http
PUT /api/employees/<emp_id>/update/
Authorization: Bearer <access_token>
Content-Type: application/json
```

```json
{
  "emp_id": "101",
  "name": "Jane Doe",
  "email": "jane@example.com",
  "department": "Engineering",
  "salary": 55000
}
```

`PATCH` is also supported for partial updates.

---

### Delete employee (Manager only)

```http
DELETE /api/employees/<emp_id>/delete/
Authorization: Bearer <access_token>
```

Example: `DELETE /api/employees/101/delete/`

---

## Notes

- PostgreSQL is used as database
- Environment variables are managed using `.env`
- Dependencies are managed using `requirements.txt`
