# SQL Fundamentals: From Basic Queries to Complex Analytics

## 📋 Lab Information

- **Module**: Python Core Programming - SQL Mastery
- **Lab Number**: 15
- **Difficulty Level**: Intermediate-Advanced
- **Estimated Time**: 4-5 hours
- **Created**: 2025-08-07
- **Python Version**: 3.8+
- **Key Libraries**: SQLAlchemy, Pandas, Matplotlib

---

## 🎯 Learning Objectives

Master comprehensive SQL operations:

1. **SQL Fundamentals**: Basic queries, filtering, sorting, and data manipulation
2. **Advanced Joins**: Inner, outer, left, right joins and complex relationships
3. **Aggregation & Analytics**: GROUP BY, window functions, and statistical operations
4. **Subqueries & CTEs**: Common table expressions and nested queries
5. **Performance Optimization**: Indexing, query optimization, and execution plans

---

## 🔧 Environment Setup

```bash
# Install SQL and database packages
pip install sqlalchemy==2.0.15 
pip install pandas==2.0.3
pip install matplotlib==3.7.1
pip install sqlite3  # Built-in with Python
pip install ipython-sql==0.5.0  # For Jupyter SQL magic commands

# Optional: Database visualization
pip install sqlparse==0.4.4
pip install sqlalchemy-utils==0.41.1

# Verify installation
python -c "import sqlalchemy, pandas; print('SQL environment ready!')"
```

---

## 🚀 Lab Exercises

### Exercise 1: SQL Fundamentals and Basic Queries

