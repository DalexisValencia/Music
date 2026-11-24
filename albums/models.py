from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column
from database.base import Base

class Albums(Base):
    __tablename__ = "albums"
    
    id: Mapped[id] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )
    
    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )
    
    artist_id: Mapped[int] = mapped_column(
        ForeignKey("artists.id"),
        nullable=False
    )