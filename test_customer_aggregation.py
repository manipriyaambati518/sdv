import pandas as pd
from unittest.mock import patch, MagicMock
from customer_aggregation import run_aggregation


# Mock customer records
mock_data = [
    (1, "Rahul", "Hyderabad", 28, 15000),
    (2, "Sneha", "Hyderabad", 27, 25000),
    (3, "Priya", "Bangalore", 25, 22000)
]

columns = [
    "customer_id",
    "customer_name",
    "city",
    "age",
    "purchase_amount"
]


def setup_mock_mysql(mock_connect):
    connection = MagicMock()
    cursor = MagicMock()

    mock_connect.return_value = connection
    connection.cursor.return_value = cursor

    cursor.fetchall.return_value = mock_data
    cursor.description = [(col,) for col in columns]


# TC01: MySQL extraction and CSV generation
def test_mysql_to_csv(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    with patch("customer_aggregation.mysql.connector.connect") as mock_connect:
        setup_mock_mysql(mock_connect)

        run_aggregation()

        df = pd.read_csv("customer.csv")

        assert len(df) == 3
        assert list(df.columns) == columns
        assert df["customer_name"].tolist() == [
            "Rahul", "Sneha", "Priya"
        ]

        mock_connect.assert_called_once()


# TC02: SUM, MIN, MAX, COUNT validation
def test_aggregation(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    with patch("customer_aggregation.mysql.connector.connect") as mock_connect:
        setup_mock_mysql(mock_connect)

        run_aggregation()

        df = pd.read_csv("customer_aggregation.csv")

        hyderabad = df[df["city"] == "Hyderabad"].iloc[0]

        assert hyderabad["sum"] == 40000
        assert hyderabad["min"] == 15000
        assert hyderabad["max"] == 25000
        assert hyderabad["count"] == 2