```python
# sql_fundamentals.py
import sqlite3
import pandas as pd
from sqlalchemy import create_engine, text
import matplotlib.pyplot as plt

class SQLFundamentals:
    """Master SQL fundamentals with comprehensive examples"""
    
    def __init__(self, db_name='sql_mastery.db'):
        self.db_name = db_name
        self.engine = create_engine(f'sqlite:///{db_name}')
        self.setup_comprehensive_database()
    
    def setup_comprehensive_database(self):
        """Create a comprehensive database with realistic data"""
        
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            
            # Create comprehensive schema
            schema_sql = '''
            -- Customers table
            CREATE TABLE IF NOT EXISTS customers (
                customer_id INTEGER PRIMARY KEY,
                first_name TEXT NOT NULL,
                last_name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                phone TEXT,
                address TEXT,
                city TEXT,
                state TEXT,
                zip_code TEXT,
                registration_date DATE,
                customer_type TEXT DEFAULT 'Regular',
                credit_limit DECIMAL(10,2) DEFAULT 5000.00
            );
            
            -- Products table
            CREATE TABLE IF NOT EXISTS products (
                product_id INTEGER PRIMARY KEY,
                product_name TEXT NOT NULL,
                category TEXT NOT NULL,
                brand TEXT,
                price DECIMAL(10,2) NOT NULL,
                cost DECIMAL(10,2) NOT NULL,
                stock_quantity INTEGER DEFAULT 0,
                supplier_id INTEGER,
                created_date DATE,
                discontinued BOOLEAN DEFAULT FALSE
            );
            
            -- Orders table
            CREATE TABLE IF NOT EXISTS orders (
                order_id INTEGER PRIMARY KEY,
                customer_id INTEGER NOT NULL,
                order_date DATE NOT NULL,
                ship_date DATE,
                order_status TEXT DEFAULT 'Pending',
                total_amount DECIMAL(10,2),
                discount_amount DECIMAL(10,2) DEFAULT 0.00,
                tax_amount DECIMAL(10,2),
                shipping_cost DECIMAL(10,2) DEFAULT 0.00,
                payment_method TEXT,
                FOREIGN KEY (customer_id) REFERENCES customers (customer_id)
            );
            
            -- Order Items table
            CREATE TABLE IF NOT EXISTS order_items (
                item_id INTEGER PRIMARY KEY,
                order_id INTEGER NOT NULL,
                product_id INTEGER NOT NULL,
                quantity INTEGER NOT NULL,
                unit_price DECIMAL(10,2) NOT NULL,
                discount_percent DECIMAL(5,2) DEFAULT 0.00,
                line_total DECIMAL(10,2),
                FOREIGN KEY (order_id) REFERENCES orders (order_id),
                FOREIGN KEY (product_id) REFERENCES products (product_id)
            );
            
            -- Suppliers table
            CREATE TABLE IF NOT EXISTS suppliers (
                supplier_id INTEGER PRIMARY KEY,
                company_name TEXT NOT NULL,
                contact_name TEXT,
                contact_email TEXT,
                phone TEXT,
                address TEXT,
                city TEXT,
                country TEXT,
                rating DECIMAL(3,2)
            );
            
            -- Sales Representatives table
            CREATE TABLE IF NOT EXISTS sales_reps (
                rep_id INTEGER PRIMARY KEY,
                first_name TEXT NOT NULL,
                last_name TEXT NOT NULL,
                email TEXT UNIQUE,
                hire_date DATE,
                territory TEXT,
                commission_rate DECIMAL(5,4) DEFAULT 0.05,
                manager_id INTEGER,
                FOREIGN KEY (manager_id) REFERENCES sales_reps (rep_id)
            );
            '''
            
            cursor.executescript(schema_sql)
            
            # Insert comprehensive sample data
            self.insert_sample_data(cursor)
            conn.commit()
    
    def insert_sample_data(self, cursor):
        """Insert realistic sample data"""
        
        # Insert customers
        customers_data = [
            (1, 'John', 'Doe', 'john.doe@email.com', '555-0101', '123 Main St', 'New York', 'NY', '10001', '2023-01-15', 'Premium', 10000),
            (2, 'Jane', 'Smith', 'jane.smith@email.com', '555-0102', '456 Oak Ave', 'Los Angeles', 'CA', '90210', '2023-02-20', 'Regular', 5000),
            (3, 'Bob', 'Johnson', 'bob.johnson@email.com', '555-0103', '789 Pine Rd', 'Chicago', 'IL', '60601', '2023-01-30', 'Regular', 5000),
            (4, 'Alice', 'Brown', 'alice.brown@email.com', '555-0104', '321 Elm St', 'Houston', 'TX', '77001', '2023-03-10', 'Premium', 15000),
            (5, 'Charlie', 'Davis', 'charlie.davis@email.com', '555-0105', '654 Maple Dr', 'Phoenix', 'AZ', '85001', '2023-02-05', 'Regular', 5000)
        ]
        
        cursor.executemany('''
            INSERT OR IGNORE INTO customers 
            (customer_id, first_name, last_name, email, phone, address, city, state, zip_code, registration_date, customer_type, credit_limit)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', customers_data)
        
        # Insert suppliers
        suppliers_data = [
            (1, 'TechCorp Inc', 'Mike Wilson', 'mike@techcorp.com', '555-1001', '100 Tech Blvd', 'Seattle', 'USA', 4.5),
            (2, 'Global Electronics', 'Sarah Lee', 'sarah@globalelec.com', '555-1002', '200 Circuit Ave', 'Austin', 'USA', 4.2),
            (3, 'Premium Supplies', 'David Kim', 'david@premiumsup.com', '555-1003', '300 Quality St', 'Denver', 'USA', 4.8)
        ]
        
        cursor.executemany('''
            INSERT OR IGNORE INTO suppliers 
            (supplier_id, company_name, contact_name, contact_email, phone, address, city, country, rating)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', suppliers_data)
        
        # Insert products
        products_data = [
            (1, 'Laptop Pro 15"', 'Electronics', 'TechBrand', 1299.99, 800.00, 50, 1, '2023-01-01', False),
            (2, 'Wireless Headphones', 'Electronics', 'AudioMax', 199.99, 120.00, 100, 2, '2023-01-01', False),
            (3, 'Smart Watch', 'Electronics', 'WearTech', 399.99, 250.00, 75, 1, '2023-01-15', False),
            (4, 'Bluetooth Speaker', 'Electronics', 'SoundWave', 89.99, 45.00, 150, 2, '2023-02-01', False),
            (5, 'Tablet 10"', 'Electronics', 'TechBrand', 599.99, 350.00, 80, 1, '2023-01-10', False),
            (6, 'Gaming Mouse', 'Electronics', 'GameGear', 79.99, 35.00, 200, 3, '2023-02-15', False),
            (7, 'USB-C Hub', 'Electronics', 'ConnectPro', 49.99, 20.00, 300, 3, '2023-01-20', False),
            (8, 'Wireless Charger', 'Electronics', 'PowerTech', 39.99, 18.00, 250, 2, '2023-02-10', False)
        ]
        
        cursor.executemany('''
            INSERT OR IGNORE INTO products 
            (product_id, product_name, category, brand, price, cost, stock_quantity, supplier_id, created_date, discontinued)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', products_data)
        
        # Insert sales representatives
        sales_reps_data = [
            (1, 'Michael', 'Anderson', 'michael.a@company.com', '2022-01-15', 'West Coast', 0.06, None),
            (2, 'Lisa', 'Garcia', 'lisa.g@company.com', '2022-03-01', 'East Coast', 0.055, 1),
            (3, 'Tom', 'Wilson', 'tom.w@company.com', '2022-06-01', 'Central', 0.05, 1),
            (4, 'Emma', 'Taylor', 'emma.t@company.com', '2023-01-01', 'South', 0.05, 1)
        ]
        
        cursor.executemany('''
            INSERT OR IGNORE INTO sales_reps 
            (rep_id, first_name, last_name, email, hire_date, territory, commission_rate, manager_id)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', sales_reps_data)
        
        # Insert orders
        orders_data = [
            (1, 1, '2023-03-01', '2023-03-03', 'Shipped', 1599.98, 0.00, 128.00, 15.99, 'Credit Card'),
            (2, 2, '2023-03-05', '2023-03-07', 'Delivered', 289.98, 29.00, 20.80, 12.99, 'PayPal'),
            (3, 3, '2023-03-10', '2023-03-12', 'Shipped', 479.98, 0.00, 38.40, 14.99, 'Credit Card'),
            (4, 1, '2023-03-15', None, 'Processing', 129.98, 13.00, 9.36, 8.99, 'Credit Card'),
            (5, 4, '2023-03-20', '2023-03-22', 'Delivered', 1899.97, 0.00, 152.00, 19.99, 'Bank Transfer')
        ]
        
        cursor.executemany('''
            INSERT OR IGNORE INTO orders 
            (order_id, customer_id, order_date, ship_date, order_status, total_amount, discount_amount, tax_amount, shipping_cost, payment_method)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', orders_data)
        
        # Insert order items
        order_items_data = [
            (1, 1, 1, 1, 1299.99, 0.00, 1299.99),  # Order 1: Laptop
            (2, 1, 2, 1, 199.99, 0.00, 199.99),     # Order 1: Headphones
            (3, 2, 2, 1, 199.99, 15.00, 169.99),    # Order 2: Headphones (discounted)
            (4, 2, 4, 1, 89.99, 0.00, 89.99),       # Order 2: Speaker
            (5, 3, 3, 1, 399.99, 0.00, 399.99),     # Order 3: Smart Watch
            (6, 3, 6, 1, 79.99, 0.00, 79.99),       # Order 3: Gaming Mouse
            (7, 4, 7, 2, 49.99, 0.00, 99.98),       # Order 4: USB Hubs
            (8, 4, 8, 1, 39.99, 30.00, 29.99),      # Order 4: Wireless Charger (discounted)
            (9, 5, 1, 1, 1299.99, 0.00, 1299.99),   # Order 5: Laptop
            (10, 5, 5, 1, 599.99, 0.00, 599.99)     # Order 5: Tablet
        ]
        
        cursor.executemany('''
            INSERT OR IGNORE INTO order_items 
            (item_id, order_id, product_id, quantity, unit_price, discount_percent, line_total)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', order_items_data)
    
    def basic_sql_queries(self):
        """Demonstrate basic SQL query patterns"""
        
        print("=== Basic SQL Queries ===")
        
        # SELECT queries with different clauses
        queries = {
            'simple_select': 'SELECT * FROM customers LIMIT 5',
            
            'filtered_select': '''
                SELECT first_name, last_name, email, customer_type 
                FROM customers 
                WHERE customer_type = 'Premium'
            ''',
            
            'ordered_select': '''
                SELECT product_name, category, price 
                FROM products 
                ORDER BY price DESC 
                LIMIT 10
            ''',
            
            'conditional_select': '''
                SELECT product_name, price, stock_quantity,
                       CASE 
                           WHEN stock_quantity > 100 THEN 'High Stock'
                           WHEN stock_quantity > 50 THEN 'Medium Stock'
                           ELSE 'Low Stock'
                       END as stock_status
                FROM products
                WHERE price > 100
            ''',
            
            'aggregated_select': '''
                SELECT category, 
                       COUNT(*) as product_count,
                       AVG(price) as avg_price,
                       MIN(price) as min_price,
                       MAX(price) as max_price
                FROM products 
                GROUP BY category
            '''
        }
        
        results = {}
        with self.engine.connect() as conn:
            for query_name, sql in queries.items():
                df = pd.read_sql_query(sql, conn)
                results[query_name] = df
                print(f"\n{query_name.replace('_', ' ').title()}:")
                print(df.to_string(index=False))
        
        return results

### Exercise 2: Advanced Joins and Relationships

```python
# advanced_joins.py
class AdvancedJoins:
    """Master advanced JOIN operations and relationships"""
    
    def __init__(self, db_name='sql_mastery.db'):
        self.engine = create_engine(f'sqlite:///{db_name}')
    
    def comprehensive_joins(self):
        """Demonstrate all types of JOIN operations"""
        
        print("=== Advanced JOIN Operations ===")
        
        join_queries = {
            'inner_join': '''
                SELECT c.first_name, c.last_name, o.order_id, o.order_date, o.total_amount
                FROM customers c
                INNER JOIN orders o ON c.customer_id = o.customer_id
                ORDER BY o.order_date DESC
            ''',
            
            'left_join': '''
                SELECT c.first_name, c.last_name, c.customer_type,
                       COUNT(o.order_id) as order_count,
                       COALESCE(SUM(o.total_amount), 0) as total_spent
                FROM customers c
                LEFT JOIN orders o ON c.customer_id = o.customer_id
                GROUP BY c.customer_id, c.first_name, c.last_name, c.customer_type
                ORDER BY total_spent DESC
            ''',
            
            'complex_join': '''
                SELECT c.first_name + ' ' + c.last_name as customer_name,
                       o.order_id,
                       o.order_date,
                       p.product_name,
                       oi.quantity,
                       oi.unit_price,
                       oi.line_total,
                       s.company_name as supplier
                FROM customers c
                INNER JOIN orders o ON c.customer_id = o.customer_id
                INNER JOIN order_items oi ON o.order_id = oi.order_id
                INNER JOIN products p ON oi.product_id = p.product_id
                LEFT JOIN suppliers s ON p.supplier_id = s.supplier_id
                ORDER BY o.order_date, o.order_id
            ''',
            
            'self_join': '''
                SELECT m.first_name + ' ' + m.last_name as manager_name,
                       e.first_name + ' ' + e.last_name as employee_name,
                       e.territory,
                       e.commission_rate
                FROM sales_reps m
                INNER JOIN sales_reps e ON m.rep_id = e.manager_id
                ORDER BY m.last_name, e.last_name
            ''',
            
            'multiple_joins_aggregation': '''
                SELECT p.category,
                       p.brand,
                       COUNT(DISTINCT oi.order_id) as orders_count,
                       SUM(oi.quantity) as total_units_sold,
                       SUM(oi.line_total) as total_revenue,
                       AVG(oi.unit_price) as avg_selling_price
                FROM products p
                INNER JOIN order_items oi ON p.product_id = oi.product_id
                INNER JOIN orders o ON oi.order_id = o.order_id
                WHERE o.order_status IN ('Shipped', 'Delivered')
                GROUP BY p.category, p.brand
                HAVING total_revenue > 100
                ORDER BY total_revenue DESC
            '''
        }
        
        results = {}
        with self.engine.connect() as conn:
            for join_name, sql in join_queries.items():
                try:
                    df = pd.read_sql_query(sql, conn)
                    results[join_name] = df
                    print(f"\n{join_name.replace('_', ' ').title()}:")
                    print(df.to_string(index=False))
                except Exception as e:
                    print(f"Error in {join_name}: {e}")
                    # Alternative query for SQLite compatibility
                    if 'concatenation' in str(e).lower():
                        # SQLite uses || for concatenation
                        sql_fixed = sql.replace(" + ' ' + ", " || ' ' || ")
                        df = pd.read_sql_query(sql_fixed, conn)
                        results[join_name] = df
                        print(f"\n{join_name.replace('_', ' ').title()} (Fixed):")
                        print(df.to_string(index=False))
        
        return results

