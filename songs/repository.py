from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from database.connection import SessionLocal
from songs.models import Songs
from artists.models import Artist
from albums.models import Albums

def get_all_songs() -> list[Songs]:
    with SessionLocal.begin() as session:
        statement = select(Songs)
        
        songs = session.scalars(statement).all()
        
        return [
            {
                "id": song.id,
                "title": song.title,
                "url": song.url
            }
            for song in songs
        ]

def add_new_song(
    title: str,
    id_artist: int,
    id_album: int,
    url: str
) -> tuple[bool, str]:
    with SessionLocal.begin() as session:
        song = Songs(
            title=title,
            id_artist=id_artist,
            id_album=id_album,
            url=url
        )
        try: 
            session.add(song)
            return True, "Song added successfuly"
        except SQLAlchemyError as error:
            return False, f"An error has happend: {error}"
            
def delete_song(
    id_song
) -> tuple[bool, str]:
    try:
        with SessionLocal.begin() as session:
            song = session.get(Songs, id_song)
            
            if song is None:
                return False, "Song not found"

            session.delete(song)

            return True, "Song deleted successfully"
    except SQLAlchemyError as error:
        return False, f"Database error: {error}"

def get_artist_by_id(
    id: int
) -> tuple[bool, str | dict]:
    try:
        with SessionLocal.begin() as session:
            song = session.get(Songs, id)
            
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

def get_songs_with_details():
    statement = (
        select(
            Songs.id.label("song_id"),
            Songs.title.label("song_name"),
            Artist.name.label("artist_name"),
            Albums.name.label("album_name")
        )
        .join(Artist, Songs.id_artist == Artist.id)
        .join(Albums, Songs.id_album == Albums.id)
    )
    
    with SessionLocal.begin() as session:
        results = session.execute(statement).all()
        return [
            dict(row._mapping)
            for row in results
        ]

def get_songs_by_artist(
    artist_id: int
): 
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
    
    with SessionLocal.begin() as session:
        results = session.execute(statement).all()
        return [
            dict(row._mapping)
            for row in results
        ]