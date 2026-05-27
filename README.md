## API Endpoints

### Get All Employees

```http
GET /employees/
```

---

### Get Single Employee

```http
GET /employees/<emp_id>/
```

---

### Create Employee

```http
POST /employees/
```

Sample Request Body:

```json
{
  "emp_id": "101",
  "name": "test1",
  "email": "test1@example.com",
  "department": "HR",
  "salary": 50000
}
```

---

### Update Employee

```http
PUT /employees/<emp_id>/
```

---

### Delete Employee

```http
DELETE /employees/<emp_id>/
```

---

## Admin Panel

```text
http://127.0.0.1/admin/
```

---

## Notes

- PostgreSQL is used as database
- Environment variables are managed using `.env`
- Dependencies are managed using `requirements.txt`