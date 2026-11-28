import sqlite3

connection = sqlite3.connect("FruitBasket2.sl3", timeout=5)
cur = connection.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS Fruits (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, color TEXT);")
cur.execute("DELETE FROM Fruits;")
cur.execute("INSERT INTO Fruits (name, color) VALUES ('Яблуко', 'Червоне');")
cur.execute("INSERT INTO Fruits (name, color) VALUES ('Банан', 'Жовтий');")
cur.execute("INSERT INTO Fruits (name, color) VALUES ('Апельсин', 'Помаранчевий');")
cur.execute("UPDATE Fruits SET color = 'Зелене' WHERE name = 'Яблуко';")
connection.commit()
cur.execute("SELECT id, name, color FROM Fruits WHERE color = 'Жовтий';")
res_yellow = cur.fetchall()
print("Жовті фрукти:", res_yellow)
cur.execute("SELECT id, name, color FROM Fruits;")
res_all = cur.fetchall()

print("Усі фрукти:", res_all)
connection.close()