from repository_protocol import ArtistProtocol

class ArtistService():
    def __init__(self, artist_repository: ArtistProtocol):
       self.artist_repository = artist_repository

    def add_new_artist(self, name: str, age: int, country: str):
        if not name.strip():
            raise ValueError("Artist name is required.")

        if age <= 0:
            raise ValueError("Age must be greater than zero.")

        if not country.strip():
            raise ValueError("Country is required.")

        status, artist = self.artist_repository.create(
            name=name,
            age=age,
            country=country
        )
        
        if not status:
            raise RuntimeError(f"An error has happened adding your Artist")
        else:
            return artist
            
    def get_artists(self):
        status, artists = self.artist_repository.get_artists()
        
        if not status:
            raise ValueError(
                f"An error has happened listing your Album"
            )
        else:
            return artists
        
    def get_artist_by_id(self, artist_id: int):
        if not artist_id:
            raise ValueError("ID not provided")
        
        status, artist = self.artist_repository.get_artist_by_id(artist_id)
        
        if not status:
            raise ValueError(
                f"An error has happened adding your Album"
            )
        else:
            return artist
    
    def delete(self, artist_id: int):
        if not artist_id:
            raise ValueError("ID not provided")
        status, artist = self.artist_repository.delete(artist_id)
        return artist
            
    def update_artist(self, artist_id: int, name: str, age: int, country: str):
        if not artist_id:
            raise ValueError("ID not provided")
                
        status, message = self.artist_repository.update_artist(
            artist_id=artist_id,
            new_name=name,
            new_age=age,
            new_country=country
        )
        
        return status, message
             