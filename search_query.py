import os
from dotenv import load_dotenv
from  find_song import get_songs
import  argparse


def main():
    load_dotenv(".env")
    api_key = os.environ["API_KEY"]
    folder_songs = "songs"
    if not os.path.isdir(folder_songs):
        os.mkdir(folder_songs)
    parser = argparse.ArgumentParser(description="музыкальный плейлист")
    parser.add_argument("-n", "--name", default=None, help="Введите название песни, которое необходимо найти", required=False)
    parser.add_argument("-s", "--search", default="Diddy", help="Введите поисковой запрос", required=False)
    args = parser.parse_args()
    name_song = args.name
    search_song = args.search
    get_songs(api_key, folder_songs, name_song, search_song)


if __name__ == '__main__':
    main()
