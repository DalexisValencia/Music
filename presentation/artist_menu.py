from artists.artist_repository import ArtistRepository
from artists.artist_actions import ArtistActions

artist_actions = ArtistActions(ArtistRepository)

def artis_menu():
    artist_id = None
    related_text = "relate to artist {artist_id}" if artist_id != None else ""
    while True:
        print("\n::::: ARTIST MENU :::::")
        print("1. Return to main menu.")
        print("2. Add Artist.")
        print(f"3. Add album. {related_text}")
        print(f"4. Add song. {related_text}")
        
        option = input("\nSelect one option: ").strip()
        
        if option == "1":
            return
        
        elif option == "2":
            # artist_id = artist_actions.add_new_artist()
            print("jejeje")

        elif option == "3":
            # add_new_album(artist_id)
            print("other")
            
        elif option == "4":
            print("Show song menu")
            
        else:
            print("invalid option")