import pymysql

conn = pymysql.connect(
    host="localhost",
    user="root",
    password="1234",
    database="test1"
    # charset= "utf8mb4",
    # cursorclass=pymysql.cursors.DictCursor, 
)


cursor=conn.cursor()

# sql= """
# CREATE TABLE IF NOT EXISTS users (
# id INT AUTO_INCREMENT PRIMARY KEY,
# name VARCHAR(100) NOT NULL,
# age INT,
# email VARCHAR(100) UNIQUE
# )
# """

# sql="""INSERT INTO users (name, age, email) VALUES 
# ('Alice', 25,'alice2@example.com');"""

# sql="drop table users"

sql="DELETE FROM users WHERE id = 5"

cursor.execute(sql)
conn.commit()
print("생성완료")

conn.close()
