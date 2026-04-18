from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from models import HCP
from schemas import HCPCreate, HCP as HCPSchema

router = APIRouter()

@router.post("/", response_model=HCPSchema)
def create_hcp(hcp: HCPCreate, db: Session = Depends(get_db)):
    db_hcp = HCP(**hcp.dict())
    db.add(db_hcp)
    db.commit()
    db.refresh(db_hcp)
    return db_hcp

@router.get("/", response_model=List[HCPSchema])
def get_hcps(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    hcps = db.query(HCP).offset(skip).limit(limit).all()
    return hcps

@router.get("/{hcp_id}", response_model=HCPSchema)
def get_hcp(hcp_id: int, db: Session = Depends(get_db)):
    hcp = db.query(HCP).filter(HCP.id == hcp_id).first()
    if not hcp:
        raise HTTPException(status_code=404, detail="HCP not found")
    return hcp