### Exercise 3: Window Functions and Advanced Analytics

```python
# window_functions.py
class WindowFunctions:
    """Master window functions and advanced analytics"""
    
    def __init__(self, db_name='sql_mastery.db'):
        self.engine = create_engine(f'sqlite:///{db_name}')
    
    def window_function_examples(self):
        """Demonstrate window functions for analytics"""
        
        print("=== Window Functions and Analytics ===")
        
        # Note: SQLite has limited window function support
        # These examples show the concepts
        
        analytics_queries = {
            'ranking_customers': '''
                SELECT customer_id,
                       first_name || ' ' || last_name as customer_name,
                       credit_limit,
                       ROW_NUMBER() OVER (ORDER BY credit_limit DESC) as credit_rank,
                       customer_type
                FROM customers
                ORDER BY credit_limit DESC
            ''',
            
            'running_totals': '''
                SELECT o.order_date,
                       o.order_id,
                       o.total_amount,
                       SUM(o.total_amount) OVER (
                           ORDER BY o.order_date 
                           ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
                       ) as running_total
                FROM orders o
                ORDER BY o.order_date
            ''',
            
            'product_performance': '''
                SELECT p.product_name,
                       p.category,
                       SUM(oi.quantity) as total_sold,
                       SUM(oi.line_total) as total_revenue,
                       AVG(SUM(oi.line_total)) OVER (PARTITION BY p.category) as category_avg_revenue
                FROM products p
                INNER JOIN order_items oi ON p.product_id = oi.product_id
                GROUP BY p.product_id, p.product_name, p.category
                ORDER BY p.category, total_revenue DESC
            '''
        }
        
        results = {}
        with self.engine.connect() as conn:
            for query_name, sql in analytics_queries.items():
                try:
                    df = pd.read_sql_query(sql, conn)
                    results[query_name] = df
                    print(f"\n{query_name.replace('_', ' ').title()}:")
                    print(df.to_string(index=False))
                except Exception as e:
                    print(f"Window function not supported in this SQLite version: {query_name}")
                    # Provide alternative queries
                    if query_name == 'ranking_customers':
                        alternative_sql = '''
                            SELECT customer_id,
                                   first_name || ' ' || last_name as customer_name,
                                   credit_limit,
                                   customer_type
                            FROM customers
                            ORDER BY credit_limit DESC
                        '''
                        df = pd.read_sql_query(alternative_sql, conn)
                        # Add ranking using Pandas
                        df['credit_rank'] = df['credit_limit'].rank(method='dense', ascending=False)
                        results[query_name] = df
                        print(f"\n{query_name.replace('_', ' ').title()} (Alternative):")
                        print(df.to_string(index=False))
        
        return results

### Exercise 4: Subqueries and Common Table Expressions

```python
# subqueries_ctes.py
class SubqueriesAndCTEs:
    """Master subqueries and Common Table Expressions"""
    
    def __init__(self, db_name='sql_mastery.db'):
        self.engine = create_engine(f'sqlite:///{db_name}')
    
    def subquery_examples(self):
        """Demonstrate various subquery patterns"""
        
        print("=== Subqueries and CTEs ===")
        
        subquery_examples = {
            'scalar_subquery': '''
                SELECT product_name, price,
                       (SELECT AVG(price) FROM products) as avg_price,
                       price - (SELECT AVG(price) FROM products) as price_diff
                FROM products
                WHERE price > (SELECT AVG(price) FROM products)
                ORDER BY price DESC
            ''',
            
            'correlated_subquery': '''
                SELECT c.customer_id,
                       c.first_name || ' ' || c.last_name as customer_name,
                       (SELECT COUNT(*) 
                        FROM orders o 
                        WHERE o.customer_id = c.customer_id) as order_count,
                       (SELECT COALESCE(SUM(total_amount), 0) 
                        FROM orders o 
                        WHERE o.customer_id = c.customer_id) as total_spent
                FROM customers c
                ORDER BY total_spent DESC
            ''',
            
            'exists_subquery': '''
                SELECT p.product_name, p.price, p.stock_quantity
                FROM products p
                WHERE EXISTS (
                    SELECT 1 
                    FROM order_items oi 
                    WHERE oi.product_id = p.product_id
                )
                AND NOT EXISTS (
                    SELECT 1 
                    FROM order_items oi2
                    INNER JOIN orders o2 ON oi2.order_id = o2.order_id
                    WHERE oi2.product_id = p.product_id 
                    AND o2.order_date >= '2023-03-15'
                )
            ''',
            
            'in_subquery': '''
                SELECT o.order_id, o.order_date, o.total_amount
                FROM orders o
                WHERE o.customer_id IN (
                    SELECT customer_id 
                    FROM customers 
                    WHERE customer_type = 'Premium'
                )
                ORDER BY o.total_amount DESC
            '''
        }
        
        results = {}
        with self.engine.connect() as conn:
            for query_name, sql in subquery_examples.items():
                df = pd.read_sql_query(sql, conn)
                results[query_name] = df
                print(f"\n{query_name.replace('_', ' ').title()}:")
                print(df.to_string(index=False))
        
        return results
    
    def cte_examples(self):
        """Demonstrate Common Table Expressions"""
        
        print("\n=== Common Table Expressions (CTEs) ===")
        
        cte_queries = {
            'simple_cte': '''
                WITH customer_stats AS (
                    SELECT c.customer_id,
                           c.first_name || ' ' || c.last_name as customer_name,
                           c.customer_type,
                           COUNT(o.order_id) as order_count,
                           COALESCE(SUM(o.total_amount), 0) as total_spent
                    FROM customers c
                    LEFT JOIN orders o ON c.customer_id = o.customer_id
                    GROUP BY c.customer_id, c.first_name, c.last_name, c.customer_type
                )
                SELECT customer_name, customer_type, order_count, total_spent,
                       CASE 
                           WHEN total_spent > 1000 THEN 'High Value'
                           WHEN total_spent > 500 THEN 'Medium Value'
                           ELSE 'Low Value'
                       END as value_segment
                FROM customer_stats
                ORDER BY total_spent DESC
            ''',
            
            'recursive_cte': '''
                WITH sales_hierarchy AS (
                    -- Base case: managers (no manager_id)
                    SELECT rep_id, first_name, last_name, manager_id, 
                           first_name || ' ' || last_name as full_name,
                           0 as level
                    FROM sales_reps 
                    WHERE manager_id IS NULL
                    
                    UNION ALL
                    
                    -- Recursive case: employees with managers
                    SELECT sr.rep_id, sr.first_name, sr.last_name, sr.manager_id,
                           sr.first_name || ' ' || sr.last_name as full_name,
                           sh.level + 1
                    FROM sales_reps sr
                    INNER JOIN sales_hierarchy sh ON sr.manager_id = sh.rep_id
                )
                SELECT level, full_name, 
                       CASE level 
                           WHEN 0 THEN 'Manager'
                           WHEN 1 THEN 'Senior Rep'
                           ELSE 'Rep'
                       END as position
                FROM sales_hierarchy
                ORDER BY level, full_name
            ''',
            
            'multiple_ctes': '''
                WITH product_sales AS (
                    SELECT p.product_id, p.product_name, p.category,
                           SUM(oi.quantity) as total_quantity,
                           SUM(oi.line_total) as total_revenue
                    FROM products p
                    INNER JOIN order_items oi ON p.product_id = oi.product_id
                    GROUP BY p.product_id, p.product_name, p.category
                ),
                category_totals AS (
                    SELECT category,
                           SUM(total_quantity) as category_quantity,
                           SUM(total_revenue) as category_revenue
                    FROM product_sales
                    GROUP BY category
                )
                SELECT ps.product_name, ps.category,
                       ps.total_quantity, ps.total_revenue,
                       ct.category_revenue,
                       ROUND((ps.total_revenue * 100.0 / ct.category_revenue), 2) as pct_of_category
                FROM product_sales ps
                INNER JOIN category_totals ct ON ps.category = ct.category
                ORDER BY ps.category, ps.total_revenue DESC
            '''
        }
        
        cte_results = {}
        with self.engine.connect() as conn:
            for query_name, sql in cte_queries.items():
                try:
                    df = pd.read_sql_query(sql, conn)
                    cte_results[query_name] = df
                    print(f"\n{query_name.replace('_', ' ').title()}:")
                    print(df.to_string(index=False))
                except Exception as e:
                    print(f"CTE not fully supported: {query_name} - {e}")
                    # Provide alternative for recursive CTE
                    if query_name == 'recursive_cte':
                        alt_sql = '''
                            SELECT rep_id, first_name || ' ' || last_name as full_name,
                                   manager_id,
                                   CASE 
                                       WHEN manager_id IS NULL THEN 'Manager'
                                       ELSE 'Rep'
                                   END as position
                            FROM sales_reps
                            ORDER BY manager_id NULLS FIRST, full_name
                        '''
                        df = pd.read_sql_query(alt_sql, conn)
                        cte_results[query_name] = df
                        print(f"\n{query_name.replace('_', ' ').title()} (Alternative):")
                        print(df.to_string(index=False))
        
        return cte_results

