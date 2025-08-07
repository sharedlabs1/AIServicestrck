# Pandas: DataFrames, Series & Data Manipulation Mastery

## 📋 Lab Information

- **Module**: Python Core Programming - Data Analysis Fundamentals
- **Lab Number**: 13
- **Difficulty Level**: Intermediate-Advanced
- **Estimated Time**: 4-5 hours
- **Created**: 2025-08-07
- **Python Version**: 3.8+
- **Key Libraries**: Pandas, NumPy, Matplotlib, Seaborn

---

## 🎯 Learning Objectives

Master comprehensive data manipulation and analysis:

1. **DataFrame & Series Fundamentals**: Creation, indexing, and basic operations
2. **Data Import/Export**: Reading from various sources (CSV, JSON, Excel, databases)
3. **Data Cleaning & Preprocessing**: Handling missing data, duplicates, and data types
4. **Advanced Data Manipulation**: Grouping, aggregation, merging, and pivoting
5. **Time Series Analysis**: Date/time handling and temporal data operations

---

## 🔧 Environment Setup

```bash
# Install comprehensive data analysis stack
pip install pandas==2.0.3 numpy==1.24.3 matplotlib==3.7.1 seaborn==0.12.2
pip install openpyxl==3.1.2 xlsxwriter==3.1.2 sqlalchemy==2.0.15
pip install jupyter==1.0.0 ipywidgets==8.0.6

# Verify installation
python -c "import pandas as pd; print(f'Pandas: {pd.__version__}')"
```

---

## 🚀 Lab Exercises

### Exercise 1: Pandas Fundamentals and Data Structures

