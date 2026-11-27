from repository_protocol import SongProtocol

class SongService():
    def __init__(self, song_repository: SongProtocol):
        self.song_repository = song_repository

    def add_new_song(self, 
            id_artist: int | None,
            id_album:int | None,
            title: str,
            url: str,
        ):
        
        status, song = self.song_repository.create(
            title=title,
            id_artist=id_artist,
            id_album=id_album,
            url=url
        )
        
        if not status:
            raise RuntimeError(f"An error has happened adding your song")
        else:
            return song
            
    def delete_song(self, song_id: int):
        if not song_id:
            raise ValueError("ID not provided")        
        status, message = self.song_repository.delete(song_id)
        if not status:
            raise RuntimeError(f"An error has happened deleting your song")
        else:
            return message
        
    def get_songs(self):
        status, songs = self.song_repository.get_songs()
        if not status:
            raise ValueError(
                f"An error has happened listing your Songs"
            )
        else:
            return songs

    def get_song_by_id(self, song_id: int):
        if not song_id:
            raise ValueError("ID not provided")   
        status, song = self.song_repository.get_songs_by_id(song_id)
        if not status:
            raise ValueError(
                f"An error has happened listing your Songs"
            )
        else:
            return song
        
    def get_songs_by_artist(self, artist_id):
        if not artist_id:
            raise ValueError("ID not provided")   
        status, songs = self.song_repository.get_songs_by_artist(artist_id)
        if not status:
            raise ValueError(
                f"An error has happened listing your Songs"
            )
        else:
            return songs
