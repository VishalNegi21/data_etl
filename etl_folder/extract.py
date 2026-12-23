import pandas as pd
import requests

BASE_URL = "https://fakestoreapi.com"

def extract_products():
    url = f"{BASE_URL}/products"
    response = requests.get(url)
    response.raise_for_status()  # Raise an error for bad responses

    data = response.json()
    print(data[0])  # Print the first record for debugging
    product_df = pd.DataFrame(data)

    return product_df

def extract_users():
    url = f"{BASE_URL}/users"
    response = requests.get(url)
    response.raise_for_status()  # Raise an error for bad responses

    data = response.json()
    print(data[0])  # Print the first record for debugging
    user_df = pd.DataFrame(data)

    return user_df


extract_products()
extract_users()

