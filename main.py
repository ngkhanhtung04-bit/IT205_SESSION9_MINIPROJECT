from fastapi import FastAPI, HTTPException,status,Request
from pydantic import BaseModel, Field
from datetime import datetime

app = FastAPI()
class CourseCreate(BaseModel):
    course_name: str = Field(min_length=5)
    duration_hours: int = Field(gt=0)
    price: int = Field(ge= 0)

courses_db = [
    {"id": 1, "course_name": "FastAPI Masterclass", "duration_hours": 32, "price": 1500000, "status": "active", "created_at": "2026-07-01T02:00:00Z"},
    {"id": 2, "course_name": "NextJS Next-Level", "duration_hours": 45, "price": 1800000, "status": "active", "created_at": "2026-07-01T03:15:00Z"}
]


@app.get("/courses")
def get_course():
    return courses_db

@app.post("/courses")
def create_course(course: CourseCreate):

    for item in courses_db:
        if item["course_name"].lower() == course.course_name.lower():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Tên khóa học đã tồn tại!"
            )

    new_course = {
        "id": max(item["id"] for item in courses_db) + 1 if courses_db else 1,
        "course_name": course.course_name,
        "duration_hours": course.duration_hours,
        "price": course.price,
        "status": "active",
        "created_at": datetime.now().isoformat()
    }

    courses_db.append(new_course)

    return new_course


@app.delete("/courses/{course_id}")
def delete_course(course_id: int, request: Request):
    for course in courses_db:
        if course["id"] == course_id:
            courses_db.remove(course)
            return response_template(
                200,
                "Xóa khóa học thành công!",
                None,
                None,
                request.url.path,
            )

    raise HTTPException(
        status_code=404,
        detail={
            "message": "Lỗi: Không tìm thấy mã khóa học yêu cầu để xóa!",
            "error": "ERR-EDU-02: Target course ID can not be found.",
        },
    )
    
