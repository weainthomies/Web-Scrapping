import requests
from bs4 import BeautifulSoup

keywords = ['дизайн', 'фото', 'web', 'python']
URL = 'https://habr.com/ru/articles/'
HEADERS = {
    'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36(KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36'
}

def articles_with_keywords(url, keywords):
    """
    Парсит страницу со статьями и возвращает список статей, содержащих ключевые слова.
    """
    try:
        response = requests.get(url, headers=HEADERS)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')
        articles_block = soup.select_one('div.tm-articles-list')
        articles_list = articles_block.select('article.tm-articles-list__item')
        parsed_data = []

        for article in articles_list:
            date_tag = article.find('time')
            date = date_tag.get('datetime', '') if date_tag else 'Дата не указана'
            date_display = date.split('T')[0] if 'T' in date else date
            title_tag = article.select_one('a.tm-title__link')
            if not title_tag:
                continue

            span =  title_tag.select_one('span')
            title = span.get_text(strip=True).lower()
            href = title_tag.get('href', '')
            full_url = url.rstrip('/') + href if href.startswith('/') else href

            preview_tag = article.select_one('div.article-formatted-body')
            preview_text = preview_tag.get_text(strip=True).lower() if preview_tag else ''

            if any(keyword in title or keyword in preview_text for keyword in keywords):
                original_title = title_tag.get_text(strip=True)
                parsed_data.append(f"{date_display} – {original_title} – {full_url}")

        return parsed_data

    except requests.RequestException as e:
        print(f"Ошибка при запросе к {url}: {e}")
        return []
    except Exception as e:
        print(f"Произошла ошибка при парсинге: {e}")
        return []

if __name__ == '__main__':
    result = articles_with_keywords(URL, keywords)
    if result:
        print("\nНайденные статьи:")
        for item in result:
            print(item)
    else:
        print("Подходящие статьи не найдены.")
