## Description

This script is a simple web scraper, designed as a foundational "Reconnaissance" (Recon) tool. It connects to a target URL, fetches the entire HTML content, and then parses it to extract and display the human-readable *text* of every link (`<a>` tag) found on the page.

This project demonstrates the combined use of the `requests` library (for HTTP communication) and the `BeautifulSoup4` library (for HTML parsing).

## A Note on My Learning Process (Protocol v3.0)

This project marks a significant step in my development path. While my earlier projects (1-17) were built with heavy AI assistance to accelerate my learning (Protocol v2.0), this is the first project where I have **written the code entirely myself.**

I am now operating under "Protocol v3.0": The AI (my "Lead Engineer") provides the 'technical specs' (the problem) and the 'blueprint' (the required libraries), and I (the 'Developer') build the solution from scratch and debug it.

## Features

* **HTTP Requests:** Uses the `requests` library to fetch the target URL.
* **Anti-Bot Evasion:** Includes a `User-Agent` header in the request to mimic a real web browser and avoid simple `403 Forbidden` errors.
* **HTML Parsing:** Uses `BeautifulSoup4` with the `lxml` parser to efficiently navigate the HTML structure (DOM).
* **Robust Error Handling:** The entire network operation is wrapped in a `try...except` block to gracefully handle `HTTPError`, `ConnectionError`, `Timeout`, and other exceptions.
* **Data Extraction:** Specifically targets all `<a>` (anchor) tags and extracts their `.text` content.
* **Clean Output:** Uses `termcolor` to provide a clean, color-coded summary of the results.

## How to Use

1.  **Prerequisites:** This tool requires several libraries.
    ```bash
    pip install requests beautifulsoup4 lxml termcolor
    ```

2.  **Run the Script:** The target URL (`http://testphp.vulnweb.com`) is currently hard-coded in the `if __name__ == "__main__":` block.
    ```bash
    python scraper.py
    ```

## Example Usage and Output

---Simple Web Scraper started--- [+] Found 20 links on http://testphp.vulnweb.com:

Acunetix Web Vulnerability Scanner home categories artists disclaimer your cart guestbook AJAX Demo Browse categories Browse artists Your cart Signup Your profile Our guestbook AJAX Demo Security art PHP scanner PHP vuln help Fractal Explorer About Us Privacy Policy Contact Us Shop HTTP Parameter Pollution ---Scraping finished---


## Disclaimer

⚠️ **FOR EDUCATIONAL AND AUTHORIZED USE ONLY.** ⚠️

This tool is a proof-of-concept. It should **NEVER** be used on any website or system without explicit, written permission from the owner. The default target `http://testphp.vulnweb.com` is a well-known, intentionally vulnerable website provided for the sole purpose of testing security tools.