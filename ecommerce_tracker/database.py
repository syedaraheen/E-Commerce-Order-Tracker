"""
Database module for E-Commerce Order Tracker
Handles SQLite database operations and schema creation
"""

import sqlite3
import pandas as pd
from typing import List, Dict, Any
import os


class EcommerceDatabase:
    """Handles all database operations for the e-commerce tracker"""
    
    def __init__(self, db_path: str = "ecommerce_tracker.db"):
        self.db_path = db_path
        self.connection = None
        self._create_tables()
    
    def _get_connection(self):
        """Get database connection"""
        if self.connection is None:
            self.connection = sqlite3.connect(self.db_path)
            self.connection.row_factory = sqlite3.Row  # Enable column access by name
        return self.connection
    
    def _create_tables(self):
        """Create all required tables"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        # Products table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS products (
                sku TEXT PRIMARY KEY,
                design_no TEXT,
                category TEXT,
                size TEXT,
                color TEXT,
                stock_level REAL,
                weight REAL,
                catalog TEXT
            )
        """)
        
        # Pricing table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS pricing (
                sku TEXT PRIMARY KEY,
                amazon_mrp REAL,
                flipkart_mrp REAL,
                myntra_mrp REAL,
                ajio_mrp REAL,
                paytm_mrp REAL,
                limeroad_mrp REAL,
                snapdeal_mrp REAL,
                amazon_fba_mrp REAL,
                final_mrp_old REAL,
                mrp_old REAL,
                FOREIGN KEY (sku) REFERENCES products (sku)
            )
        """)
        
        # Orders table (we'll create sample data since we don't have actual order data)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                order_id TEXT PRIMARY KEY,
                sku TEXT,
                date TEXT,
                quantity INTEGER,
                rate_per_piece REAL,
                gross_amount REAL,
                amount_paid REAL,
                fulfilled_by TEXT,
                currency TEXT DEFAULT 'INR',
                b2b_status TEXT DEFAULT 'B2C',
                FOREIGN KEY (sku) REFERENCES products (sku)
            )
        """)
        
        # Profitability table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS profitability (
                sku TEXT PRIMARY KEY,
                tp1_cost REAL,
                tp2_cost REAL,
                yearly_expenses REAL,
                profit_margin REAL,
                FOREIGN KEY (sku) REFERENCES products (sku)
            )
        """)
        
        # Query cache table for caching Gemini responses
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS query_cache (
                query_hash TEXT PRIMARY KEY,
                natural_query TEXT,
                sql_query TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        conn.commit()
    
    def load_products_from_csv(self, csv_path: str):
        """Load products data from CSV file"""
        try:
            df = pd.read_csv(csv_path)
            
            # Map CSV columns to our schema
            if 'SKU Code' in df.columns:
                df = df.rename(columns={
                    'SKU Code': 'sku',
                    'Design No.': 'design_no',
                    'Category': 'category',
                    'Size': 'size',
                    'Color': 'color',
                    'Stock': 'stock_level'
                })
            
            # Insert data
            conn = self._get_connection()
            df.to_sql('products', conn, if_exists='replace', index=False)
            conn.commit()
            print(f"Loaded {len(df)} products from {csv_path}")
            
        except Exception as e:
            print(f"Error loading products from {csv_path}: {e}")
    
    def load_pricing_from_csv(self, csv_path: str):
        """Load pricing data from CSV file"""
        try:
            df = pd.read_csv(csv_path)
            
            # Map CSV columns to our schema
            if 'Sku' in df.columns:
                df = df.rename(columns={
                    'Sku': 'sku',
                    'Amazon MRP': 'amazon_mrp',
                    'Flipkart MRP': 'flipkart_mrp',
                    'Myntra MRP': 'myntra_mrp',
                    'Ajio MRP': 'ajio_mrp',
                    'Paytm MRP': 'paytm_mrp',
                    'Limeroad MRP': 'limeroad_mrp',
                    'Snapdeal MRP': 'snapdeal_mrp',
                    'Amazon FBA MRP': 'amazon_fba_mrp',
                    'Final MRP Old': 'final_mrp_old',
                    'MRP Old': 'mrp_old'
                })
            
            # Insert data
            conn = self._get_connection()
            df.to_sql('pricing', conn, if_exists='replace', index=False)
            conn.commit()
            print(f"Loaded {len(df)} pricing records from {csv_path}")
            
        except Exception as e:
            print(f"Error loading pricing from {csv_path}: {e}")
    
    def load_profitability_from_csv(self, csv_path: str):
        """Load profitability data from CSV file"""
        try:
            df = pd.read_csv(csv_path)
            
            # Map CSV columns to our schema
            if 'Sku' in df.columns:
                df = df.rename(columns={
                    'Sku': 'sku',
                    'TP 1': 'tp1_cost',
                    'TP 2': 'tp2_cost'
                })
            
            # Calculate profit margin (simplified)
            if 'tp1_cost' in df.columns and 'Amazon MRP' in df.columns:
                df['profit_margin'] = ((df['Amazon MRP'] - df['tp1_cost']) / df['Amazon MRP'] * 100).round(2)
            
            # Set default yearly expenses (this would come from actual expense data)
            df['yearly_expenses'] = 1000.0  # Default value
            
            # Select only required columns
            profitability_df = df[['sku', 'tp1_cost', 'tp2_cost', 'yearly_expenses', 'profit_margin']].copy()
            
            # Insert data
            conn = self._get_connection()
            profitability_df.to_sql('profitability', conn, if_exists='replace', index=False)
            conn.commit()
            print(f"Loaded {len(profitability_df)} profitability records from {csv_path}")
            
        except Exception as e:
            print(f"Error loading profitability from {csv_path}: {e}")
    
    def create_sample_orders(self, num_orders: int = 100):
        """Create sample order data for demonstration"""
        import random
        from datetime import datetime, timedelta
        
        conn = self._get_connection()
        cursor = conn.cursor()
        
        # Get available SKUs
        cursor.execute("SELECT sku FROM products LIMIT 50")
        skus = [row[0] for row in cursor.fetchall()]
        
        if not skus:
            print("No products found. Please load product data first.")
            return
        
        # Get pricing data
        cursor.execute("SELECT sku, amazon_mrp FROM pricing WHERE amazon_mrp IS NOT NULL")
        pricing_data = {row[0]: row[1] for row in cursor.fetchall()}
        
        # Fulfillment partners
        fulfillment_partners = ['Shiprocket', 'Delhivery', 'Blue Dart', 'Ecom Express', 'Xpressbees']
        
        # Generate sample orders
        orders = []
        for i in range(num_orders):
            sku = random.choice(skus)
            order_id = f"ORD{datetime.now().strftime('%Y%m%d')}{i+1:04d}"
            
            # Random date in the last 6 months
            start_date = datetime.now() - timedelta(days=180)
            random_date = start_date + timedelta(days=random.randint(0, 180))
            
            quantity = random.randint(1, 10)
            rate_per_piece = pricing_data.get(sku, random.uniform(500, 2000))
            gross_amount = quantity * rate_per_piece
            amount_paid = gross_amount * random.uniform(0.8, 1.0)  # Some orders might be partially paid
            
            orders.append((
                order_id,
                sku,
                random_date.strftime('%Y-%m-%d'),
                quantity,
                rate_per_piece,
                gross_amount,
                amount_paid,
                random.choice(fulfillment_partners),
                'INR',
                random.choice(['B2C', 'B2B'])
            ))
        
        # Insert orders
        cursor.executemany("""
            INSERT OR REPLACE INTO orders 
            (order_id, sku, date, quantity, rate_per_piece, gross_amount, amount_paid, fulfilled_by, currency, b2b_status)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, orders)
        
        conn.commit()
        print(f"Created {num_orders} sample orders")
    
    def execute_query(self, query: str) -> List[Dict[str, Any]]:
        """Execute SQL query and return results"""
        try:
            conn = self._get_connection()
            cursor = conn.cursor()
            cursor.execute(query)
            
            # Convert to list of dictionaries
            columns = [description[0] for description in cursor.description]
            results = []
            for row in cursor.fetchall():
                results.append(dict(zip(columns, row)))
            
            return results
            
        except Exception as e:
            print(f"Error executing query: {e}")
            return []
    
    def get_schema_info(self) -> str:
        """Get database schema information for AI agent"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        schema_info = "Database Schema:\n\n"
        
        # Get table information
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = cursor.fetchall()
        
        for table in tables:
            table_name = table[0]
            cursor.execute(f"PRAGMA table_info({table_name})")
            columns = cursor.fetchall()
            
            schema_info += f"Table: {table_name}\n"
            for col in columns:
                col_name, col_type = col[1], col[2]
                schema_info += f"  - {col_name} ({col_type})\n"
            schema_info += "\n"
        
        return schema_info
    
    def cache_query(self, query_hash: str, natural_query: str, sql_query: str):
        """Cache a query for future use"""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT OR REPLACE INTO query_cache (query_hash, natural_query, sql_query)
            VALUES (?, ?, ?)
        """, (query_hash, natural_query, sql_query))
        conn.commit()
    
    def get_cached_query(self, query_hash: str) -> str:
        """Get cached SQL query"""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT sql_query FROM query_cache WHERE query_hash = ?", (query_hash,))
        result = cursor.fetchone()
        return result[0] if result else None
    
    def close(self):
        """Close database connection"""
        if self.connection:
            self.connection.close()
            self.connection = None