```python
# pandas_fundamentals.py
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

class PandasFundamentals:
    """Master Pandas fundamentals and core data structures"""
    
    @staticmethod
    def series_operations():
        """Comprehensive Series operations and methods"""
        
        print("=== Pandas Series Operations ===")
        
        # Create Series from different sources
        data_list = [10, 20, 30, 40, 50]
        series_from_list = pd.Series(data_list, index=['a', 'b', 'c', 'd', 'e'])
        
        data_dict = {'Apple': 150, 'Google': 2800, 'Microsoft': 350, 'Amazon': 3300}
        series_from_dict = pd.Series(data_dict)
        
        print(f"Series from list:\n{series_from_list}\n")
        print(f"Stock prices:\n{series_from_dict}\n")
        
        # Series operations and methods
        print("Advanced Series Operations:")
        print(f"Mathematical operations: {series_from_list * 2}")
        print(f"Boolean indexing: {series_from_dict[series_from_dict > 1000]}")
        
        # Statistical operations
        print(f"Statistics: Mean={series_from_list.mean()}, Std={series_from_list.std():.2f}")
        
        return series_from_list, series_from_dict
    
    @staticmethod
    def dataframe_operations():
        """Comprehensive DataFrame operations"""
        
        print("\n=== DataFrame Operations ===")
        
        # Create DataFrame from dictionary
        employee_data = {
            'Name': ['Alice', 'Bob', 'Charlie', 'Diana', 'Eve'],
            'Age': [25, 30, 35, 28, 32],
            'Department': ['Engineering', 'Marketing', 'Engineering', 'HR', 'Marketing'],
            'Salary': [75000, 65000, 85000, 60000, 70000],
            'Years_Experience': [3, 5, 8, 2, 6]
        }
        
        df = pd.DataFrame(employee_data)
        print(f"Employee DataFrame:\n{df}\n")
        
        # DataFrame information and statistics
        print("DataFrame Analysis:")
        print(f"Shape: {df.shape}")
        print(f"Info:\n{df.info()}")
        print(f"Description:\n{df.describe()}")
        
        # Advanced operations
        df['Salary_Per_Year_Experience'] = df['Salary'] / df['Years_Experience']
        df['Salary_Category'] = pd.cut(df['Salary'], 
                                     bins=[0, 65000, 75000, float('inf')],
                                     labels=['Low', 'Medium', 'High'])
        
        print(f"Enhanced DataFrame:\n{df}")
        
        return df

### Exercise 2: Data Import/Export and File Operations

```python
# data_io_operations.py
class DataIOOperations:
    """Master data import/export operations"""
    
    @staticmethod
    def csv_operations():
        """CSV import/export with various options"""
        
        print("=== CSV Operations ===")
        
        # Create sample data
        sales_data = pd.DataFrame({
            'Date': pd.date_range('2023-01-01', periods=100),
            'Product': np.random.choice(['Laptop', 'Phone', 'Tablet'], 100),
            'Region': np.random.choice(['North', 'South', 'East', 'West'], 100),
            'Sales': np.random.randint(1000, 5000, 100),
            'Profit': np.random.randint(100, 1000, 100)
        })
        
        # Export to CSV with different options
        sales_data.to_csv('sales_basic.csv', index=False)
        sales_data.to_csv('sales_custom.csv', 
                         index=False, 
                         sep=';',
                         date_format='%Y-%m-%d')
        
        # Import CSV with parsing options
        imported_basic = pd.read_csv('sales_basic.csv', parse_dates=['Date'])
        imported_custom = pd.read_csv('sales_custom.csv', 
                                    sep=';',
                                    parse_dates=['Date'])
        
        print(f"Basic CSV import shape: {imported_basic.shape}")
        print(f"Custom CSV import shape: {imported_custom.shape}")
        
        return sales_data, imported_basic
    
    @staticmethod
    def excel_operations():
        """Excel import/export with multiple sheets"""
        
        print("\n=== Excel Operations ===")
        
        # Create multiple datasets
        customers = pd.DataFrame({
            'Customer_ID': range(1, 101),
            'Name': [f'Customer_{i}' for i in range(1, 101)],
            'Age': np.random.randint(18, 80, 100),
            'City': np.random.choice(['NYC', 'LA', 'Chicago'], 100)
        })
        
        orders = pd.DataFrame({
            'Order_ID': range(1, 201),
            'Customer_ID': np.random.randint(1, 101, 200),
            'Product': np.random.choice(['A', 'B', 'C'], 200),
            'Amount': np.random.uniform(50, 500, 200)
        })
        
        # Export to Excel with multiple sheets
        with pd.ExcelWriter('business_data.xlsx', engine='openpyxl') as writer:
            customers.to_excel(writer, sheet_name='Customers', index=False)
            orders.to_excel(writer, sheet_name='Orders', index=False)
            
            # Summary sheet
            summary = orders.groupby('Product')['Amount'].agg(['sum', 'mean', 'count'])
            summary.to_excel(writer, sheet_name='Summary')
        
        # Import from Excel
        excel_data = pd.read_excel('business_data.xlsx', sheet_name=None)
        
        print(f"Excel sheets imported: {list(excel_data.keys())}")
        print(f"Customers shape: {excel_data['Customers'].shape}")
        print(f"Orders shape: {excel_data['Orders'].shape}")
        
        return customers, orders, excel_data

### Exercise 3: Data Cleaning and Preprocessing

