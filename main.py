from selenium import webdriver
import time
from selenium.webdriver.common.by import By
import os
from urllib.parse import urlparse

SIMILAR_ACCOUNT = "https://www.instagram.com/"
USERNAME = "MAILID"
PASSWORD = "PASSWORD"

class InstaFollower:
    import os

    def __init__(self):
        chrome_options = webdriver.ChromeOptions()

        # Save Chrome session and login cookies
        profile_path = os.path.expanduser("~/selenium-instagram-profile")
        chrome_options.add_argument(f"--user-data-dir={profile_path}")

        chrome_options.add_experimental_option("detach", True)

        self.driver = webdriver.Chrome(options=chrome_options)

    def login(self):
        self.driver.get("https://www.instagram.com/")
        time.sleep(5)

        print("Instagram opened!")

    pass

    def find_followers(self):
        self.driver.get(SIMILAR_ACCOUNT)
        time.sleep(5)

        input("Click Followers, wait for the popup, then press Enter here...")

        links = self.driver.find_elements(By.XPATH, "//a")

        followers = set()

        excluded = {
            "lawofattractionlive",
            "arshchezz",
            "reels",
            "explore",
            "direct",
            "locations",
            "privacy",
            "terms",
            "tagged",
            "reposts",
            "popular",
            "followers",
            "following"
        }

        # Find the followers popup
        dialogs = self.driver.find_elements(
            By.CSS_SELECTOR, 'div[role="dialog"]'
        )

        print("Popups found:", len(dialogs))

        for dialog in dialogs:
            links = dialog.find_elements(By.TAG_NAME, "a")

            for link in links:
                href = link.get_attribute("href")

                if not href:
                    continue

                parsed = urlparse(href)

                # Accept only Instagram profile links
                if parsed.hostname != "www.instagram.com":
                    continue

                parts = parsed.path.strip("/").split("/")

                # A profile URL should have exactly one path segment
                if len(parts) != 1:
                    continue

                username = parts[0]

                if username.lower() not in excluded:
                    followers.add(username)

        print("\nActual profile links found:")

        for username in sorted(followers):
            print(username)

        print("Total:", len(followers))

        with open("followers.txt", "w") as file:
            for username in sorted(followers):
                file.write(username + "\n")

        print("Usernames saved to followers.txt")

    def find_following(self):
        self.driver.get(SIMILAR_ACCOUNT)
        time.sleep(5)

        input("Click Following, wait for the popup, then press Enter here...")
        excluded = {
            "lawofattractionlive",
            "arshchezz",
            "reels",
            "explore",
            "direct",
            "locations",
            "privacy",
            "terms",
            "tagged",
            "reposts",
            "popular",
            "followers",
            "following"
        }

        following = set()

        dialogs = self.driver.find_elements(
            By.CSS_SELECTOR, 'div[role="dialog"]'
        )

        print("Popups found:", len(dialogs))

        for dialog in dialogs:
            links = dialog.find_elements(By.TAG_NAME, "a")

            for link in links:
                href = link.get_attribute("href")

                if not href:
                    continue

                parsed = urlparse(href)

                if parsed.hostname != "www.instagram.com":
                    continue

                parts = parsed.path.strip("/").split("/")

                if len(parts) != 1:
                    continue

                username = parts[0]

                if username.lower() not in excluded:
                    following.add(username)

        with open("following.txt", "w") as file:
            for username in sorted(following):
                file.write(username + "\n")

        print("Following usernames saved!")
        print("Total following collected:", len(following))

    def follow(self):
        all_buttons = self.driver.find_elements(
            By.CSS_SELECTOR, 'div[role="dialog"] button'
        )

        print("\nChecking buttons in followers popup:")

        for button in all_buttons:
            button_text = button.text.strip()

            if button_text in ["Follow", "Following", "Requested"]:
                print("Detected:", button_text)

        print("Button checking completed!")


bot = InstaFollower()
bot.login()
bot.find_following()
# Read followers
with open("followers.txt", "r") as file:
    followers = set(file.read().splitlines())

with open("following.txt", "r") as file:
    following = set(file.read().splitlines())

not_following_back = following - followers

print("\nAccounts that don't follow back:")

for username in sorted(not_following_back):
    print(username)

print("\nTotal:", len(not_following_back))
import csv

with open("instagram_analysis.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Username", "Status"])

    for username in sorted(not_following_back):
        writer.writerow([username, "Does not follow back"])

print("CSV report created: instagram_analysis.csv")