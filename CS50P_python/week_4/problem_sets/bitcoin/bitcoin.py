import json
import requests
import sys


# API: https://rest.coincap.io/v3/assets/bitcoin?apiKey=7f83956da185abef746d2557558bde7e8e380282909ae28c3bf2501afa8b9b81


def main():
    if len(sys.argv) != 2:
        print("Missing command-line argument")
        sys.exit()
    try:
        quantity = float(sys.argv[1])
    except ValueError:
        print("Command-line argument is not a number")
        sys.exit()

    try:
        response = requests.get("https://rest.coincap.io/v3/assets/bitcoin?apiKey=7f83956da185abef746d2557558bde7e8e380282909ae28c3bf2501afa8b9b81")
        data = response.json()["data"]
        price_per_quant = float(data["priceUsd"][:10])
    except (requests.RequestException, ValueError, KeyError):
        print("API request error")
        sys.exit()
    
    price = round(price_per_quant * quantity, 4)

    print(f"${price:,}")
                        



    return



if __name__ == "__main__":
    main()
