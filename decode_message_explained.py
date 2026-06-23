# This script reads a published Google Doc that lists characters and their
# (x, y) positions, then prints those characters on a grid so they form a
# picture of some uppercase letters (the "secret message").
#
# We use two external libraries:
#   - requests: to download the web page (the published Google Doc).
#   - BeautifulSoup (bs4): to read the HTML and pull values out of the table.

import requests
from bs4 import BeautifulSoup


def print_secret_message(url):
    # 1) Download the document. requests.get(url) fetches the page and
    #    .text gives us the raw HTML of that page as a string.
    html = requests.get(url).text

    # 2) Hand the HTML to BeautifulSoup so we can search through it easily
    #    instead of dealing with the raw text ourselves.
    soup = BeautifulSoup(html, "html.parser")

    # 3) Walk through every table row (<tr>) in the document and collect the
    #    data we care about into a list of (x, character, y) tuples.
    points = []
    for row in soup.find_all("tr"):
        # Each cell is a <td>. get_text() returns just the text inside the
        # cell, and strip() removes any extra spaces or newlines around it.
        cells = [c.get_text().strip() for c in row.find_all("td")]

        # A real data row always has exactly 3 cells (x, character, y) and its
        # first cell is a number. The header row ("x-coordinate", ...) is not
        # a number, so this check lets us skip the header and anything odd.
        if len(cells) != 3 or not cells[0].isdigit():
            continue

        # The x and y values come in as text, so turn them into integers.
        # The middle cell is the character to draw and stays as text.
        x = int(cells[0])
        char = cells[1]
        y = int(cells[2])
        points.append((x, char, y))

    # 4) Work out how big the grid needs to be. The biggest x tells us the
    #    width and the biggest y tells us the height. We add 1 because the
    #    coordinates start counting at 0 (so a max x of 3 means 4 columns).
    width = max(x for x, _, _ in points) + 1
    height = max(y for _, _, y in points) + 1

    # 5) Build a grid that is completely filled with spaces to begin with.
    #    It is a list of rows, and each row is a list of single characters.
    #    Any spot we never fill in just stays a space, exactly as required.
    grid = [[" "] * width for _ in range(height)]

    # 6) Place every character at its (x, y) position. grid[y] picks the row
    #    and [x] picks the column within that row.
    for x, char, y in points:
        grid[y][x] = char

    # 7) Print the grid. The point (0, 0) is the BOTTOM-left corner, meaning y
    #    grows upward. On screen we print from the top down, so we go through
    #    the rows in reverse (highest y first) to show the picture right-side up.
    #    "".join(row) glues a row's characters into one line of text.
    for row in reversed(grid):
        print("".join(row))


# This block runs only when you execute this file directly (not when it is
# imported). It calls the function with the example document's URL.
if __name__ == "__main__":
    url = "https://docs.google.com/document/d/e/2PACX-1vTMOmshQe8YvaRXi6gEPKKlsC6UpFJSMAk4mQjLm_u1gmHdVVTaeh7nBNFBRlui0sTZ-snGwZM4DBCT/pub"
    print_secret_message(url)
