# 🛒 E-Commerce Order Tracker

> **Transform your e-commerce data into actionable insights with the power of natural language!**

An intelligent e-commerce analytics application that allows business owners and analysts to query their sales data using plain English. No SQL knowledge required - just ask questions like "What are my top-selling products?" and get instant, formatted results.

## 📸 Screenshots

![E-Commerce Order Tracker Interface](screenshots/output.png)

*The E-Commerce Order Tracker in action - asking natural language questions about sales data*

## 🎯 Why Use This Tool?

### For Business Owners
- **No Technical Skills Required**: Ask questions in plain English
- **Instant Insights**: Get answers to complex business questions in seconds
- **Data-Driven Decisions**: Make informed decisions based on your actual sales data
- **Time Saving**: No need to wait for technical team to create reports

### For Data Analysts
- **Rapid Prototyping**: Quickly test hypotheses about your data
- **Natural Language Interface**: Focus on insights, not SQL syntax
- **Cached Results**: Faster repeated queries with intelligent caching
- **Export Ready**: Results formatted for easy sharing and presentation

## ✨ Key Features

### 🤖 **AI-Powered Intelligence**
- **Natural Language Processing**: Ask questions in plain English
- **Smart SQL Generation**: Uses Google's Gemini AI to convert questions to SQL
- **Context-Aware**: Understands your business domain and data relationships
- **Safe Queries**: Built-in protection against dangerous database operations

### 📊 **Comprehensive Data Management**
- **Multi-Platform Pricing**: Track prices across Amazon, Flipkart, Myntra, and more
- **Order Tracking**: Complete order lifecycle from placement to fulfillment
- **Inventory Management**: Real-time stock levels and product information
- **Profitability Analysis**: Calculate margins and identify profitable products

### ⚡ **Performance & Usability**
- **Lightning Fast**: SQLite database for instant query responses
- **Smart Caching**: Repeated queries served from cache for speed
- **Clean Interface**: Intuitive command-line interface
- **Error Recovery**: Graceful handling of invalid queries and API issues

### 🔒 **Enterprise Ready**
- **Data Security**: Local SQLite database keeps your data private
- **Scalable**: Handles thousands of products and orders efficiently
- **Extensible**: Easy to add new data sources and features
- **Reliable**: Robust error handling and validation

## 🗄️ Database Schema

The application uses SQLite with the following tables:

### Products
- `sku` (Primary Key): Product SKU code
- `design_no`: Design number
- `category`: Product category
- `size`: Product size
- `color`: Product color
- `stock_level`: Current stock quantity
- `weight`: Product weight
- `catalog`: Catalog information

### Pricing
- `sku` (Primary Key): Product SKU code
- `amazon_mrp`: Amazon MRP
- `flipkart_mrp`: Flipkart MRP
- `myntra_mrp`: Myntra MRP
- `ajio_mrp`: Ajio MRP
- `paytm_mrp`: Paytm MRP
- `limeroad_mrp`: Limeroad MRP
- `snapdeal_mrp`: Snapdeal MRP
- `amazon_fba_mrp`: Amazon FBA MRP
- `final_mrp_old`: Final MRP (old)
- `mrp_old`: MRP (old)

### Orders
- `order_id` (Primary Key): Unique order identifier
- `sku`: Product SKU
- `date`: Order date
- `quantity`: Order quantity
- `rate_per_piece`: Rate per piece
- `gross_amount`: Total order amount
- `amount_paid`: Amount paid
- `fulfilled_by`: Fulfillment partner
- `currency`: Currency (default: INR)
- `b2b_status`: B2B or B2C status

### Profitability
- `sku` (Primary Key): Product SKU code
- `tp1_cost`: Trade Price 1 cost
- `tp2_cost`: Trade Price 2 cost
- `yearly_expenses`: Yearly expenses
- `profit_margin`: Calculated profit margin

## 🚀 Quick Start Guide

