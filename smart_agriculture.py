import mysql.connector
#Database Connection
con = mysql.connector.connect(
    host="localhost",
    port=3307,
    user="root",
    password="2511",
    database="SmartAgriculture"
)
print("MySQL Connected Successfully")
cur=con.cursor()
#CREATE-Insert Record
cur.execute(
    "INSERT INTO SensorData VALUES(7,18.5,NOW())"
)
con.commit()
print("Record Inserted Successfully")
#READ-Display Records
cur.execute("SELECT * FROM SensorData")
for row in cur.fetchall():
    print(row)
#UPDATE-Update Record
cur.execute( 
"UPDATE SensorData SET MoistureLevel=35 WHERE SensorID=1"
)
con.commit()
print("Record Updated Successfully")
#DELETE-Delete Record
cur.execute(
    "DELETE FROM SensorData WHERE SensorID=4"
)
con.commit()
print("Record Deleted Successfully")

cur.close()
con.close()


