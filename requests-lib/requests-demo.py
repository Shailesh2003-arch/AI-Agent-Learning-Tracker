import requests

url = f"https://api.github.com/events"

# resp = requests.get(url)
# print(resp.json())
# print(resp.headers)

# Like wise a post request where we send some to data to the API generally known as the payload in the key-value pair.



try:
    response = requests.get(url)
    print(response.status_code)
except:
    print(f"Failed fetching data from the API")