### Prerequisites
- **Python 3.8+** installed on your system
- **Gemini API Key** (free from Google)
- **Basic command-line knowledge** (we'll guide you through everything!)

### Step 1: Get Your Gemini API Key (2 minutes)
1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the generated key (starts with `AIza...`)

### Step 2: Install the Application (1 minute)
```bash
# Download or clone the project
git clone <your-repo-url>  # or download and extract the ZIP

# Navigate to the project directory
cd ecommerce_tracker

# Install all required packages
pip install -r requirements.txt
```

### Step 3: Configure the Application (30 seconds)
Create a `.env` file in the `ecommerce_tracker` directory:
```bash
# Create the environment file
echo "GEMINI_API_KEY=your_actual_api_key_here" > .env
```

**Replace `your_actual_api_key_here` with the API key you copied in Step 1.**

### Step 4: Load Your Data (1 minute)
```bash
# Load sample data and create the database
python load_data.py
```

You should see output like:
```
🔄 Loading E-Commerce Data...
📦 Loading products data...
💰 Loading pricing data...
📈 Loading profitability data...
📋 Creating sample orders...
✅ Data loading completed!
```

### Step 5: Start Using the Application! (Instant)
```bash
# Launch the interactive interface
python cli_interface.py
```

🎉 **You're ready to go!** Try asking: `"Show me the top 5 products by sales"`

---

## 🔧 Alternative: Automated Setup

For a completely automated setup, use our setup script:

```bash
python setup.py
```

This will guide you through the entire process step-by-step!

## 🎯 How to Use the Application

### Starting the Application
```bash
python cli_interface.py
```

You'll see a welcome screen like this:
```
============================================================
🛒 E-Commerce Order Tracker
============================================================
Ask questions about your e-commerce data in natural language!
Examples:
  • 'Show me the top 5 products by sales'
  • 'List all orders fulfilled by Shiprocket in August 2025'
  • 'What is the average order value?'
  • 'Which products have the highest profit margin?'
  • 'How many orders were placed last month?'

Type 'help' for more commands, 'quit' to exit
============================================================

💬 Your question: 
```

### 💡 Example Queries by Category

#### 📈 **Sales & Revenue Analytics**
| Question | What It Shows |
|----------|---------------|
| `"Show me the top 5 products by sales"` | Best-selling products with total sales amounts |
| `"What is the average order value?"` | Average amount per order |
| `"How many orders were placed last month?"` | Order count for the previous month |
| `"What is the total revenue this year?"` | Sum of all order values |
| `"Show me daily sales for the last week"` | Day-by-day sales breakdown |

#### 🛍️ **Product Analysis**
| Question | What It Shows |
|----------|---------------|
| `"Which products have the highest profit margin?"` | Products ranked by profitability |
| `"Show me products with low stock levels"` | Items that need restocking |
| `"What is the average profit margin by category?"` | Profitability by product category |
| `"List the top 10 most expensive products"` | Highest-priced items |
| `"Which products are out of stock?"` | Items with zero inventory |

#### 🚚 **Fulfillment & Operations**
| Question | What It Shows |
|----------|---------------|
| `"List all orders fulfilled by Shiprocket"` | Orders handled by specific partner |
| `"What is the total revenue by fulfillment partner?"` | Revenue breakdown by partner |
| `"Which fulfillment partner has the most orders?"` | Most active fulfillment partner |
| `"Show me orders from last week"` | Recent order activity |
| `"How many orders are pending fulfillment?"` | Unfulfilled orders count |

#### 💰 **Financial Analysis**
| Question | What It Shows |
|----------|---------------|
| `"How many B2B vs B2C orders do we have?"` | Business vs consumer order split |
| `"What is our total profit this quarter?"` | Quarterly profit calculation |
| `"Show me the most profitable product categories"` | Categories ranked by profit |
| `"What is the average order value by month?"` | Monthly order value trends |
| `"Which products have the lowest profit margins?"` | Underperforming products |

#### 📊 **Inventory & Pricing**
| Question | What It Shows |
|----------|---------------|
| `"Show me products priced above ₹2000"` | High-value product filter |
| `"What is the price difference between Amazon and Flipkart?"` | Platform price comparison |
| `"Which products need price updates?"` | Items with outdated pricing |
| `"Show me inventory levels by category"` | Stock distribution across categories |
| `"What is the average price by product size?"` | Pricing analysis by size |

### 🎮 Interactive Commands

While using the application, you can type these special commands:

| Command | Description | Example |
|---------|-------------|---------|
| `help` | Show detailed help and examples | `help` |
| `schema` | Display complete database structure | `schema` |
| `stats` | Show database statistics and counts | `stats` |
| `cache` | View cached queries and performance | `cache` |
| `clear` | Clear the query cache | `clear` |
| `quit` | Exit the application | `quit` or `exit` |

### 🔍 Understanding the Results

When you ask a question, the application will:

1. **🤖 Generate SQL**: Convert your natural language to SQL
2. **🔍 Execute Query**: Run the query on your database
3. **📊 Format Results**: Display results in a clean table format
4. **💾 Cache Query**: Save for faster future access

Example output:
```
🤖 Generating SQL query...
🔍 Executing SQL: SELECT p.sku, p.design_no, SUM(o.gross_amount) as total_sales FROM products p JOIN orders o ON p.sku = o.sku GROUP BY p.sku, p.design_no ORDER BY total_sales DESC LIMIT 5

📋 Results:
+------------------+------------+-------------+
| sku              | design_no  | total_sales |
+==================+============+=============+
| AN201-RED-L      | AN201      | 15420.50    |
| AN202-ORANGE-M   | AN202      | 12890.25    |
| AN203-BLUE-XL    | AN203      | 11200.00    |
+------------------+------------+-------------+
```

## 📊 Try It Out!

### 🎮 Interactive Demo
Experience the application with pre-loaded sample data:

```bash
python example_queries.py
```

Choose from:
1. **Automated Demo**: See 10+ example queries run automatically
2. **Interactive Mode**: Try your own questions with sample data

### 🧪 Test Your Setup
Run these commands to verify everything works:

```bash
# Test 1: Check if data loaded correctly
python -c "from database import EcommerceDatabase; db = EcommerceDatabase(); print('✅ Database ready!')"

# Test 2: Test AI agent (requires API key)
python -c "from ai_agent import GeminiSQLAgent; agent = GeminiSQLAgent(); print('✅ AI agent ready!')"

# Test 3: Run sample queries
python example_queries.py
```

## 🔧 Configuration Options

### Environment Variables
Create a `.env` file in the `ecommerce_tracker` directory:

```env
# Required: Your Gemini API key
GEMINI_API_KEY=your_gemini_api_key_here

# Optional: Database settings
DATABASE_PATH=ecommerce_tracker.db
CACHE_SIZE=100

# Optional: Application settings
APP_NAME=E-Commerce Order Tracker
APP_VERSION=1.0.0
```

### Configuration File
You can also modify `config.py` for advanced settings:

```python
class Config:
    # API Configuration
    GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
    
    # Database Configuration
    DATABASE_PATH = os.getenv('DATABASE_PATH', 'ecommerce_tracker.db')
    
    # Cache Configuration
    CACHE_SIZE = int(os.getenv('CACHE_SIZE', '100'))
```

## 🏗️ Project Structure

```
New_folder/
├── ecommerce_tracker/          # Main application directory
│   ├── database.py             # Database operations and schema
│   ├── ai_agent.py             # Gemini AI integration
│   ├── cli_interface.py        # Command-line interface
│   ├── load_data.py            # Data loading script
│   ├── example_queries.py      # Example queries and demo
│   ├── config.py              # Configuration management
│   └── requirements.txt       # Python dependencies
├── Ecommerce_Dataset/          # Sample data files
│   ├── Amazon Sale Report.csv
│   ├── Sale Report.csv
│   └── ... (other CSV files)
├── screenshots/                # Application screenshots
│   └── output.png
└── README.md                   # This file
```

## 🛠️ Technical Details

### AI Agent
- Uses Google's Gemini Pro model for natural language processing
- Converts natural language queries to SQLite-compatible SQL
- Includes query validation and safety checks
- Supports complex queries with JOINs, aggregations, and filtering

### Caching System
- In-memory cache for frequently asked queries
- Persistent cache in SQLite database
- Automatic cache management with size limits

### Error Handling
- Validates generated SQL queries
- Handles API errors gracefully
- Provides helpful error messages
- Prevents dangerous SQL operations

## 🎨 Future Enhancements

- **GUI Interface**: Add Streamlit or Tkinter interface
- **Advanced Analytics**: Add more sophisticated analytics features
- **Data Visualization**: Include charts and graphs
- **Export Features**: Export results to CSV/Excel
- **Multi-language Support**: Support for multiple languages
- **Real-time Data**: Connect to live e-commerce APIs

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📝 License

This project is open source and available under the MIT License.

## 🆘 Troubleshooting & FAQ

### Common Issues & Solutions

#### ❌ **"Gemini API key not found" Error**
**Problem**: Application can't find your API key
**Solution**:
```bash
# Check if .env file exists
ls -la ecommerce_tracker/.env

# If missing, create it
echo "GEMINI_API_KEY=your_actual_key_here" > ecommerce_tracker/.env

# Verify the key is set
python -c "import os; from dotenv import load_dotenv; load_dotenv('ecommerce_tracker/.env'); print('Key found!' if os.getenv('GEMINI_API_KEY') else 'Key missing!')"
```

#### ❌ **"No module named 'google.generativeai'" Error**
**Problem**: Missing required packages
**Solution**:
```bash
# Install missing packages
pip install google-generativeai python-dotenv pandas tabulate

# Or reinstall all requirements
pip install -r ecommerce_tracker/requirements.txt
```

#### ❌ **"No results found" for Valid Queries**
**Problem**: Database is empty or data loading failed
**Solution**:
```bash
# Check if data was loaded
cd ecommerce_tracker
python -c "from database import EcommerceDatabase; db = EcommerceDatabase(); result = db.execute_query('SELECT COUNT(*) as count FROM products'); print(f'Products: {result[0][\"count\"]}')"

# If empty, reload data
python load_data.py
```

#### ❌ **"Generated SQL query is invalid" Error**
**Problem**: AI generated malformed SQL
**Solution**:
- Try rephrasing your question more simply
- Use more specific terms (e.g., "products" instead of "items")
- Check if you're asking about data that exists in your database

#### ❌ **Slow Response Times**
**Problem**: First-time queries are slow
**Solution**:
- This is normal for the first query (AI processing time)
- Subsequent similar queries will be much faster (cached)
- Check your internet connection for API calls

### Frequently Asked Questions

#### 🤔 **Q: Do I need to know SQL to use this?**
**A**: No! The whole point is to ask questions in plain English. The AI converts your natural language to SQL automatically.

#### 🤔 **Q: Is my data secure?**
**A**: Yes! Your data stays on your local machine in a SQLite database. Only your questions are sent to Google's Gemini API for processing.

#### 🤔 **Q: Can I use my own data instead of sample data?**
**A**: Absolutely! Replace the CSV files in the `Ecommerce_Dataset` folder with your own data, following the same column structure.

#### 🤔 **Q: What if the AI generates wrong SQL?**
**A**: The application has built-in validation and will warn you about potentially dangerous queries. If you get unexpected results, try rephrasing your question.

#### 🤔 **Q: Can I export the results?**
**A**: Currently, results are displayed in the terminal. You can copy/paste them or redirect output to a file: `python cli_interface.py > results.txt`

#### 🤔 **Q: How much does the Gemini API cost?**
**A**: Google offers free usage for Gemini API. Check their [pricing page](https://ai.google.dev/pricing) for current rates.

#### 🤔 **Q: Can I add more data sources?**
**A**: Yes! The database schema is designed to be extensible. You can add new tables or modify existing ones in `database.py`.

#### 🤔 **Q: Why is my question not working?**
**A**: Try these tips:
- Use specific terms from your database (e.g., "products", "orders", "revenue")
- Be more specific (e.g., "top 5" instead of "best")
- Check if the data exists (use `stats` command)
- Try simpler questions first

### 🐛 Debug Mode

Enable detailed logging to troubleshoot issues:

```bash
# Set debug environment variable
export DEBUG=1
cd ecommerce_tracker
python cli_interface.py
```

### 📞 Getting Help

If you're still stuck:

1. **Check the logs**: Look for error messages in the terminal output
2. **Verify setup**: Run the test commands in the "Try It Out" section
3. **Check data**: Use the `stats` command to see what data is available
4. **Try examples**: Use the example queries to test if the system works
5. **Rephrase questions**: Sometimes a different wording works better

## 🎉 Quick Start Summary

**5-minute setup**:
```bash
# 1. Get API key from https://makersuite.google.com/app/apikey
# 2. Install and configure
cd ecommerce_tracker
pip install -r requirements.txt
echo "GEMINI_API_KEY=your_key_here" > .env

# 3. Load data and start
python load_data.py
python cli_interface.py

# 4. Try your first query
💬 Your question: Show me the top 5 products by sales
```

**Ready to transform your e-commerce data into insights!** 🚀

---

*Built with ❤️ for business owners who want data insights without the technical complexity.*# E-Commerce-Order-Tracker
