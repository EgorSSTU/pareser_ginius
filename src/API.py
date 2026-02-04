import requests
import time

def _get_artist_songs_page(artist_id, page=1):

    url = f"https://genius.com/api/artists/{artist_id}/songs?page={page}&sort=popularity"
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code != 200:
            return []
        return response.json()["response"]["songs"]
    except:
        return []


def get_all_artist_song_urls(artist_id):

    print(f"🔍 Загружаю список песен артиста ID={artist_id}...")

    page = 1
    all_songs = []

    while True:
        songs = _get_artist_songs_page(artist_id, page)
        if not songs:
            break

        all_songs.extend(songs)
        print(f"   Страница {page}: +{len(songs)} песен (всего: {len(all_songs)})")
        page += 1
        time.sleep(2)

    song_urls = [song["url"].strip() for song in all_songs if song.get("url")]

    print(f" Найдено {len(song_urls)} песен\n")
    return song_urls