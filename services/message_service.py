# services.py
from datetime import datetime, timezone
from typing import Dict, Any, Optional, List
from repositories.message_repo import IMessageRepo

# Lista de palabras prohibidas
BANNED_WORDS = {"prohibido", "imposible", "inaceptable", "no permitido"}


class MessageService:
    def __init__(self, repo: IMessageRepo):
        self.repo = repo

    def process_and_store(self, message: Dict[str, Any]) -> Dict[str, Any]:
        """Procesa un mensaje y lo guarda en el repositorio."""

        # Validar contenido
        lowered = message["content"].lower()
        for bad in BANNED_WORDS:
            if bad in lowered:
                raise ValueError("Contenido inapropiado")
        

        # Calcular metadata
        processed_at = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
        metadata = {
            "word_count": len(message["content"].split()),
            "character_count": len(message["content"]),
            "processed_at": processed_at
        }

        # Preparar registro para guardar
        record = {
            "message_id": message["message_id"],
            "session_id": message["session_id"],
            "content": message["content"],
            "timestamp": message["timestamp"].isoformat() if hasattr(message["timestamp"], "isoformat") else message["timestamp"],
            "sender": message["sender"],
            "word_count": metadata["word_count"],
            "character_count": metadata["character_count"],
            "processed_at": metadata["processed_at"]
        }

        # Guardar en la base de datos
        self.repo.insert(record)

        # Devolver datos con metadata
        return {**message, "metadata": metadata}

    def get_messages(self, session_id: str, limit: int = 50, offset: int = 0, sender: Optional[str] = None) -> List[Dict[str, Any]]:
        """Obtiene mensajes desde el repositorio."""
        return self.repo.get_by_session(session_id, limit, offset, sender)
