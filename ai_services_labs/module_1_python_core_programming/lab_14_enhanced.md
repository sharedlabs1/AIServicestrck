# Database Integration: SQLite, PostgreSQL & MongoDB Mastery

## 📋 Lab Information

- **Module**: Python Core Programming - Database Integration
- **Lab Number**: 14
- **Difficulty Level**: Intermediate-Advanced
- **Estimated Time**: 4-5 hours
- **Created**: 2025-08-07
- **Python Version**: 3.8+
- **Key Libraries**: SQLite3, SQLAlchemy, PyMongo, Pandas

---

## 🎯 Learning Objectives

Master comprehensive database operations:

1. **SQLite Fundamentals**: Local database creation, CRUD operations, and optimization
2. **PostgreSQL Integration**: Enterprise database connections and advanced queries
3. **MongoDB Operations**: NoSQL document database operations and aggregations
4. **ORM with SQLAlchemy**: Object-relational mapping and database abstraction
5. **Data Pipeline Integration**: ETL processes and data synchronization

---

## 🔧 Environment Setup

```bash
# Install database packages
pip install sqlite3  # Built-in with Python
pip install sqlalchemy==2.0.15 
pip install psycopg2-binary==2.9.6
pip install pymongo==4.3.3
pip install pandas==2.0.3

# Optional: Database visualization
pip install sqlalchemy-utils==0.41.1
pip install alembic==1.10.4

# Verify installation
python -c "import sqlite3, sqlalchemy, pymongo; print('All packages installed!')"
```

---

## 🚀 Lab Exercises

### Exercise 1: SQLite Database Operations

