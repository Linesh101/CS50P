import requests,sys

if (len(sys.argv)!=2):
    sys.exit("Enter only 1 cla")

try:
    bitcoin=float(sys.argv[1])
except ValueError:
    sys.exit("Enter a valid value")

url = "https://rest.coincap.io/v3/assets/bitcoin?apiKey=b35d7faecfc315d238309999a4422fc0f5fa5f3f697407d2c320bfcacb18f5fa"
try:
    response=requests.get(url)
except requests.RequestException:
    sys.exit("Request failed")

data=response.json()

value=float(data["data"]["priceUsd"])
print(f"${value*bitcoin:,.4f}")


