#!/usr/bin/env python3
"""
Database initialization script for Expense Tracker
Run this script to create the database and tables
"""

from app import app, db
from flask import Flask
import pymysql
from decimal import Decimal
from config import Config

def create_database():
    """Create the database if it doesn't exist"""
    try:
        # Connect to MySQL server without specifying database
        connection = pymysql.connect(
            host=Config.MYSQL_HOST,
            port=int(Config.MYSQL_PORT),
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD
        )
        
        with connection.cursor() as cursor:
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {Config.MYSQL_DB}")
            print(f"Database '{Config.MYSQL_DB}' created successfully!")
        
        connection.close()
        
    except Exception as e:
        print(f"Error creating database: {e}")
        return False
    
    return True

def create_tables():
    """Create all tables"""
    try:
        with app.app_context():
            db.create_all()
            print("All tables created successfully!")
            return True
    except Exception as e:
        print(f"Error creating tables: {e}")
        return False

def add_sample_data():
    """Add some sample transactions"""
    from app import Transaction
    from datetime import date
    
    try:
        with app.app_context():
            # Check if we already have data
            if Transaction.query.count() > 0:
                print("Sample data already exists!")
                return True
            
            # Sample transactions
            sample_transactions = [
                Transaction(
                    date=date(2024, 1, 1),
                    bank_wallet='Cash',
                    category='Salary',
                    payment_type='credit',
                    particulars='Monthly Salary',
                    amount=Decimal('5000.00'),
                    balance=Decimal('5000.00')
                ),
                Transaction(
                    date=date(2024, 1, 2),
                    bank_wallet='Credit Card',
                    category='Food & Dining',
                    payment_type='debit',
                    particulars='Lunch at restaurant',
                    amount=Decimal('25.50'),
                    balance=Decimal('4974.50')
                ),
                Transaction(
                    date=date(2024, 1, 3),
                    bank_wallet='Bank Account',
                    category='Transportation',
                    payment_type='debit',
                    particulars='Gas for car',
                    amount=Decimal('60.00'),
                    balance=Decimal('4914.50')
                ),
                Transaction(
                    date=date(2024, 1, 4),
                    bank_wallet='Cash',
                    category='Shopping',
                    payment_type='debit',
                    particulars='Groceries',
                    amount=Decimal('120.75'),
                    balance=Decimal('4793.75')
                ),
                Transaction(
                    date=date(2024, 1, 5),
                    bank_wallet='Bank Account',
                    category='Bills & Utilities',
                    payment_type='debit',
                    particulars='Electricity bill',
                    amount=Decimal('85.00'),
                    balance=Decimal('4708.75')
                )
            ]
            
            for transaction in sample_transactions:
                db.session.add(transaction)
            
            db.session.commit()
            print("Sample data added successfully!")
            return True
            
    except Exception as e:
        print(f"Error adding sample data: {e}")
        return False

if __name__ == '__main__':
    print("Initializing Expense Tracker Database...")
    
    # Step 1: Create database
    if create_database():
        print("✓ Database creation completed")
    else:
        print("✗ Database creation failed")
        exit(1)
    
    # Step 2: Create tables
    if create_tables():
        print("✓ Table creation completed")
    else:
        print("✗ Table creation failed")
        exit(1)
    
    # Step 3: Add sample data (optional)
    response = input("Do you want to add sample data? (y/n): ").lower()
    if response == 'y':
        if add_sample_data():
            print("✓ Sample data added")
        else:
            print("✗ Sample data creation failed")
    
    print("\nDatabase initialization completed!")
    print("\nTo start the application, run:")
    print("python app.py")
