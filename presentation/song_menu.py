from songs.song_repository import SongRepository
from songs.songs_actions import SongActions

actions = SongActions(SongRepository)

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
            actions.add_new_song()

        elif option == "3":
            actions.delete_song()
            
        elif option == "4":
            actions.get_songs()
        
        elif option == "5":
            actions.get_song_by_id()
        
        elif option == "6":
            actions.get_songs_by_artist()
            
        else:
            print("invalid option")