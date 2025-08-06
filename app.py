from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, send_file
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timedelta
import os
from decimal import Decimal
import pandas as pd
from io import BytesIO
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
from collections import defaultdict
import calendar
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

db = SQLAlchemy(app)

# Models
class Transaction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False, default=datetime.utcnow)
    bank_wallet = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(100), nullable=False)
    payment_type = db.Column(db.String(20), nullable=False)  # credit, debit, debt
    particulars = db.Column(db.String(200), nullable=False)
    amount = db.Column(db.Numeric(10, 2), nullable=False)
    balance = db.Column(db.Numeric(10, 2), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Transaction {self.particulars}: {self.amount}>'

# Routes
@app.route('/')
def dashboard():
    # Get current month transactions
    now = datetime.now()
    start_of_month = datetime(now.year, now.month, 1).date()
    end_of_month = datetime(now.year, now.month, calendar.monthrange(now.year, now.month)[1]).date()
    
    current_month_transactions = Transaction.query.filter(
        Transaction.date >= start_of_month,
        Transaction.date <= end_of_month
    ).all()
    
    # Calculate totals
    total_income = sum(t.amount for t in current_month_transactions if t.payment_type == 'credit')
    total_expense = sum(t.amount for t in current_month_transactions if t.payment_type == 'debit')
    total_debt = sum(t.amount for t in current_month_transactions if t.payment_type == 'debt')
    
    # Get current balance
    latest_transaction = Transaction.query.order_by(Transaction.created_at.desc()).first()
    current_balance = latest_transaction.balance if latest_transaction else 0
    
    # Category-wise expenses
    category_expenses = defaultdict(float)
    for transaction in current_month_transactions:
        if transaction.payment_type == 'debit':
            category_expenses[transaction.category] += float(transaction.amount)
    
    # Top spending category
    top_spending_category = max(category_expenses.items(), key=lambda x: x[1]) if category_expenses else ("No expenses", 0)
    
    # Recent transactions
    recent_transactions = Transaction.query.order_by(Transaction.created_at.desc()).limit(5).all()
    
    return render_template('dashboard.html',
                         total_income=total_income,
                         total_expense=total_expense,
                         total_debt=total_debt,
                         current_balance=current_balance,
                         top_spending_category=top_spending_category,
                         recent_transactions=recent_transactions,
                         category_expenses=dict(category_expenses))

@app.route('/transactions')
def transactions():
    page = request.args.get('page', 1, type=int)
    search = request.args.get('search', '')
    category_filter = request.args.get('category', '')
    payment_type_filter = request.args.get('payment_type', '')
    date_from = request.args.get('date_from', '')
    date_to = request.args.get('date_to', '')
    
    query = Transaction.query
    
    # Apply filters
    if search:
        query = query.filter(Transaction.particulars.contains(search))
    
    if category_filter:
        query = query.filter(Transaction.category == category_filter)
    
    if payment_type_filter:
        query = query.filter(Transaction.payment_type == payment_type_filter)
    
    if date_from:
        query = query.filter(Transaction.date >= datetime.strptime(date_from, '%Y-%m-%d').date())
    
    if date_to:
        query = query.filter(Transaction.date <= datetime.strptime(date_to, '%Y-%m-%d').date())
    
    transactions = query.order_by(Transaction.created_at.desc()).paginate(
        page=page, per_page=20, error_out=False
    )
    
    # Get unique categories for filter dropdown
    categories = db.session.query(Transaction.category).distinct().all()
    categories = [cat[0] for cat in categories]
    
    return render_template('transactions.html',
                         transactions=transactions,
                         categories=categories,
                         search=search,
                         category_filter=category_filter,
                         payment_type_filter=payment_type_filter,
                         date_from=date_from,
                         date_to=date_to)

@app.route('/add_transaction', methods=['GET', 'POST'])
def add_transaction():
    if request.method == 'POST':
        try:
            # Get form data
            date_str = request.form['date']
            bank_wallet = request.form['bank_wallet']
            category = request.form['category']
            payment_type = request.form['payment_type']
            particulars = request.form['particulars']
            amount = Decimal(request.form['amount'])
            
            # Calculate running balance
            latest_transaction = Transaction.query.order_by(Transaction.created_at.desc()).first()
            current_balance = latest_transaction.balance if latest_transaction else Decimal('0')
            
            if payment_type == 'credit':
                new_balance = current_balance + amount
            else:  # debit or debt
                new_balance = current_balance - amount
            
            # Create new transaction
            transaction = Transaction(
                date=datetime.strptime(date_str, '%Y-%m-%d').date(),
                bank_wallet=bank_wallet,
                category=category,
                payment_type=payment_type,
                particulars=particulars,
                amount=amount,
                balance=new_balance
            )
            
            db.session.add(transaction)
            db.session.commit()
            
            flash('Transaction added successfully!', 'success')
            return redirect(url_for('transactions'))
            
        except Exception as e:
            flash(f'Error adding transaction: {str(e)}', 'error')
    
    return render_template('add_transaction.html')

@app.route('/edit_transaction/<int:id>', methods=['GET', 'POST'])
def edit_transaction(id):
    transaction = Transaction.query.get_or_404(id)
    
    if request.method == 'POST':
        try:
            # Store old amount and type for balance recalculation
            old_amount = transaction.amount
            old_type = transaction.payment_type
            
            # Update transaction
            transaction.date = datetime.strptime(request.form['date'], '%Y-%m-%d').date()
            transaction.bank_wallet = request.form['bank_wallet']
            transaction.category = request.form['category']
            transaction.payment_type = request.form['payment_type']
            transaction.particulars = request.form['particulars']
            transaction.amount = Decimal(request.form['amount'])
            
            # Recalculate balance (simplified - in production, you'd recalculate all subsequent balances)
            balance_adjustment = Decimal('0')
            
            # Reverse old transaction effect
            if old_type == 'credit':
                balance_adjustment -= old_amount
            else:
                balance_adjustment += old_amount
            
            # Apply new transaction effect
            if transaction.payment_type == 'credit':
                balance_adjustment += transaction.amount
            else:
                balance_adjustment -= transaction.amount
            
            transaction.balance += balance_adjustment
            
            db.session.commit()
            flash('Transaction updated successfully!', 'success')
            return redirect(url_for('transactions'))
            
        except Exception as e:
            flash(f'Error updating transaction: {str(e)}', 'error')
    
    return render_template('edit_transaction.html', transaction=transaction)

@app.route('/delete_transaction/<int:id>')
def delete_transaction(id):
    transaction = Transaction.query.get_or_404(id)
    
    try:
        db.session.delete(transaction)
        db.session.commit()
        flash('Transaction deleted successfully!', 'success')
    except Exception as e:
        flash(f'Error deleting transaction: {str(e)}', 'error')
    
    return redirect(url_for('transactions'))

@app.route('/monthly_report')
def monthly_report():
    month = request.args.get('month', datetime.now().month, type=int)
    year = request.args.get('year', datetime.now().year, type=int)
    
    start_date = datetime(year, month, 1).date()
    end_date = datetime(year, month, calendar.monthrange(year, month)[1]).date()
    
    transactions = Transaction.query.filter(
        Transaction.date >= start_date,
        Transaction.date <= end_date
    ).all()
    
    # Calculate monthly summary
    total_income = sum(t.amount for t in transactions if t.payment_type == 'credit')
    total_expense = sum(t.amount for t in transactions if t.payment_type == 'debit')
    total_debt = sum(t.amount for t in transactions if t.payment_type == 'debt')
    net_savings = total_income - total_expense - total_debt
    
    # Category breakdown
    category_breakdown = defaultdict(float)
    for transaction in transactions:
        if transaction.payment_type in ['debit', 'debt']:
            category_breakdown[transaction.category] += float(transaction.amount)
    
    return render_template('monthly_report.html',
                         transactions=transactions,
                         month=month,
                         year=year,
                         month_name=calendar.month_name[month],
                         total_income=total_income,
                         total_expense=total_expense,
                         total_debt=total_debt,
                         net_savings=net_savings,
                         category_breakdown=dict(category_breakdown))

@app.route('/download_report')
def download_report():
    month = request.args.get('month', datetime.now().month, type=int)
    year = request.args.get('year', datetime.now().year, type=int)
    
    start_date = datetime(year, month, 1).date()
    end_date = datetime(year, month, calendar.monthrange(year, month)[1]).date()
    
    transactions = Transaction.query.filter(
        Transaction.date >= start_date,
        Transaction.date <= end_date
    ).all()
    
    # Create DataFrame
    data = []
    for t in transactions:
        data.append({
            'Date': t.date.strftime('%Y-%m-%d'),
            'Bank/Wallet': t.bank_wallet,
            'Category': t.category,
            'Payment Type': t.payment_type,
            'Particulars': t.particulars,
            'Amount': float(t.amount),
            'Balance': float(t.balance)
        })
    
    df = pd.DataFrame(data)
    
    # Create Excel file in memory
    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name=f'{calendar.month_name[month]}_{year}', index=False)
    
    output.seek(0)
    
    filename = f'expense_report_{calendar.month_name[month].lower()}_{year}.xlsx'
    
    return send_file(
        output,
        mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        as_attachment=True,
        download_name=filename
    )

@app.route('/chart_data')
def chart_data():
    # Get last 6 months data
    end_date = datetime.now().date()
    start_date = end_date - timedelta(days=180)
    
    transactions = Transaction.query.filter(
        Transaction.date >= start_date,
        Transaction.date <= end_date
    ).all()
    
    # Group by month
    monthly_data = defaultdict(lambda: {'income': 0, 'expense': 0})
    
    for transaction in transactions:
        month_key = transaction.date.strftime('%Y-%m')
        if transaction.payment_type == 'credit':
            monthly_data[month_key]['income'] += float(transaction.amount)
        else:
            monthly_data[month_key]['expense'] += float(transaction.amount)
    
    # Format for Chart.js
    months = sorted(monthly_data.keys())
    income_data = [monthly_data[month]['income'] for month in months]
    expense_data = [monthly_data[month]['expense'] for month in months]
    
    # Format month labels
    month_labels = [datetime.strptime(month, '%Y-%m').strftime('%b %Y') for month in months]
    
    return jsonify({
        'labels': month_labels,
        'income': income_data,
        'expense': expense_data
    })

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
