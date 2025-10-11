# Student Management System

A full-stack web application for managing student records with dual login portals (Admin and Student).

## Features

### Admin Portal
- **Login**: Secure authentication with hardcoded credentials
- **User Management**: Complete CRUD operations (Create, Read, Update, Delete)
- **Excel Upload**: Bulk import users from Excel files (.xls, .xlsx)
- **Dashboard**: View all student records in a table format

### Student Portal
- **Login**: Authenticate using registration number and date of birth
- **View Details**: Display personal information including degree, year, hall number, and seat number

## Tech Stack

### Backend
- **FastAPI**: Modern Python web framework
- **Uvicorn**: ASGI server
- **Pandas**: Excel file processing
- **Openpyxl**: Excel file support

### Frontend
- **React**: UI library
- **TypeScript**: Type-safe JavaScript
- **Material-UI**: Component library
- **Axios**: HTTP client
- **React Router**: Navigation

## Getting Started

### Prerequisites
- Python 3.11+
- Node.js 20+

### Installation

The project is already set up with all dependencies installed. If you need to reinstall:

**Backend:**
```bash
cd backend
pip install fastapi uvicorn pandas openpyxl python-multipart
```

**Frontend:**
```bash
cd frontend
npm install
```

### Running the Application

The application runs automatically via Replit workflows:

**Backend** (Port 8000):
```bash
cd backend && python main.py
```

**Frontend** (Port 5000):
```bash
cd frontend && npm run dev
```

## Usage

### Admin Login
1. Navigate to `/admin`
2. Use credentials:
   - Email: `admin@local`
   - Password: `admin123`
3. Access the dashboard to manage users

### Student Login
1. Navigate to `/student`
2. Enter your registration number and date of birth
3. View your personal details

### Excel Upload
1. Login as admin
2. Click "Upload Excel" button
3. Select an Excel file with the following columns:
   - firstname
   - lastname
   - regno (unique)
   - dateofbirth
   - degree
   - year
   - hall_no
   - seat_no

A sample Excel file is provided at `backend/sample_users.xlsx`

## API Endpoints

### Authentication
- `POST /auth/admin/login` - Admin login
- `POST /auth/student/login` - Student login

### User Management (Admin)
- `GET /users` - List all users
- `POST /users` - Create new user
- `PUT /users/{id}` - Update user
- `DELETE /users/{id}` - Delete user
- `POST /users/upload-excel` - Upload Excel file

## Project Structure

```
├── backend/
│   ├── main.py              # FastAPI application
│   └── sample_users.xlsx    # Sample data file
├── frontend/
│   ├── src/
│   │   ├── components/      # React components
│   │   │   ├── Home.tsx
│   │   │   ├── AdminLogin.tsx
│   │   │   ├── AdminDashboard.tsx
│   │   │   ├── StudentLogin.tsx
│   │   │   └── StudentDetails.tsx
│   │   ├── App.tsx          # Main app with routing
│   │   └── main.tsx         # Entry point
│   └── vite.config.ts       # Vite configuration
└── README.md
```

## Data Storage

Currently uses in-memory storage for MVP. Data is lost on server restart. For production, consider migrating to PostgreSQL or another persistent database.

## Future Enhancements

- PostgreSQL database integration
- JWT-based authentication
- Session management
- Password hashing for admin users
- Advanced search and filtering
- Data export functionality
- Multiple admin accounts
- Email notifications

## License

This project is created for educational purposes.
