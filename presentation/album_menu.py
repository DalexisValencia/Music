from albums.album_repository import AlbumRepository
from albums.album_actions import AlbumActions

album_actions = AlbumActions(AlbumRepository)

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
            album_actions.add_new_album()

        elif option == "3":
            album_actions.delete_album()
            
        elif option == "4":
            album_actions.get_albums()
        
        elif option == "5":
            album_actions.get_album_by_id()
        
        elif option == "6":
            album_actions.get_album_by_artist_id()
            
        else:
            print("invalid option")