from artists.actions import artistsActions
from songs.actions import songsActions
from albums.actions import albumsActions

def main():
    print("::::: WELCOME MUSIC CLI :::::")
    print()
    print()
    print("1. Artist.")
    print("2. Songs.")
    print("3. Albums.")
    
    option = input("\nChoose one option: ").strip()

    if option == "1":
        artistsActions()
    elif option == "2":
        songsActions()
    elif option == "3":
        albumsActions()
    else:
        raise RuntimeError("Invalid option")

if __name__ == "__main__":
    main()