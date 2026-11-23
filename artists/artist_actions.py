from artists.artist_repository import ArtistRepository
from artists.artist_service import ArtistService

service = ArtistService(ArtistRepository)

def add_new_artist():
    artist_name = input("Insert your artist's name: ").strip()
    if artist_name == "":
        raise RuntimeError("Your artist's name is mandatory")
    
    artist_age = input("Insert your artist's age : ").strip()
    if artist_age == "":
        raise RuntimeError("Your artist's age is mandatory")
    
    artist_country = input("Insert your artit's country: ").strip()
    if artist_country == "":
        raise RuntimeError("Your artist's country is mandatory")

    status, artist = service.create_artist(
        name=artist_name,
        age=artist_age,
        country=artist_country
    )
    
    if status == False:
        raise RuntimeError(f"An error has happened adding your Artist")
    else:
        return artist["artist_id"]