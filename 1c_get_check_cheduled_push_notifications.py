from datetime import datetime
from urllib.request import urlopen

now = datetime.now()
day = now.strftime('%d')
weekDay = now.strftime('%w')

key = f'F2H7kuG{day}{weekDay}'

url = f'http://192.168.0.233/1c_coffee_api/hs/mobile/app/check_sheduled_push_notifications?key={key}'
 
response = urlopen(url)
print(response.read().decode('utf-8'))