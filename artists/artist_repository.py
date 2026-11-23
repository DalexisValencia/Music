from sqlalchemy.exc import SQLAlchemyError
from database.connection import SessionLocal
from sqlalchemy import select
from artists.models import Artist

class ArtistRepository():
    def create(
        name: str,
        age: int,
        country: str,
    ):
        with SessionLocal.begin() as session:
            artist = Artist(
                name=name,
                age=age,
                country=country
            )
            
            session.add(artist)
            session.flush()
            return {
                "artist_id": artist.id,
                "artist_name": artist.name,
            }