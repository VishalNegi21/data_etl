from etl_folder.extract import extract_products, extract_users
from etl_folder.transform import transform_products, transform_users
from etl_folder.load import load_to_postgres

def run_etl():
    print("Starting ETL process...")
    # Extract
    print("Extracting data...")
    product_df = extract_products()
    user_df = extract_users()

    # Transform
    print("Transforming data...")
    transformed_product_df = transform_products(product_df)
    transformed_user_df = transform_users(user_df)

    # Load
    print("Loading data into PostgreSQL...")
    load_to_postgres(transformed_product_df, "products")
    load_to_postgres(transformed_user_df, "users")

    print("ETL process completed successfully.")

if __name__ == "__main__":
    run_etl()