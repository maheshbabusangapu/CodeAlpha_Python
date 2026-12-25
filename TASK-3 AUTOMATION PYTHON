import os
import re
import shutil

import requests  # pip install requests beautifulsoup4
from bs4 import BeautifulSoup


def move_jpg_files(source, destination):
    """Move all .jpg files from source folder to a new folder."""
    os.makedirs(destination, exist_ok=True)
    count = 0
    for file in os.listdir(source):
        if file.lower().endswith(".jpg"):
            shutil.move(os.path.join(source, file), os.path.join(destination, file))
            count += 1
    print(f"Moved {count} .jpg file(s) to '{destination}'")


def extract_emails(input_file, output_file):
    """Extract all email addresses from a .txt file."""
    with open(input_file, "r", encoding="utf-8") as f:
        text = f.read()
    emails = sorted(set(re.findall(r"[\w.+-]+@[\w-]+\.[\w.-]+", text)))
    with open(output_file, "w") as f:
        f.write("\n".join(emails))
    print(f"Saved {len(emails)} email(s) to '{output_file}'")


def scrape_title(url, output_file):
    """Scrape the title of a webpage and save it."""
    response = requests.get(url, timeout=10)
    soup = BeautifulSoup(response.text, "html.parser")
    title = soup.title.string.strip() if soup.title else "No title found"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(title)
    print("Title saved:", title)


if __name__ == "__main__":
    print("1. Move .jpg files\n2. Extract emails\n3. Scrape webpage title")
    choice = input("Choose (1/2/3): ")
    if choice == "1":
        move_jpg_files(input("Source folder: "), input("New folder: "))
    elif choice == "2":
        extract_emails(input("Input .txt file: "), "emails.txt")
    elif choice == "3":
        scrape_title(input("URL (https://...): "), "title.txt")
    else:
        print("Invalid choice.")
