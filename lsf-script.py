import csv
import sqlite3
import matplotlib.pyplot as plt
import requests
from bs4 import BeautifulSoup

url = "https://www.loveshackfancy.com/collections/shop-all-women"
headers = {"User-Agent": "Mozilla/5.0"}
response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")
products = soup.find_all("product-item")
data = []

for p in products:
    name_tag = p.find("a", class_="product-item-meta__title")
    if name_tag:
        name = name_tag.get_text(strip=True)
        link = "https://www.loveshackfancy.com" + name_tag["href"]
        data.append((name, link))

with open("products.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Name", "URL"])
    writer.writerows(data)

print(f"Saved {len(data)} products to products.csv")

motifs = [
    "lace",
    "ruffle",
    "toile",
    "puff",
    "floral",
    "pastel",
    "sweetheart",
    "silk",
    "pointelle",
    "bow",
    "eyelet",
    "pink",
    "chiffon"
]

conn = sqlite3.connect("products.db")
c = conn.cursor()

# Create products table
c.execute("DROP TABLE IF EXISTS products")
c.execute("""
CREATE TABLE products (
    name TEXT,
    url TEXT
)
""")
c.executemany("INSERT INTO products (name, url) VALUES (?, ?)", data)

# Create motifs table
c.execute("DROP TABLE IF EXISTS motifs")
c.execute("""
CREATE TABLE motifs (
    motif TEXT
)
""")
for motif in motifs:
    c.execute("INSERT INTO motifs (motif) VALUES (?)", (motif,))

conn.commit()

# Count motifs in product names 
c.execute("SELECT name FROM products")
product_names = c.fetchall()

c.execute("SELECT motif FROM motifs")
motif_list = [row[0] for row in c.fetchall()]

motif_counts = {motif: 0 for motif in motif_list}

for (name,) in product_names:
    name_lower = name.lower()
    for motif in motif_list:
        if motif.lower() in name_lower:
            motif_counts[motif] += 1

# Create motif_counts table 
c.execute("DROP TABLE IF EXISTS motif_counts")
c.execute("""
CREATE TABLE motif_counts (
    motif TEXT,
    count INTEGER
)
""")

for motif, count in motif_counts.items():
    c.execute("INSERT INTO motif_counts (motif, count) VALUES (?, ?)", (motif, count))

conn.commit()
conn.close()

# Print results
print("\nRomantic motif counts table generated")


# Generate a graph for motifs
conn = sqlite3.connect("products.db")
c = conn.cursor()
c.execute("SELECT motif, count FROM motif_counts")
rows = c.fetchall()
conn.close()

motifs, counts = zip(*rows)

plt.bar(motifs, counts, color='pink')
plt.title("Romantic Motifs in LoveShack Fancy Products")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.tight_layout()  # prevents labels from being cut off
plt.savefig("motif_counts.png")  # saves to current folder
plt.show()