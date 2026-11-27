from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from database.connection import SessionLocal
from songs.models import Songs
from artists.models import Artist
from albums.models import Albums

class SongRepository():
    def create(
        title: str,
        id_artist: int,
        id_album: int,
        url: str
    ) -> tuple[bool, str]:
        try: 
            with SessionLocal.begin() as session:
                song = Songs(
                    title=title,
                    id_artist=id_artist,
                    id_album=id_album,
                    url=url
                )
                
                session.add(song)
                session.flush()
                return True, {
                    "song_id": song.id,
                    "song_name": song.title,
                }
        except SQLAlchemyError as error:
            return False, f"Database Error: {error}"
    
    def get_songs() -> tuple[bool, str | tuple[dict]]:
        try:
            with SessionLocal.begin() as session:
                statement = (
                    select(
                        Songs.id.label("song_id"),
                        Songs.title.label("song_title"),
                        Songs.url.label("song_url"),
                        Artist.name.label("artist_name"),
                        Albums.name.label("album_name")
                    )
                    .join(Artist, Songs.id_artist == Artist.id)
                    .join(Albums, Songs.id_album == Albums.id)
                )
                
                songs = session.execute(statement).all()
                
                if songs is None:
                    return False, f"There are no records"
                
                return True, [
                    dict(row._mapping)
                    for row in songs
                ]
        except SQLAlchemyError as error:
            return False, f"Database Error: {error}"

    def get_songs_by_id( id_song: int ) -> tuple[bool, str | dict]:
        try:
            with SessionLocal.begin() as session:
                song = session.get(Songs, id_song)
                
                if song is None:
                    return False, f"Song not found"

                return True, {
                    "id": song.id,
                    "title": song.title,
                    "id_artist": song.id_artist,
                    "id_album":song.id_album,
                    "url": song.url
                }
        except SQLAlchemyError as error:
            return False, f"Database error: {error}"
            
    def delete( id_song ) -> tuple[bool, str]:
        try:
            with SessionLocal.begin() as session:
                song = session.get(Songs, id_song)
                
                if song is None:
                    return False, "Song not found"

                session.delete(song)

                return True, "Song deleted successfully"
        except SQLAlchemyError as error:
            return False, f"Database error: {error}"

    def get_songs_by_artist( artist_id: int ) -> tuple[bool, str | tuple[dict]]: 
        statement = (
            select(
                Songs.id.label("song_id"),
                Songs.title.label("song_name"),
                Artist.name.label("artist_name"),
                Albums.name.label("album_name")
            )
            .join(Artist, Songs.id_artist == Artist.id)
            .join(Albums, Songs.id_album == Albums.id)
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