```python
# data_cleaning.py
class DataCleaning:
    """Advanced data cleaning and preprocessing techniques"""
    
    @staticmethod
    def handle_missing_data():
        """Comprehensive missing data handling"""
        
        print("=== Missing Data Handling ===")
        
        # Create dataset with missing values
        data = pd.DataFrame({
            'A': [1, 2, np.nan, 4, 5, np.nan, 7, 8, 9, 10],
            'B': [1, np.nan, 3, np.nan, 5, 6, np.nan, 8, 9, 10],
            'C': ['x', 'y', None, 'z', 'x', 'y', None, 'z', 'x', 'y'],
            'D': [10, 20, 30, np.nan, 50, 60, 70, 80, np.nan, 100]
        })
        
        print(f"Original data:\n{data}\n")
        
        # Missing data analysis
        missing_analysis = pd.DataFrame({
            'Missing_Count': data.isnull().sum(),
            'Missing_Percentage': (data.isnull().sum() / len(data)) * 100
        })
        print(f"Missing data analysis:\n{missing_analysis}\n")
        
        # Different handling strategies
        strategies = {}
        
        # Drop strategies
        strategies['drop_any'] = data.dropna()
        strategies['drop_thresh'] = data.dropna(thresh=3)  # Keep rows with at least 3 non-null values
        
        # Fill strategies
        strategies['fill_forward'] = data.fillna(method='ffill')
        strategies['fill_mean'] = data.fillna(data.mean(numeric_only=True))
        
        # Advanced filling
        fill_dict = {
            'A': data['A'].median(),
            'B': data['B'].mean(),
            'C': data['C'].mode()[0] if not data['C'].mode().empty else 'unknown',
            'D': data['D'].interpolate().mean()
        }
        strategies['fill_custom'] = data.fillna(fill_dict)
        
        for name, result in strategies.items():
            print(f"{name} strategy result:\n{result}\n")
        
        return data, strategies
    
    @staticmethod
    def data_type_conversion():
        """Data type optimization and conversion"""
        
        print("=== Data Type Conversion ===")
        
        # Create sample data with mixed types
        data = pd.DataFrame({
            'integers': ['1', '2', '3', '4', '5'],
            'floats': ['1.1', '2.2', '3.3', '4.4', '5.5'],
            'categories': ['A', 'B', 'A', 'C', 'B'],
            'dates': ['2023-01-01', '2023-01-02', '2023-01-03', '2023-01-04', '2023-01-05'],
            'booleans': ['True', 'False', 'True', 'False', 'True']
        })
        
        print(f"Original data types:\n{data.dtypes}\n")
        
        # Convert data types
        data['integers'] = pd.to_numeric(data['integers'])
        data['floats'] = pd.to_numeric(data['floats'])
        data['categories'] = data['categories'].astype('category')
        data['dates'] = pd.to_datetime(data['dates'])
        data['booleans'] = data['booleans'].map({'True': True, 'False': False})
        
        print(f"Converted data types:\n{data.dtypes}\n")
        print(f"Final data:\n{data}")
        
        return data

### Exercise 4: Advanced Data Manipulation

```python
# advanced_manipulation.py
class AdvancedDataManipulation:
    """Advanced data manipulation techniques"""
    
    def __init__(self):
        self.setup_sample_data()
    
    def setup_sample_data(self):
        """Create comprehensive sample datasets"""
        
        # Sales dataset
        np.random.seed(42)
        self.sales = pd.DataFrame({
            'Date': pd.date_range('2023-01-01', periods=365),
            'Product': np.random.choice(['Laptop', 'Phone', 'Tablet', 'Watch'], 365),
            'Region': np.random.choice(['North', 'South', 'East', 'West'], 365),
            'Salesperson': np.random.choice(['Alice', 'Bob', 'Charlie', 'Diana'], 365),
            'Units_Sold': np.random.randint(1, 20, 365),
            'Unit_Price': np.random.uniform(100, 1000, 365),
            'Cost': np.random.uniform(50, 500, 365)
        })
        
        self.sales['Revenue'] = self.sales['Units_Sold'] * self.sales['Unit_Price']
        self.sales['Profit'] = self.sales['Revenue'] - (self.sales['Units_Sold'] * self.sales['Cost'])
    
    def groupby_operations(self):
        """Advanced groupby operations"""
        
        print("=== Advanced GroupBy Operations ===")
        
        # Basic groupby
        product_stats = self.sales.groupby('Product').agg({
            'Revenue': ['sum', 'mean', 'std'],
            'Units_Sold': ['sum', 'mean'],
            'Profit': ['sum', 'mean']
        }).round(2)
        
        print(f"Product statistics:\n{product_stats}\n")
        
        # Multiple groupby
        region_product_stats = self.sales.groupby(['Region', 'Product']).agg({
            'Revenue': 'sum',
            'Profit': 'mean'
        }).round(2)
        
        print(f"Region-Product statistics:\n{region_product_stats.head(10)}\n")
        
        # Custom aggregation functions
        def profit_margin(x):
            return (x['Profit'].sum() / x['Revenue'].sum()) * 100
        
        custom_stats = self.sales.groupby('Product').apply(profit_margin)
        print(f"Profit margins by product:\n{custom_stats}\n")
        
        # Time-based groupby
        monthly_performance = self.sales.set_index('Date').groupby(pd.Grouper(freq='M')).agg({
            'Revenue': 'sum',
            'Units_Sold': 'sum',
            'Profit': 'sum'
        })
        
        print(f"Monthly performance:\n{monthly_performance.head()}")
        
        return product_stats, monthly_performance
    
    def pivot_operations(self):
        """Pivot tables and cross-tabulations"""
        
        print("\n=== Pivot Operations ===")
        
        # Basic pivot table
        pivot_basic = pd.pivot_table(
            self.sales,
            values='Revenue',
            index='Product',
            columns='Region',
            aggfunc='sum',
            fill_value=0
        )
        
        print(f"Basic pivot table:\n{pivot_basic}\n")
        
        # Multi-level pivot
        pivot_advanced = pd.pivot_table(
            self.sales,
            values=['Revenue', 'Profit'],
            index=['Product', 'Salesperson'],
            columns='Region',
            aggfunc={'Revenue': 'sum', 'Profit': 'mean'},
            fill_value=0
        )
        
        print(f"Advanced pivot table:\n{pivot_advanced.head()}\n")
        
        # Cross-tabulation
        crosstab = pd.crosstab(
            self.sales['Product'],
            self.sales['Region'],
            values=self.sales['Units_Sold'],
            aggfunc='sum',
            normalize='index'
        )
        
        print(f"Cross-tabulation (normalized):\n{crosstab}")
        
        return pivot_basic, pivot_advanced

