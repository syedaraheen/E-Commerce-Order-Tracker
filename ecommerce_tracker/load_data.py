"""
Data Loader Script for E-Commerce Order Tracker
Loads CSV data into SQLite database and creates sample orders
"""

import os
import sys
from database import EcommerceDatabase


def load_all_data():
    """Load all available CSV data into the database"""
    
    # Initialize database
    db = EcommerceDatabase()
    
    print("🔄 Loading E-Commerce Data...")
    print("=" * 50)
    
    # Define data paths
    data_dir = "../Ecommerce_Dataset"
    
    # Load products data
    products_file = os.path.join(data_dir, "Sale Report.csv")
    if os.path.exists(products_file):
        print("📦 Loading products data...")
        db.load_products_from_csv(products_file)
    else:
        print(f"⚠️  Products file not found: {products_file}")
    
    # Load pricing data (use May-2022 data as it has pricing info)
    pricing_file = os.path.join(data_dir, "May-2022.csv")
    if os.path.exists(pricing_file):
        print("💰 Loading pricing data...")
        db.load_pricing_from_csv(pricing_file)
    else:
        print(f"⚠️  Pricing file not found: {pricing_file}")
    
    # Load profitability data (use P&L March 2021 data)
    profitability_file = os.path.join(data_dir, "P  L March 2021.csv")
    if os.path.exists(profitability_file):
        print("📈 Loading profitability data...")
        db.load_profitability_from_csv(profitability_file)
    else:
        print(f"⚠️  Profitability file not found: {profitability_file}")
    
    # Create sample orders
    print("📋 Creating sample orders...")
    db.create_sample_orders(200)  # Create 200 sample orders
    
    # Display final statistics
    print("\n✅ Data loading completed!")
    print("=" * 50)
    
    # Show statistics
    try:
        stats = {}
        tables = ['products', 'pricing', 'orders', 'profitability']
        
        for table in tables:
            result = db.execute_query(f"SELECT COUNT(*) as count FROM {table}")
            stats[table] = result[0]['count'] if result else 0
        
        print("📊 Final Database Statistics:")
        print(f"  Products: {stats['products']:,}")
        print(f"  Pricing Records: {stats['pricing']:,}")
        print(f"  Orders: {stats['orders']:,}")
        print(f"  Profitability Records: {stats['profitability']:,}")
        
        if stats['orders'] > 0:
            result = db.execute_query("""
                SELECT 
                    COUNT(*) as total_orders,
                    SUM(gross_amount) as total_revenue,
                    AVG(gross_amount) as avg_order_value
                FROM orders
            """)
            if result:
                data = result[0]
                print(f"\n💰 Sample Order Statistics:")
                print(f"  Total Revenue: ₹{data['total_revenue']:,.2f}")
                print(f"  Average Order Value: ₹{data['avg_order_value']:,.2f}")
        
    except Exception as e:
        print(f"Error getting final statistics: {e}")
    
    db.close()
    print("\n🎉 Ready to use! Run 'python cli_interface.py' to start the application.")


def main():
    """Main entry point"""
    try:
        load_all_data()
    except Exception as e:
        print(f"❌ Error loading data: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()