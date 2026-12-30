import mysql.connector
import pandas as pd


def run_aggregation():
    connection = mysql.connector.connect(
        host="127.0.0.1",
        port=3306,
        user="sdv_user",
        password="testpass123",
        database="sdv_db"
    )

    cursor = None

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM customer")

        rows = cursor.fetchall()
        columns = [col[0] for col in cursor.description]

        # Generate customer CSV
        df = pd.DataFrame(rows, columns=columns)
        df.to_csv("customer.csv", index=False)

        # Read CSV and perform aggregation
        df = pd.read_csv("customer.csv")

        agg_df = df.groupby("city")["purchase_amount"].agg(
            ["sum", "min", "max", "count"]
        ).reset_index()

        # Generate aggregation CSV
        agg_df.to_csv("customer_aggregation.csv", index=False)

        return agg_df

    finally:
        if cursor:
            cursor.close()
        connection.close()


if __name__ == "__main__":
    result = run_aggregation()
    print("Aggregation Results:")
    print(result)