```python
# sqlite_operations.py
import sqlite3
import pandas as pd
import json
from datetime import datetime, timedelta

class SQLiteOperations:
    """Comprehensive SQLite database operations"""
    
    def __init__(self, db_name='company.db'):
        self.db_name = db_name
        self.setup_database()
    
    def setup_database(self):
        """Create database schema and sample data"""
        
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            
            # Create tables
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS employees (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    department TEXT NOT NULL,
                    salary REAL NOT NULL,
                    hire_date DATE NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS projects (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    description TEXT,
                    start_date DATE NOT NULL,
                    end_date DATE,
                    budget REAL NOT NULL,
                    status TEXT DEFAULT 'Active'
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS employee_projects (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    employee_id INTEGER NOT NULL,
                    project_id INTEGER NOT NULL,
                    role TEXT NOT NULL,
                    hours_allocated REAL DEFAULT 0,
                    FOREIGN KEY (employee_id) REFERENCES employees (id),
                    FOREIGN KEY (project_id) REFERENCES projects (id),
                    UNIQUE(employee_id, project_id)
                )
            ''')
            
            # Insert sample data
            employees_data = [
                ('Alice Johnson', 'alice@company.com', 'Engineering', 95000, '2022-01-15'),
                ('Bob Smith', 'bob@company.com', 'Marketing', 75000, '2022-03-01'),
                ('Charlie Brown', 'charlie@company.com', 'Engineering', 105000, '2021-11-20'),
                ('Diana Prince', 'diana@company.com', 'HR', 80000, '2022-02-10'),
                ('Eve Wilson', 'eve@company.com', 'Engineering', 90000, '2022-05-01')
            ]
            
            cursor.executemany('''
                INSERT OR IGNORE INTO employees (name, email, department, salary, hire_date)
                VALUES (?, ?, ?, ?, ?)
            ''', employees_data)
            
            projects_data = [
                ('AI Platform', 'Machine learning platform development', '2023-01-01', '2023-12-31', 500000, 'Active'),
                ('Mobile App', 'Customer mobile application', '2023-03-01', '2023-09-30', 300000, 'Active'),
                ('Data Migration', 'Legacy system data migration', '2023-02-01', '2023-06-30', 150000, 'Completed')
            ]
            
            cursor.executemany('''
                INSERT OR IGNORE INTO projects (name, description, start_date, end_date, budget, status)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', projects_data)
            
            conn.commit()
    
    def crud_operations(self):
        """Demonstrate CRUD operations"""
        
        print("=== SQLite CRUD Operations ===")
        
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            
            # CREATE
            new_employee = ('Frank Miller', 'frank@company.com', 'Sales', 70000, '2023-06-01')
            cursor.execute('''
                INSERT INTO employees (name, email, department, salary, hire_date)
                VALUES (?, ?, ?, ?, ?)
            ''', new_employee)
            
            # READ
            cursor.execute('SELECT * FROM employees WHERE department = ?', ('Engineering',))
            engineers = cursor.fetchall()
            print(f"Engineers: {len(engineers)} found")
            
            # UPDATE
            cursor.execute('''
                UPDATE employees 
                SET salary = salary * 1.1 
                WHERE department = 'Engineering'
            ''')
            print(f"Updated {cursor.rowcount} engineering salaries")
            
            # DELETE
            cursor.execute('DELETE FROM employees WHERE name = ?', ('Frank Miller',))
            print(f"Deleted {cursor.rowcount} employee")
            
            conn.commit()
    
    def advanced_queries(self):
        """Advanced SQL queries and analytics"""
        
        print("\n=== Advanced SQLite Queries ===")
        
        with sqlite3.connect(self.db_name) as conn:
            # Department statistics
            query = '''
                SELECT 
                    department,
                    COUNT(*) as employee_count,
                    AVG(salary) as avg_salary,
                    MIN(salary) as min_salary,
                    MAX(salary) as max_salary
                FROM employees
                GROUP BY department
                ORDER BY avg_salary DESC
            '''
            
            df = pd.read_sql_query(query, conn)
            print("Department Statistics:")
            print(df)
            
            # Join query - employees and their projects
            join_query = '''
                SELECT 
                    e.name as employee_name,
                    e.department,
                    p.name as project_name,
                    ep.role,
                    ep.hours_allocated
                FROM employees e
                JOIN employee_projects ep ON e.id = ep.employee_id
                JOIN projects p ON ep.project_id = p.id
                ORDER BY e.name
            '''
            
            projects_df = pd.read_sql_query(join_query, conn)
            print(f"\nEmployee-Project Assignments: {len(projects_df)} records")
            
            return df, projects_df
    
    def backup_and_restore(self):
        """Database backup and restore operations"""
        
        print("\n=== Backup and Restore Operations ===")
        
        # Backup to JSON
        with sqlite3.connect(self.db_name) as conn:
            employees_df = pd.read_sql_query('SELECT * FROM employees', conn)
            projects_df = pd.read_sql_query('SELECT * FROM projects', conn)
            
            backup_data = {
                'employees': employees_df.to_dict('records'),
                'projects': projects_df.to_dict('records'),
                'backup_timestamp': datetime.now().isoformat()
            }
            
            with open('database_backup.json', 'w') as f:
                json.dump(backup_data, f, indent=2, default=str)
            
            print("Database backed up to database_backup.json")
        
        return backup_data

### Exercise 2: SQLAlchemy ORM Operations

```python
# sqlalchemy_orm.py
from sqlalchemy import create_engine, Column, Integer, String, Float, Date, DateTime, ForeignKey, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
import pandas as pd

Base = declarative_base()

