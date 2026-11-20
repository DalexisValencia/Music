from sqlalchemy.exc import SQLAlchemyError
from database.connection import SessionLocal
from sqlalchemy import select
from artists.models import Artist

def create_artist(
    name: str,
    age: int,
    country: str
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

def get_artist_by_id(artist_id: int) -> Artist | None:
    with SessionLocal.begin() as session:
        artist = session.get(Artist, artist_id)
        return {
            "id": artist.id,
            "name": artist.name,
            "age": artist.age,
            "country": artist.country,
            "created_at": artist.created_at,
        }

def get_all_artists() -> list[Artist]:
    with SessionLocal.begin() as session:
        statement = select(Artist)
        
        artists = session.scalars(statement).all()
        return [
            {
                "id": artist.id,
                "name": artist.name,
                "age": artist.age,
                "country": artist.country,
                "created_at": artist.created_at,
            }
            for artist in artists
        ]

def delete_artist(artist_id: int) -> tuple[bool, str]:
    try:
        with SessionLocal.begin() as session:
            artist = session.get(Artist, artist_id)
            
            if artist is None:
                return False, "Artist not found."
            
            session.delete(artist)
        
        return True, "Artist deleted successfully."
    
    except SQLAlchemyError as error:
        return False, f"Database error: {error}"

def update_artist_age(
    artist_id: int,
    new_age: int
) -> bool:
    with SessionLocal.begin() as session:
        artist = session.get(Artist, artist_id)
        
        if artist is None:
            return False
        
        artist.age = new_age