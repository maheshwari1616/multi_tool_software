import time
import pandas as pd
import requests
from bs4 import BeautifulSoup
Kk = input("Enter the URL :")
req = requests.get(Kk)
soup = BeautifulSoup(req.content, "html.parser")
print(soup.prettify())
file = open('data.txt','w')
file.write = soup.prettify()
file.close()
time.sleep(200)