from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()
  


class contact(BaseModel):
    student_id:int
    contact_no:str
    pincode:str    
    


class user(BaseModel):
    name:str
    role:str
    batch:str
    address:contact

Student = [
    {"name": "Aniket", "role": "Developer", "batch": "2026", "id": 1},
    {"name": "Sunny", "role": "Designer", "batch": "2025", "id": 2},
    {"name": "Shivam", "role": "Tester", "batch": "2026", "id": 3},
    {"name": "Sanju", "role": "Manager", "batch": "2024", "id": 4},
    {"name": "Power", "role": "Analyst", "batch": "2027", "id": 5}
]

contacts_db = [
    {"student_id": 1, "contact_no": "9876543210", "pincode": "110001"},
    {"student_id": 2, "contact_no": "8765432109", "pincode": "400001"},
    {"student_id": 3, "contact_no": "7654321098", "pincode": "800001"}
]

@app.get("/")
def read():
    return {
        "data": {"message": "Hello World", "id": 1},
        "meta": {"code": 200}
    }

@app.get("/about")
def ani():
    return {
        "name": "Aniket",
        "role": "Developer"
    }

@app.get("/students")
def get_students():
    namesonly = [s["name"] for s in Student] 
    return {
        "Names": namesonly
    }

@app.get("/students/{id}")
def get_student(id: int):
    for student in Student:
        if student["id"] == id:
            return {
                "Studentdetails": student
            }
    raise HTTPException(status_code=404, detail="Student not found")

@app.get("/users")
def get_users(name: str): # Good practice to declare the type (str)
    for student in Student:
        if student["name"].lower() == name.lower():
            return {
                "result": {
                    "message": "User Found", 
                    "name": student["name"],
                    "batch": student["batch"],
                    "role": student["role"]

                }
            }
            
    # If the loop finishes without finding a match, it drops down to here
    return {
        "result": {"message": "User Not Found"}
    }
    
# FIX 2: Moved this completely to the left margin!
@app.post("/upstudents")
def addstudents(new_student: user):
    student_dict = new_student.model_dump()
    Student.append(student_dict)
    return {
       "message": "Student data saved successfully"
    }

@app.get("/full_students")
def get_full_students():
    full_students = []
    for student in Student:
        student_id = student["id"]
        contact_info = next((contact for contact in contacts_db if contact["student_id"] == student_id), None)
        if contact_info:
            full_student = {
                "name": student["name"],
                "role": student["role"],
                "batch": student["batch"],
                "contact_no": contact_info["contact_no"],
                "pincode": contact_info["pincode"]
            }
            full_students.append(full_student)
    return {
        "full_students": full_students
    }

@app.post("/add_fullstudents")
def add_fullstudents(new_student: user):
    student_dict = new_student.model_dump()
    Student.append(student_dict)
    
    contact_info = student_dict.get("address")
    if contact_info:
        contacts_db.append(contact_info)
    
    return {
        "message": "Full student data saved successfully"
    }

@app.get("/search-student")
def search_student_by_name(name: str):
    
    # Step 1: Search the students_db for the name
    student_record = None
    for s in students_db:
        # Using .lower() makes it case-insensitive (so "sunny" matches "Sunny")
        if s["name"].lower() == name.lower():
            student_record = s
            break
            
    # If the loop finishes and we didn't find anyone, throw an error
    if not student_record:
        raise HTTPException(status_code=404, detail="Student not found")

    # Step 2: Now that we have the student, we extract their ID to find their contact info
    found_id = student_record["id"]
    contact_record = None
    
    for c in contacts_db:
        if c["student_id"] == found_id:
            contact_record = c
            break

    # Step 3: Combine and return the full profile
    return {
        **student_record, 
        "contact": contact_record
    }