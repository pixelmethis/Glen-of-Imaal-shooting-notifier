import requests
from bs4 import BeautifulSoup
from datetime import datetime

URL = "https://www.military.ie/en/public-information/road-closures/glen-of-imaal-walking-route-closures/"

def fetch_glen_dates():
    resp = requests.get(URL, timeout=10)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")

    # Find the section that contains the walking area closures list
    dates_section = None
    for h3 in soup.find_all("h3"):
        if "WALKING AREA CLOSURES" in h3.get_text().upper():
            dates_section = h3
            break

    if not dates_section:
        return []

    # Dates are in <li> elements after that heading
    dates = []
    ul = dates_section.find_next("ul")
    if not ul:
        return []

    for li in ul.find_all("li"):
        text = li.get_text(strip=True)
        if not text:
            continue
        dates.append(text)

    return dates

if __name__ == "__main__":
    dates = fetch_glen_dates()
    print("Glen of Imaal live firing / closure dates:")
    for d in dates:
        print(" -", d)
