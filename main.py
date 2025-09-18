from urllib.parse import urlencode
from bs4 import BeautifulSoup
import requests
import sqlite3
from urllib.parse import urlparse, urlunparse
import re
import sys

url = "https://www.linkedin.com/jobs/search"
posisi = "devops"
filecv = "cv.txt"
with open(filecv, "r", encoding="utf-8") as f:
    isi_file = f.read()
content_cv = isi_file

#+TODO: Collect list of geoId
param = {
        "trk": "guest_homepage-basic_guest_nav_menu_job",
        "keywords": posisi,
        "position": "1",
        "locationlead": "Indonesia",
        "geoId": 102478259
        }

search_url = f"{url}?{urlencode(param)}"
print(search_url)
array_pekerjaan = []

conn = sqlite3.connect("loker.db")
cur = conn.cursor()
cur.execute("""
CREATE TABLE IF NOT EXISTS lowongan (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    posisi TEXT,
    link TEXT UNIQUE,
    deskripsi TEXT
)
""")
conn.commit()

email_pattern = r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+'

#+DONE: Scraping data link dan Deskripsi
response = requests.get(search_url)
if response.status_code == 200:
    content = response.text  # as string
    # content = response.content  # as raw bytes
    #print(content)
    soup = BeautifulSoup(content, "html.parser")
    links = soup.find_all(class_="base-card__full-link")
    for link in links:
        link_deskripsi = link.get('href')
        print(link_deskripsi)
#        print(link_deskripsi)
        response_detail = requests.get(link_deskripsi)
        print(link_deskripsi)
        content_detail = response_detail.text
        soup2 = BeautifulSoup(content_detail, "html.parser")
        deskripsi = soup2.find_all(class_="description__text")
        print(deskripsi)
        if(len(deskripsi) > 0):
            deskripsi_pekerjaan = deskripsi[0].get_text(strip=True)
            link_deskripsi = urlunparse(urlparse(link_deskripsi)._replace(query=""))
            #print(link_deskripsi)
            array_pekerjaan.append({"link": link_deskripsi, "deskripsi": deskripsi_pekerjaan, "posisi": posisi})
            #print(array_pekerjaan)
            emails = re.findall(email_pattern, deskripsi_pekerjaan)
            print(emails)
            try:
                cur.execute(
                    "INSERT INTO lowongan (posisi, link, deskripsi) VALUES (?, ?, ?)",
                    (posisi, link_deskripsi, deskripsi_pekerjaan)
                )
                conn.commit()
                print(posisi)
                print(link_deskripsi)
                print("insert complete..")
            except sqlite3.IntegrityError:
                print(f"Link sudah ada, skip: {link_deskripsi}")
else:
    print(f"Failed to fetch URL, status code: {response.status_code}")

#+DONE: Simpan ke dalam database sqlite aja cukup dah kayaknya, isikan posisi, link, dan deskripsi, unik nya di link biar ngga duplikat

#+DONE: Scrape yang ada kontak email nya

#+TODO: Ambil data txt (yang berisi CV existing ke dalam variable)

#+TODO: Append array data txt yang berisi CV dan Deskripsi Pekerjaan

#+TODO: Coba generate cover letter berdasarkan array berisi data CV dan deskripsi pekerjaan

#+TODO: Coba generate CV based on array berisi data CV dan deskripsi pekerjaan

#+TODO: Konversi Cover Letter dan CV ke PDF (Python PDF)
