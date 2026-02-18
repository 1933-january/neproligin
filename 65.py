import sqlite3

conn = sqlite3.connect('example.db')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS Students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER,
        grade INTEGER,
        city TEXT 
    )
''')

students = [
    ('Иван', 18, 5, 'Москва'),
    ('Ольга', 19, 4, 'Казань'),
    ('Сергей', 20, 5, 'Самара'),
    ('Мария', 18, 3, 'Омск'),
    ('Анна', 21, 4, 'Тула'),
    ('Павел', 22, 5, 'Пермь'),
    ('Юлия', 20, 3, 'Томск'),
    ('Андрей', 19, 4, 'Сочи'),
    ('Виктор', 18, 5, 'Уфа'),
    ('Светлана', 21, 4, 'Воронеж')
]
cursor.executemany('INSERT INTO Students (name, age, grade, city) VALUES (?, ?, ?, ?)', students)

print("=" * 70)
print("📋 ПОЛНЫЙ СПИСОК СТУДЕНТОВ")
print("=" * 70)
cursor.execute('SELECT id, name, age, grade, city FROM Students')
rows = cursor.fetchall()
print(f"{'ID':<5} {'Имя':<15} {'Возраст':<10} {'Оценка':<8} {'Город':<15}")
print("-" * 70)
for row in rows:
    print(f"{row[0]:<5} {row[1]:<15} {row[2]:<10} {row[3]:<8} {row[4]:<15}")

print("\n" + "=" * 70)
print("⭐ СТУДЕНТЫ С ОЦЕНКОЙ 5")
print("=" * 70)
cursor.execute('SELECT id, name, age, grade, city FROM Students WHERE grade = 5')
rows = cursor.fetchall()
print(f"{'ID':<5} {'Имя':<15} {'Возраст':<10} {'Оценка':<8} {'Город':<15}")
print("-" * 70)
for row in rows:
    print(f"{row[0]:<5} {row[1]:<15} {row[2]:<10} {row[3]:<8} {row[4]:<15}")

print("\n" + "=" * 70)
print("⭐⭐ СТУДЕНТЫ С ОЦЕНКОЙ 4")
print("=" * 70)
cursor.execute('SELECT id, name, age, grade, city FROM Students WHERE grade = 4')
rows = cursor.fetchall()
print(f"{'ID':<5} {'Имя':<15} {'Возраст':<10} {'Оценка':<8} {'Город':<15}")
print("-" * 70)
for row in rows:
    print(f"{row[0]:<5} {row[1]:<15} {row[2]:<10} {row[3]:<8} {row[4]:<15}")

print("\n" + "=" * 70)
print("⭐⭐⭐ СТУДЕНТЫ С ОЦЕНКОЙ 3")
print("=" * 70)
cursor.execute('SELECT id, name, age, grade, city FROM Students WHERE grade = 3')
rows = cursor.fetchall()
print(f"{'ID':<5} {'Имя':<15} {'Возраст':<10} {'Оценка':<8} {'Город':<15}")
print("-" * 70)
for row in rows:
    print(f"{row[0]:<5} {row[1]:<15} {row[2]:<10} {row[3]:<8} {row[4]:<15}")

print("\n" + "=" * 70)
print("🏙️ СТУДЕНТЫ ИЗ МОСКВЫ")
print("=" * 70)
cursor.execute('SELECT id, name, age, grade, city FROM Students WHERE city = "Москва"')
rows = cursor.fetchall()
print(f"{'ID':<5} {'Имя':<15} {'Возраст':<10} {'Оценка':<8} {'Город':<15}")
print("-" * 70)
for row in rows:
    print(f"{row[0]:<5} {row[1]:<15} {row[2]:<10} {row[3]:<8} {row[4]:<15}")

print("\n" + "=" * 70)
print("📊 СТАТИСТИКА")
print("=" * 70)
cursor.execute('SELECT grade, COUNT(*) FROM Students GROUP BY grade ORDER BY grade DESC')
stats = cursor.fetchall()
for grade, count in stats:
    print(f"Оценка {grade}: {count} студент(ов)")

conn.commit()
conn.close()
print("\n✅ Данные сохранены в 'example.db'")