from songs.actions import songsActions
from albums.actions import albumsActions

def mainMenu(artist_id:int | None = None ):
    print(f"Hi!! {artist_id}")
    
    if artist_id is not None:
        print(f"Your add Adding songs and Albums to the artist {artist_id}")

    print("2. Songs.")
    print("3. Albums.")
    
    option = input("\nChoose one option: ").strip()

    if option == "2":
        songsActions()
    elif option == "3":
        albumsActions()
    else:
        raise RuntimeError("Invalid option")