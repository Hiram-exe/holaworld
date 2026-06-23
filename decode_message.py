import requests
from bs4 import BeautifulSoup


def print_secret_message(url):
    # Download the published doc and parse its table.
    html = requests.get(url).text
    soup = BeautifulSoup(html, "html.parser")

    points = []
    for row in soup.find_all("tr"):
        cells = [c.get_text().strip() for c in row.find_all("td")]
        # Each data row is: x, character, y. Skip the header / anything else.
        if len(cells) != 3 or not cells[0].isdigit():
            continue
        x, char, y = int(cells[0]), cells[1], int(cells[2])
        points.append((x, char, y))

    width = max(x for x, _, _ in points) + 1
    height = max(y for _, _, y in points) + 1

    # Start with a grid full of spaces, then drop each character in place.
    grid = [[" "] * width for _ in range(height)]
    for x, char, y in points:
        grid[y][x] = char

    # (0, 0) is the bottom-left corner, so print the top row (highest y) first.
    for row in reversed(grid):
        print("".join(row))


if __name__ == "__main__":
    url = "https://docs.google.com/document/d/e/2PACX-1vTMOmshQe8YvaRXi6gEPKKlsC6UpFJSMAk4mQjLm_u1gmHdVVTaeh7nBNFBRlui0sTZ-snGwZM4DBCT/pub"
    print_secret_message(url)