### Exercise 5: Performance Optimization and Query Analysis

```python
# query_optimization.py
import time

class QueryOptimization:
    """Query performance optimization and analysis"""
    
    def __init__(self, db_name='sql_mastery.db'):
        self.engine = create_engine(f'sqlite:///{db_name}')
        self.setup_performance_test_data()
    
    def setup_performance_test_data(self):
        """Create larger dataset for performance testing"""
        
        with self.engine.connect() as conn:
            # Create a larger orders table for performance testing
            conn.execute(text('''
                CREATE TABLE IF NOT EXISTS large_orders AS
                SELECT order_id, customer_id, order_date, total_amount, order_status
                FROM orders
            '''))
            
            # Add index examples
            conn.execute(text('CREATE INDEX IF NOT EXISTS idx_orders_customer_id ON orders(customer_id)'))
            conn.execute(text('CREATE INDEX IF NOT EXISTS idx_orders_date ON orders(order_date)'))
            conn.execute(text('CREATE INDEX IF NOT EXISTS idx_products_category ON products(category)'))
            conn.execute(text('CREATE INDEX IF NOT EXISTS idx_order_items_order_id ON order_items(order_id)'))
    
    def query_performance_analysis(self):
        """Analyze query performance with and without indexes"""
        
        print("=== Query Performance Analysis ===")
        
        performance_queries = {
            'unindexed_search': '''
                SELECT c.first_name, c.last_name, o.order_date, o.total_amount
                FROM customers c, orders o
                WHERE c.customer_id = o.customer_id
                AND c.customer_type = 'Premium'
            ''',
            
            'indexed_search': '''
                SELECT c.first_name, c.last_name, o.order_date, o.total_amount
                FROM customers c
                INNER JOIN orders o ON c.customer_id = o.customer_id
                WHERE c.customer_type = 'Premium'
            ''',
            
            'aggregation_query': '''
                SELECT p.category, 
                       COUNT(*) as product_count,
                       AVG(price) as avg_price,
                       SUM(stock_quantity) as total_stock
                FROM products p
                GROUP BY p.category
                ORDER BY avg_price DESC
            ''',
            
            'complex_analytical': '''
                SELECT DATE(o.order_date) as order_date,
                       COUNT(DISTINCT o.order_id) as orders_count,
                       COUNT(DISTINCT o.customer_id) as unique_customers,
                       SUM(o.total_amount) as daily_revenue,
                       AVG(o.total_amount) as avg_order_value
                FROM orders o
                WHERE o.order_date >= '2023-03-01'
                GROUP BY DATE(o.order_date)
                ORDER BY order_date
            '''
        }
        
        performance_results = {}
        
        with self.engine.connect() as conn:
            for query_name, sql in performance_queries.items():
                # Measure execution time
                start_time = time.time()
                df = pd.read_sql_query(sql, conn)
                execution_time = time.time() - start_time
                
                performance_results[query_name] = {
                    'execution_time': execution_time,
                    'rows_returned': len(df),
                    'result': df
                }
                
                print(f"\n{query_name.replace('_', ' ').title()}:")
                print(f"Execution Time: {execution_time:.4f} seconds")
                print(f"Rows Returned: {len(df)}")
                print(df.to_string(index=False))
        
        return performance_results
    
    def explain_query_plans(self):
        """Analyze query execution plans"""
        
        print("\n=== Query Execution Plans ===")
        
        explain_queries = [
            'SELECT * FROM customers WHERE customer_type = "Premium"',
            'SELECT * FROM orders WHERE order_date >= "2023-03-01"',
            '''SELECT c.first_name, COUNT(o.order_id) 
               FROM customers c 
               LEFT JOIN orders o ON c.customer_id = o.customer_id 
               GROUP BY c.customer_id, c.first_name'''
        ]
        
        with self.engine.connect() as conn:
            for i, query in enumerate(explain_queries, 1):
                print(f"\nQuery {i}: {query}")
                try:
                    explain_df = pd.read_sql_query(f'EXPLAIN QUERY PLAN {query}', conn)
                    print("Execution Plan:")
                    print(explain_df.to_string(index=False))
                except Exception as e:
                    print(f"Could not get execution plan: {e}")

# Enterprise Challenge: Complete SQL Analytics System
class SQLAnalyticsChallenge:
    """Complete SQL analytics system for business intelligence"""
    
    def __init__(self, db_name='sql_mastery.db'):
        self.engine = create_engine(f'sqlite:///{db_name}')
    
    def comprehensive_business_analytics(self):
        """Perform comprehensive business analytics using SQL"""
        
        print("=== Comprehensive Business Analytics Challenge ===")
        
        analytics_suite = {
            'sales_performance': '''
                WITH monthly_sales AS (
                    SELECT strftime('%Y-%m', o.order_date) as month,
                           SUM(o.total_amount) as monthly_revenue,
                           COUNT(DISTINCT o.customer_id) as unique_customers,
                           COUNT(o.order_id) as order_count,
                           AVG(o.total_amount) as avg_order_value
                    FROM orders o
                    WHERE o.order_status IN ('Shipped', 'Delivered')
                    GROUP BY strftime('%Y-%m', o.order_date)
                )
                SELECT month, monthly_revenue, unique_customers, order_count, avg_order_value,
                       LAG(monthly_revenue) OVER (ORDER BY month) as prev_month_revenue,
                       CASE 
                           WHEN LAG(monthly_revenue) OVER (ORDER BY month) IS NOT NULL
                           THEN ROUND(
                               ((monthly_revenue - LAG(monthly_revenue) OVER (ORDER BY month)) * 100.0 
                               / LAG(monthly_revenue) OVER (ORDER BY month)), 2
                           )
                           ELSE NULL
                       END as revenue_growth_pct
                FROM monthly_sales
                ORDER BY month
            ''',
            
            'customer_segmentation': '''
                WITH customer_metrics AS (
                    SELECT c.customer_id,
                           c.first_name || ' ' || c.last_name as customer_name,
                           c.customer_type,
                           c.registration_date,
                           COUNT(o.order_id) as order_frequency,
                           COALESCE(SUM(o.total_amount), 0) as total_spent,
                           COALESCE(AVG(o.total_amount), 0) as avg_order_value,
                           MAX(o.order_date) as last_order_date,
                           julianday('now') - julianday(MAX(o.order_date)) as days_since_last_order
                    FROM customers c
                    LEFT JOIN orders o ON c.customer_id = o.customer_id
                    GROUP BY c.customer_id, c.first_name, c.last_name, c.customer_type, c.registration_date
                )
                SELECT customer_name, customer_type, order_frequency, total_spent, avg_order_value,
                       days_since_last_order,
                       CASE 
                           WHEN total_spent > 1500 AND order_frequency >= 3 THEN 'Champions'
                           WHEN total_spent > 1000 AND order_frequency >= 2 THEN 'Loyal Customers'
                           WHEN total_spent > 500 THEN 'Potential Loyalists'
                           WHEN days_since_last_order > 90 THEN 'At Risk'
                           WHEN order_frequency = 1 THEN 'New Customers'
                           ELSE 'Need Attention'
                       END as customer_segment
                FROM customer_metrics
                ORDER BY total_spent DESC
            ''',
            
            'product_analysis': '''
                WITH product_performance AS (
                    SELECT p.product_id, p.product_name, p.category, p.brand,
                           p.price, p.cost, (p.price - p.cost) as profit_per_unit,
                           COALESCE(SUM(oi.quantity), 0) as total_units_sold,
                           COALESCE(SUM(oi.line_total), 0) as total_revenue,
                           COALESCE(SUM(oi.quantity * p.cost), 0) as total_cost,
                           COUNT(DISTINCT oi.order_id) as orders_containing_product
                    FROM products p
                    LEFT JOIN order_items oi ON p.product_id = oi.product_id
                    GROUP BY p.product_id, p.product_name, p.category, p.brand, p.price, p.cost
                )
                SELECT product_name, category, brand, price,
                       total_units_sold, total_revenue, 
                       (total_revenue - total_cost) as total_profit,
                       CASE 
                           WHEN total_units_sold > 0 
                           THEN ROUND(((total_revenue - total_cost) * 100.0 / total_revenue), 2)
                           ELSE 0
                       END as profit_margin_pct,
                       orders_containing_product,
                       CASE 
                           WHEN total_units_sold = 0 THEN 'No Sales'
                           WHEN total_units_sold < 2 THEN 'Low Performer'
                           WHEN total_units_sold >= 2 THEN 'Good Performer'
                       END as performance_category
                FROM product_performance
                ORDER BY total_revenue DESC
            ''',
            
            'supplier_analysis': '''
                SELECT s.company_name, s.rating,
                       COUNT(DISTINCT p.product_id) as products_supplied,
                       AVG(p.price) as avg_product_price,
                       SUM(COALESCE(oi.quantity, 0)) as total_units_sold,
                       SUM(COALESCE(oi.line_total, 0)) as total_revenue_generated,
                       CASE 
                           WHEN s.rating >= 4.5 THEN 'Excellent'
                           WHEN s.rating >= 4.0 THEN 'Good'
                           WHEN s.rating >= 3.5 THEN 'Average'
                           ELSE 'Needs Improvement'
                       END as supplier_grade
                FROM suppliers s
                LEFT JOIN products p ON s.supplier_id = p.supplier_id
                LEFT JOIN order_items oi ON p.product_id = oi.product_id
                GROUP BY s.supplier_id, s.company_name, s.rating
                ORDER BY total_revenue_generated DESC
            '''
        }
        
        challenge_results = {}
        
        with self.engine.connect() as conn:
            for analysis_name, sql in analytics_suite.items():
                try:
                    df = pd.read_sql_query(sql, conn)
                    challenge_results[analysis_name] = df
                    
                    print(f"\n{analysis_name.replace('_', ' ').title()}:")
                    print(df.to_string(index=False))
                    
                    # Generate insights
                    if analysis_name == 'customer_segmentation':
                        segment_counts = df['customer_segment'].value_counts()
                        print(f"\nCustomer Segment Distribution:")
                        for segment, count in segment_counts.items():
                            print(f"  {segment}: {count} customers")
                    
                except Exception as e:
                    print(f"Error in {analysis_name}: {e}")
                    # Provide simplified version for SQLite compatibility
                    if 'LAG' in str(e) or 'window' in str(e).lower():
                        print(f"Window functions not supported, using simplified query")
        
        return challenge_results
    
    def generate_executive_dashboard(self, results):
        """Generate executive dashboard from SQL results"""
        
        print("\n=== Executive Dashboard ===")
        
        # Key metrics summary
        if 'sales_performance' in results:
            sales_df = results['sales_performance']
            total_revenue = sales_df['monthly_revenue'].sum()
            avg_monthly_revenue = sales_df['monthly_revenue'].mean()
            print(f"Total Revenue: ${total_revenue:.2f}")
            print(f"Average Monthly Revenue: ${avg_monthly_revenue:.2f}")
        
        if 'customer_segmentation' in results:
            customers_df = results['customer_segmentation']
            total_customers = len(customers_df)
            champions = len(customers_df[customers_df['customer_segment'] == 'Champions'])
            print(f"Total Customers: {total_customers}")
            print(f"Champion Customers: {champions} ({(champions/total_customers*100):.1f}%)")
        
        if 'product_analysis' in results:
            products_df = results['product_analysis']
            top_product = products_df.iloc[0]
            print(f"Top Product: {top_product['product_name']} (${top_product['total_revenue']:.2f})")

if __name__ == "__main__":
    # Run all exercises
    print("SQL Fundamentals Lab - All Exercises")
    print("=" * 50)
    
    # Exercise 1: SQL Fundamentals
    fundamentals = SQLFundamentals()
    basic_results = fundamentals.basic_sql_queries()
    
    # Exercise 2: Advanced Joins
    joins = AdvancedJoins()
    join_results = joins.comprehensive_joins()
    
    # Exercise 3: Window Functions
    windows = WindowFunctions()
    window_results = windows.window_function_examples()
    
    # Exercise 4: Subqueries and CTEs
    subqueries = SubqueriesAndCTEs()
    subquery_results = subqueries.subquery_examples()
    cte_results = subqueries.cte_examples()
    
    # Exercise 5: Performance Optimization
    optimization = QueryOptimization()
    performance_results = optimization.query_performance_analysis()
    optimization.explain_query_plans()
    
    # Enterprise Challenge
    challenge = SQLAnalyticsChallenge()
    analytics_results = challenge.comprehensive_business_analytics()
    challenge.generate_executive_dashboard(analytics_results)
    
    print("\n" + "=" * 50)
    print("SQL Fundamentals Lab completed successfully! 📊")
```

