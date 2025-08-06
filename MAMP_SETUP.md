# MAMP Setup Guide for Expense Tracker

## 🎯 Quick MAMP Setup Instructions

### 1. Start MAMP
1. Open MAMP application
2. Click "Start Servers" to start Apache and MySQL
3. Verify that both Apache and MySQL show green lights

### 2. Access phpMyAdmin (Optional - for database management)
1. Click "WebStart" in MAMP or go to: `http://localhost:8888/phpMyAdmin/`
2. Login with:
   - **Username:** `root`
   - **Password:** ``

### 3. Default MAMP Settings (Already configured in the app)
- **MySQL Host:** `localhost`
- **MySQL Port:** `8889`
- **MySQL Username:** `root`
- **MySQL Password:** ``
- **Apache Port:** `8888` (not needed for our Flask app)

### 4. Initialize the Database
```bash
# Make sure you're in the expense_tracker directory
cd /Users/macbook/Documents/expense_tracker

# Activate virtual environment
source venv/bin/activate

# Initialize database (this will create the database and tables)
python init_db.py
```

### 5. Run the Flask Application
```bash
# Make sure virtual environment is activated
source venv/bin/activate

# Run the application
python app.py
```

The application will be available at: `http://localhost:5000`

### 6. Troubleshooting

#### If you get "Connection refused" error:
1. Make sure MAMP servers are running (green lights)
2. Check that MySQL port in MAMP preferences is set to `8889`
3. Verify MySQL is running on the correct port:
   ```bash
   # Test MySQL connection
   mysql -h localhost -P 8889 -u root -p
   # Password: root
   ```

#### If you've changed MAMP settings:
1. Update `config.py` with your custom settings, OR
2. Set environment variables:
   ```bash
   export MYSQL_PORT=your_custom_port
   export MYSQL_PASSWORD=your_custom_password
   ```

#### To check MAMP MySQL status:
```bash
# Check if MySQL is running on port 8889
netstat -an | grep 8889
```

### 7. Database Management via phpMyAdmin
- Access: `http://localhost:8888/phpMyAdmin/`
- View the `expense_tracker` database
- Browse tables: `transaction`
- Run SQL queries if needed

### 8. Stopping the Application
1. Stop Flask app: `Ctrl+C` in terminal
2. Stop MAMP servers: Click "Stop Servers" in MAMP

---

**Note:** The application is already configured to work with MAMP's default settings. Just start MAMP, run the init script, and you're ready to go! 🚀
