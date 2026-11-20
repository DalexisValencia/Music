from songs.repository import (
    get_all_songs as getAllSongsFromDB,
    add_new_song as addNewSongFromDB,
    delete_song as deleteSongFromDB,
    get_artist_by_id as getSongFromDB,
    get_songs_with_details as getDetailedSongs,
    get_songs_by_artist as getSongsByArtistFromDB,
)

def songsActions():
    print("\n::::::What do you want to do?::::::")
    print()
    
    print("1. List all songs.")
    print("2. Add new song.")
    print("3. Delete a song.")
    print("4. Get a song.")
    print("5. Get songs with detail info.")
    print("6. Get song by artist ID")
    
    action = input("\nChoose one option: ")
    
    if action == "1":
        get_all_songs()
    elif action == "2":
        add_new_song()
    elif action == "3":
        delete_song()
    elif action == "4":
        get_artist_by_id()
    elif action == "5":
        get_songs_with_details()
    elif action == "6":
        get_songs_by_artist()
    else:
        raise RuntimeError("Select a valid option")
    
def get_all_songs():
    songs = getAllSongsFromDB()
    
    for song in songs:
        print(f"id: {song["id"]}")
        print(f"title: {song["title"]}")
        print(f"url: {song["url"]}")

def add_new_song(
    id_artist: int | None = None,
    id_album:int | None  = None
):
    song_title = input("Insert your song's title: ").strip()
    if song_title == "":
        raise RuntimeError("Insert your song's title is mandatory")
    
    song_artist_id = id_artist
    if id_artist is None:
        song_artist_id = input("Insert your song's artist id: ").strip()
        if song_artist_id == "":
            raise RuntimeError("Insert your song's artist id mandatory")
    
    song_album_id = id_album
    if id_album is None:
        song_album_id = input("Insert your song's album id: ").strip()
        if song_album_id == "":
            raise RuntimeError("Insert your song's album id mandatory")
        
    song_url = input("Insert your song's url: ").strip()
    if song_url == "":
        raise RuntimeError("Insert your song's url id mandatory")
    
    status, message = addNewSongFromDB(
        title=song_title,
        id_artist=song_artist_id,
        id_album=song_album_id,
        url=song_url
    )
    
    if status:
        print(f"state: {message}")
    else:
        print(f"state: {message}")
        
def delete_song():
    id = int(input("Insert your song ID: ").strip())
    if id == "":
        raise RuntimeError("Please, Insert a id")
    
    status, message = deleteSongFromDB(id)
    print(status, message)

def get_artist_by_id():
    id = int(input("Insert your song ID: ").strip())
    if id == "":
        raise RuntimeError("Please, Insert a id")
    status, song = getSongFromDB(id)

    if status:
        print(song["id"])
        print(song["title"]) 
    else:
        print(f"An error has happened: {song}")
    
def get_songs_with_details():
    songs = getDetailedSongs()
    if songs:
        for song in songs:
            print(f"Id: {song["song_id"]}")
            print(f"Id: {song["song_name"]}")
            print(f"Id: {song["artist_name"]}")
            print(f"Id: {song["album_name"]}")

def get_songs_by_artist():
    id_artist = input("Insert your artist name: ").strip()
    if id_artist == "":
        raise RuntimeError("Insert a valid id")
    songs = getSongsByArtistFromDB(int(id_artist))
    if bool(songs):
        for song in songs:
            print(f"Id Song: {song["song_id"]}")
            print(f"Song Name: {song["song_name"]}")
            print(f"Artist name: {song["artist_name"]}")
            print(f"Artist name: {song["artist_name"]}")
    else:
        print(f"There are no songs with the id: {id_artist}")
