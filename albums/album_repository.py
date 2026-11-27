from sqlalchemy.exc import SQLAlchemyError
from database.connection import SessionLocal
from sqlalchemy import select
from albums.models import Albums
from artists.models import Artist

class AlbumRepository():
    def create( name: str, id_artist: int | None = None) -> tuple[bool, str]:
        try:    
            with SessionLocal.begin() as session:
                album = Albums(
                    name=name,
                    artist_id=id_artist
                )
                
                session.add(album)
                session.flush()
                return True, {
                    "album_id": album.id,
                    "album_name": album.name,
                }
        except SQLAlchemyError as error:
            return False, f"Database Error: {error}"
        
    def get_albums() -> tuple[bool, str | tuple[dict]]:
        try: 
            with SessionLocal.begin() as session:
                statement = (
                    select(
                        Albums.id.label("album_id"),
                        Albums.name.label("album_name"),
                        Artist.name.label("artist_name"),
                    )
                    .join(Artist, Albums.artist_id == Artist.id)
                )
                
                albums = session.execute(statement).all()
                
                if albums is None:
                    return False, f"There are no records"
                   
                return True, [
                    {
                        "id": album.album_id,
                        "name": album.album_name,
                        "artist_name": album.artist_name,
                    }
                    for album in albums
                ]

        except SQLAlchemyError as error:
            return False, f"Database Error: {error}"
        
    def get_album_by_id( album_id: int ) -> tuple[bool, str | dict]:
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
        
    def delete( album_id: int ) -> tuple[bool, str | dict]:
        try:
            with SessionLocal.begin() as session:
                album = session.get(Albums, album_id)
                if album is None:
                    return False, "Album not has been found"
                
                session.delete(album)
                return True, "Album has been deleted"
        except SQLAlchemyError as error:
            return False, f"Datbase error: {error}"
    
    def get_album_by_artist( artist_id: int ) -> tuple[bool, str | tuple[dict]]:
        statement = (
            select(
                Albums.id.label("album_id"),
                Albums.name.label("album_name"),
                Artist.name.label("artist_name"),
                Artist.age.label("artist_age"),
            )
            .join(Artist, Albums.artist_id == Artist.id)
            .where(Artist.id == artist_id)
        )
        
        try:
            with SessionLocal.begin() as session:
                results = session.execute(statement).all()
                
                return True, [
                    dict(row._mapping)
                    for row in results
                ]
        except SQLAlchemyError as error:
            return False, f"Datbase error: {error}"