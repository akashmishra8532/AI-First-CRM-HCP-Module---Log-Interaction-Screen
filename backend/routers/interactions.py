from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import json
from database import get_db
from models import Interaction, HCP
from schemas import InteractionCreate, InteractionUpdate, Interaction as InteractionSchema

router = APIRouter()

@router.post("/", response_model=InteractionSchema)
def create_interaction(interaction: InteractionCreate, db: Session = Depends(get_db)):
    # Check if HCP exists
    hcp = db.query(HCP).filter(HCP.id == interaction.hcp_id).first()
    if not hcp:
        raise HTTPException(status_code=404, detail="HCP not found")
    
    db_interaction = Interaction(
        hcp_id=interaction.hcp_id,
        interaction_type=interaction.interaction_type,
        date=interaction.date,
        duration_minutes=interaction.duration_minutes,
        summary=interaction.summary,
        topics_discussed=json.dumps(interaction.topics_discussed) if interaction.topics_discussed else None,
        follow_up_actions=json.dumps(interaction.follow_up_actions) if interaction.follow_up_actions else None,
        sentiment=interaction.sentiment,
        products_mentioned=json.dumps(interaction.products_mentioned) if interaction.products_mentioned else None
    )
    db.add(db_interaction)
    db.commit()
    db.refresh(db_interaction)
    return db_interaction

@router.get("/", response_model=List[InteractionSchema])
def get_interactions(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    interactions = db.query(Interaction).offset(skip).limit(limit).all()
    return interactions

@router.get("/{interaction_id}", response_model=InteractionSchema)
def get_interaction(interaction_id: int, db: Session = Depends(get_db)):
    interaction = db.query(Interaction).filter(Interaction.id == interaction_id).first()
    if not interaction:
        raise HTTPException(status_code=404, detail="Interaction not found")
    return interaction

@router.put("/{interaction_id}", response_model=InteractionSchema)
def update_interaction(interaction_id: int, interaction: InteractionUpdate, db: Session = Depends(get_db)):
    db_interaction = db.query(Interaction).filter(Interaction.id == interaction_id).first()
    if not db_interaction:
        raise HTTPException(status_code=404, detail="Interaction not found")
    
    update_data = interaction.dict(exclude_unset=True)
    for key, value in update_data.items():
        if key in ["topics_discussed", "follow_up_actions", "products_mentioned"] and value is not None:
            setattr(db_interaction, key, json.dumps(value))
        else:
            setattr(db_interaction, key, value)
    
    db.commit()
    db.refresh(db_interaction)
    return db_interaction

@router.get("/hcp/{hcp_id}", response_model=List[InteractionSchema])
def get_interactions_by_hcp(hcp_id: int, db: Session = Depends(get_db)):
    interactions = db.query(Interaction).filter(Interaction.hcp_id == hcp_id).all()
    return interactions
