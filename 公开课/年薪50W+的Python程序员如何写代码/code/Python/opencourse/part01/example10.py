import logging
import random
import time

import requests
from bs4 import BeautifulSoup

logger = logging.getLogger(__name__)

for page in range(10):
    try:
        resp = requests.get(
            url=f'https://movie.douban.com/top250?start={25 * page}',
            headers={'User-Agent': 'BaiduSpider'}
        )
        resp.raise_for_status()
    except requests.RequestException as err:
        logger.error('请求第%d页失败: %s', page + 1, err)
        continue
    soup = BeautifulSoup(resp.text, "lxml")
    for elem in soup.select('a > span.title:nth-child(1)'):
        print(elem.text)
    time.sleep(random.random() * 5)
