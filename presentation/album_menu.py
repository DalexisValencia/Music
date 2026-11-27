from albums.album_repository import AlbumRepository
from albums.album_service import AlbumService

album_repository = AlbumRepository()
album_service = AlbumService(
    album_repository=album_repository
)

def album_menu():
    while True:
        print("\n::::: ALBUM MENU :::::")
        print("1. Return to main menu.")
        print("2. Add Album.")
        print("3. Delete Album.")
        print("4. List all Albums.")
        print("5. List Album by ID.")
        print("6. List Albums by artist ID.")
        
        option = input("\nSelect one option: ").strip()
        
        if option == "1":
            return
        
        elif option == "2":
            add_new_album()

        elif option == "3":
            delete_album()
            
        elif option == "4":
            get_albumms()
        
        elif option == "5":
            get_album_by_id()
        
        elif option == "6":
            get_album_by_artist()
            
        else:
            print("invalid option")
            
def add_new_album(id_artist: int | None = None):
    album_name = input("Insert your album's name: ").strip()
            
    if album_name == "":
        raise ValueError("Insert your song's title is mandatory")
    
    artist_id = id_artist
    if id_artist is None:
        artist_id = input("Insert your album's artist: ").strip()
        if artist_id == "":
            raise ValueError("Insert your album's artist is mandatory")
        
    album = album_service.add_new_album(
        id_artist=id_artist,
        name=album_name
    )
    
    print(f"A new Album with ID: {album["album_id"]} has been added")
    
def delete_album():
    album_id = int(input("Insert your album ID: ").strip())
    if album_id == "":
        raise ValueError("ID not provided")
    message = album_service.delete_album()
    print(message)

def get_albumms():
    albums = album_service.get_albums()
   
    print("::: Your Albums are :::")
    print()    
    for album in albums:
        print(":::::")
        print(f"Id: {album["id"]}")
        print(f"Name: {album["name"]}")
        print(f"Artist Name: {album["artist_name"]}")
        print(":::::")
        print("")

def get_album_by_id():
    album_id = int(input("Insert your album ID: ").strip())
    if album_id == "":
        raise ValueError("ID not provided")
    
    album = album_service.get_album_by_id(album_id=album_id)
    
    if album:
        print("::: Your Album selected is :::")
        print(f"Album id {album["id"]}")
        print(f"Album Name {album["name"]}")
        print(f"Album Name {album["artist_id"]}")
        print("::::::::::::::")
        
def get_album_by_artist():
    artist_id = input("Insert your artist ID: ").strip()
    if artist_id == "":
        raise ValueError("Insert a valid id")
    albums = album_service.get_album_by_artist_id(int(artist_id))
    
    print("::: Your Album selected is :::")
    if len(albums) == 0:
        print()
        print("There are no records.")    
    elif album:
        for album in albums:
            print()
            print(f"Album ID: {album["album_id"]}")
            print(f"Album Name: {album["album_name"]}")
            print(f"Artist Name: {album["artist_name"]}")
            print(f"Artist Age: {album["artist_age"]}")
            print("::::::::::::::")
    
    