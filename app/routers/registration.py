from fastapi import APIRouter,status,Request,HTTPException
from sqlalchemy.orm import Session
from fastapi import Depends
from app.database import get_db
from app.services import registration, student, workshop
from app.schemas import default
from app.schemas.registrations import RegistrationStruct
from sqlalchemy.exc import IntegrityError

router = APIRouter()

base_response = default.BaseResponse

@router.post("/registrations")
def add(add_data: RegistrationStruct,request: Request,db: Session = Depends(get_db)):
    student_item = student.get_by_id(db, add_data.student_id)
    if not student_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sinh viên không tồn tại"
        )
    if student_item.status != "ACTIVE":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Sinh viên không còn hoạt động"
        )
    workshop_item = workshop.get_by_id(db, add_data.workshop_id)
    if not workshop_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workshop không tồn tại"
        )
    if workshop_item.status != "OPEN":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Workshop đã đóng"
        )
    active_count = registration.count_active_by_workshop(db, add_data.workshop_id)
    if active_count >= workshop_item.maximum_participants:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Workshop đã đủ người"
        )
    existing = registration.get_active_by_student_and_workshop(db, add_data.student_id, add_data.workshop_id)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Sinh viên đã đăng ký workshop này"
        )
    add_result = None
    try:
        add_result = registration.add(db, add_data.model_dump())
    except IntegrityError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Lỗi đăng ký"
        )
    result = base_response.create(
        status.HTTP_200_OK,
        "Đăng ký thành công",
        add_result,
        None,
        None,
        request.url.path
    )
    return result

@router.delete("/registrations/{id}")
def cancel_delete(id: int,request: Request,db: Session = Depends(get_db)):
    reg_item = registration.get_by_id(db, id)
    if not reg_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Đăng ký không tồn tại"
        )
    if reg_item.status == "CANCELLED":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Đăng ký đã bị hủy trước đó"
        )
    cancel_result = registration.cancel(db, id)
    result = base_response.create(
        status.HTTP_200_OK,
        "Hủy đăng ký thành công",
        cancel_result,
        None,
        None,
        request.url.path
    )
    return result

@router.put("/registrations/{id}")
def cancel_put(id: int,request: Request,db: Session = Depends(get_db)):
    reg_item = registration.get_by_id(db, id)
    if not reg_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Đăng ký không tồn tại"
        )
    if reg_item.status == "CANCELLED":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Đăng ký đã bị hủy trước đó"
        )
    cancel_result = registration.cancel(db, id)
    result = base_response.create(
        status.HTTP_200_OK,
        "Hủy đăng ký thành công",
        cancel_result,
        None,
        None,
        request.url.path
    )
    return result