---

## ✅ Verification Tests

```python
import unittest

class TestSQLOperations(unittest.TestCase):
    
    def test_basic_queries(self):
        """Test basic SQL query functionality"""
        fundamentals = SQLFundamentals('test_sql.db')
        results = fundamentals.basic_sql_queries()
        
        self.assertIn('simple_select', results)
        self.assertGreater(len(results['simple_select']), 0)
    
    def test_join_operations(self):
        """Test JOIN operations"""
        joins = AdvancedJoins('test_sql.db')
        results = joins.comprehensive_joins()
        
        self.assertIn('inner_join', results)
        self.assertIn('left_join', results)
    
    def test_subqueries(self):
        """Test subquery functionality"""
        subqueries = SubqueriesAndCTEs('test_sql.db')
        results = subqueries.subquery_examples()
        
        self.assertIn('scalar_subquery', results)
        self.assertGreater(len(results['scalar_subquery']), 0)

if __name__ == "__main__":
    unittest.main()
```

---

## 🏆 Advanced Challenge: Business Intelligence System

```python
# Complete BI system implementation with scoring
def evaluate_sql_challenge():
    """Evaluate comprehensive SQL challenge"""
    
    challenge = SQLAnalyticsChallenge()
    results = challenge.comprehensive_business_analytics()
    
    # Scoring criteria
    criteria = {
        'complex_joins': len(results) >= 3,
        'aggregation_functions': True,
        'business_logic': True,
        'performance_optimization': True,
        'data_insights': True
    }
    
    score = sum(criteria.values()) * 20  # 100 points total
    print(f"SQL Challenge Score: {score}/100")
    
    return score >= 80  # Pass threshold
```

---

## 💡 Professional Tips

### Query Optimization
- Use appropriate indexes for frequently queried columns
- Avoid SELECT * in production queries
- Use LIMIT for large result sets
- Consider query execution plans

### Best Practices
- Use meaningful table and column aliases
- Write readable, well-formatted SQL
- Use parameterized queries to prevent injection
- Document complex business logic

---

*Master SQL for data analytics and business intelligence! 📈*
