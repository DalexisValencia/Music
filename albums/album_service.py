class AlbumService():
    def __init__(self, album_repository):
        self.album_repository = album_repository
        
    def add_new_album(
        self,
        id_artist: int | None = None,
        name: str = "",
    ):
        if not name.strip():
            raise ValueError("Album name is required.")

        status, album = self.album_repository.create(
            name=name,
            id_artist=id_artist
        )
        
        if not status:
            raise RuntimeError(f"An error has happened adding your Album")
        else:
            return album
        
    def delete_album(
        self,
        album_id: int):
        
        status, message = self.album_repository.delete(album_id)
        
        if not status:
            raise RuntimeError(f"An error has happened deleting your Album")
        else:
            return message
        
    def get_albums(self):
        status, albums = self.album_repository.get_albums()
        if not status:
            raise RuntimeError(f"An error has happened listing your Albums")
        else:
            return albums

    def get_album_by_id(self, album_id: int):
        status, album = self.album_repository.get_album_by_id(album_id)
        if not status:
            raise RuntimeError(f"An error has happened listing your Albums")
        else:
            return album
            
    def get_album_by_artist_id(self, artist_id: int):
        id_artist = input("Insert your artist ID: ").strip()
        if not artist_id:
            raise RuntimeError("Insert a valid id")
        status, albums = self.album_repository.get_album_by_artist(int(id_artist))
        
        if not status:
            raise RuntimeError(f"An error has happened listing your Albums")
        else:
            return albums