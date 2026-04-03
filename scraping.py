import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_data():
    url = "http://quotes.toscrape.com"
    print(f"Sedang mengambil data dari: {url}...")
    
    response = requests.get(url)
    
    if response.status_code == 200:
        soup = BeautifulSoup(response.text, 'html.parser')
        hasil = []

        # Mencari semua elemen kutipan
        quotes = soup.find_all('div', class_='quote')

        for q in quotes:
            teks = q.find('span', class_='text').text
            penulis = q.find('small', class_='author').text
            
            hasil.append({
                'Quote': teks,
                'Author': penulis
            })
        
        return hasil
    else:
        print("Gagal terhubung ke website.")
        return None

# Eksekusi
data_quotes = scrape_data()

if data_quotes:
    df = pd.DataFrame(data_quotes)
    
    # Simpan ke CSV
    df.to_csv('hasil_scraping.csv', index=False)
    # Simpan ke JSON
    df.to_json('hasil_scraping.json', orient='records', indent=4)
    
    print("Selesai! File 'hasil_scraping.csv' dan 'hasil_scraping.json' telah dibuat.")