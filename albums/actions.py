from albums.repository import (
    get_all_albums as getAllAlbumsFromDB,
    add_new_album as addNewAlbumFromDB,
    delete_album as DeleteAlbumFromDB,
    get_album_by_id as getAlbumFromDB,
    get_albums_by_artist as getAlbumByArtist,
)

from songs.actions import (
    add_new_song as addNewSongFromActions,
)

def albumsActions():
    print("\n::::::What do you want to do?::::::")
    print()
    
    print("1. List all Albums.")
    print("2. Add new Albums.")
    print("3. Delete an Albums.")
    print("4. Get an Album by ID.")
    print("5. Get an Album by Artist ID.")
    
    action = input("\nChoose one option: ")
    
    if action == "1":
        get_all_albums()
    elif action == "2":
        add_new_album()
    elif action == "3":
        delete_album()
    elif action == "4":
        get_artist_by_id()
    elif action == "5":
        get_albums_by_artist()
    else:
        raise RuntimeError("Select a valid option")
    
def get_all_albums():
    albums = getAllAlbumsFromDB()
    for album in albums:
        print(f"Id: {album["id"]}")
        print(f"Name: {album["name"]}")
        print(f"artist_id: {album["artist_id"]}")

def add_new_album(id_artist: int | None = None):
    album_name = input("Insert your album's name: ").strip()
    
    if album_name == "":
        raise RuntimeError("Insert your song's title is mandatory")
    
    artist_id = id_artist
    if id_artist is None:
        artist_id = input("Insert your album's artist: ").strip()
        if artist_id == "":
            raise RuntimeError("Insert your album's artist is mandatory")
    
    status, album = addNewAlbumFromDB(
        name=album_name,
        artist_id=artist_id
    )
    
    if status:
        print()
        print("What do you want to do next?")
        print(f"1. Add song to this album: {album["album_name"]}")
        action = input("\nChoose one option: ")
        
        if action == "1":
            addNewSongFromActions(
                id_artist=id_artist,
                id_album=int(album["album_id"])
            )
        
    else:
        print(f"state: {album}")
    
def delete_album():
    id = int(input("Insert your album ID: ").strip())
    if id == "":
        raise RuntimeError("Please, Insert a id")
    status, message = DeleteAlbumFromDB(id)
    print(status, message)

def get_artist_by_id():
    id = int(input("Insert your album ID: ").strip())
    if id == "":
        raise RuntimeError("Please, Insert a id")
    status, album = getAlbumFromDB(id)
    
    if status:
        print(album["id"])
        print(album["name"])
        print(album["artist_id"])
    else:
        print(f"An error has happened: {album}")

def get_albums_by_artist():
    id_artist = input("Insert your artist ID: ").strip()
    if id_artist == "":
        raise RuntimeError("Insert a valid id")
    albums = getAlbumByArtist(int(id_artist))
    
    if bool(albums):
        for album in albums:
            print(f"Album ID: {album["album_id"]}")
            print(f"Album Name: {album["album_name"]}")
            print(f"Artist Name: {album["artist_name"]}")
            print(f"Artist Age: {album["artist_age"]}")
            print("::::::::::::::")
    else:
        print(f"There are no Albums with the id: {id_artist}")
    