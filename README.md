# Personal Expense Tracker

A comprehensive Flask web application for tracking personal expenses, income, and generating detailed financial reports.

## Features

### 🏠 Dashboard
- Monthly income, expense, and debt summaries
- Current running balance display
- Interactive charts showing monthly trends
- Top spending category analysis
- Recent transactions overview
- Category-wise expense breakdown with pie charts

### 💰 Transaction Management
- Add new transactions with detailed information
- Edit existing transactions
- Delete transactions with confirmation
- Track date, bank/wallet, category, payment type, particulars, amount, and running balance
- Automatic balance calculation

### 🔍 Advanced Filtering & Search
- Search transactions by particulars
- Filter by category, payment type, and date range
- Pagination for large transaction lists
- Real-time filtering

### 📊 Monthly Reports
- Comprehensive monthly financial reports
- Category-wise expense breakdown
- Visual charts and graphs
- Excel report download functionality
- Net savings calculation

### 💾 Running Balance System
**What is Running Balance?**
The running balance is your account balance after each transaction, calculated automatically:
- **Credit (Income)**: Adds to your balance (salary, freelance, gifts, etc.)
- **Debit (Expense)**: Subtracts from your balance (food, transportation, bills, etc.)  
- **Debt**: Subtracts from your balance (money you owe to others)

Example:
- Starting balance: $1000
- Income +$500 → New balance: $1500
- Expense -$200 → New balance: $1300
- Debt -$100 → New balance: $1200

## Technology Stack

- **Backend**: Python Flask
- **Database**: MySQL
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **Charts**: Chart.js
- **Icons**: Font Awesome
- **Data Export**: pandas, openpyxl
- **Styling**: Custom CSS with gradients and animations

## Installation & Setup

### Prerequisites
- Python 3.8+
- MySQL 8.0+
- pip (Python package manager)

### 1. Clone/Download the Project
```bash
cd /path/to/your/projects
# If you have the files, navigate to the expense_tracker directory
cd expense_tracker
```

### 2. Create Virtual Environment (Recommended)
```bash
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup MySQL Database

#### Install MySQL (if not already installed)
- **macOS**: `brew install mysql`
- **Ubuntu**: `sudo apt install mysql-server`
- **Windows**: Download from [MySQL website](https://dev.mysql.com/downloads/mysql/)

#### Start MySQL Service
```bash
# macOS
brew services start mysql

# Ubuntu
sudo systemctl start mysql

# Windows - MySQL should start automatically
```

#### Create Database User (Optional but recommended)
```sql
mysql -u root -p

CREATE USER 'expense_user'@'localhost' IDENTIFIED BY 'your_password';
GRANT ALL PRIVILEGES ON expense_tracker.* TO 'expense_user'@'localhost';
FLUSH PRIVILEGES;
EXIT;
```

### 5. Configure Database Connection

Edit `config.py` and update the MySQL credentials:

```python
MYSQL_USER = 'your_mysql_username'  # default: 'root'
MYSQL_PASSWORD = 'your_mysql_password'
MYSQL_HOST = 'localhost'
MYSQL_DB = 'expense_tracker'
```

Or set environment variables:
```bash
export MYSQL_USER=your_username
export MYSQL_PASSWORD=your_password
export MYSQL_HOST=localhost
export MYSQL_DB=expense_tracker
```

### 6. Initialize Database
```bash
python init_db.py
```

This will:
- Create the database if it doesn't exist
- Create all required tables
- Optionally add sample data for testing

### 7. Run the Application
```bash
python app.py
```

The application will be available at: `http://localhost:5000`

## Usage Guide

### Adding Transactions

1. **Navigate to "Add Transaction"**
2. **Fill in the details**:
   - **Date**: Transaction date
   - **Bank/Wallet**: Source of payment (e.g., "Chase Bank", "Cash", "PayPal")
   - **Category**: Type of transaction (e.g., "Food & Dining", "Salary", "Transportation")
   - **Payment Type**: 
     - Credit (Income): Money coming in
     - Debit (Expense): Money going out
     - Debt: Money you owe
   - **Particulars**: Brief description
   - **Amount**: Transaction amount
3. **Running balance will be calculated automatically**

### Viewing Reports

1. **Go to "Monthly Report"**
2. **Select month and year**
3. **View comprehensive breakdown**:
   - Income vs Expenses vs Debt
   - Category-wise spending
   - Net savings/loss
   - Detailed transaction list
4. **Download Excel report** for offline analysis

### Filtering Transactions

1. **Go to "Transactions" page**
2. **Use filter options**:
   - Search by description
   - Filter by category
   - Filter by payment type
   - Date range filtering
3. **Results update automatically**

## Project Structure

```
expense_tracker/
├── app.py                 # Main Flask application
├── config.py             # Configuration settings
├── init_db.py            # Database initialization script
├── requirements.txt      # Python dependencies
├── README.md            # This file
└── templates/           # HTML templates
    ├── base.html        # Base template with navigation
    ├── dashboard.html   # Dashboard page
    ├── transactions.html # Transactions listing
    ├── add_transaction.html # Add transaction form
    ├── edit_transaction.html # Edit transaction form
    └── monthly_report.html # Monthly report page
```

## Database Schema

### Transactions Table
- `id`: Primary key (auto-increment)
- `date`: Transaction date
- `bank_wallet`: Payment source
- `category`: Transaction category
- `payment_type`: credit/debit/debt
- `particulars`: Description
- `amount`: Transaction amount (decimal)
- `balance`: Running balance after transaction
- `created_at`: Timestamp

## Customization

### Adding New Categories
The application includes common categories, but you can add custom ones:
- Edit the datalist in `add_transaction.html` and `edit_transaction.html`
- Categories are automatically saved when used

### Styling Customization
- Edit the `<style>` section in `templates/base.html`
- Customize colors, gradients, and animations
- Bootstrap classes can be modified

### Adding New Features
The modular structure makes it easy to add features:
- Add new routes in `app.py`
- Create new templates in `templates/`
- Extend the database model as needed

## Troubleshooting

### Common Issues

1. **Database Connection Error**
   ```
   Solution: Check MySQL credentials in config.py
   Ensure MySQL server is running
   ```

2. **Module Not Found Errors**
   ```
   Solution: Activate virtual environment and install requirements
   pip install -r requirements.txt
   ```

3. **Permission Denied on Database**
   ```
   Solution: Grant proper privileges to MySQL user
   Or run as root user temporarily
   ```

4. **Chart Not Loading**
   ```
   Solution: Check internet connection (Chart.js loads from CDN)
   Alternatively, download Chart.js locally
   ```

## Security Notes

- Change the `SECRET_KEY` in production
- Use environment variables for sensitive data
- Consider using HTTPS in production
- Implement user authentication for multi-user scenarios

## Future Enhancements

- User authentication and multi-user support
- Bank account integration via APIs
- Mobile app version
- Advanced analytics and forecasting
- Budget planning and alerts
- Receipt image upload and OCR
- Recurring transaction automation
- Data import/export from other financial apps

## License

This project is open source and available under the MIT License.

## Contributing

1. Fork the repository
2. Create your feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## Support

For questions or issues:
1. Check the troubleshooting section
2. Review the code comments
3. Create an issue with detailed description

---

**Happy expense tracking! 💰📊**
