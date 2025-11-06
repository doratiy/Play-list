import requests
from download_lyrics import download_song_text
from download_picture import download_song_image


def get_songs(api_key, folder_songs, name_song, search_song):
    url = f"https://api.genius.com/search"
    header = {
        'Authorization': f'Bearer {api_key}'
    }
    data = {
        'q': search_song
    }
    response = requests.get(headers=header, data=data, url=url)
    response.raise_for_status()
    for element in response.json()["response"]["hits"]:
        title =  element['result']["full_title"]
        artist_names = element['result']["artist_names"]
        api_path = element['result']["api_path"]
        lyrics_url =  f"https://genius.com{api_path}"
        image = element['result']["header_image_thumbnail_url"]
        date = element["result"]["release_date_for_display"]
        if name_song is None or title == name_song:
            download_song_image(image, artist_names, folder_songs, title)
            download_song_text(folder_songs, artist_names, lyrics_url, title)
            print(f"Название: {title}\nМузыкант: {artist_names}\nСсылка на текст {lyrics_url}\nСсылка на изображение {image}\nДата выхода {date}\n")
