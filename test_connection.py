#!/usr/bin/env python3
"""
Test MySQL connection to MAMP
"""

import pymysql
from config import Config

def test_connection():
    try:
        print("Testing MAMP MySQL connection...")
        print(f"Host: {Config.MYSQL_HOST}")
        print(f"Port: {Config.MYSQL_PORT}")
        print(f"User: {Config.MYSQL_USER}")
        print(f"Password: {'*' * len(Config.MYSQL_PASSWORD) if Config.MYSQL_PASSWORD else '(empty)'}")
        
        connection = pymysql.connect(
            host=Config.MYSQL_HOST,
            port=int(Config.MYSQL_PORT),
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD
        )
        
        print("✅ Connection successful!")
        
        with connection.cursor() as cursor:
            cursor.execute("SHOW DATABASES")
            databases = cursor.fetchall()
            print(f"Available databases: {[db[0] for db in databases]}")
        
        connection.close()
        return True
        
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        print("\n🔧 Troubleshooting steps:")
        print("1. Make sure MAMP is running")
        print("2. Check that both Apache and MySQL have green lights in MAMP")
        print("3. Verify MySQL port is 8889 in MAMP preferences")
        print("4. Try accessing phpMyAdmin at http://localhost:8888/phpMyAdmin/")
        return False

if __name__ == '__main__':
    test_connection()
