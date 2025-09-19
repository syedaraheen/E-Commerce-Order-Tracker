"""
Example Queries for E-Commerce Order Tracker
Demonstrates various natural language queries and their results
"""

import os
from database import EcommerceDatabase
from ai_agent import GeminiSQLAgent
from tabulate import tabulate


def run_example_queries():
    """Run example queries to demonstrate the system"""
    
    # Initialize components
    db = EcommerceDatabase()
    ai_agent = GeminiSQLAgent()
    schema_info = db.get_schema_info()
    
    print("🛒 E-Commerce Order Tracker - Example Queries")
    print("=" * 60)
    
    # Example queries
    example_queries = [
        "Show me the top 5 products by sales",
        "What is the average order value?",
        "List all orders fulfilled by Shiprocket in the last 3 months",
        "Which products have the highest profit margin?",
        "How many orders were placed in each month?",
        "What is the total revenue by fulfillment partner?",
        "Show me products with low stock levels (less than 10)",
        "What is the average profit margin by category?",
        "List the top 10 most expensive products",
        "How many B2B vs B2C orders do we have?"
    ]
    
    for i, query in enumerate(example_queries, 1):
        print(f"\n📝 Example {i}: {query}")
        print("-" * 50)
        
        try:
            # Generate SQL
            sql_query = ai_agent.generate_sql(query, schema_info)
            print(f"🔍 Generated SQL: {sql_query}")
            
            # Execute query
            results = db.execute_query(sql_query)
            
            if results:
                # Format and display results
                headers = list(results[0].keys())
                rows = [list(row.values()) for row in results]
                
                print(f"\n📊 Results ({len(results)} rows):")
                print(tabulate(rows, headers=headers, tablefmt="grid", floatfmt=".2f"))
            else:
                print("❌ No results found")
                
        except Exception as e:
            print(f"❌ Error: {e}")
        
        print("\n" + "=" * 60)
    
    db.close()


def interactive_demo():
    """Interactive demo mode"""
    from cli_interface import EcommerceCLI
    
    print("🎮 Starting Interactive Demo...")
    print("Try these example queries:")
    print("  • 'Show me the top 5 products by sales'")
    print("  • 'What is the average order value?'")
    print("  • 'List all orders fulfilled by Shiprocket'")
    print("  • 'Which products have the highest profit margin?'")
    print("  • 'How many orders were placed last month?'")
    print("\nType 'quit' to exit the demo")
    print("=" * 60)
    
    cli = EcommerceCLI()
    cli.run()


def main():
    """Main entry point"""
    print("Choose demo mode:")
    print("1. Run example queries automatically")
    print("2. Interactive demo (type your own queries)")
    
    choice = input("\nEnter choice (1 or 2): ").strip()
    
    if choice == "1":
        run_example_queries()
    elif choice == "2":
        interactive_demo()
    else:
        print("Invalid choice. Running example queries...")
        run_example_queries()


if __name__ == "__main__":
    main()