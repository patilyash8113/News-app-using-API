
import requests

# Infinite loop so the program keeps running
while True:

    # Ask the user what type of news they want
    # The user input will be stored in the variable "query"
    query = input("What type of news are you interested in today?: ")

    # Your API key from NewsAPI
    # This key allows your program to access the API
    api = "7dd9a83cae3046aab7156675376ffc5b"

    # Creating the API request URL using f-string
    # {query} will be replaced with the user input
    # {api} will be replaced with the API key
    url = f"https://newsapi.org/v2/everything?q={query}&from=2026-02-11&sortBy=publishedAt&apiKey={api}"

    # Print the URL so we can see what request is being sent
    print(url)

    # Send a GET request to the API server using requests library
    r = requests.get(url)

    # Convert the API response (JSON format) into a Python dictionary
    data = r.json()

    # Extract the "articles" list from the dictionary
    # This contains all news articles returned by the API
    articles = data["articles"]

    # Loop through all articles using enumerate
    # enumerate gives both index number and article data
    for index, article in enumerate(articles):

        # Print article number, title of the news, and its URL
        # index+1 is used because index starts from 0
        print(index + 1, article["title"], article["url"])

        # Print a separator line between articles
        print("\n**************************************\n")
