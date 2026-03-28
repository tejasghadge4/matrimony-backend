# Matrimony Backend API (Tornado)

---

## ⚙️ Setup Instructions

### 1. Clone Repository

```
git clone <your-repo-link>
cd project
```

### 2. Create Virtual Environment

```
python -m venv env
env\Scripts\activate
```

### 3. Install Dependencies

```
pip install tornado bcrypt PyJWT
```

### 4. Run Server

```
python app.py
```

Server will run at:

```
http://localhost:8000
```

---

## 📡 API Documentation

### 🔐 Authentication

#### Register

```
POST /register
```

Request:

```json
{
  "name": "Tejas",
  "email": "tejas@test.com",
  "password": "123456"
}
```

Response:

```json
{
  "message": "User registered successfully"
}
```

---

#### Login

```
POST /login
```

Request:

```json
{
  "email": "tejas@test.com",
  "password": "123456"
}
```

Response:

```json
{
  "message": "Login successful",
  "token": "JWT_TOKEN"
}
```

---

### 👤 Profile APIs

> All below APIs require header:

```
Authorization: Bearer <JWT_TOKEN>
```

---

#### Create Profile

```
POST /profile
```

Request:

```json
{
  "age": 25,
  "gender": "Male",
  "religion": "Hindu",
  "city": "Pune",
  "bio": "Software Developer"
}
```

Response:

```json
{
  "message": "Profile created"
}
```

---

#### Get All Profiles (with filters & pagination)

```
GET /profile?page=1
```

Optional Filters:

```
/profile?city=Pune
/profile?religion=Hindu
/profile?age_min=20&age_max=30
```

Response:

```json
{
  "page": 1,
  "page_size": 5,
  "profiles": [...]
}
```

---

#### Get Profile by ID

```
GET /profile/{id}
```

Response:

```json
{
  "profile": [...]
}
```

---

#### Get My Profile

```
GET /my-profile
```

Response:

```json
{
  "profile": [...]
}
```

---

#### Update Profile

```
PUT /profile
```

Request:

```json
{
  "age": 28,
  "gender": "Male",
  "religion": "Hindu",
  "city": "Mumbai",
  "bio": "Updated bio"
}
```

Response:

```json
{
  "message": "Profile updated"
}
```

---

#### Delete Profile

```
DELETE /profile
```

Response:

```json
{
  "message": "Profile deleted"
}
```

---

## ⚠️ Assumptions Made

* Each user can create only one profile
* JWT token is used for authentication and expires after a fixed time
* Pagination is implemented with a fixed page size of 5
* SQLite is used as the database for simplicity
* Basic validation is applied; advanced validation can be added as an improvement

---
