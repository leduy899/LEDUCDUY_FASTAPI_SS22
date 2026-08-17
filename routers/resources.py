from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from schemas.resource import ResourceCreate, ResourceResponse
from database import get_db
from models import Resource, User
from services.dependencies import get_current_user, require_admin

router = APIRouter(prefix="/resources", tags=["Resources"])

@router.get("", response_model=List[ResourceResponse])
def get_resources(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if current_user.role == "admin":
        return db.query(Resource).all()
    return db.query(Resource).filter(Resource.is_published == True).all()

@router.get("/{resource_id}", response_model=ResourceResponse)
def get_resource(resource_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    resource = db.query(Resource).filter(Resource.id == resource_id).first()
    
    if not resource:
        raise HTTPException(status_code=404, detail="Không tìm thấy tài nguyên")
    
    if not resource.is_published and current_user.role != "admin":
        raise HTTPException(status_code=404, detail="Không tìm thấy tài nguyên")
        
    return resource

@router.post("", response_model=ResourceResponse, status_code=201)
def create_resource(data: ResourceCreate, admin_user: User = Depends(require_admin), db: Session = Depends(get_db)):
    new_resource = Resource(
        title=data.title,
        description=data.description,
        url=data.url,
        is_published=False,
        created_by=admin_user.username
    )
    db.add(new_resource)
    db.commit()
    db.refresh(new_resource)
    return new_resource

@router.patch("/{resource_id}/publish")
def publish_resource(resource_id: int, admin_user: User = Depends(require_admin), db: Session = Depends(get_db)):
    resource = db.query(Resource).filter(Resource.id == resource_id).first()
    if not resource:
        raise HTTPException(status_code=404, detail="Không tìm thấy tài nguyên")
    
    resource.is_published = True
    db.commit()
    db.refresh(resource)
    return {"message": "Xuất bản tài nguyên thành công", "resource": resource}

@router.delete("/{resource_id}")
def delete_resource(resource_id: int, admin_user: User = Depends(require_admin), db: Session = Depends(get_db)):
    resource = db.query(Resource).filter(Resource.id == resource_id).first()
    if not resource:
        raise HTTPException(status_code=404, detail="Không tìm thấy tài nguyên")
    
    db.delete(resource)
    db.commit()
    return {"message": "Xóa tài nguyên thành công"}