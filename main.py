import requests
import lxml
from bs4 import BeautifulSoup
from fake_headers import Headers

# Задать список ключевых слов
KEYWORDS = ['дизайн', 'фото', 'web', 'python']
# Страничка для парсинга
url = 'https://habr.com/ru/articles/'
# Задать фейковые заголовки
headers = Headers(
    browser='chrome',
    os='mac',
    headers=True
).generate()
# Скачать страницу при помощи requests
response = requests.get(url, headers=headers)
# Проверить валидность полученного ответа
if response.status_code == 200:
    # Парсить HTML при помощи Beautiful Soup
    soup = BeautifulSoup(response.text, 'lxml')
    for article in soup.find_all("article"):
        # Искать ключевые слова в статьях
        if any(word in article.text.lower() for word in KEYWORDS):
            # Запомнить заголовок статьи
            title_text = article.find("h2").find("a").span.text
            # Запомнить дату публикации
            time_text = article.find("time")["title"]
            # Запомнить ссылку на статью
            link_text = article.find("h2").find("a")["href"]
            # Вывести результат
            print(time_text + " " + title_text + " " + link_text)