import requests
import re
from bs4 import BeautifulSoup

# Function to scrape emails from a given URL

def scrape_emails(url):
    # Set a user-agent header to simulate a request from a web browser
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'
    }
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()  # Raise an error for bad responses

        # Use BeautifulSoup to parse the HTML
        soup = BeautifulSoup(response.text, 'html.parser')
        # Regex pattern for extracting emails
        email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        emails = re.findall(email_pattern, soup.get_text())
        return set(emails)  # Return unique emails
    except requests.exceptions.RequestException as e:
        print(f'Error fetching {url}: {e}')  # Error handling
        return set()


# Example usage
if __name__ == '__main__':
    url_input = input('Enter the URL to scrape emails from: ')
    extracted_emails = scrape_emails(url_input)
    if extracted_emails:
        print('Extracted emails:', extracted_emails)
    else:
        print('No emails found or an error occurred.');