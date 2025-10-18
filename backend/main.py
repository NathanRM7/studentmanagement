from fastapi import FastAPI, HTTPException, UploadFile, File, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from datetime import date
import pandas as pd
from io import BytesIO
import uvicorn
from db import get_existing_regnos_uidnos, insert_student_records 

app = FastAPI(title="Student Management System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5000"],  # React app's origin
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
    degree: str=""
    year: str=None
    hall_no: str=""
    seat_no: str=""
    desk_no : str
    college_name: str
    room:str
    session:str
    date_of_allotment:str
    course:str
    code:str
    subject:str

class student (BaseModel):  
    RegNo:str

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
    # Modified query to fetch additional columns as per the provided query
    query = """
    SELECT id, uidno, sl_no, regno, fm_nm_en, dob, course, code, subj, q_no, dated, session, room, desk, c_code, c_name, repo, dummy, strength, slno
    FROM public.students
    WHERE regno = %s AND dob = %s
    """
    
    try:
        # Establishing the database connection and executing the query
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query, (credentials.regno, credentials.dateofbirth))
            row = cursor.fetchone()  # Fetch a single row from the result
            
            if row:
                # Map the fetched data to a dictionary
                user = {
                    "id": row[0],
                    "uidno": row[1],
                    "sl_no": row[2],
                    "regno": row[3],
                    "firstname": row[4],
                    "dateofbirth": row[5],
                    "course": row[6],
                    "code": row[7],
                    "subject": row[8],
                    "q_no": row[9],
                    "date_of_allotment": row[10],
                    "session": row[11],
                    "room": row[12],
                    "desk_no": row[13],
                    "c_code": row[14],
                    "college_name": row[15],
                    "repo": row[16],
                    "dummy": row[17],
                    "strength": row[18],
                    "slno": row[19],
                }
                return {
                    "success": True,
                    "message": "Login successful",
                    "data": user
                }
            else:
                # If no matching row is found, raise an Unauthorized error
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Invalid registration number or date of birth"
                )
    except Exception as e:
        # Catching and handling any database or internal errors
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error logging in: {str(e)}"
        )
from fastapi import FastAPI, HTTPException, status
from db import get_db_connection  # Import the db connection function


@app.get("/users")
async def get_users():
    query = "SELECT id, uidno, sl_no, regno, fm_nm_en, dob, course, code, subj, q_no, dated, session, room, desk, c_code, c_name, repo, dummy, strength, slno FROM public.students  where is_active= true and is_deleted=false order by id desc"
    
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query)
            rows = cursor.fetchall()

            if not rows:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="No users found"
                )

            # Convert rows to a list of dictionaries
            users = [
                {
                    "id": row[0],
                    "uidno": row[1],
                    "sl_no": row[2],
                    "regno": row[3],
                    "firstname": row[4],
                    "dateofbirth": row[5],
                    "course": row[6],
                    "code": row[7],
                    "subject": row[8],
                    "q_no": row[9],
                    "date_of_allotment": row[10],
                    "session": row[11],
                    "room": row[12],
                    "desk_no": row[13],
                    "c_code": row[14],
                    "college_name": row[15],
                    "repo": row[16],
                    "dummy": row[17],
                    "strength": row[18],
                    "slno": row[19],
                }
                for row in rows
            ]
            
            return {
                "success": True,
                "message": "Users fetched successfully",
                "data": users
            }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching users: {str(e)}"
        )

@app.post("/students")
async def get_students(student: student):
    # global user_id_counter
    
    # if any(u["regno"] == user.regno for u in users_db):
    #     raise HTTPException(
    #         status_code=status.HTTP_400_BAD_REQUEST,
    #         detail="Registration number already exists"
    #     )
    
    query="select * from public.students where regno=%s"
    user_dict = {}

    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query,(student.RegNo,))
            row = cursor.fetchone()
            if row:
                user_dict = {
                    "id": row[0],
                    "uidno": row[1],
                    "sl_no": row[2],
                    "regno": row[3],
                    "firstname": row[4],
                    "dateofbirth": row[5],
                    "course": row[6],
                    "code": row[7],
                    "subject": row[8],
                    "q_no": row[9],
                    "date_of_allotment": row[10],
                    "session": row[11],
                    "room": row[12],
                    "desk_no": row[13],
                    "c_code": row[14],
                    "college_name": row[15],
                    "repo": row[16],
                    "dummy": row[17],
                    "strength": row[18],
                    "slno": row[19],
                }
            else:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="No users found"
                )
                
    
            return {
                "success": True,
                "message": "User created successfully",
                "data": user_dict
            }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching users: {str(e)}"
        )


# ✅ Insert endpoint
@app.post("/users")
def create_user(user: User):
    
    try:
        with get_db_connection() as conn:
                cursor = conn.cursor()  
            # ✅ RealDictCursor for dict results

                # Check for duplicate regno
                cursor.execute("SELECT * FROM students WHERE regno = %s", (user.regno,))
                existing_user = cursor.fetchone()
                if existing_user:
                    raise HTTPException(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        detail="User with this Registration Number already exists."
                    )

                # Insert new user
                cursor.execute("""
                    INSERT INTO students (
                        regno, fm_nm_en, dob, course, code, subj,
                        q_no, dated, session, room, desk, c_code, c_name,
                        repo, dummy, strength, slno
                    ) VALUES (
                        %s, %s, %s, %s, %s, %s,
                        %s, %s, %s, %s, %s, %s, %s,
                        %s, %s, %s, %s
                    )
                    RETURNING id
                """, (
                    user.regno,
                    f"{user.firstname} {user.lastname}",
                    user.dateofbirth,
                    user.course,
                    user.code,
                    user.subject,
                    None,
                    user.date_of_allotment,
                    user.session,
                    user.room,
                    user.desk_no,
                    user.code,
                    user.college_name,
                    None,
                    None,
                    None,
                    None
                ))

                # new_id = cursor.fetchone()["id"]
                 # ✅ Access as dict key
                conn.commit()

                return {
                    "success": True,
                    "message": "User created successfully",
                    "data": {}
                }
    except Exception as e:
        # conn.rollback()
        print(e)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )
    finally:
        cursor.close()
        conn.close()
