class ArtistActions():
    def __init__(self, artist_repository):
       self.artist_repository = artist_repository

    def add_new_artist(self):
        artist_name = input("Insert your artist's name: ").strip()
        if artist_name == "":
            raise RuntimeError("Your artist's name is mandatory")
        
        artist_age = input("Insert your artist's age : ").strip()
        if artist_age == "":
            raise RuntimeError("Your artist's age is mandatory")
        
        artist_country = input("Insert your artit's country: ").strip()
        if artist_country == "":
            raise RuntimeError("Your artist's country is mandatory")

        status, artist = self.artist_repository.create(
            name=artist_name,
            age=artist_age,
            country=artist_country
        )
        
        if status == False:
            raise RuntimeError(f"An error has happened adding your Artist")
        else:
            print()
            print()
            print(
                f"Your Album {artist["artist_name"]} has been created successfully with id {artist["artist_id"]}!"
            )
            print()
            return artist["artist_id"]
            
    def get_artists(self):
        status, artists = self.artist_repository.get_artists()
        if status == False:
            raise RuntimeError(
                f"An error has happened adding your Album"
            )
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
    
    def get_artist_by_id(self):
        id_artist = input("Insert your artist's ID: ").strip()
        if id_artist == "":
            raise RuntimeError("ID not provided")
        status, artist = self.artist_repository.get_artist_by_id(id_artist)
        
        if status:
            print("::: Your Artist selected is :::")
            print(f"ID: {artist["id"]}")
            print(f"Name: {artist["name"]}")
            print(f"Age: {artist["age"]}")
            print(f"Country: {artist["country"]}")
            print(":::::")
        else:
            print(f"An error has happened: {artist}")
    
    def delete(self):
        artist_id = input("Insert your artist's ID: ").strip()
        if id == "":
            raise RuntimeError("ID not provided")
        status, artist = self.artist_repository.delete(int(artist_id))
        
        print(f"Your record has beed deleted")
            
    def update_artist(self):
        id_artist = input("Insert artist's Id: ").strip()
        artist_new_name = input("New Artist name: ")
        artist_new_age = input("New Artist age: ")
        artist_new_country = input("New Artist country: ")
        
        status, message = self.artist_repository.update_artist(
            artist_id=id_artist,
            new_name=artist_new_name,
            new_age=artist_new_age,
            new_country=artist_new_country
        )
        
        print(f"Your action is: {message}")
             