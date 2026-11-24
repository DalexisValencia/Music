from artists.artist_repository import ArtistRepository
from artists.artist_service import ArtistService
from albums.album_service import AlbumService
from albums.album_repository import AlbumRepository
from songs.song_repository import SongRepository
from songs.song_service import SongService

artist_actions = ArtistService(ArtistRepository)

def artis_menu():
    artist_id = None
    album_actions= None
    song_actions = None

    while True:
        print("\n::::: ARTIST MENU :::::")
        print("1. Return to main menu.")
        print("2. Add Artist.")
        print("3. Delete Artist.")
        print("4. List all Artist.")
        print("5. List Artist by Id.")
        print("6. Update Artist by Id")
        
        if artist_id is not None:
            print(f"7. Add album.")
            print(f"8. Add song.")
        
        option = input("\nSelect one option: ").strip()
        
        if option == "1":
            return
        
        elif option == "2":
            artist_id = add_artist()

        elif option == "3":
            delete_artist()
        
        elif option == "4":
            get_artists()
            
        elif option == "5":
            get_artist_by_id()
            
        elif option == "6":
            update_artist()
            
        elif option == "7" and artist_id is not None:
            if album_actions is None:
                album_actions = AlbumService(AlbumRepository)
            
                album_actions.add_new_album(
                    id_artist=int(artist_id)
                )
            
        elif option == "8" and artist_id is not None:
            if song_actions is None:
                song_actions = SongService(SongRepository)
                
                song_actions.add_new_song(
                    id_artist=int(artist_id)
                )
            
        else:
            print("invalid option")

def add_artist():
    artist_name = input("Insert your artist's name: ").strip()
    if artist_name == "":
        raise ValueError("Your artist's name is mandatory")
    
    artist_age = input("Insert your artist's age : ").strip()
    if artist_age == "":
        raise ValueError("Your artist's age is mandatory")
    
    artist_country = input("Insert your artit's country: ").strip()
    if artist_country == "":
        raise ValueError("Your artist's country is mandatory")
    
    artist = artist_actions.add_new_artist(
        name=artist_name,
        age=int(artist_age),
        country=artist_country
    )
    
    return artist["artist_id"]
    
def delete_artist():
    artist_id = input("Insert your artist's ID: ").strip()
    if not artist_id:
        raise ValueError("ID not provided")
    
    message = artist_actions.delete(
        artist_id=int(artist_id)
    )
    
    print(message)

def get_artists():
    artists = artist_actions.get_artists()
    
    print("::: Your Songs are :::")
    print()
    for artist in artists:
        print(":::::")
        print(f"ID: {artist["id"]}")
        print(f"Name: {artist["name"]}")
        print(f"Age: {artist["age"]}")
        print(f"Country: {artist["country"]}")
        print(f"Created at: {artist["created_at"]}")
        print(":::::")
        print("")
        
def get_artist_by_id():
    id_artist = input("Insert your artist's ID: ").strip()
    if id_artist == "":
        raise ValueError("ID not provided")
    
    artist = artist_actions.get_artist_by_id(id_artist)
    
    if artist:
        print("::: Your Artist selected is :::")
        print(f"ID: {artist["id"]}")
        print(f"Name: {artist["name"]}")
        print(f"Age: {artist["age"]}")
        print(f"Country: {artist["country"]}")
        print(":::::")

def update_artist():
    id_artist = input("Insert artist's Id: ").strip()
    artist_new_name = input("New Artist name: ")
    artist_new_age = input("New Artist age: ")
    artist_new_country = input("New Artist country: ")
    
    status, message = artist_actions.update_artist(
        artist_id=id_artist,
        name=artist_new_name,
        age=artist_new_age,
        country=artist_new_country
    )
    
    print(message)