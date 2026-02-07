from API import get_all_artist_song_urls
from parser_song import parser_song
import time

# C:/Users/Egor2005/PycharmProjects/pareser_ginius/src/data/output/* - Путь к песням
# Slava KPSS 993773

def main():
    artist_id = 626435

    song_urls = get_all_artist_song_urls(artist_id)

    for i, url in enumerate(song_urls, 1):
        print(f"[{i}/{len(song_urls)}] Парсинг: {url}")
        lyrics = parser_song(url)
        print(f"✅ {len(lyrics)} символов извлечено\n")
        time.sleep(2)




if __name__ == "__main__":
    main()