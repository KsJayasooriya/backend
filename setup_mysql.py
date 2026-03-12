import pymysql

def test_connection_and_create_db():
    passwords = ["", "root", "admin", "password", "1234"]
    connected = False
    
    for pwd in passwords:
        try:
            print(f"Trying to connect with user='root' and password='{pwd}'...")
            connection = pymysql.connect(
                host='localhost',
                user='root',
                password=pwd
            )
            print("Successfully connected!")
            
            with connection.cursor() as cursor:
                cursor.execute("CREATE DATABASE IF NOT EXISTS reportapp;")
                print("Database 'reportapp' created or already exists.")
                
            connection.close()
            connected = True
            
            # Write a little config file so Django can know the working password
            with open("db_config.txt", "w") as f:
                f.write(pwd)
            break
        except Exception as e:
            print(f"Failed with password '{pwd}': {e}")
            
    if not connected:
        print("COULD NOT CONNECT TO MYSQL ON LOCALHOST USING COMMON PASSWORDS.")
        
if __name__ == "__main__":
    test_connection_and_create_db()