### Exercise 5: Time Series Analysis

```python
# time_series_analysis.py
class TimeSeriesAnalysis:
    """Advanced time series operations"""
    
    @staticmethod
    def datetime_operations():
        """Comprehensive datetime operations"""
        
        print("=== DateTime Operations ===")
        
        # Create time series data
        dates = pd.date_range('2023-01-01', periods=365, freq='D')
        ts_data = pd.DataFrame({
            'Date': dates,
            'Value': np.random.randn(365).cumsum() + 100,
            'Volume': np.random.randint(1000, 10000, 365)
        })
        
        # Set datetime index
        ts_data.set_index('Date', inplace=True)
        
        # Extract datetime components
        ts_data['Year'] = ts_data.index.year
        ts_data['Month'] = ts_data.index.month
        ts_data['DayOfWeek'] = ts_data.index.dayofweek
        ts_data['Quarter'] = ts_data.index.quarter
        
        print(f"Time series data with datetime components:\n{ts_data.head()}\n")
        
        # Resampling operations
        monthly_avg = ts_data.resample('M').mean()
        weekly_sum = ts_data.resample('W').sum()
        quarterly_stats = ts_data.resample('Q').agg({
            'Value': ['mean', 'std', 'min', 'max'],
            'Volume': ['sum', 'mean']
        })
        
        print(f"Monthly averages:\n{monthly_avg.head()}\n")
        print(f"Quarterly statistics:\n{quarterly_stats}")
        
        return ts_data, monthly_avg, quarterly_stats
    
    @staticmethod
    def rolling_operations():
        """Rolling window operations"""
        
        print("\n=== Rolling Operations ===")
        
        # Create sample time series
        dates = pd.date_range('2023-01-01', periods=100, freq='D')
        data = pd.DataFrame({
            'Price': np.random.randn(100).cumsum() + 100,
            'Volume': np.random.randint(1000, 5000, 100)
        }, index=dates)
        
        # Rolling statistics
        data['MA_7'] = data['Price'].rolling(window=7).mean()
        data['MA_30'] = data['Price'].rolling(window=30).mean()
        data['Rolling_Std'] = data['Price'].rolling(window=7).std()
        data['Rolling_Min'] = data['Price'].rolling(window=7).min()
        data['Rolling_Max'] = data['Price'].rolling(window=7).max()
        
        # Expanding operations
        data['Expanding_Mean'] = data['Price'].expanding().mean()
        data['Expanding_Std'] = data['Price'].expanding().std()
        
        print(f"Rolling operations data:\n{data.head(10)}")
        
        return data

# Enterprise Challenge: Complete Financial Analysis System
class FinancialAnalysisChallenge:
    """Complete financial data analysis system"""
    
    def __init__(self):
        self.load_financial_data()
    
    def load_financial_data(self):
        """Load comprehensive financial datasets"""
        
        # Stock price data
        np.random.seed(42)
        dates = pd.date_range('2022-01-01', '2023-12-31', freq='D')
        symbols = ['AAPL', 'GOOGL', 'MSFT', 'AMZN', 'TSLA']
        
        self.stock_data = pd.DataFrame(index=dates)
        
        for symbol in symbols:
            # Generate realistic price movements
            returns = np.random.normal(0.001, 0.02, len(dates))
            prices = 100 * np.exp(np.cumsum(returns))
            self.stock_data[f'{symbol}_Price'] = prices
            self.stock_data[f'{symbol}_Volume'] = np.random.randint(1000000, 50000000, len(dates))
        
        # Portfolio data
        self.portfolio = pd.DataFrame({
            'Symbol': symbols,
            'Shares': [100, 50, 150, 75, 200],
            'Purchase_Price': [150, 2800, 300, 3200, 800],
            'Purchase_Date': pd.to_datetime(['2022-01-15', '2022-02-01', '2022-01-30', '2022-03-15', '2022-02-15'])
        })
    
    def comprehensive_analysis(self):
        """Perform comprehensive financial analysis"""
        
        print("=== Comprehensive Financial Analysis ===")
        
        # 1. Calculate daily returns
        returns_data = pd.DataFrame(index=self.stock_data.index)
        
        for symbol in ['AAPL', 'GOOGL', 'MSFT', 'AMZN', 'TSLA']:
            price_col = f'{symbol}_Price'
            returns_data[f'{symbol}_Return'] = self.stock_data[price_col].pct_change()
        
        # 2. Portfolio performance
        portfolio_value = pd.DataFrame(index=self.stock_data.index)
        
        for _, row in self.portfolio.iterrows():
            symbol = row['Symbol']
            shares = row['Shares']
            price_col = f'{symbol}_Price'
            portfolio_value[f'{symbol}_Value'] = self.stock_data[price_col] * shares
        
        portfolio_value['Total_Value'] = portfolio_value.sum(axis=1)
        portfolio_value['Daily_Return'] = portfolio_value['Total_Value'].pct_change()
        
        # 3. Risk metrics
        risk_metrics = {}
        
        # Portfolio statistics
        risk_metrics['Annual_Return'] = portfolio_value['Daily_Return'].mean() * 252
        risk_metrics['Annual_Volatility'] = portfolio_value['Daily_Return'].std() * np.sqrt(252)
        risk_metrics['Sharpe_Ratio'] = risk_metrics['Annual_Return'] / risk_metrics['Annual_Volatility']
        
        # Value at Risk (95% confidence)
        risk_metrics['VaR_95'] = portfolio_value['Daily_Return'].quantile(0.05)
        
        # Maximum drawdown
        cumulative_returns = (1 + portfolio_value['Daily_Return']).cumprod()
        running_max = cumulative_returns.expanding().max()
        drawdown = (cumulative_returns - running_max) / running_max
        risk_metrics['Max_Drawdown'] = drawdown.min()
        
        print(f"Portfolio Risk Metrics:")
        for metric, value in risk_metrics.items():
            print(f"{metric}: {value:.4f}")
        
        # 4. Correlation analysis
        correlation_matrix = returns_data.corr()
        print(f"\nStock Correlation Matrix:\n{correlation_matrix}")
        
        # 5. Performance attribution
        individual_performance = {}
        for _, row in self.portfolio.iterrows():
            symbol = row['Symbol']
            purchase_price = row['Purchase_Price']
            current_price = self.stock_data[f'{symbol}_Price'].iloc[-1]
            
            total_return = (current_price - purchase_price) / purchase_price
            individual_performance[symbol] = {
                'Purchase_Price': purchase_price,
                'Current_Price': current_price,
                'Total_Return': total_return,
                'Value': current_price * row['Shares']
            }
        
        performance_df = pd.DataFrame(individual_performance).T
        print(f"\nIndividual Stock Performance:\n{performance_df}")
        
        return {
            'portfolio_value': portfolio_value,
            'risk_metrics': risk_metrics,
            'correlation_matrix': correlation_matrix,
            'individual_performance': performance_df
        }

if __name__ == "__main__":
    # Run all exercises
    print("Pandas Comprehensive Lab - All Exercises")
    print("=" * 50)
    
    # Exercise 1: Fundamentals
    fundamentals = PandasFundamentals()
    fundamentals.series_operations()
    df = fundamentals.dataframe_operations()
    
    # Exercise 2: Data I/O
    io_ops = DataIOOperations()
    io_ops.csv_operations()
    io_ops.excel_operations()
    
    # Exercise 3: Data Cleaning
    cleaning = DataCleaning()
    cleaning.handle_missing_data()
    cleaning.data_type_conversion()
    
    # Exercise 4: Advanced Manipulation
    manipulation = AdvancedDataManipulation()
    manipulation.groupby_operations()
    manipulation.pivot_operations()
    
    # Exercise 5: Time Series
    ts_analysis = TimeSeriesAnalysis()
    ts_analysis.datetime_operations()
    ts_analysis.rolling_operations()
    
    # Enterprise Challenge
    financial_challenge = FinancialAnalysisChallenge()
    challenge_results = financial_challenge.comprehensive_analysis()
    
    print("\n" + "=" * 50)
    print("Pandas Lab completed successfully! 📊")
```

