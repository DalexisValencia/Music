from presentation.artist_menu import artis_menu
from presentation.song_menu import song_menu
from presentation.album_menu import album_menu

def main_menu():
    while True:
        print("::::: MAIN MENU :::::")
        print("1. Artist.")
        print("2. Songs.")
        print("3. Albums.")
        
        option = input("\nSelect one option: ").strip()
        
        if option == "1":
            artis_menu()
        elif option == "2":
            song_menu()
        elif option == "3":
            album_menu()
        else:
            raise RuntimeError("Invalid option")
        
        option = input("\nSelect one option: ").strip()