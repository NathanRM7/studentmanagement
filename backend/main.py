from fastapi import FastAPI, HTTPException, UploadFile, File, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from datetime import date
import pandas as pd
from io import BytesIO
import uvicorn

app = FastAPI(title="Student Management System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

users_db = []
user_id_counter = 1

class User(BaseModel):
    id: Optional[int] = None
    firstname: str
    lastname: str
    regno: str
    dateofbirth: str
    degree: str
    year: str
    hall_no: str
    seat_no: str

class AdminLogin(BaseModel):
    email: str
    password: str

class StudentLogin(BaseModel):
    regno: str
    dateofbirth: str

@app.post("/auth/admin/login")
async def admin_login(credentials: AdminLogin):
    if credentials.email == "admin@local" and credentials.password == "admin123":
        return {
            "success": True,
            "message": "Login successful",
            "data": {"role": "admin", "email": credentials.email}
        }
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid credentials"
    )

@app.post("/auth/student/login")
async def student_login(credentials: StudentLogin):
    user = next(
        (u for u in users_db 
         if u["regno"] == credentials.regno and u["dateofbirth"] == credentials.dateofbirth),
        None
    )
    if user:
        return {
            "success": True,
            "message": "Login successful",
            "data": user
        }
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid registration number or date of birth"
    )

@app.get("/users")
async def get_users():
    return {
        "success": True,
        "message": "Users fetched successfully",
        "data": users_db
    }

@app.post("/users")
async def create_user(user: User):
    global user_id_counter
    
    if any(u["regno"] == user.regno for u in users_db):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Registration number already exists"
        )
    
    user_dict = user.dict()
    user_dict["id"] = user_id_counter
    user_id_counter += 1
    users_db.append(user_dict)
    
    return {
        "success": True,
        "message": "User created successfully",
        "data": user_dict
    }

@app.put("/users/{user_id}")
async def update_user(user_id: int, user: User):
    user_index = next((i for i, u in enumerate(users_db) if u["id"] == user_id), None)
    
    if user_index is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    if any(u["regno"] == user.regno and u["id"] != user_id for u in users_db):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Registration number already exists"
        )
    
    user_dict = user.dict()
    user_dict["id"] = user_id
    users_db[user_index] = user_dict
    
    return {
        "success": True,
        "message": "User updated successfully",
        "data": user_dict
    }

@app.delete("/users/{user_id}")
async def delete_user(user_id: int):
    user_index = next((i for i, u in enumerate(users_db) if u["id"] == user_id), None)
    
    if user_index is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    deleted_user = users_db.pop(user_index)
    
    return {
        "success": True,
        "message": "User deleted successfully",
        "data": deleted_user
    }

@app.post("/users/upload-excel")
async def upload_excel(file: UploadFile = File(...)):
    if not file.filename or not file.filename.endswith(('.xls', '.xlsx')):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="File must be an Excel file (.xls or .xlsx)"
        )
    
    try:
        global user_id_counter
        contents = await file.read()
        df = pd.read_excel(BytesIO(contents))
        
        required_columns = ['firstname', 'lastname', 'regno', 'dateofbirth', 'degree', 'year', 'hall_no', 'seat_no']
        missing_columns = [col for col in required_columns if col not in df.columns]
        
        if missing_columns:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Missing required columns: {', '.join(missing_columns)}"
            )
        
        added_users = []
        skipped_users = []
        
        for _, row in df.iterrows():
            regno = str(row['regno'])
            
            if regno in [u["regno"] for u in users_db]:
                skipped_users.append(regno)
                continue
            
            dob_value = row['dateofbirth']
            dob_str = str(dob_value)[:10] if pd.notna(dob_value) else ""
            
            user_dict = {
                "id": user_id_counter,
                "firstname": str(row['firstname']),
                "lastname": str(row['lastname']),
                "regno": regno,
                "dateofbirth": dob_str,
                "degree": str(row['degree']),
                "year": str(row['year']),
                "hall_no": str(row['hall_no']),
                "seat_no": str(row['seat_no'])
            }
            
            users_db.append(user_dict)
            added_users.append(user_dict)
            user_id_counter += 1
        
        return {
            "success": True,
            "message": f"Uploaded {len(added_users)} users successfully. Skipped {len(skipped_users)} duplicates.",
            "data": {
                "added": len(added_users),
                "skipped": len(skipped_users),
                "users": added_users
            }
        }
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing file: {str(e)}"
        )

@app.get("/")
async def root():
    return {
        "success": True,
        "message": "Student Management System API",
        "endpoints": {
            "admin_login": "POST /auth/admin/login",
            "student_login": "POST /auth/student/login",
            "users": "GET /users",
            "create_user": "POST /users",
            "update_user": "PUT /users/{id}",
            "delete_user": "DELETE /users/{id}",
            "upload_excel": "POST /users/upload-excel"
        }
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
