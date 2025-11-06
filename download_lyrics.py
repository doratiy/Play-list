import os
import requests
from bs4 import BeautifulSoup


def download_song_text(folder_songs, artist_names, lyrics_url,title):
    path = f"{folder_songs}\{artist_names}\lyrics"
    os.makedirs(path, exist_ok=True)
    response = requests.get(lyrics_url)
    bs = BeautifulSoup(response.text, 'html.parser')
    lyrics = bs.find("div", {"data-lyrics-container": "true"})
    if lyrics is not None:
        with open(os.path.join(path, f"{title}.txt"), 'w', encoding="utf-8") as file:
            file.write(lyrics.get_text(separator='\n'))
