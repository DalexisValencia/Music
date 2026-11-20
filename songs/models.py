from sqlalchemy import Integer, String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database.base import Base

class Songs(Base):
    __tablename__ = "songs"
    
    # with relationship you can work with related tables
    # artist = relationship("Artist")
    # album = relationship("Album")
    
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )
    
    title: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )
    
    id_artist: Mapped[int] = mapped_column(
        # ForeignKey(artist.id),
        Integer,
    )
    
    id_album: Mapped[int] = mapped_column(
        # ForeignKey(album.id),
        Integer,
    )
    
    url: Mapped[str] = mapped_column(
        String
    )
    