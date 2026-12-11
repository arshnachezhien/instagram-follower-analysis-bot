
# Instagram Follower Analysis Bot

A Python automation project that uses Selenium to collect Instagram follower and following usernames and identify accounts that do not follow back.

## Features

- Opens Instagram using Selenium WebDriver.
- Collects follower and following usernames.
- Saves collected usernames into text files.
- Identifies accounts that do not follow back.
- Exports analysis results to a CSV file.

## Technologies Used

- Python
- Selenium
- Google Chrome

## Installation

1. Clone this repository.
2. Install the required packages:

   ```bash
   pip install -r requirements.txt
   ```
3. Run the Python script:

   ```bash
   python main.py
   ```

## Output

The project generates:

- `followers.txt`
- `following.txt`
- `instagram_analysis.csv`

## Important Notes

- This is an educational project created for learning Python automation.
- Instagram login may need to be completed manually.
- The project is intended for read-only analysis and does not automatically follow or unfollow accounts.
- Use responsibly and respect Instagram's terms and rate limits.
