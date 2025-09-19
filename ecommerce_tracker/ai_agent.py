"""
AI Agent module for E-Commerce Order Tracker
Handles natural language to SQL conversion using Gemini API
"""

import google.generativeai as genai
import hashlib
import os
from typing import Optional, Dict, Any
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class GeminiSQLAgent:
    """AI agent that converts natural language queries to SQL using Gemini API"""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv('GEMINI_API_KEY')
        if not self.api_key:
            raise ValueError("Gemini API key not found. Please set GEMINI_API_KEY environment variable.")
        
        # Configure Gemini
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel('gemini-pro')
        
        # System prompt for SQL generation
        self.system_prompt = """
You are an expert SQL query generator for an e-commerce database. 
Your task is to convert natural language questions into accurate SQL queries.

Database Schema:
- products (sku, design_no, category, size, color, stock_level, weight, catalog)
- pricing (sku, amazon_mrp, flipkart_mrp, myntra_mrp, ajio_mrp, paytm_mrp, limeroad_mrp, snapdeal_mrp, amazon_fba_mrp, final_mrp_old, mrp_old)
- orders (order_id, sku, date, quantity, rate_per_piece, gross_amount, amount_paid, fulfilled_by, currency, b2b_status)
- profitability (sku, tp1_cost, tp2_cost, yearly_expenses, profit_margin)

Important Guidelines:
1. Always use proper SQL syntax for SQLite
2. Use JOINs when querying multiple tables
3. Use appropriate date functions for date filtering
4. Use LIMIT for "top N" queries
5. Use ORDER BY for sorting
6. Use WHERE clauses for filtering
7. Use aggregate functions (SUM, COUNT, AVG) when appropriate
8. Return ONLY the SQL query, no explanations or markdown formatting
9. Use single quotes for string literals
10. Be careful with date formats - use 'YYYY-MM-DD' format

Examples:
- "Show me the top 5 products by sales" → "SELECT p.sku, p.design_no, SUM(o.gross_amount) as total_sales FROM products p JOIN orders o ON p.sku = o.sku GROUP BY p.sku, p.design_no ORDER BY total_sales DESC LIMIT 5"
- "List all orders fulfilled by Shiprocket in August 2025" → "SELECT * FROM orders WHERE fulfilled_by = 'Shiprocket' AND date LIKE '2025-08-%'"
- "What is the average order value?" → "SELECT AVG(gross_amount) as avg_order_value FROM orders"
"""
    
    def generate_sql(self, natural_query: str, schema_info: str = "") -> str:
        """Generate SQL query from natural language"""
        try:
            # Create the full prompt
            full_prompt = f"{self.system_prompt}\n\nSchema Information:\n{schema_info}\n\nUser Query: {natural_query}\n\nSQL Query:"
            
            # Generate response
            response = self.model.generate_content(full_prompt)
            
            # Extract SQL query (remove any markdown formatting)
            sql_query = response.text.strip()
            if sql_query.startswith('```sql'):
                sql_query = sql_query[6:]
            if sql_query.startswith('```'):
                sql_query = sql_query[3:]
            if sql_query.endswith('```'):
                sql_query = sql_query[:-3]
            
            return sql_query.strip()
            
        except Exception as e:
            print(f"Error generating SQL: {e}")
            return ""
    
    def generate_query_hash(self, natural_query: str) -> str:
        """Generate hash for query caching"""
        return hashlib.md5(natural_query.lower().strip().encode()).hexdigest()
    
    def validate_sql(self, sql_query: str) -> bool:
        """Basic SQL validation"""
        if not sql_query:
            return False
        
        # Check for basic SQL keywords
        sql_lower = sql_query.lower().strip()
        if not any(keyword in sql_lower for keyword in ['select', 'insert', 'update', 'delete']):
            return False
        
        # Check for potentially dangerous operations
        dangerous_keywords = ['drop', 'truncate', 'alter', 'create', 'delete', 'update', 'insert']
        if any(keyword in sql_lower for keyword in dangerous_keywords):
            print("Warning: Query contains potentially dangerous operations")
            return False
        
        return True


class QueryCache:
    """Simple in-memory cache for queries"""
    
    def __init__(self, max_size: int = 100):
        self.cache = {}
        self.max_size = max_size
    
    def get(self, query_hash: str) -> Optional[str]:
        """Get cached SQL query"""
        return self.cache.get(query_hash)
    
    def set(self, query_hash: str, sql_query: str):
        """Cache SQL query"""
        if len(self.cache) >= self.max_size:
            # Remove oldest entry (simple FIFO)
            oldest_key = next(iter(self.cache))
            del self.cache[oldest_key]
        
        self.cache[query_hash] = sql_query
    
    def clear(self):
        """Clear cache"""
        self.cache.clear()