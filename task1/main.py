import re

import psycopg2
import json


def ruby_to_json(ruby_str):
    ruby_str = re.sub(r':(\w+)', r'"\1"', ruby_str)
    ruby_str = ruby_str.replace("=>", ":")
    return json.loads(ruby_str)


def read_from_file(filename):
    with open(filename, 'r') as f:
        return f.read()


EURO = 1.2

conn = psycopg2.connect(
    database="internship_data",
    user='postgres',
    password='1',
    host='localhost',
    port='5432'
)

cursor = conn.cursor()

data_str = read_from_file('task1_d.json')
data_json = ruby_to_json(data_str)
row_str = ''
for index, item in enumerate(data_json, start=1):
    _id = item.get('id')
    title = item.get('title').replace("'", "''")
    author = item.get('author').replace("'", "''")
    genre = item.get('genre').replace("'", "''")
    publisher = item.get('publisher').replace("'", "''")
    year = item.get('year')
    if _id == 10710862295239027728:
        pass

    price = item.get('price')
    if price.startswith('$'):
        price = float(price[1:])
    else:
        price = float(price[1:]) * EURO
    add_comma = ',' if index < len(data_json) else ''
    row_str += f"""('{_id}', '{title}', '{author}', '{genre}',' {publisher}', {year}, {price} ){add_comma}"""

sql1 = f'''insert into task1(id, title, author, genre, publisher, year, price)
          values {row_str}'''
cursor.execute(sql1)


conn.commit()
conn.close()
