'''Helper functions for SQL, connecting and performing queries'''
from getpass import getpass

import pandas as pd
from sqlalchemy import URL, Engine, create_engine, text


def connect_to_database():
    '''Connects to AdventureWorks2025'''

    # Fyll i anslutningsuppgifterna. Skriv eventuell port separat från servernamnet.
    server = r"localhost"
    port = None                  # None eller publicerad port som heltal, utan citattecken
    auth = "windows"             # "windows" för Windowsinloggning, "sql" normalt för Docker
    username = ""                # Fylls bara i för SQL-inloggning
    database = "AdventureWorks2025"
    driver = "ODBC Driver 18 for SQL Server"
    trust_local_certificate = True  # True endast för egen lokal server med självsignerat certifikat

    # Färdig anslutningskod. Lösenord matas in dolt vid SQL-inloggning.
    auth = auth.strip().lower()
    if not server.strip():
        raise ValueError("Fyll i servernamnet ovan.")
    options = {
        "driver": driver,
        "Encrypt": "yes",
        "TrustServerCertificate": "yes" if trust_local_certificate is True else "no",
    }
    credentials = {}
    if auth == "windows":
        options["Trusted_Connection"] = "yes"
    elif auth == "sql":
        if not username.strip():
            raise ValueError("Fyll i SQL-användarnamnet ovan.")
        credentials = {"username": username.strip(), "password": getpass("SQL-lösenord ")}
    else:
        raise ValueError('Välj auth = "windows" eller auth = "sql".')

    engine = create_engine(URL.create(
        "mssql+pyodbc", host=server.strip(), port=port, database=database,
        query=options, **credentials
    ))
    del credentials

    with engine.connect() as connection:
        print("Ansluten till databasen", connection.execute(text("SELECT DB_NAME()")).scalar_one())

    return engine

def query(sql_query: str, engine: Engine) -> pd.DataFrame:
    '''Performs a sql query and returns a dataframe'''
    with engine.connect() as connection:
        return pd.read_sql(sql_query, connection)
