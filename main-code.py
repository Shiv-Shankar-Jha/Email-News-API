import requests

API_KEY = "f90133d956f8419983741776a1afd666"

URL = "https://newsapi.org/v2/everything?q=tesla&from=" \
"2026-05-27&sortBy=publishedAt&apiKey=" \
"f90133d956f8419983741776a1afd666"

request = requests.get(URL)

# Makes a request to the News API and prints the response text.

content = request.json()

# Gets a dictionary data type with the help of this method.
# The response is in jsaon format, so we can use that method to convert it into a dictionary.

# for article in content["articles"]:
#     print(article["title"])
#     print(article["description"])

# Access the titles and descriptions of the articles key in the dictionary and prints them out.
# This cant be send directly cause the emial should be in string format.

body = ""
for article in content["articles"]:
    body = body + article["title"] + "\n" + article["description"] + 2*"\n"

# This will turn the body variable into a string format that can be sent in an email.