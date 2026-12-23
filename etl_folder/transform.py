
import pandas as pd


def transform_products(product_df):

    df = product_df.copy()

    # 1. Remove duplicate products
    df = df.drop_duplicates(subset=["id"])

    # 2. Handle missing values
    df = df.dropna(subset=["id", "title", "price", "category"])

    # 3. Convert price into numeric format
    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df = df.dropna(subset=["price"])

    # 4. Clean text columns
    df["title"] = df["title"].str.strip()
    df["category"] = df["category"].str.strip()

    # 5. Flatten nested rating dictionary
    rating_df = pd.json_normalize(df["rating"])

    # 6. Rename rating columns
    rating_df = rating_df.rename(columns={
        "rate": "rating_rate",
        "count": "rating_count"
    })

    # 7. Remove original nested rating column
    df = df.drop(columns=["rating"])

    # 8. Combine original and flattened data
    df = pd.concat([
        df.reset_index(drop=True),
        rating_df.reset_index(drop=True)
    ], axis=1)

    print(f"Products transformed: {len(df)} records")

    return df


def transform_users(user_df):

    df = user_df.copy()

    # 1. Remove duplicate users
    df = df.drop_duplicates(subset=["id"])

    # 2. Handle missing values
    df = df.dropna(subset=["id", "username", "email"])

    # 3. Clean text columns
    df["username"] = df["username"].str.strip()
    df["email"] = df["email"].str.strip().str.lower()

    # 4. Flatten nested name dictionary
    name_df = pd.json_normalize(df["name"])

    name_df = name_df.rename(columns={
        "firstname": "first_name",
        "lastname": "last_name"
    })

    # 5. Flatten nested address dictionary
    address_df = pd.json_normalize(df["address"])

    address_df = address_df.rename(columns={
        "geolocation.lat": "latitude",
        "geolocation.long": "longitude"
    })

    # 6. Remove original nested columns
    df = df.drop(columns=["name", "address", "password"])

    # 7. Combine original data with flattened name and address
    df = pd.concat([
        df.reset_index(drop=True),
        name_df.reset_index(drop=True),
        address_df.reset_index(drop=True)
    ], axis=1)

    print(f"Users transformed: {len(df)} records")

    return df
