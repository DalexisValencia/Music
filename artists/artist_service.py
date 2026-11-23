class ArtistService:
    def __init__(self, artist_repository):
        self.artist_repository = artist_repository
        
    def create_artist(
        self,
        name: str,
        age: int | str,
        country: str
    ):
        if not name.strip():
            raise ValueError("Artist name cannot be empty.")
       
        artist = self.artist_repository.create(
            name,
            age,
            country
        )
    
        if artist == None:
            return False, ""
        else:
            return True, artist