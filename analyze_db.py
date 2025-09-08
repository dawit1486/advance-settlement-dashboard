import pyodbc

def analyze_database():
    """
    Connects to the GFCHRMS database on ITC\SQLEXPRESS using Windows Authentication
    and lists all the tables.
    """
    try:
        # Connection string
        conn_str = (
            r'DRIVER={ODBC Driver 11 for SQL Server};'
            r'SERVER=ITC\SQLEXPRESS;'
            r'DATABASE=GFCHRMS;'
            r'Trusted_Connection=yes;'
        )

        # Establish connection
        print("Connecting to the database...")
        cnxn = pyodbc.connect(conn_str)
        print("Connection successful.")
        
        cursor = cnxn.cursor()

        # Query to get all views in the database
        query = """
            SELECT TABLE_NAME
            FROM INFORMATION_SCHEMA.VIEWS
            ORDER BY TABLE_NAME;
        """

        print("\nFetching all views in the database...")
        cursor.execute(query)

        rows = cursor.fetchall()

        if rows:
            print("\nAvailable Views:")
            print("-"*30)
            for row in rows:
                print(row[0])
        else:
            print("\nNo views found in the database.")

    except pyodbc.Error as ex:
        sqlstate = ex.args[0]
        print(f"Database connection error: {sqlstate}")
        print(ex)
        print("\nPlease ensure:")
        print("1. The server 'ITC\\SQLEXPRESS' is correct and running.")
        print("2. The database 'GFCHRMS' exists.")
        print("3. You have the necessary permissions to access the database.")
        print("4. 'ODBC Driver 17 for SQL Server' is installed.")

    finally:
        # Clean up
        if 'cursor' in locals() and cursor:
            cursor.close()
        if 'cnxn' in locals() and cnxn:
            cnxn.close()
            print("\nConnection closed.")

if __name__ == "__main__":
    analyze_database()