---

## ✅ Verification Tests

```python
import unittest
import pandas as pd
import numpy as np

class TestPandasOperations(unittest.TestCase):
    
    def test_dataframe_creation(self):
        """Test DataFrame creation and basic operations"""
        data = {'A': [1, 2, 3], 'B': [4, 5, 6]}
        df = pd.DataFrame(data)
        
        self.assertEqual(df.shape, (3, 2))
        self.assertEqual(list(df.columns), ['A', 'B'])
        self.assertEqual(df['A'].sum(), 6)
    
    def test_data_filtering(self):
        """Test data filtering operations"""
        df = pd.DataFrame({'x': [1, 2, 3, 4, 5], 'y': [10, 20, 30, 40, 50]})
        filtered = df[df['x'] > 3]
        
        self.assertEqual(len(filtered), 2)
        self.assertEqual(filtered['x'].min(), 4)
    
    def test_groupby_operations(self):
        """Test groupby functionality"""
        df = pd.DataFrame({
            'category': ['A', 'B', 'A', 'B'],
            'values': [1, 2, 3, 4]
        })
        grouped = df.groupby('category')['values'].sum()
        
        self.assertEqual(grouped['A'], 4)
        self.assertEqual(grouped['B'], 6)
    
    def test_missing_data_handling(self):
        """Test missing data operations"""
        df = pd.DataFrame({'A': [1, 2, np.nan, 4], 'B': [1, np.nan, 3, 4]})
        
        # Test dropna
        dropped = df.dropna()
        self.assertEqual(len(dropped), 2)
        
        # Test fillna
        filled = df.fillna(0)
        self.assertEqual(filled.isnull().sum().sum(), 0)
    
    def test_merge_operations(self):
        """Test DataFrame merging"""
        df1 = pd.DataFrame({'key': ['A', 'B', 'C'], 'value1': [1, 2, 3]})
        df2 = pd.DataFrame({'key': ['A', 'B', 'D'], 'value2': [4, 5, 6]})
        
        # Inner merge
        inner_merged = pd.merge(df1, df2, on='key', how='inner')
        self.assertEqual(len(inner_merged), 2)
        
        # Outer merge
        outer_merged = pd.merge(df1, df2, on='key', how='outer')
        self.assertEqual(len(outer_merged), 4)

if __name__ == "__main__":
    unittest.main(verbosity=2)
```

