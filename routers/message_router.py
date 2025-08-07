# routers.py
from fastapi import APIRouter, Depends, HTTPException
from typing import Optional
from fastapi import Query
from models.schemas import Message, MessageResponse
from services.message_service import MessageService
from repositories.message_repo import SqliteMessageRepo, IMessageRepo

router = APIRouter()

# Provider para el repositorio
def get_repo() -> IMessageRepo:
    return SqliteMessageRepo()

# Provider para el servicio
def get_service(repo: IMessageRepo = Depends(get_repo)) -> MessageService:
    return MessageService(repo)

@router.post("/api/messages", response_model=MessageResponse)
def create_message(message: Message, service: MessageService = Depends(get_service)):
    try:
        result = service.process_and_store(message.model_dump())
        return {"status": "success", "data": result}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")
    
@router.get("/api/messages/{session_id}")
def get_messages(
    session_id: str,
    limit: int = Query(50, ge=1, le=100, description="Max number of messages to return"),
    offset: int = Query(0, ge=0, description="Number of messages to skip"),
    sender: Optional[str] = Query(None, description="Filter by sender: 'user' or 'system'"),
    service: MessageService = Depends(get_service)
):
    try:
        messages = service.get_messages(session_id, limit, offset, sender)
        return {"status": "success", "data": messages}
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")
