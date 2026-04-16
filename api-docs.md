# Grace Harbour Fellowship API Docs

Base URL: `/api/`

All responses use this shape:

```json
{
  "status": "success",
  "message": "Human readable message",
  "data": {}
}
```

Error responses use:

```json
{
  "status": "error",
  "message": "Human readable message",
  "errors": {}
}
```

## Authentication

### POST `/api/auth/login/`

Admin-only JWT login using the built-in Django superuser/staff account.

Request:

```json
{
  "username": "admin",
  "password": "your-password"
}
```

Success response:

```json
{
  "status": "success",
  "message": "Login successful",
  "data": {
    "access": "jwt-access-token",
    "refresh": "jwt-refresh-token",
    "user": {
      "id": 1,
      "username": "admin",
      "email": "admin@example.com",
      "is_staff": true,
      "is_superuser": true
    }
  }
}
```

### POST `/api/auth/refresh/`

Request:

```json
{
  "refresh": "jwt-refresh-token"
}
```

Success response:

```json
{
  "status": "success",
  "message": "Token refreshed successfully",
  "data": {
    "access": "new-jwt-access-token"
  }
}
```

## Sermons

### GET `/api/sermons/`

Public endpoint. Returns published sermons.

### GET `/api/sermons/{id}/`

Public endpoint. Returns one sermon.

### POST `/api/sermons/`

Admin only. Use `Authorization: Bearer <access_token>`.

Request fields:

```json
{
  "title": "Sunday Service",
  "pastor": "Pastor James",
  "date": "2026-04-16",
  "description": "Message summary",
  "audio_url": "https://example.com/audio.mp3",
  "is_published": true
}
```

`thumbnail` should be sent as multipart form-data when uploading an image.

### PUT `/api/sermons/{id}/`

Admin only. Full update.

### PATCH `/api/sermons/{id}/`

Admin only. Partial update.

### DELETE `/api/sermons/{id}/`

Admin only.

## Events

### GET `/api/events/`

Public endpoint. Returns published events.

### GET `/api/events/{id}/`

Public endpoint. Returns one event.

### POST `/api/events/`

Admin only.

Request:

```json
{
  "title": "Youth Fellowship",
  "date": "2026-04-20",
  "time": "14:30:00",
  "location": "Main Sanctuary",
  "description": "Event details",
  "is_published": true
}
```

### PUT `/api/events/{id}/`

Admin only.

### PATCH `/api/events/{id}/`

Admin only.

### DELETE `/api/events/{id}/`

Admin only.

## Blog

### GET `/api/blog/`

Public endpoint. Returns published blog posts.

### GET `/api/blog/{slug}/`

Public endpoint. Returns one blog post by slug.

### POST `/api/blog/`

Admin only.

Request:

```json
{
  "title": "Weekly Reflection",
  "body": "Post body here",
  "author": "Pastor Grace",
  "is_published": true
}
```

`slug` is generated automatically from `title`.

### PUT `/api/blog/{slug}/`

Admin only.

### PATCH `/api/blog/{slug}/`

Admin only.

### DELETE `/api/blog/{slug}/`

Admin only.

## Donations

The payment flow is built around Paystack's official transaction endpoints:

1. Frontend collects `donor_name`, `email`, `amount`, and `category`
2. Frontend calls `POST /api/donations/initiate/`
3. Backend calls Paystack `POST https://api.paystack.co/transaction/initialize`
4. Backend returns `authorization_url`
5. Frontend redirects donor to Paystack checkout
6. After payment, frontend calls `POST /api/donations/verify/` with the Paystack reference
7. Backend calls Paystack `GET https://api.paystack.co/transaction/verify/{reference}`
8. Verified transaction is saved in the database

### POST `/api/donations/initiate/`

Public endpoint.

Request:

```json
{
  "donor_name": "John Doe",
  "email": "john@example.com",
  "amount": 1500,
  "category": "Tithe"
}
```

Notes:

- `amount` is sent in KES from the frontend
- The backend multiplies it by `100` before sending to Paystack
- Allowed categories are `Tithe`, `Offering`, `Building Fund`, `Missions`

Success response:

```json
{
  "status": "success",
  "message": "Donation initiated successfully",
  "data": {
    "authorization_url": "https://checkout.paystack.com/...",
    "reference": "generated-reference",
    "access_code": "access-code"
  }
}
```

### POST `/api/donations/verify/`

Public endpoint.

Request:

```json
{
  "reference": "generated-reference"
}
```

Success response returns the saved donation transaction.

### GET `/api/donations/`

Admin only. Returns all saved donations ordered by newest first.

## Contact

### POST `/api/contact/`

Public endpoint. Sends an email through Zoho SMTP to the church admin email. Nothing is stored in the database.

Request:

```json
{
  "name": "Jane Doe",
  "email": "jane@example.com",
  "phone": "+254700000000",
  "message": "Please pray with me.",
  "is_prayer_request": true
}
```

Subject line rules:

- `is_prayer_request: true` -> `Prayer Request - Grace Harbour Fellowship`
- `is_prayer_request: false` -> `Contact Message - Grace Harbour Fellowship`

## Auth Header for Admin Routes

Use this header on admin-only endpoints:

```http
Authorization: Bearer <access_token>
```

## Required `.env` Variables

```env
SECRET_KEY=
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
TIME_ZONE=Africa/Nairobi

CORS_ALLOWED_ORIGINS=http://localhost:3000,http://127.0.0.1:3000

DB_ENGINE=django.db.backends.sqlite3
DB_NAME=db.sqlite3
DB_USER=
DB_PASSWORD=
DB_HOST=
DB_PORT=

JWT_ACCESS_MINUTES=60
JWT_REFRESH_DAYS=7

EMAIL_HOST=smtp.zoho.com
EMAIL_PORT=587
EMAIL_HOST_USER=
EMAIL_HOST_PASSWORD=
EMAIL_USE_TLS=True
DEFAULT_FROM_EMAIL=
CHURCH_ADMIN_EMAIL=

PAYSTACK_SECRET_KEY=
PAYSTACK_BASE_URL=https://api.paystack.co
PAYSTACK_CALLBACK_URL=
```
