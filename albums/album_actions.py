class AlbumActions():
    def __init__(self, album_repository):
        self.album_repository = album_repository
        
    def add_new_album(
        self,
        id_artist: int | None = None,
    ):
        album_name = input("Insert your album's name: ").strip()
            
        if album_name == "":
            raise RuntimeError("Insert your song's title is mandatory")
        
        artist_id = id_artist
        if id_artist is None:
            artist_id = input("Insert your album's artist: ").strip()
            if artist_id == "":
                raise RuntimeError("Insert your album's artist is mandatory")
        
        status, album = self.album_repository.create(
            name=album_name,
            artist_id=artist_id
        )
        
        if status == False:
            raise RuntimeError(
                f"An error has happened adding your Album"
            )
        else:
            print()
            print()
            print(f"Your Album {album["album_id"]} has been created successfully!")
            print()
        
    def delete_album(self):
        album_id = int(input("Insert your album ID: ").strip())
        if album_id == "":
            raise RuntimeError("Please, Insert a id")
        status, message = self.album_repository.delete(album_id)
        
        print(f"Your status action is {status} with message: {message}")
        
    def get_albums(self):
        status, albums = self.album_repository.get_albums()
        if status == False:
            raise RuntimeError(
                f"An error has happened adding your Album"
            )
        print("::: Your Albums are :::")
        print()    
        for album in albums:
            print(":::::")
            print(f"Id: {album["id"]}")
            print(f"Name: {album["name"]}")
            print(f"Artist Name: {album["artist_name"]}")
            print(":::::")
            print("")

    def get_album_by_id(self):
        id_album = int(input("Insert your album ID: ").strip())
        if id_album == "":
            raise RuntimeError("Please, Insert a id")

        status, album = self.album_repository.get_album_by_id(id_album)
        if status:
            print("::: Your Album selected is :::")
            print(f"Album id {album["id"]}")
            print(f"Album Name {album["name"]}")
            print(f"Album Name {album["artist_id"]}")
            print("::::::::::::::")
        else:
            print(f"An error has happened: {album}")
            
    def get_album_by_artist_id(self):
        id_artist = input("Insert your artist ID: ").strip()
        if id_artist == "":
            raise RuntimeError("Insert a valid id")
        status, albums = self.album_repository.get_album_by_artist(int(id_artist))
        
        print("::: Your Album selected is :::")
        if status and len(albums) == 0:
            print()
            print("There are no records.")    
        elif status:
            for album in albums:
                print()
                print(f"Album ID: {album["album_id"]}")
                print(f"Album Name: {album["album_name"]}")
                print(f"Artist Name: {album["artist_name"]}")
                print(f"Artist Age: {album["artist_age"]}")
                print("::::::::::::::")
        else:
            print(f"There are no Albums with the id: {id_artist}")