class Employee(Base):
    __tablename__ = 'orm_employees'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    department = Column(String(50), nullable=False)
    salary = Column(Float, nullable=False)
    hire_date = Column(Date, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationship
    project_assignments = relationship("ProjectAssignment", back_populates="employee")

class Project(Base):
    __tablename__ = 'orm_projects'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    description = Column(Text)
    budget = Column(Float, nullable=False)
    status = Column(String(20), default='Active')
    
    # Relationship
    project_assignments = relationship("ProjectAssignment", back_populates="project")

class ProjectAssignment(Base):
    __tablename__ = 'orm_project_assignments'
    
    id = Column(Integer, primary_key=True)
    employee_id = Column(Integer, ForeignKey('orm_employees.id'))
    project_id = Column(Integer, ForeignKey('orm_projects.id'))
    role = Column(String(50), nullable=False)
    hours_allocated = Column(Float, default=0)
    
    # Relationships
    employee = relationship("Employee", back_populates="project_assignments")
    project = relationship("Project", back_populates="project_assignments")

class SQLAlchemyORM:
    """SQLAlchemy ORM operations"""
    
    def __init__(self, db_url='sqlite:///orm_company.db'):
        self.engine = create_engine(db_url)
        Base.metadata.create_all(self.engine)
        Session = sessionmaker(bind=self.engine)
        self.session = Session()
        self.setup_sample_data()
    
    def setup_sample_data(self):
        """Create sample data using ORM"""
        
        # Check if data already exists
        if self.session.query(Employee).count() > 0:
            return
        
        # Create employees
        employees = [
            Employee(name='Alice Johnson', email='alice.orm@company.com', 
                    department='Engineering', salary=95000, hire_date=datetime(2022, 1, 15).date()),
            Employee(name='Bob Smith', email='bob.orm@company.com', 
                    department='Marketing', salary=75000, hire_date=datetime(2022, 3, 1).date()),
            Employee(name='Charlie Brown', email='charlie.orm@company.com', 
                    department='Engineering', salary=105000, hire_date=datetime(2021, 11, 20).date())
        ]
        
        # Create projects
        projects = [
            Project(name='AI Platform', description='ML platform development', budget=500000),
            Project(name='Mobile App', description='Customer mobile app', budget=300000),
            Project(name='Data Migration', description='Legacy migration', budget=150000, status='Completed')
        ]
        
        # Add to session
        for emp in employees:
            self.session.add(emp)
        for proj in projects:
            self.session.add(proj)
        
        self.session.commit()
        
        # Create project assignments
        assignments = [
            ProjectAssignment(employee_id=1, project_id=1, role='Lead Developer', hours_allocated=40),
            ProjectAssignment(employee_id=2, project_id=2, role='Marketing Lead', hours_allocated=35),
            ProjectAssignment(employee_id=3, project_id=1, role='Senior Developer', hours_allocated=40)
        ]
        
        for assignment in assignments:
            self.session.add(assignment)
        
        self.session.commit()
    
    def orm_queries(self):
        """Demonstrate ORM query operations"""
        
        print("=== SQLAlchemy ORM Queries ===")
        
        # Basic queries
        all_employees = self.session.query(Employee).all()
        print(f"Total employees: {len(all_employees)}")
        
        # Filtered queries
        engineers = self.session.query(Employee).filter(Employee.department == 'Engineering').all()
        print(f"Engineers: {len(engineers)}")
        
        # Join queries
        employee_projects = self.session.query(Employee, Project, ProjectAssignment)\
            .join(ProjectAssignment)\
            .join(Project)\
            .all()
        
        print(f"Employee-Project assignments: {len(employee_projects)}")
        
        # Aggregation queries
        from sqlalchemy import func
        dept_stats = self.session.query(
            Employee.department,
            func.count(Employee.id).label('count'),
            func.avg(Employee.salary).label('avg_salary')
        ).group_by(Employee.department).all()
        
        print("Department Statistics:")
        for dept, count, avg_sal in dept_stats:
            print(f"  {dept}: {count} employees, ${avg_sal:.2f} avg salary")
        
        return all_employees, engineers, employee_projects
    
    def bulk_operations(self):
        """Bulk insert and update operations"""
        
        print("\n=== Bulk Operations ===")
        
        # Bulk insert
        new_employees = [
            Employee(name=f'Employee_{i}', email=f'emp{i}@company.com', 
                    department='Operations', salary=60000, hire_date=datetime.now().date())
            for i in range(10, 15)
        ]
        
        self.session.bulk_save_objects(new_employees)
        self.session.commit()
        
        # Bulk update
        self.session.query(Employee)\
            .filter(Employee.department == 'Operations')\
            .update({Employee.salary: Employee.salary * 1.05})
        
        self.session.commit()
        
        print("Bulk operations completed")

### Exercise 3: MongoDB Operations

```python
# mongodb_operations.py
from pymongo import MongoClient
import pandas as pd
from datetime import datetime, timedelta
import json

class MongoDBOperations:
    """Comprehensive MongoDB operations"""
    
    def __init__(self, connection_string='mongodb://localhost:27017/', db_name='company_nosql'):
        try:
            self.client = MongoClient(connection_string, serverSelectionTimeoutMS=5000)
            # Test connection
            self.client.server_info()
            self.db = self.client[db_name]
            self.setup_collections()
            print("Connected to MongoDB successfully")
        except Exception as e:
            print(f"MongoDB connection failed: {e}")
            print("Using simulation mode...")
            self.simulate_mongodb()
    
    def simulate_mongodb(self):
        """Simulate MongoDB operations for environments without MongoDB"""
        
        print("=== MongoDB Simulation Mode ===")
        
        # Simulate document operations
        employees_docs = [
            {
                "_id": i,
                "name": f"Employee_{i}",
                "email": f"emp{i}@company.com",
                "department": ["Engineering", "Marketing", "HR"][i % 3],
                "salary": 70000 + (i * 1000),
                "skills": ["Python", "SQL", "MongoDB"][:i%3+1],
                "projects": [{"name": f"Project_{j}", "role": "Developer"} for j in range(i%3+1)],
                "created_at": datetime.now()
            }
            for i in range(1, 11)
        ]
        
        print(f"Simulated {len(employees_docs)} employee documents")
        
        # Simulate aggregation
        dept_stats = {}
        for doc in employees_docs:
            dept = doc['department']
            if dept not in dept_stats:
                dept_stats[dept] = {'count': 0, 'total_salary': 0}
            dept_stats[dept]['count'] += 1
            dept_stats[dept]['total_salary'] += doc['salary']
        
        for dept, stats in dept_stats.items():
            avg_salary = stats['total_salary'] / stats['count']
            print(f"{dept}: {stats['count']} employees, ${avg_salary:.2f} avg salary")
        
        return employees_docs
    
    def setup_collections(self):
        """Setup MongoDB collections with sample data"""
        
        # Employee documents
        employees_collection = self.db.employees
        
        # Clear existing data
        employees_collection.delete_many({})
        
        # Insert sample documents
        employees_docs = [
            {
                "name": "Alice Johnson",
                "email": "alice.mongo@company.com",
                "department": "Engineering",
                "salary": 95000,
                "skills": ["Python", "Machine Learning", "Docker"],
                "projects": [
                    {"name": "AI Platform", "role": "Lead Developer", "status": "Active"},
                    {"name": "Data Pipeline", "role": "Architect", "status": "Completed"}
                ],
                "address": {
                    "street": "123 Tech St",
                    "city": "San Francisco",
                    "state": "CA",
                    "zip": "94105"
                },
                "created_at": datetime.now(),
                "last_updated": datetime.now()
            },
            {
                "name": "Bob Smith",
                "email": "bob.mongo@company.com",
                "department": "Marketing",
                "salary": 75000,
                "skills": ["Digital Marketing", "Analytics", "SQL"],
                "projects": [
                    {"name": "Campaign Analytics", "role": "Marketing Lead", "status": "Active"}
                ],
                "address": {
                    "street": "456 Business Ave",
                    "city": "New York",
                    "state": "NY",
                    "zip": "10001"
                },
                "created_at": datetime.now(),
                "last_updated": datetime.now()
            }
        ]
        
        employees_collection.insert_many(employees_docs)
        
        print("MongoDB collections setup completed")
    
    def document_operations(self):
        """MongoDB document CRUD operations"""
        
        print("=== MongoDB Document Operations ===")
        
        employees = self.db.employees
        
        # CREATE
        new_employee = {
            "name": "Charlie Brown",
            "email": "charlie.mongo@company.com",
            "department": "Engineering",
            "salary": 105000,
            "skills": ["Java", "Kubernetes", "MongoDB"],
            "projects": [],
            "created_at": datetime.now()
        }
        
        result = employees.insert_one(new_employee)
        print(f"Inserted employee with ID: {result.inserted_id}")
        
        # READ
        engineer_count = employees.count_documents({"department": "Engineering"})
        print(f"Engineers in database: {engineer_count}")
        
        # Find with complex query
        skilled_engineers = employees.find({
            "department": "Engineering",
            "skills": {"$in": ["Python", "Machine Learning"]}
        })
        
        print("Engineers with Python/ML skills:")
        for engineer in skilled_engineers:
            print(f"  - {engineer['name']}: {engineer['skills']}")
        
        # UPDATE
        update_result = employees.update_many(
            {"department": "Engineering"},
            {"$mul": {"salary": 1.1}, "$set": {"last_updated": datetime.now()}}
        )
        print(f"Updated {update_result.modified_count} engineering salaries")
        
        # DELETE
        delete_result = employees.delete_one({"name": "Charlie Brown"})
        print(f"Deleted {delete_result.deleted_count} document")
    
    def aggregation_operations(self):
        """MongoDB aggregation pipeline operations"""
        
        print("\n=== MongoDB Aggregation Operations ===")
        
        employees = self.db.employees
        
        # Aggregation pipeline
        pipeline = [
            # Group by department
            {
                "$group": {
                    "_id": "$department",
                    "count": {"$sum": 1},
                    "avg_salary": {"$avg": "$salary"},
                    "total_salary": {"$sum": "$salary"},
                    "employees": {"$push": "$name"}
                }
            },
            # Sort by average salary
            {"$sort": {"avg_salary": -1}},
            # Add computed fields
            {
                "$addFields": {
                    "salary_budget": {"$multiply": ["$avg_salary", "$count"]}
                }
            }
        ]
        
        dept_stats = list(employees.aggregate(pipeline))
        
        print("Department Statistics (Aggregation):")
        for dept in dept_stats:
            print(f"Department: {dept['_id']}")
            print(f"  Employees: {dept['count']}")
            print(f"  Average Salary: ${dept['avg_salary']:.2f}")
            print(f"  Total Budget: ${dept['total_salary']:.2f}")
            print(f"  Team: {', '.join(dept['employees'])}")
        
        return dept_stats

### Exercise 4: Database Integration Pipeline

```python
# database_integration.py
class DatabaseIntegrationPipeline:
    """Integrate multiple database systems"""
    
    def __init__(self):
        self.sqlite_ops = SQLiteOperations()
        self.sqlalchemy_ops = SQLAlchemyORM()
        try:
            self.mongo_ops = MongoDBOperations()
        except:
            print("MongoDB not available, using simulation")
            self.mongo_ops = None
    
    def data_synchronization(self):
        """Synchronize data across different database systems"""
        
        print("=== Database Integration Pipeline ===")
        
        # Extract data from SQLite
        with sqlite3.connect(self.sqlite_ops.db_name) as conn:
            sqlite_data = pd.read_sql_query('SELECT * FROM employees', conn)
        
        print(f"Extracted {len(sqlite_data)} records from SQLite")
        
        # Transform and load into SQLAlchemy
        for _, row in sqlite_data.iterrows():
            existing_emp = self.sqlalchemy_ops.session.query(Employee)\
                .filter(Employee.email == row['email']).first()
            
            if not existing_emp:
                new_emp = Employee(
                    name=row['name'],
                    email=row['email'],
                    department=row['department'],
                    salary=row['salary'],
                    hire_date=datetime.strptime(row['hire_date'], '%Y-%m-%d').date()
                )
                self.sqlalchemy_ops.session.add(new_emp)
        
        self.sqlalchemy_ops.session.commit()
        print("Data synchronized to SQLAlchemy ORM")
        
        # Sync to MongoDB (if available)
        if self.mongo_ops and hasattr(self.mongo_ops, 'db'):
            employees_collection = self.mongo_ops.db.employees_sync
            
            for _, row in sqlite_data.iterrows():
                doc = {
                    "name": row['name'],
                    "email": row['email'],
                    "department": row['department'],
                    "salary": row['salary'],
                    "hire_date": row['hire_date'],
                    "synced_at": datetime.now()
                }
                
                employees_collection.update_one(
                    {"email": row['email']},
                    {"$set": doc},
                    upsert=True
                )
            
            print("Data synchronized to MongoDB")
        
        return sqlite_data
    
    def cross_database_analytics(self):
        """Perform analytics across multiple databases"""
        
        print("\n=== Cross-Database Analytics ===")
        
        analytics_results = {}
        
        # SQLite analytics
        with sqlite3.connect(self.sqlite_ops.db_name) as conn:
            sqlite_stats = pd.read_sql_query('''
                SELECT department, COUNT(*) as count, AVG(salary) as avg_salary
                FROM employees GROUP BY department
            ''', conn)
            analytics_results['sqlite'] = sqlite_stats
        
        # SQLAlchemy analytics
        from sqlalchemy import func
        sqlalchemy_stats = self.sqlalchemy_ops.session.query(
            Employee.department,
            func.count(Employee.id).label('count'),
            func.avg(Employee.salary).label('avg_salary')
        ).group_by(Employee.department).all()
        
        analytics_results['sqlalchemy'] = pd.DataFrame(sqlalchemy_stats, 
                                                      columns=['department', 'count', 'avg_salary'])
        
        print("Analytics comparison:")
        print("SQLite results:")
        print(analytics_results['sqlite'])
        print("\nSQLAlchemy results:")
        print(analytics_results['sqlalchemy'])
        
        return analytics_results

if __name__ == "__main__":
    # Run all exercises
    print("Database Integration Lab - All Exercises")
    print("=" * 50)
    
    # Exercise 1: SQLite
    sqlite_ops = SQLiteOperations()
    sqlite_ops.crud_operations()
    sqlite_ops.advanced_queries()
    sqlite_ops.backup_and_restore()
    
    # Exercise 2: SQLAlchemy ORM
    orm_ops = SQLAlchemyORM()
    orm_ops.orm_queries()
    orm_ops.bulk_operations()
    
    # Exercise 3: MongoDB
    try:
        mongo_ops = MongoDBOperations()
        mongo_ops.document_operations()
        mongo_ops.aggregation_operations()
    except Exception as e:
        print(f"MongoDB operations skipped: {e}")
    
    # Exercise 4: Integration
    integration = DatabaseIntegrationPipeline()
    integration.data_synchronization()
    integration.cross_database_analytics()
    
    print("\n" + "=" * 50)
    print("Database Integration Lab completed successfully! 🗄️")
```

---

## ✅ Verification Tests

```python
import unittest

class TestDatabaseOperations(unittest.TestCase):
    
    def test_sqlite_operations(self):
        """Test SQLite CRUD operations"""
        ops = SQLiteOperations('test.db')
        
        # Test connection and table creation
        with sqlite3.connect('test.db') as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
            tables = cursor.fetchall()
            
        self.assertGreater(len(tables), 0)
    
    def test_sqlalchemy_orm(self):
        """Test SQLAlchemy ORM operations"""
        orm_ops = SQLAlchemyORM('sqlite:///test_orm.db')
        
        # Test employee creation and query
        all_employees = orm_ops.session.query(Employee).all()
        self.assertGreater(len(all_employees), 0)
    
    def test_data_integration(self):
        """Test database integration pipeline"""
        pipeline = DatabaseIntegrationPipeline()
        
        # Test synchronization
        result = pipeline.data_synchronization()
        self.assertIsNotNone(result)

if __name__ == "__main__":
    unittest.main()
```

---

## 🏆 Advanced Challenge: Complete Database Management System

```python
# database_management_challenge.py
class DatabaseManagementChallenge:
    """Complete database management system with multi-database support"""
    
    def __init__(self):
        self.setup_multi_database_environment()
    
    def comprehensive_data_management(self):
        """Implement complete data management solution"""
        
        # 1. Database schema design and optimization
        schema_design = self.design_optimal_schemas()
        
        # 2. Data migration and ETL processes
        migration_results = self.execute_data_migration()
        
        # 3. Performance optimization and indexing
        optimization_results = self.optimize_database_performance()
        
        # 4. Data consistency and validation
        validation_results = self.validate_data_consistency()
        
        # 5. Backup and disaster recovery
        backup_strategy = self.implement_backup_strategy()
        
        return {
            'schema_design': schema_design,
            'migration_results': migration_results,
            'optimization': optimization_results,
            'validation': validation_results,
            'backup_strategy': backup_strategy
        }

# Challenge scoring: 100 points for complete implementation
```

---

## 💡 Professional Tips

### Performance Optimization
- Use appropriate indexes for frequently queried columns
- Implement connection pooling for high-traffic applications
- Use prepared statements to prevent SQL injection
- Monitor and optimize slow queries

### Best Practices
- Always use parameterized queries
- Implement proper error handling and rollbacks
- Use transactions for data consistency
- Document database schema and relationships

---

*Master database integration with Python! 🗄️*
