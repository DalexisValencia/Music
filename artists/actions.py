from menus.main_menu import mainMenu

from artists.repository import (
    get_all_artists as getArtistFromDB,
    create_artist,
    get_artist_by_id,
    delete_artist
)

from albums.actions import (
    add_new_album as addNewAlbumFromActions,
)

from songs.actions import (
    add_new_song as addNewSongFromActions,
)

def artistsActions():
    print("\n::::::What do you want to do?::::::")
    
    print()
    print("1. List all artist.")
    print("2. Add new artist.")
    print("3. Find an artist by ID.")
    print("4. Delete an artist by ID.")
    print()
    
    action = input("\nChoose one option: ")
    
    if action == "1":
        get_all_artists()
        
    elif action == "2":
        add_new_artist()
    
    elif action == "3":
        find_artist_by_id()
        
    elif action == "4":
        delete_artist_by_id()
    
    else:
        raise RuntimeError("Invalid option")
        
def get_all_artists():
    artists = getArtistFromDB()
    
    for artist in artists:
        print(f"ID: {artist["id"]}")
        print(f"Name: {artist["name"]}")
        print(f"Age: {artist["age"]}")
        print(f"Country: {artist["country"]}")
        print(f"Created at: {artist["created_at"]}")
        print("-" * 40)
    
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
    
    artist = create_artist(
        name=artist_name,
        age=int(artist_age),
        country=artist_country
    )

    if artist == None:
        raise RuntimeError(f"An error has happened adding your Artist")
    else:
        print("\n::::::What do you want to do Next?::::::")
        print()
        print(f"1. Add Album to this artist: {artist["artist_name"]}")
        print(f"2. Add Song to this artist: {artist["artist_name"]}")
        
        chose_option = input("Insert your option: ").strip()
        
        if chose_option == "1":
            add_new_album(artist["artist_id"])
        elif chose_option == "2":
            add_new_song(artist["artist_id"])
    

def find_artist_by_id():
    id = input("Insert your artist's ID: ").strip()
    if id == "":
        raise RuntimeError("ID not provided")
    artist = get_artist_by_id(id)
    print(f"Find artist by Name {artist["name"]}")
    
def delete_artist_by_id():
    id = input("Insert your artist's ID: ").strip()
    if id == "":
        raise RuntimeError("ID not provided")
    success, message = delete_artist(int(id))
    
    if success:
        print(f"SUCCESS: {message}")
    else:
        print(f"ERROR: {message}")

def add_new_album(id_artist: int):
    addNewAlbumFromActions(id_artist=id_artist)

def add_new_song(id_artist: int):
    print(id_artist)
    addNewSongFromActions(id_artist)