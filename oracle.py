from pyspark.sql import SparkSession
spark = SparkSession.builder \
    .appName("Oracle_Connection") \
    .config("spark.jars", "/sdv-run/smart-data-validator/accenturesmartdatavalidator/dependentjars/oracle/ojdbc11.jar") \
    .getOrCreate()
 
oracle_url = "jdbc:oracle:thin:@//3.227.185.66:1521/cdb1"
oracle_properties = {
    "user": "TPCH",
    "password": "TPCH",
    "driver": "oracle.jdbc.driver.OracleDriver"
}
 
df = spark.read \
    .format("jdbc") \
    .option("url", oracle_url) \
    .option("dbtable", "(select * from TPCH.nation FETCH FIRST 5 ROWS ONLY)") \
    .option("user", oracle_properties["user"]) \
    .option("password", oracle_properties["password"]) \
    .option("driver", oracle_properties["driver"]) \
    .load()
 
df.show()
