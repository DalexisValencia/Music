from sqlalchemy.exc import SQLAlchemyError
from database.connection import SessionLocal
from sqlalchemy import select
from artists.models import Artist

class ArtistRepository():
    def create( name: str, age: int, country: str ) -> tuple[bool, str]:
        try:
            with SessionLocal.begin() as session:
                artist = Artist(
                    name=name,
                    age=age,
                    country=country
                )
                
                session.add(artist)
                session.flush()
                return True, {
                    "artist_id": artist.id,
                    "artist_name": artist.name,
                }
        except SQLAlchemyError as error:
            return False, f"Database Error: {error}"
    
    def get_artists() -> tuple[bool, str | tuple[dict]]:
            try:
                with SessionLocal.begin() as session:
                    statement = select(Artist)
                    
                    artists = session.scalars(statement).all()
                    return True, [
                        {
                            "id": artist.id,
                            "name": artist.name,
                            "age": artist.age,
                            "country": artist.country,
                            "created_at": artist.created_at,
                        }
                        for artist in artists
                    ]
            except SQLAlchemyError as error:
                return False, f"Database Error: {error}"
        
    def get_artist_by_id( id_artist: int ) -> tuple[bool, str | dict]:
        try:
            with SessionLocal.begin() as session:
                artist = session.get(Artist, id_artist)
                
                if artist is None:
                    return False, f"Artist not found"
                                
                return True, {
                    "id": artist.id,
                    "name": artist.name,
                    "age": artist.age,
                    "country": artist.country,
                    "created_at": artist.created_at,
                }
        except SQLAlchemyError as error:
            return False, f"Database error: {error}"
        
    def delete( id_artist: int  ) -> tuple[bool, str]:
        try:
            with SessionLocal.begin() as session:
                artist = session.get(Artist, id_artist)
                
                if artist is None:
                    return False, "Artist not found."
                
                session.delete(artist)
            
            return True, "Artist deleted successfully."
        
        except SQLAlchemyError as error:
            return False, f"Database error: {error}"
        
    def update_artist(
        artist_id: int,
        new_name: str | None = None,
        new_age: int | None = None,
        new_country: str | None = None,
    ) -> tuple[bool, str]:
        try:
            with SessionLocal.begin() as session:
                artist = session.get(Artist, artist_id)
                
                if artist is None:
                    return False, "There's no artist with that ID"
                
                if new_age is not None and new_age != "":
                    artist.age = new_age
                if new_name is not None and new_name != "":
                    artist.name = new_name
                if new_country is not None and new_country != "":
                    artist.country = new_country
                
                return True, "Record updated successfully" 
        except SQLAlchemyError as error:
            return False, f"Database error: {error}"
                