import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

base_url = "https://www.saudiayp.com/category/general_business"
companies = []

# Loop through pages (each page has ~10–20 companies)
for page in range(1, 1101):  # change 6 → 1000 to go through all pages
    print(f"Scraping page {page}...")
    url = f"{base_url}/{page}" if page > 1 else base_url
    response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
    if response.status_code != 200:
        print(f"❌ Skipping page {page} (status {response.status_code})")
        continue

    soup = BeautifulSoup(response.text, "lxml")
    listings = soup.select("div.company.with_img")

    for company in listings:
        name_tag = company.select_one("h3 a")
        name = name_tag.text.strip() if name_tag else None
        link = "https://www.saudiayp.com" + name_tag["href"] if name_tag else None

        address_tag = company.select_one(".address")
        address = address_tag.text.strip() if address_tag else None

        phone_tag = company.select_one(".fa-phone + span")
        phone = phone_tag.text.strip() if phone_tag else None

        email_present = "E-mail" in company.text
        website_present = "Website" in company.text

        city = None
       # if address:
        #    parts = address.split(",")
          #  for part in parts:
               # if part.strip().lower() in ["riyadh", "jeddah", "dammam", "khobar", "makkah"]:
               #     city = part.strip()
               #     break

        companies.append({
            "Name": name,
            "City": city,
            "Address": address,
            "Phone": phone,
            "Email (link?)": email_present,
            "Website (link?)": website_present,
            "Profile URL": link
        })

    time.sleep(1)  # delay to avoid blocking

# Save to Excel
df = pd.DataFrame(companies)
df.to_excel("saudi_business_list.xlsx", index=False)
print(f"✅ Saved {len(df)} companies to saudi_business_list.xlsx")
