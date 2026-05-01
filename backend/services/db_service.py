import mysql.connector
import os

def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv('MYSQL_HOST', 'localhost'),
        user=os.getenv('MYSQL_USER', 'root'),
        password=os.getenv('MYSQL_PASSWORD', ''),
        database=os.getenv('MYSQL_DB', 'crop_db')
    )

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS recommendations (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nitrogen FLOAT,
            phosphorus FLOAT,
            potassium FLOAT,
            temperature FLOAT,
            humidity FLOAT,
            ph FLOAT,
            rainfall FLOAT,
            crop VARCHAR(50),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    cursor.close()
    conn.close()

def save_recommendation(data, crop):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO recommendations (nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall, crop)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    ''', (
        data['nitrogen'], data['phosphorus'], data['potassium'],
        data['temperature'], data['humidity'], data['ph'], data['rainfall'], crop
    ))
    conn.commit()
    cursor.close()
    conn.close()
