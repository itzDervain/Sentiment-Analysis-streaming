#   Import
import json
import time
import requests as req
import uuid

#   From ... import ...
from datetime import date
from kafka import KafkaProducer as kpr

#   Créez le producer pour Kafka
producer = kpr(bootstrap_servers='localhost:9092', value_serializer=lambda v: json.dumps(v).encode('utf-8'))

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'application/json'
}
url = 'https://movie-stream-api-bidi.onrender.com/comments/new'

def getFromApi() :
    results = req.get(url, headers=headers)
    if not results.ok :
        print('Une erreur s\'est produite')
    
    datas = results.json()['comments']
    nextIn = results.json()['next_comment_in']
    listPost = []

    for data in datas:
        idPost = uuid.uuid4().hex
        movie = data['movie']
        comment = data['comment']
        feeling = data['sentiment']
        datePost = date.fromtimestamp(data['timestamp']).strftime('%Y-%m-%d')
        listPost.append({
            'id': idPost,
            'movieName': movie,
            'comments': comment,
            'feelings': feeling,
            'datePost': datePost
        })
    
    return listPost, nextIn

mySet = set()
while True:
    toAdd, period = getFromApi()
    for info in toAdd:
        if info['id'] not in mySet:
            mySet.add(info['id'])
            producer.send('MovieStream', info)
    producer.flush()
    print(f'Ajout effectué, pause pour {period}s')
    time.sleep(period)