import requests
from bs4 import BeautifulSoup
from fake_useragent import UserAgent
import os

def sanitize_filename(filename):
    invalid_chars = '<>:"/\\|?*'
    for char in invalid_chars:
        filename = filename.replace(char, '_')
    return filename.strip()

def get_song_title_from_url(url):

    filename = url.split('/')[-1]

    if filename.endswith('-lyrics'):
        filename = filename[:-7]
    return filename

def parser_song(url, output_dir='data/output'):

    ua = UserAgent()
    headers = {
        "User-Agent": ua.random,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8"
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code != 200:
            return f" Ошибка: статус {response.status_code}"

        soup = BeautifulSoup(response.text, "html.parser")
        lyrics_containers = soup.select("div[data-lyrics-container='true']")

        if not lyrics_containers:
            return "Контейнеры с текстом не найдены"

        all_lyrics_parts = []
        for container in lyrics_containers:
            text = container.get_text(separator="\n", strip=True)
            lines = text.split("\n")

            # Обрезка "Read More"
            read_more_index = next((i for i, line in enumerate(lines) if "Read More" in line), -1)
            lyrics_lines = lines[read_more_index + 1:] if read_more_index != -1 else lines

            if lyrics_lines:
                all_lyrics_parts.append("\n".join(lyrics_lines))

        lyrics_text = "\n\n".join(all_lyrics_parts)

        os.makedirs(output_dir, exist_ok=True)

        filename = get_song_title_from_url(url)
        filename = sanitize_filename(filename)
        filepath = os.path.join(output_dir, f"{filename}.txt")

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(lyrics_text)

        return filepath


    except Exception as e:
        return f" Ошибка: {str(e)}"