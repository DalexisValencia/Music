from artists.artist_repository import ArtistRepository
from artists.artist_actions import ArtistActions
from albums.album_actions import AlbumActions
from albums.album_repository import AlbumRepository
from songs.song_repository import SongRepository
from songs.song_actions import SongActions

artist_actions = ArtistActions(ArtistRepository)

def artis_menu():
    artist_id = None
    album_actions= None
    song_actions = None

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
            if album_actions is None:
                album_actions = AlbumActions(AlbumRepository)
            
                album_actions.add_new_album(
                    id_artist=int(artist_id)
                )
            
        elif option == "8" and artist_id is not None:
            if song_actions is None:
                song_actions = SongActions(SongRepository)
                
                song_actions.add_new_song(
                    id_artist=int(artist_id)
                )
            
        else:
            print("invalid option")