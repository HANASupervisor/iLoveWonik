import requests
from urllib.request import urlopen
from bs4 import BeautifulSoup

url = 'https://forecast.weather.gov/MapClick.php?lat=37.7772&lon=-122.4168'

response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')
li_tags = soup.find_all('li', {'class': 'forecast-tombstone'})
print(li_tags)


# p_tags = soup.find_all('p', {'class': 'short-desc'})


# temperature_low_tags = soup.find_all('p', {'class': 'temp temp-low'})
# temperature_high_tags = soup.find_all('p', {'class': 'temp temp-high'})
# # 번갈아하면서 합침
# temperature_list = []
# for idx in range(max(len(temperature_low_tags), len(temperature_low_tags))):
#     if len(temperature_low_tags) > idx:
#         temperature_list.append(temperature_low_tags[idx])
#     if len(temperature_high_tags) > idx:
#         temperature_list.append(temperature_high_tags[idx])

# #     
# img_tags = soup.find_all('img')

# for li_idx in range(len(li_tags)):
#     period = li_tags[li_idx].find('p')
#     short_desc = p_tags[li_idx].text
#     print(f'[Period]: {period.text}')
#     print(f'[Short desc]: {p_tags[li_idx].text}')
#     print(f'[Temperature]: {temperature_list[li_idx].text}')
#     print(f'[Image desc]: {img_tags[li_idx+5]['alt']}')
#     # print(temperature)
