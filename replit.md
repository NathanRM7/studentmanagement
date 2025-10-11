# Student Management System

## Overview
Full-stack student management application with FastAPI backend and React TypeScript frontend. Features dual login portals for administrators and students, complete CRUD operations, and Excel bulk import functionality.

## Recent Changes
- **2025-10-11**: Initial implementation completed
  - Created FastAPI backend with all endpoints (auth, CRUD, Excel upload)
  - Implemented React TypeScript frontend with Material UI
  - Set up dual login system (admin and student)
  - Configured workflows for backend (port 8000) and frontend (port 5000)
  - Added sample Excel file for testing

## Project Architecture

### Backend (FastAPI)
- **Language**: Python 3.11
- **Framework**: FastAPI with Uvicorn server
- **Storage**: In-memory data storage (temporary, resets on restart)
- **Port**: 8000
- **Key Files**:
  - `backend/main.py` - Main API application
  - `backend/sample_users.xlsx` - Sample data for testing

### Frontend (React + TypeScript)
- **Language**: TypeScript
- **Framework**: React with Vite
- **UI Library**: Material-UI (MUI) v7
- **Routing**: React Router DOM
- **HTTP Client**: Axios
- **Port**: 5000
- **Key Directories**:
  - `frontend/src/components/` - React components
  - `frontend/vite.config.ts` - Vite configuration (configured for Replit with host 0.0.0.0)

## User Preferences
- Tech stack: FastAPI + React TypeScript (as requested)
- UI: Material-UI for modern, professional interface
- Storage: In-memory for MVP (PostgreSQL planned for next phase)
- Authentication: Hardcoded admin credentials for MVP (admin@local / admin123)

## Features

### Admin Portal
1. Login with hardcoded credentials (admin@local / admin123)
2. View all users in a table
3. Add, edit, and delete users manually
4. Upload Excel files for bulk user import
5. Automatic duplicate detection during upload

### Student Portal
1. Login with registration number and date of birth
2. View personal details (name, degree, year, hall, seat)
3. Clean, card-based layout for information display

## How to Run

Both workflows are already configured and running:

1. **Backend**: `cd backend && python main.py` (port 8000)
2. **Frontend**: `cd frontend && npm run dev` (port 5000)

Access the application at the frontend URL on port 5000.

## Testing Excel Upload

A sample Excel file is available at `backend/sample_users.xlsx` with the correct structure:
- firstname, lastname, regno, dateofbirth, degree, year, hall_no, seat_no

Use this file to test the bulk upload functionality in the admin dashboard.

## Next Phase Enhancements
- Migrate to PostgreSQL for persistent data storage
- Implement JWT-based authentication
- Add session management
- Password hashing for admin credentials
- Advanced search and filtering
- Data export (Excel/CSV download)
- Multiple admin account support