---

## 🏆 Advanced Challenge: Complete Data Pipeline

```python
# data_pipeline_challenge.py
class DataPipelineChallenge:
    """Build a complete data processing pipeline"""
    
    def __init__(self):
        self.raw_data = self.generate_raw_data()
    
    def generate_raw_data(self):
        """Generate complex, messy dataset"""
        np.random.seed(42)
        
        # Simulate real-world messy data
        data = pd.DataFrame({
            'customer_id': np.random.randint(1, 1000, 5000),
            'transaction_date': pd.date_range('2022-01-01', periods=5000, freq='H'),
            'amount': np.random.exponential(100, 5000),
            'product_category': np.random.choice(['Electronics', 'Clothing', 'Books', 'Home', None], 5000, p=[0.3, 0.25, 0.2, 0.2, 0.05]),
            'payment_method': np.random.choice(['Credit', 'Debit', 'Cash', 'PayPal'], 5000),
            'customer_age': np.random.normal(40, 15, 5000),
            'region': np.random.choice(['North', 'South', 'East', 'West'], 5000)
        })
        
        # Introduce missing values and anomalies
        missing_indices = np.random.choice(data.index, size=250, replace=False)
        data.loc[missing_indices, 'amount'] = np.nan
        
        # Add outliers
        outlier_indices = np.random.choice(data.index, size=50, replace=False)
        data.loc[outlier_indices, 'amount'] = np.random.uniform(10000, 50000, 50)
        
        return data
    
    def full_pipeline(self):
        """Execute complete data processing pipeline"""
        
        print("=== Complete Data Processing Pipeline ===")
        
        # 1. Data Quality Assessment
        quality_report = self.assess_data_quality()
        
        # 2. Data Cleaning
        cleaned_data = self.clean_data()
        
        # 3. Feature Engineering
        enhanced_data = self.engineer_features(cleaned_data)
        
        # 4. Data Analysis
        analysis_results = self.analyze_data(enhanced_data)
        
        # 5. Generate Report
        self.generate_report(quality_report, analysis_results)
        
        return enhanced_data, analysis_results
    
    def assess_data_quality(self):
        """Assess data quality metrics"""
        
        quality_metrics = {
            'total_records': len(self.raw_data),
            'missing_values': self.raw_data.isnull().sum().to_dict(),
            'duplicate_records': self.raw_data.duplicated().sum(),
            'data_types': self.raw_data.dtypes.to_dict()
        }
        
        print(f"Data Quality Assessment:")
        print(f"Total Records: {quality_metrics['total_records']}")
        print(f"Missing Values: {quality_metrics['missing_values']}")
        print(f"Duplicate Records: {quality_metrics['duplicate_records']}")
        
        return quality_metrics
    
    def clean_data(self):
        """Clean and preprocess data"""
        
        cleaned = self.raw_data.copy()
        
        # Handle missing values
        cleaned['product_category'].fillna('Unknown', inplace=True)
        cleaned['amount'].fillna(cleaned['amount'].median(), inplace=True)
        
        # Remove outliers (amounts > 99th percentile)
        amount_99th = cleaned['amount'].quantile(0.99)
        cleaned = cleaned[cleaned['amount'] <= amount_99th]
        
        # Data type conversions
        cleaned['customer_age'] = cleaned['customer_age'].clip(18, 100).astype(int)
        
        # Remove duplicates
        cleaned.drop_duplicates(inplace=True)
        
        print(f"Data cleaned: {len(self.raw_data)} -> {len(cleaned)} records")
        
        return cleaned
    
    def engineer_features(self, data):
        """Create new features from existing data"""
        
        enhanced = data.copy()
        
        # Time-based features
        enhanced['hour'] = enhanced['transaction_date'].dt.hour
        enhanced['day_of_week'] = enhanced['transaction_date'].dt.dayofweek
        enhanced['month'] = enhanced['transaction_date'].dt.month
        enhanced['is_weekend'] = enhanced['day_of_week'].isin([5, 6])
        
        # Amount-based features
        enhanced['amount_log'] = np.log1p(enhanced['amount'])
        enhanced['amount_category'] = pd.cut(enhanced['amount'], 
                                           bins=[0, 50, 200, 500, float('inf')],
                                           labels=['Low', 'Medium', 'High', 'Very High'])
        
        # Customer features
        enhanced['age_group'] = pd.cut(enhanced['customer_age'],
                                     bins=[0, 25, 35, 50, 65, 100],
                                     labels=['Young', 'Adult', 'Middle', 'Senior', 'Elder'])
        
        print(f"Features engineered: {enhanced.shape[1]} total columns")
        
        return enhanced
    
    def analyze_data(self, data):
        """Perform comprehensive data analysis"""
        
        analysis = {}
        
        # Revenue analysis
        analysis['total_revenue'] = data['amount'].sum()
        analysis['avg_transaction'] = data['amount'].mean()
        analysis['transaction_count'] = len(data)
        
        # Category analysis
        analysis['category_performance'] = data.groupby('product_category')['amount'].agg(['sum', 'mean', 'count'])
        
        # Time-based analysis
        analysis['hourly_patterns'] = data.groupby('hour')['amount'].sum()
        analysis['monthly_trends'] = data.groupby('month')['amount'].sum()
        
        # Regional analysis
        analysis['regional_performance'] = data.groupby('region')['amount'].agg(['sum', 'mean'])
        
        # Customer insights
        analysis['age_group_spending'] = data.groupby('age_group')['amount'].agg(['sum', 'mean'])
        
        print("Analysis completed:")
        print(f"Total Revenue: ${analysis['total_revenue']:,.2f}")
        print(f"Average Transaction: ${analysis['avg_transaction']:.2f}")
        print(f"Transaction Count: {analysis['transaction_count']:,}")
        
        return analysis
    
    def generate_report(self, quality_report, analysis_results):
        """Generate comprehensive data report"""
        
        print("\n=== DATA PROCESSING REPORT ===")
        print(f"Report Generated: {pd.Timestamp.now()}")
        print("\n1. DATA QUALITY SUMMARY:")
        print(f"   - Original Records: {quality_report['total_records']:,}")
        print(f"   - Final Records: {analysis_results['transaction_count']:,}")
        print(f"   - Data Completeness: {((analysis_results['transaction_count']/quality_report['total_records'])*100):.1f}%")
        
        print("\n2. BUSINESS INSIGHTS:")
        print(f"   - Total Revenue: ${analysis_results['total_revenue']:,.2f}")
        print(f"   - Average Transaction: ${analysis_results['avg_transaction']:.2f}")
        
        print("\n3. TOP PERFORMING CATEGORIES:")
        top_categories = analysis_results['category_performance'].sort_values('sum', ascending=False)
        for category, row in top_categories.head(3).iterrows():
            print(f"   - {category}: ${row['sum']:,.2f} (${row['mean']:.2f} avg)")
        
        print("\n4. REGIONAL PERFORMANCE:")
        for region, row in analysis_results['regional_performance'].iterrows():
            print(f"   - {region}: ${row['sum']:,.2f} total")

# Challenge evaluation
def evaluate_data_pipeline_challenge():
    """Evaluate the complete data pipeline challenge"""
    
    pipeline = DataPipelineChallenge()
    
    try:
        enhanced_data, analysis_results = pipeline.full_pipeline()
        
        # Scoring criteria
        criteria = {
            'data_loading': True,
            'quality_assessment': True,
            'data_cleaning': enhanced_data is not None,
            'feature_engineering': 'amount_log' in enhanced_data.columns,
            'comprehensive_analysis': len(analysis_results) >= 5,
            'report_generation': True
        }
        
        score = sum(criteria.values()) * 16.67  # ~100 points total
        
        print(f"\nChallenge Evaluation:")
        print(f"Pipeline completed successfully: {all(criteria.values())}")
        print(f"Final dataset shape: {enhanced_data.shape}")
        print(f"Analysis components: {len(analysis_results)}")
        print(f"Challenge Score: {score:.0f}/100")
        
        return score >= 80  # Pass threshold
        
    except Exception as e:
        print(f"Pipeline execution failed: {e}")
        return False

if __name__ == "__main__":
    evaluate_data_pipeline_challenge()
```

