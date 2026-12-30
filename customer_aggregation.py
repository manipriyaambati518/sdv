import mysql.connector
import pandas as pd
import boto3

# MySQL connection
'''connection = mysql.connector.connect(
    host="mysql-db",
    port=3306,
    user="sdv_user",
    password="root123",
    database="sdv_db"
)'''
connection = mysql.connector.connect(
    host="127.0.0.1",
    port=3306,
    user="sdv_user",
    password="testpass123",
    database="sdv_db"
)

try:
    # Fetch customer data
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM customer")

    rows = cursor.fetchall()
    columns = [col[0] for col in cursor.description]

    df = pd.DataFrame(rows, columns=columns)

    # Create customer CSV
    df.to_csv("customer.csv", index=False)
    print("customer.csv created successfully")

    # Read CSV
    df = pd.read_csv("customer.csv")

    # Perform aggregation
    agg_df = df.groupby("city")["purchase_amount"].agg(
        ["sum", "min", "max", "count"]
    ).reset_index()

    # Save aggregation result
    agg_df.to_csv("customer_aggregation.csv", index=False)

    print("\nAggregation Results:")
    print(agg_df)

    '''# Upload aggregation CSV to AWS S3
    s3 = boto3.client("s3")
    bucket_name = "sdm-stage-bucket"
    s3_key = "03312026070345-0/srcmodel/customer_aggregation.csv"


    s3.upload_file(
        "customer_aggregation.csv",
        bucket_name,
        s3_key
    )

    print("\nAggregation CSV uploaded to S3 successfully")
    print(f"S3 Path: s3://{bucket_name}/customer_aggregation.csv")'''

finally:
    cursor.close()
    connection.close()
