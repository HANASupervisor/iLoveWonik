import requests
from bs4 import BeautifulSoup


def scraping_use_find(html):
    """
    전체 페이지에서 태그별로 find_all()을 사용하여 수집
    """

    period_tags = html.find_all(
        'p',
        {'class': 'period-name'}
    )

    short_desc_tags = html.find_all(
        'p',
        {'class': 'short-desc'}
    )

    temperature_low_tags = html.find_all(
        'p',
        {'class': 'temp temp-low'}
    )

    temperature_high_tags = html.find_all(
        'p',
        {'class': 'temp temp-high'}
    )

    # 낮은 온도와 높은 온도를 번갈아 합침
    temperature_tags = []

    for idx in range(
        max(
            len(temperature_low_tags),
            len(temperature_high_tags)
        )
    ):
        if idx < len(temperature_low_tags):
            temperature_tags.append(
                temperature_low_tags[idx]
            )

        if idx < len(temperature_high_tags):
            temperature_tags.append(
                temperature_high_tags[idx]
            )

    li_tags = html.find_all(
        'li',
        {'class': 'forecast-tombstone'}
    )

    print('[find 함수 결과]')

    for idx in range(len(li_tags)):
        img_tag = li_tags[idx].find('img')

        print(f'[Period]: {period_tags[idx].text}')
        print(
            f'[Short desc]: '
            f'{short_desc_tags[idx].text}'
        )
        print(
            f'[Temperature]: '
            f'{temperature_tags[idx].text}'
        )
        print(
            f"[Image desc]: {img_tag['alt']}"
        )
        print()


def scraping_use_find_all(html):
    """
    forecast-tombstone 각각의 내부에서
    find(), find_all()을 사용하여 수집
    """

    li_tags = html.find_all(
        'li',
        {'class': 'forecast-tombstone'}
    )

    print('[find_all 함수 결과]')

    for li_tag in li_tags:
        period_tag = li_tag.find(
            'p',
            {'class': 'period-name'}
        )

        short_desc_tag = li_tag.find(
            'p',
            {'class': 'short-desc'}
        )

        temperature_tag = li_tag.find(
            'p',
            {'class': 'temp'}
        )

        img_tag = li_tag.find('img')

        print(f'[Period]: {period_tag.text}')
        print(
            f'[Short desc]: '
            f'{short_desc_tag.text}'
        )
        print(
            f'[Temperature]: '
            f'{temperature_tag.text}'
        )
        print(
            f"[Image desc]: {img_tag['alt']}"
        )
        print()


def main():
    url = (
        'https://forecast.weather.gov/'
        'MapClick.php?lat=37.7772&lon=-122.4168'
    )

    response = requests.get(url)
    response.raise_for_status()

    html = BeautifulSoup(
        response.text,
        'html.parser'
    )

    print('National Weather Service Scraping')
    print('---------------------------------')

    scraping_use_find(html)
    scraping_use_find_all(html)


if __name__ == '__main__':
    main()



import requests
from urllib.request import urlopen
from bs4 import BeautifulSoup

url = 'https://forecast.weather.gov/MapClick.php?lat=37.7772&lon=-122.4168'

response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')
li_tags = soup.find_all('li', {'class': 'forecast-tombstone'})
p_tags = soup.find_all('p', {'class': 'short-desc'})


temperature_low_tags = soup.find_all('p', {'class': 'temp temp-low'})
temperature_high_tags = soup.find_all('p', {'class': 'temp temp-high'})
# 번갈아하면서 합침
temperature_list = []
for idx in range(max(len(temperature_low_tags), len(temperature_low_tags))):
    if len(temperature_low_tags) > idx:
        temperature_list.append(temperature_low_tags[idx])
    if len(temperature_high_tags) > idx:
        temperature_list.append(temperature_high_tags[idx])

#     
img_tags = soup.find_all('img')

for li_idx in range(len(li_tags)):
    period = li_tags[li_idx].find('p')
    short_desc = p_tags[li_idx].text
    print(f'[Period]: {period.text}')
    print(f'[Short desc]: {p_tags[li_idx].text}')
    print(f'[Temperature]: {temperature_list[li_idx].text}')
    print(f'[Image desc]: {img_tags[li_idx+5]['alt']}')
    # print(temperature)
