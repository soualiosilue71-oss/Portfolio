from bs4 import BeautifulSoup
import requests
import os
import pandas as pd


os.chdir("U:/Documents/SAE2_06 satelite/SATELITE")

urls = ["https://www.n2yo.com/satellites/?c=32",
        "https://www.n2yo.com/satellites/?c=8",
        "https://www.n2yo.com/satellites/?c=6",
        "https://www.n2yo.com/satellites/?c=48",
        "https://www.n2yo.com/satellites/?c=49",
        "https://www.n2yo.com/satellites/?c=26"]

id_military = []

base_url = "https://www.n2yo.com"


for url in urls:
    while url:

        soup = BeautifulSoup(requests.get(url).text, "html.parser")


        for row in soup.select("tr")[3:]:
            tds = row.find_all("td")
            if len(tds) >= 2:
                id_military.append(tds[1].text.strip())


        next_page = soup.find("a", string="Next »")
        if next_page:
            url = base_url + next_page['href']
        else:
            url = None


nombre_id = len(id_military)
print(f"Nombre d'ID militaires :",nombre_id)


id_df = pd.DataFrame(id_military, columns=["NORAD ID"])
print(id_df.head())
print(id_military)

id_df.to_csv("U:/Documents/SAE2_06 satelite/SATELITE/observation.csv", index=False, encoding='UTF-8')
