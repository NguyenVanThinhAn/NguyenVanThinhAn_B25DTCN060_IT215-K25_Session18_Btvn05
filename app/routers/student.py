from fastapi import APIRouter,status,Request,HTTPException
from sqlalchemy.orm import Session
from fastapi import Depends
from app.database import get_db
from app.services import student
from app.schemas import default
from app.schemas.students import StudentStruct
from sqlalchemy.exc import IntegrityError

router = APIRouter()

base_response = default.BaseResponse

@router.get("/students")
def get(request: Request,db: Session = Depends(get_db)):
    result = base_response.create(
        status.HTTP_200_OK,
        "Đã hiển thị danh sách",
        student.get(db),
        None,
        None,
        request.url.path
    )
    return result

@router.post("/students")
def add(add_data: StudentStruct,request: Request,db: Session = Depends(get_db)):
    add_result = None
    try:
        add_result = student.add(db,add_data.model_dump())
    except IntegrityError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Bị trùng id"
        )
    
    result = base_response.create(
        status.HTTP_200_OK,
        "Đã thêm thành công",
        add_result,
        None,
        None,
        request.url.path
    )
    return result

@router.get("/students/{id}/workshops")
def get_workshops(id: int,request: Request,db: Session = Depends(get_db)):
    student_item = student.get_by_id(db, id)
    if not student_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sinh viên không tồn tại"
        )
    workshops_list = student.get_workshops(db, id)
    result = base_response.create(
        status.HTTP_200_OK,
        "Đã hiển thị danh sách workshop",
        workshops_list,
        None,
        None,
        request.url.path
    )
    return result