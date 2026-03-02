# Romance as a Brand: A Data Analysis of LoveShackFancy

Exploring how romantic design elements appear across LoveShackFancy’s product catalog using Python, SQL, and web scraping.

A small data project exploring how LoveShackFancy embeds romantic design elements into its products, not just its marketing.

Using Python, SQL, and web scraping, I collected product data from the brand’s website and analyzed how often romantic motifs appear across the collection.

This project blends fashion analysis + data science.

![Motif Chart](motif_counts.png)


## Project Question

Many brands lean into romantic aesthetics during Valentine’s season, but LoveShackFancy feels romantic year-round.

This project asks:

Is romance just part of their branding, or is it embedded into their products?

## Methodology

### 1. Web Scraping

A Python script was used to scrape product data from the LoveShackFancy website.

Extracted fields:

- Product name

- Product URL

Libraries used:

- requests

- BeautifulSoup

### 2. Data Storage

The scraped data was stored in a SQLite database.
`CREATE TABLE products (
    name TEXT,
    url TEXT
);`

### 3. Defining Romantic Motifs

To quantify “romantic style,” a list of motifs associated with feminine and romantic fashion was created.

Examples:

- lace

- ruffles

- floral

- chiffon

- bows

These were stored in a separate table.
`
CREATE TABLE motifs (
    motif TEXT
);
`
### 4. Motif Detection

SQL was used to detect when motifs appeared in product names.

`
SELECT p.name, m.motif
FROM products p
JOIN motifs m
ON LOWER(p.name) LIKE '%' || m.motif || '%';
`
This allowed a single product to match multiple motifs.

Example:

Floral Chiffon Lace Skirt → floral, chiffon, lace

### 5. Aggregating the Results

Counts of each motif were stored in a new table.
`
CREATE TABLE motif_counts (
    motif TEXT,
    count INTEGER
);
`
This allowed the data to be visualized and analyzed.

## Visualization

A Python script generates a bar chart showing how frequently each romantic motif appears across the collection.

This helps illustrate how design elements reinforce the brand’s identity.

Example insights:

- Florals appear frequently across the catalog

- Lace is a recurring design detail

- Bows and chiffon appear consistently

## Tech Stack

- Python

- BeautifulSoup

- Requests

- SQLite

- SQL

- Matplotlib

## Key Takeaway

This project shows that LoveShackFancy’s romantic identity goes beyond marketing visuals.

The data suggests romantic design elements appear repeatedly across the collection, reinforcing the brand’s aesthetic at the product level.

## Future Improvements

- Scrape multiple seasons of products

- Expand motif definitions

- Analyze descriptions instead of just product names

- Compare with other brands

