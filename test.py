import requests

r = requests.get('www.naver.com')

from bs4 import BeautifulSoup

soup = BeautifulSoup(r.text, 'lxml')

print(soup.find('daum').text)