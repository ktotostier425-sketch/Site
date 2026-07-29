# DeepWater Fishing Gear Store 🎣

A premium, interactive e-commerce platform for fishing gear, featuring an Apple-style minimalist design, seamless cart functionality, cloud database integration, and automated order email notifications.

## Features ✨

*   **Sleek UI/UX**: Minimalist, dark-themed design with smooth CSS animations.
*   **Cloud Database Ready**: Built with SQLAlchemy and psycopg2, ready to connect to PostgreSQL (Supabase/Neon) or run locally on SQLite.
*   **Automated Email Notifications**: Uses SMTP to send detailed order summaries to the store owner upon checkout.
*   **Admin Dashboard**: Protected /admin route for exporting order and user data directly to Excel (XLSX).
*   **Secure Authentication**: JWT-based auth with HttpOnly cookies and bcrypt password hashing.

---

## 🚀 Quick Start Guide

### 1. Initial Setup

**For Windows Users (Automated):**
Simply double-click the run.bat script. It will automatically:
1. Create a Python Virtual Environment (venv).
2. Install all required dependencies from requirements.txt.
3. Create a .env file (if it doesn't exist) based on .env.example.
4. Start the server at http://localhost:8000.

**Manual Setup (Mac/Linux/Windows):**
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

### 2. Cloud Database Setup (Supabase - Free & Fast) ☁️

1. Go to Supabase (https://supabase.com/) and click "Start your project" (Sign in with GitHub).
2. Create a new organization and a new project (Choose a secure password and save it).
3. Wait for the database to provision (~2 minutes).
4. Go to **Project Settings** (gear icon) -> **Database**.
5. Scroll down to **Connection string** and select **URI**.
6. Copy the URI and replace [YOUR-PASSWORD] with the password you set in step 2.
7. Open your .env file and set the DATABASE_URL:
   ```env
   DATABASE_URL=postgresql://postgres:[YOUR-PASSWORD]@db.xxxx.supabase.co:5432/postgres
   ```
   *Note: If connecting fails, try using the Transaction Pooler connection string.*

### 3. Email Notification Setup (Gmail SMTP) 📧

To receive order notifications to ktotostier425@gmail.com:

1. Go to your Google Account Settings -> **Security**.
2. Ensure **2-Step Verification** is turned ON.
3. Search for **App passwords** in the top search bar.
4. Create a new app password (name it something like "Fishing Store Backend").
5. Copy the generated 16-character password.
6. Open your .env file and configure the SMTP section:
   ```env
   SMTP_HOST=smtp.gmail.com
   SMTP_PORT=465
   SMTP_USER=ktotostier425@gmail.com
   SMTP_PASS=your_16_character_app_password_here
   ```

### 4. Admin Access 🛡️

On the very first startup, the app creates an Admin user based on credentials in .env:
```env
ADMIN_USER=admin@example.com
ADMIN_PASS=adminpassword123
```
You can log in with these credentials at /auth to gain access to the /admin dashboard.
