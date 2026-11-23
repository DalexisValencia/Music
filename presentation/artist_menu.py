from artists.artist_repository import ArtistRepository
from artists.artist_actions import ArtistActions

artist_actions = ArtistActions(ArtistRepository)

def artis_menu():
    artist_id = None
    while True:
        print("\n::::: ARTIST MENU :::::")
        print("1. Return to main menu.")
        print("2. Add Artist.")
        print("3. Delete Artist.")
        print("4. List all Artist.")
        print("5. List Artist by Id.")
        print("6. Update Artist by Id")
        
        if artist_id is not None:
            print(f"7. Add album.")
            print(f"8. Add song.")
        
        option = input("\nSelect one option: ").strip()
        
        if option == "1":
            return
        
        elif option == "2":
            artist_id = artist_actions.add_new_artist()

        elif option == "3":
            artist_actions.delete()
        
        elif option == "4":
            artist_actions.get_artists()
            
        elif option == "5":
            artist_actions.get_artist_by_id()
            
        elif option == "6":
            artist_actions.update_artist()
            
        elif option == "7" and artist_id is not None:
            print("Add Album with Id related")
            
        elif option == "8" and artist_id is not None:
            print("Add Song with Id related")
            
        else:
            print("invalid option")