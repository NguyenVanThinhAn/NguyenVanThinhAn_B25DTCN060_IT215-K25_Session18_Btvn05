from fastapi import APIRouter,status,Request,HTTPException
from sqlalchemy.orm import Session
from fastapi import Depends
from app.database import get_db
from app.services import workshop
from app.schemas import default
from app.schemas.workshops import WorkshopStruct
from sqlalchemy.exc import IntegrityError

router = APIRouter()

base_response = default.BaseResponse

@router.get("/workshops")
def get(request: Request,db: Session = Depends(get_db)):
    result = base_response.create(
        status.HTTP_200_OK,
        "Đã hiển thị danh sách",
        workshop.get(db),
        None,
        None,
        request.url.path
    )
    return result

@router.post("/workshops")
def add(add_data: WorkshopStruct,request: Request,db: Session = Depends(get_db)):
    add_result = None
    try:
        add_result = workshop.add(db,add_data.model_dump())
    except IntegrityError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Bị trùng title"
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

@router.get("/workshops/{id}")
def get_by_id(id: int,request: Request,db: Session = Depends(get_db)):
    workshop_item = workshop.get_by_id(db, id)
    if not workshop_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workshop không tồn tại"
        )
    result = base_response.create(
        status.HTTP_200_OK,
        "Đã hiển thị chi tiết workshop",
        workshop_item,
        None,
        None,
        request.url.path
    )
    return result

@router.get("/workshops/{id}/students")
def get_students(id: int,request: Request,db: Session = Depends(get_db)):
    workshop_item = workshop.get_by_id(db, id)
    if not workshop_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workshop không tồn tại"
        )
    students_list = workshop.get_students(db, id)
    result = base_response.create(
        status.HTTP_200_OK,
        "Đã hiển thị danh sách sinh viên",
        students_list,
        None,
        None,
        request.url.path
    )
    return result