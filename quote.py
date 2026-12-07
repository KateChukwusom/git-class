# quote.py
# Fetches a random quote from the ZenQuotes API and prints it.

import requests

# The web address (API endpoint) that returns a random quote.
URL = "https://zenquotes.io/api/random"

# Visit the address and wait for the reply.
response = requests.get(URL)

# The reply is JSON (structured data). This turns it into a Python list.
# ZenQuotes returns a list with one item inside it.
data = response.json()

# Take the first (and only) item from the list.
# "q" holds the quote text and "a" holds the author's name.
quote = data[0]["q"]
author = data[0]["a"]

# Show the result in the terminal.
print(f'"{quote}" - {author}')



