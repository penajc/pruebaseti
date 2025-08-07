# repositories.py
import sqlite3
from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from db import get_connection

class IMessageRepo(ABC):
    """Interfaz: define operaciones que el servicio necesita."""
    @abstractmethod
    def insert(self, record: Dict[str, Any]) -> None:
        ...

    @abstractmethod
    def get_by_session(self, session_id: str, limit: int = 50, offset: int = 0, sender: Optional[str] = None) -> List[Dict[str, Any]]:
        ...

class SqliteMessageRepo(IMessageRepo):
    """Implementación concreta usando sqlite3 y get_connection()."""

    def insert(self, record: Dict[str, Any]) -> None:
        conn = get_connection()
        try:
            cur = conn.cursor()
            cur.execute("""
                INSERT INTO messages (
                    message_id, session_id, content, timestamp, sender,
                    word_count, character_count, processed_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                record["message_id"],
                record["session_id"],
                record["content"],
                record["timestamp"],
                record["sender"],
                record.get("word_count"),
                record.get("character_count"),
                record.get("processed_at")
            ))
            conn.commit()
        finally:
            conn.close()

    def get_by_session(self, session_id: str, limit: int = 50, offset: int = 0, sender: Optional[str] = None) -> List[Dict[str, Any]]:
        conn = get_connection()
        try:
            cur = conn.cursor()
            q = """
                SELECT message_id, session_id, content, timestamp, sender, word_count, character_count, processed_at
                FROM messages
                WHERE session_id = ?
            """
            params = [session_id]
            if sender:
                q += " AND sender = ?"
                params.append(sender)
            q += " ORDER BY timestamp LIMIT ? OFFSET ?"
            params.extend([limit, offset])
            cur.execute(q, params)
            rows = cur.fetchall()
            result = []
            for r in rows:
                result.append({
                    "message_id": r[0],
                    "session_id": r[1],
                    "content": r[2],
                    "timestamp": r[3],
                    "sender": r[4],
                    "word_count": r[5],
                    "character_count": r[6],
                    "processed_at": r[7]
                })
            return result
        finally:
            conn.close()