@app.post("/userUpdate")
def update_user(user: User):
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()

            # Check if user exists
            cursor.execute("SELECT id FROM students WHERE id = %s", (user.id,))
            if cursor.fetchone() is None:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="User not found"
                )

            # Check for duplicate regno (excluding current user)
            cursor.execute("SELECT id FROM students WHERE regno = %s AND id != %s", (user.regno, user.id))
            if cursor.fetchone():
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Registration number already exists"
                )

            # Perform the update
            cursor.execute("""
                UPDATE students SET
                    regno = %s,
                    fm_nm_en = %s,
                    dob = %s,
                    course = %s,
                    code = %s,
                    subj = %s,
                    dated = %s,
                    session = %s,
                    room = %s,
                    desk = %s,
                    c_code = %s,
                    c_name = %s
                WHERE id = %s
            """, (
                user.regno,
                f"{user.firstname} {user.lastname}",
                user.dateofbirth,
                user.course,
                user.code,
                user.subject,
                user.date_of_allotment,
                user.session,
                user.room,
                user.desk_no,
                user.code,
                user.college_name,
                user.id
            ))

            conn.commit()

            return {
                "success": True,
                "message": "User updated successfully",
                "data": {
                    "id": user.id,
                    "regno": user.regno,
                    "firstname": user.firstname,
                    "lastname": user.lastname,
                    "dob": user.dateofbirth,
                    "course": user.course,
                    "code": user.code,
                    "subject": user.subject,
                    # "q_no": user.q_no,
                    "dated": user.date_of_allotment,
                    "session": user.session,
                    "room": user.room,
                    "desk": user.desk_no,
                    "c_code": user.code,
                    "c_name": user.college_name
                }
            }

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error updating user"
        )
    finally:
        cursor.close()
        conn.close
class UserId(BaseModel):
    userId: int
@app.post("/userDelete")
async def delete_user(UserId: UserId):

    # user_index = next((i for i, u in enumerate(users_db) if u["id"] == user_id), None)
    with get_db_connection() as conn:
     cursor = conn.cursor()  # ✅ RealDictCursor for dict results
     cursor.execute("update  students set is_active=false , is_deleted=true WHERE id = %s", (UserId.userId,))
     conn.commit()
     cursor.close()
    return {
        "success": True,
        "message": "User deleted successfully",
        "data": {}
    }

@app.post("/users/upload-excel")
async def upload_excel(file: UploadFile = File(...)):
    if not file.filename or not file.filename.endswith(('.xls', '.xlsx')):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="File must be an Excel file (.xls or .xlsx)"
        )
    
    try:
        contents = await file.read()
        df = pd.read_excel(BytesIO(contents))
        
        # Define the updated columns from your Excel sheet
        required_columns = [
            'FM_NM_EN', 'REG_NO', 'DOB', 'COURSE', 'CODE', 'SUBJ', 'Q_NO', 'DATED', 
            'SESSION', 'ROOM', 'DESK', 'C_CODE', 'C_NAME'
        ]
        
        # Check for any missing columns
        missing_columns = [col for col in required_columns if col not in df.columns]
        if missing_columns:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Missing required columns: {', '.join(missing_columns)}"
            )
        regnos_in_file = set(str(r) for r in df['REG_NO'].dropna().unique())
        existing_regnos = get_existing_regnos_uidnos(regnos_in_file)  # <-- You implement this
        print(existing_regnos)

        records_to_insert = []
        skipped_count = 0
        # Prepare data for bulk insertion
        records = []
        for _, row in df.iterrows():
            regno = str(row['REG_NO'])
            # print(regno)
            if regno in existing_regnos:
                print(f"Skipping duplicate regno: {regno}")
                skipped_count += 1
                continue  # skip duplicates
            dob_value = row['DOB']
            dob_str = str(dob_value)[:10] if pd.notna(dob_value) else ""

            # Create the user record (in the order of your SQL query)
            user_dict = (
                regno,  # uidno
                None,  # sl_no (if this needs a separate value, you'll need to extract it)
                regno,  # regno
                str(row['FM_NM_EN']),  # fm_nm_en (first name)
                dob_str,  # dob
                str(row['COURSE']),  # course
                str(row['CODE']),  # code
                str(row['SUBJ']),  # subj
                str(row['Q_NO']),  # q_no (assuming it's the academic year)
                str(row['DATED']),  # dated
                str(row['SESSION']),  # session
                str(row['ROOM']),  # room
                str(row['DESK']),  # desk
                str(row['C_CODE']),  # c_code
                str(row['C_NAME']),  # c_name
                None,  # repo (if it's needed)
                None,  # dummy (if it's needed)
                None,  # strength (if it's needed)
                None  # slno (if it's needed)
            )
            print(user_dict)
            records_to_insert.append(user_dict)
        
        # Insert the records into the database
        if records_to_insert:
            insert_student_records(records_to_insert)
        
        return {"success": True, "message": f"Uploaded {len(records_to_insert)} users successfully."}
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing file: {str(e)}"
        )

@app.get("/")
async def root():
    # users_db = []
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
