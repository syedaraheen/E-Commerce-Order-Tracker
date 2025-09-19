"""
CLI Interface for E-Commerce Order Tracker
Provides command-line interface for natural language queries
"""

import os
import sys
from typing import List, Dict, Any
from tabulate import tabulate
from database import EcommerceDatabase
from ai_agent import GeminiSQLAgent, QueryCache


class EcommerceCLI:
    """Command-line interface for the e-commerce tracker"""
    
    def __init__(self):
        self.db = EcommerceDatabase()
        self.ai_agent = GeminiSQLAgent()
        self.cache = QueryCache()
        self.schema_info = self.db.get_schema_info()
    
    def display_welcome(self):
        """Display welcome message"""
        print("=" * 60)
        print("🛒 E-Commerce Order Tracker")
        print("=" * 60)
        print("Ask questions about your e-commerce data in natural language!")
        print("Examples:")
        print("  • 'Show me the top 5 products by sales'")
        print("  • 'List all orders fulfilled by Shiprocket in August 2025'")
        print("  • 'What is the average order value?'")
        print("  • 'Which products have the highest profit margin?'")
        print("  • 'How many orders were placed last month?'")
        print("\nType 'help' for more commands, 'quit' to exit")
        print("=" * 60)
    
    def display_help(self):
        """Display help information"""
        print("\n📚 Available Commands:")
        print("  help     - Show this help message")
        print("  schema   - Display database schema")
        print("  stats    - Show database statistics")
        print("  cache    - Show cache statistics")
        print("  clear    - Clear query cache")
        print("  quit/exit - Exit the application")
        print("\n💡 Query Examples:")
        print("  • 'Show me the top 10 products by sales'")
        print("  • 'List all orders from last month'")
        print("  • 'What is the total revenue this year?'")
        print("  • 'Which fulfillment partner has the most orders?'")
        print("  • 'Show products with low stock levels'")
        print("  • 'What is the average profit margin by category?'")
    
    def display_schema(self):
        """Display database schema"""
        print("\n🗄️  Database Schema:")
        print(self.schema_info)
    
    def display_stats(self):
        """Display database statistics"""
        try:
            # Get table counts
            tables = ['products', 'pricing', 'orders', 'profitability']
            stats = {}
            
            for table in tables:
                result = self.db.execute_query(f"SELECT COUNT(*) as count FROM {table}")
                stats[table] = result[0]['count'] if result else 0
            
            print("\n📊 Database Statistics:")
            print(f"  Products: {stats['products']:,}")
            print(f"  Pricing Records: {stats['pricing']:,}")
            print(f"  Orders: {stats['orders']:,}")
            print(f"  Profitability Records: {stats['profitability']:,}")
            
            # Get some sample data
            if stats['orders'] > 0:
                result = self.db.execute_query("""
                    SELECT 
                        COUNT(*) as total_orders,
                        SUM(gross_amount) as total_revenue,
                        AVG(gross_amount) as avg_order_value
                    FROM orders
                """)
                if result:
                    data = result[0]
                    print(f"\n💰 Order Statistics:")
                    print(f"  Total Revenue: ₹{data['total_revenue']:,.2f}")
                    print(f"  Average Order Value: ₹{data['avg_order_value']:,.2f}")
            
        except Exception as e:
            print(f"Error getting statistics: {e}")
    
    def display_cache_stats(self):
        """Display cache statistics"""
        cache_size = len(self.cache.cache)
        print(f"\n💾 Cache Statistics:")
        print(f"  Cached Queries: {cache_size}")
        if cache_size > 0:
            print("  Recent Queries:")
            for i, (query_hash, sql) in enumerate(list(self.cache.cache.items())[-5:], 1):
                print(f"    {i}. {sql[:50]}...")
    
    def format_results(self, results: List[Dict[str, Any]]) -> str:
        """Format query results for display"""
        if not results:
            return "No results found."
        
        # Convert to table format
        if len(results) == 1 and len(results[0]) == 1:
            # Single value result
            key, value = next(iter(results[0].items()))
            return f"{key}: {value}"
        
        # Table format
        headers = list(results[0].keys())
        rows = [list(row.values()) for row in results]
        
        return tabulate(rows, headers=headers, tablefmt="grid", floatfmt=".2f")
    
    def process_query(self, natural_query: str) -> str:
        """Process a natural language query"""
        try:
            # Generate query hash for caching
            query_hash = self.ai_agent.generate_query_hash(natural_query)
            
            # Check cache first
            cached_sql = self.cache.get(query_hash)
            if cached_sql:
                print("💾 Using cached query...")
                sql_query = cached_sql
            else:
                print("🤖 Generating SQL query...")
                sql_query = self.ai_agent.generate_sql(natural_query, self.schema_info)
                
                # Validate SQL
                if not self.ai_agent.validate_sql(sql_query):
                    return "❌ Error: Generated SQL query is invalid or potentially dangerous."
                
                # Cache the query
                self.cache.set(query_hash, sql_query)
                self.db.cache_query(query_hash, natural_query, sql_query)
            
            print(f"🔍 Executing SQL: {sql_query}")
            
            # Execute query
            results = self.db.execute_query(sql_query)
            
            if not results:
                return "No results found for your query."
            
            return self.format_results(results)
            
        except Exception as e:
            return f"❌ Error processing query: {e}"
    
    def run(self):
        """Main CLI loop"""
        self.display_welcome()
        
        while True:
            try:
                # Get user input
                user_input = input("\n💬 Your question: ").strip()
                
                if not user_input:
                    continue
                
                # Handle special commands
                if user_input.lower() in ['quit', 'exit', 'q']:
                    print("👋 Goodbye!")
                    break
                elif user_input.lower() == 'help':
                    self.display_help()
                    continue
                elif user_input.lower() == 'schema':
                    self.display_schema()
                    continue
                elif user_input.lower() == 'stats':
                    self.display_stats()
                    continue
                elif user_input.lower() == 'cache':
                    self.display_cache_stats()
                    continue
                elif user_input.lower() == 'clear':
                    self.cache.clear()
                    print("🗑️  Cache cleared!")
                    continue
                
                # Process natural language query
                print("\n" + "=" * 60)
                result = self.process_query(user_input)
                print(f"\n📋 Results:\n{result}")
                print("=" * 60)
                
            except KeyboardInterrupt:
                print("\n\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"❌ Unexpected error: {e}")
        
        # Cleanup
        self.db.close()


def main():
    """Main entry point"""
    try:
        cli = EcommerceCLI()
        cli.run()
    except Exception as e:
        print(f"❌ Failed to start application: {e}")
        print("Please check your Gemini API key and try again.")
        sys.exit(1)


if __name__ == "__main__":
    main()