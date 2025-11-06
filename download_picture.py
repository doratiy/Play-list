import os
from sanitize_filename import sanitize
import requests


def download_song_image(image, artist_names, folder_songs,title):
    ext = os.path.splitext(image.split()[0])[1]
    path = f"{folder_songs}\{artist_names}"
    os.makedirs(path, exist_ok=True)
    path = f"{path}\images"
    os.makedirs(path, exist_ok=True)
    image = requests.get(image)
    image.raise_for_status()
    with open(os.path.join(path, f"{sanitize(title)}{ext}"), 'wb') as file:
        file.write(image.content)
