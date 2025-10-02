import requests
from bs4 import BeautifulSoup
import pandas as pd
from time import time

# url = 'https://liderstroyinstrument.ru/catalog/instrument-dlya-montazha-kabelnykh-styazhek/'

#main parser
def parser(url):
    data_site = {
        'name_product': [],
        'cost_after': [],
        'cost_before': [],
        'url_product': [],
    }
    response = requests.get(url=url)
    soup = BeautifulSoup(response.text, 'lxml')
    products = soup.find_all('div', class_='card-product')
    for product in products:
        name_product = product.find('span').text
        url_product = product.find('a', class_='card-product__title').get('href')
        cost_split = []
        try:
            cost_product = product.find('div', class_='card-product__price card-product__price_new').text.split('р')
            for i in cost_product:
                    cost_split.append(i.strip())

            i, j, _ = cost_split

            cost_after = int(i.replace(' ', ''))
            cost_before = int(j.replace(' ', ''))
        except AttributeError:
            cost_product = product.find('div', class_='card-product__price').text.split('р')
            for i in cost_product:
                cost_split.append(i.strip())
            i, _ = cost_split

            cost_after = int(i.replace(' ', ''))
            cost_before = None

        data_site['name_product'].append(name_product)
        data_site['cost_after'].append(cost_after)
        data_site['cost_before'].append(cost_before)
        data_site['url_product'].append(url_product)

    return data_site

def check_for_need(response_data):
    try:
        for data_check in response_data:
            check = data_check.find('div', class_='col-lg-3 col-md-4 col-sm-5').text
    except AttributeError:
            return 1
    else:
        return 0


full_urls_dict = []
def parser_for_url(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'lxml')
    response_data = soup.find_all('li', class_='catalog__item')
    if check_for_need(response_data) == 1:
        for data in response_data:
            url_data = 'https://liderstroyinstrument.ru' + data.find('a', class_='catalog__link').get('href')
            name_data = data.find('img', class_='catalog__img').get('alt')
            parser_for_url(url_data)
    elif check_for_need(response_data) == 0:
        full_urls_dict.append(url)

#write in csv
def data_output(file_name, data):
    df = pd.DataFrame(data)
    df.to_csv(file_name + '.csv')

if __name__ == '__main__':
    data = parser_for_url('https://liderstroyinstrument.ru/')
    print(full_urls_dict)
    # data_output('adad', data)
    # urls = parser_for_url('https://liderstroyinstrument.ru/')
    # all_urls = {}
    # for _, i in urls.items(): #Get all required url
    #     data = parser_for_url(i)
    #     for name, url in data.items():
    #         all_urls[name] = url
    #
    # for file_name, url in all_urls.items():
    #     data = parser(url)
    #     data_output(file_name, data)