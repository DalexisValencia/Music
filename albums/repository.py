from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from database.connection import SessionLocal
from albums.models import Albums
from artists.models import Artist

def get_all_albums() -> list[Albums]:
    with SessionLocal.begin() as session:
        statement = select(Albums)
        
        albums = session.scalars(statement).all()
        
        return [
            {
                "id": album.id,
                "name": album.name,
                "artist_id": album.artist_id,
            }
            for album in albums
        ]

def add_new_album(
    name: str,
    artist_id: int,
) -> tuple[bool, str | dict]:
    try:    
        with SessionLocal.begin() as session:
            album = Albums(
                name=name,
                artist_id=artist_id
            )
            
            session.add(album)
            session.flush()
            return True, {
                "album_id": album.id,
                "album_name": album.name,
            }
    except SQLAlchemyError as error:
        return False, f"Database Error: {error}"

def delete_album(
    id: int
) -> tuple[bool, str]:
    try:
        with SessionLocal.begin() as session:
            album = session.get(Albums, id)
            if album is None:
                return False, "Album not found"
            
            session.delete(album)
            return True, "Album deleted"
    except SQLAlchemyError as error:
        return False, f"Datbase error: {error}"

def get_album_by_id(
    album_id: int
) -> tuple[bool, str | dict]:
    try:
        with SessionLocal.begin() as session:
            album = session.get(Albums, album_id)
            if album is None:
                return False, "User not found"

            return True, {
                "id": album.id,
                "name": album.name,
                "artist_id": album.artist_id
            }
    
    except SQLAlchemyError as error:
        return False, f"Database error: {error}"

def get_albums_by_artist(
    album_id: int
):
    statement = (
        select(
            Albums.id.label("album_id"),
            Albums.name.label("album_name"),
            Artist.name.label("artist_name"),
            Artist.age.label("artist_age"),
        )
        .join(Artist, Albums.artist_id == Artist.id)
        .where(Artist.id == album_id)
    )
    
    with SessionLocal.begin() as session:
        results = session.execute(statement).all()
        
        return [
            dict(row._mapping)
            for row in results
        ]