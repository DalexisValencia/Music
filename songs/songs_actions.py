class SongActions():
    def __init__(self, song_repository):
        self.song_repository = song_repository

    def add_new_song(self, id_artist: int | None = None, id_album:int | None  = None):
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
        
        status, song = self.song_repository.create(
            title=song_title,
            id_artist=song_artist_id,
            id_album=song_album_id,
            url=song_url
        )
        
        if status == False:
            raise RuntimeError(
                f"An error has happened adding your Album"
            )
        else:
            print()
            print()
            print(
                f"Your Album {song["song_name"]} has been created successfully with id {song["song_id"]}!"
            )
            print()
            
    def delete_song(self):
        song_id = int(input("Insert your song ID: ").strip())
        if song_id == "":
            raise RuntimeError("Please, Insert a id")
        
        status, message = self.song_repository.delete(song_id)
        print(f"Your status action is {status} with message: {message}")
        
    def get_songs(self):
        status, songs = self.song_repository.get_songs()
        if status == False:
            raise RuntimeError(
                f"An error has happened adding your Album"
            )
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

    def get_song_by_id(self):
        id_song = int(input("Insert your song ID: ").strip())
        if id_song == "":
            raise RuntimeError("Please, Insert a id")
        status, song = self.song_repository.get_songs_by_id(id_song)

        if status:
            print("::: Your Album selected is :::")
            print(f"ID: {song["id"]}")
            print(f"Title: {song["title"]}")
            print(f"Artist: {song["id_artist"]}")
            print(f"Album: {song["id_album"]}")
            print(f"URL: {song["url"]}")
            print(":::::")
        else:
            print(f"An error has happened: {song}")
        
    def get_songs_by_artist(self):
        id_artist = input("Insert your artist name: ").strip()
        if id_artist == "":
            raise RuntimeError("Insert a valid id")
        status, songs = self.song_repository.get_songs_by_artist(int(id_artist))
        print("::: Your Album selected is :::")
        if status and len(songs) == 0:
            print()
            print("There are no records.") 
        if status:
            for song in songs:
                print()
                print(f"Id Song: {song["song_id"]}")
                print(f"Song Name: {song["song_name"]}")
                print(f"Artist name: {song["artist_name"]}")
                print(f"Album: {song["album_name"]}")
                print("::::::::::::::")
        else:
            print(f"There are no songs with the id: {id_artist}")
