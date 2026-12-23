
from database import engine


def load_to_postgres(df, table_name):

    with engine.begin() as connection:

        df.to_sql(
            name=table_name,
            con=connection,
            if_exists="replace",
            index=False
        )

    print(f"Data loaded into {table_name} successfully.")
