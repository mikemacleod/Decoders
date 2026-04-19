import requests
import csv
import io

def print_unicode_grid(url):
    response = requests.get(url)
    if response.status_code != 200:
        print(f"❌ HTTP Error {response.status_code}")
        return

    rows = list(csv.reader(io.StringIO(response.text)))

    x_col, y_col, char_col = 0, 1, 2

    data = []
    max_x, max_y = 0, 0

    for row in rows[1:]:
        try:
            x    = int(row[x_col].strip())
            y    = int(row[y_col].strip())
            char = row[char_col].strip()
            data.append((x, y, char))
            max_x = max(max_x, x)
            max_y = max(max_y, y)
        except (ValueError, IndexError):
            continue

    grid = [[' ' for _ in range(max_x + 1)] for _ in range(max_y + 1)]
    for x, y, char in data:
        grid[y][x] = char

    for row_idx in range(max_y, -1, -1):
        print("".join(grid[row_idx]))

url = "https://docs.google.com/spreadsheets/d/e/2PACX-1vSurSQva-GFFPuzorPWkXz6uLoHuAVIdT5MTVtZFg1vL4jT6Nt0UJl2H_wH0YwBQlAdW-2dt8ewWkCw/pub?output=csv"
print_unicode_grid(url)
