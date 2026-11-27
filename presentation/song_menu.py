from songs.song_repository import SongRepository
from songs.song_service import SongService

song_repository = SongRepository()
song_service = SongService(
    song_repository=song_repository
)

def song_menu():
    while True:
        print("\n::::: ALBUM MENU :::::")
        print("1. Return to main menu.")
        print("2. Add Song.")
        print("3. Delete Song.")
        print("4. List all Songs.")
        print("5. List Song by ID.")
        print("6. List Songs by artist ID.")
        
        option = input("\nSelect one option: ").strip()
        
        if option == "1":
            return
        
        elif option == "2":
            add_song()

        elif option == "3":
            delete_song()
            
        elif option == "4":
            get_songs()
        
        elif option == "5":
            get_song_by_id()
        
        elif option == "6":
            get_songs_by_artist()
            
        else:
            print("invalid option")
            
def add_song(id_artist: int | None = None, id_album: int | None = None):
    song_title = input("Insert your song's title: ").strip()
    if song_title == "":
        raise ValueError("Insert your song's title is mandatory")
    
    song_artist_id = id_artist
    if id_artist is None:
        song_artist_id = input("Insert your song's artist id: ").strip()
        if song_artist_id == "":
            raise ValueError("Insert your song's artist id mandatory")
    
    song_album_id = id_album
    if id_album is None:
        song_album_id = input("Insert your song's album id: ").strip()
        if song_album_id == "":
            raise ValueError("Insert your song's album id mandatory")
        
    song_url = input("Insert your song's url: ").strip()
    if song_url == "":
        raise ValueError("Insert your song's url id mandatory")
    
    song = song_service.add_new_song(
        id_artist=id_artist,
        id_album=id_album,
        title=song_title,
        url=song_url
    )
    
    if song:
        print(f"A new Album with ID: {song["song_id"]} has been added")
        
def delete_song():
    song_id = int(input("Insert your song ID: ").strip())
    if song_id == "":
        raise ValueError("ID not provided")
    
    message = song_service.delete_song(song_id = song_id)
    print(message)
    
def get_songs():
    songs = song_service.get_songs()
    if len(songs) == 0:
        print()
        print("There are no records.") 
    if songs:
        print("::: Your Songs are :::")
        print()
        for song in songs:
            print(":::::")
            print(f"Id: {song["song_id"]}")
            print(f"Title: {song["song_title"]}")
            print(f"Url: {song["song_url"]}")
            print(f"Artist: {song["artist_name"]}")
            print(f"Album: {song["album_name"]}")
            print(":::::")
            print("")
            
def get_song_by_id():
    song_id = int(input("Insert your song ID: ").strip())
    if song_id == "":
        raise ValueError("Please, Insert a id")
    song = song_service.get_song_by_id(song_id=song_id)
    if len(song) == 0:
        print()
        print("There are no records.") 
    if song:
        print("::: Your song selected is :::")
        print(f"ID: {song["id"]}")
        print(f"Title: {song["title"]}")
        print(f"Artist: {song["id_artist"]}")
        print(f"Album: {song["id_album"]}")
        print(f"URL: {song["url"]}")
        print(":::::")
        
def get_songs_by_artist():
    artist_id = input("Insert your artist ID: ").strip()
    if artist_id == "":
        raise RuntimeError("Insert a valid id")
    songs = song_service.get_songs_by_artist(artist_id=int(artist_id))
    if len(songs) == 0:
        print()
        print("There are no records.") 
    if songs:
        print("::: Your Album selected is :::")
        for song in songs:
            print()
            print(f"Id Song: {song["song_id"]}")
            print(f"Song Name: {song["song_name"]}")
            print(f"Artist name: {song["artist_name"]}")
            print(f"Album: {song["album_name"]}")
            print("::::::::::::::")