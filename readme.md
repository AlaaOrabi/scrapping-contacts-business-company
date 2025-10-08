# 🕌 Saudi Business Directory Scraper

This project scrapes company data — including **contact person**, **phone**, **email**, and **website** — from [SaudiAYP.com](https://www.saudiayp.com), specifically from the **General Business** category (and others if needed).

---

## 🚀 Features
- Scrapes company name and profile URL from category pages  
- Visits each company detail page to extract:
  - 👤 Contact person or manager name  
  - 📞 Phone number  
  - 📧 Email address  
  - 🌐 Website link  
- Saves all data to an Excel file (`saudi_business_people.xlsx`)  
- Supports multi-page crawling  
- Includes polite request delays to avoid blocking  

---

## 🧰 Requirements

- Python 3.8+
- The following Python packages:

```bash
pip install requests beautifulsoup4 lxml pandas openpyxl