---

## 💡 Professional Tips

### Performance Optimization
- Use vectorized operations instead of loops
- Leverage `.query()` for complex filtering
- Use categorical data types for memory efficiency
- Consider chunking for large datasets

### Best Practices
- Always validate data after import
- Use meaningful column names and indices
- Document data transformations
- Implement proper error handling

### Memory Management
- Use appropriate data types (int32 vs int64)
- Drop unnecessary columns early
- Use `pd.read_csv()` with `chunksize` for large files
- Consider using Parquet format for storage

---

## 🏆 Lab Completion

✅ **Checklist for Lab Completion**:
- [ ] Environment setup completed (20 points)
- [ ] Exercise 1: Pandas fundamentals mastered (40 points)
- [ ] Exercise 2: Data I/O operations (35 points)
- [ ] Exercise 3: Data cleaning techniques (40 points)
- [ ] Exercise 4: Advanced manipulation (45 points)
- [ ] Exercise 5: Time series analysis (35 points)
- [ ] Verification tests pass (50 points)
- [ ] Advanced challenge completed (100 points)
- [ ] Professional optimization techniques (15 points)

**Total Points**: 380

**Grading Scale**:
- A+ (95-100%): 361+ points
- A (90-94%): 342-360 points
- B+ (85-89%): 323-341 points
- B (80-84%): 304-322 points

---

*Master data manipulation with Pandas! 📊*
