# 🏦 Intelligent Portfolio Builder

A professional quantitative portfolio construction application that uses advanced optimization techniques to build institutional-grade investment portfolios with comprehensive risk management constraints.

![Portfolio Builder](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20App-red.svg)
![Optimization](https://img.shields.io/badge/Optimization-Advanced-green.svg)

## 📋 Table of Contents

- [Overview](#overview)
- [Key Features](#key-features)
- [How It Works](#how-it-works)
- [Key Concepts Explained](#key-concepts-explained)
- [Installation](#installation)
- [Usage](#usage)
- [Data Requirements](#data-requirements)
- [Technical Architecture](#technical-architecture)
- [Performance Metrics](#performance-metrics)
- [Contributing](#contributing)
- [License](#license)

## 🎯 Overview

The Intelligent Portfolio Builder is a sophisticated quantitative finance application that constructs optimal investment portfolios using advanced mathematical optimization techniques. It's designed for institutional-grade portfolio management with comprehensive risk controls and professional-grade analytics.

<img width="1421" height="781" alt="Screenshot 2025-08-04 at 12 35 29 AM" src="https://github.com/user-attachments/assets/dad75e09-f501-4e41-97c6-d01310966ce4" />

### What This Application Does

- **Portfolio Optimization**: Uses mathematical algorithms to find the best asset allocation
- **Risk Management**: Implements institutional-grade risk controls and constraints
- **Performance Analytics**: Provides comprehensive performance metrics and visualizations
- **Currency Conversion**: Handles multi-currency assets with FX rate conversion
- **Smart Asset Selection**: Intelligently selects high-quality assets based on risk-adjusted returns

## ✨ Key Features

### 🎯 Core Functionality
- **Advanced Optimization**: Bayesian optimization with institutional constraints
- **Real-time Analytics**: Comprehensive performance metrics and visualizations
- **Interactive UI**: Modern Streamlit web interface with professional styling
- **Multi-currency Support**: FX rate conversion for international assets

### 🛡️ Risk Management
- **Minimum Allocation**: Ensures diversification across assets
- **Asset Class Limits**: Controls concentration in specific asset classes
- **Maximum Drawdown**: Monitors worst peak-to-trough decline
- **Sharpe Ratio**: Optimizes for risk-adjusted returns
- **Smart Asset Selection**: Quality-based asset filtering

### 📊 Performance Metrics
- **CAGR (Compound Annual Growth Rate)**: Geometric mean return calculation
- **Annualized Volatility**: Standard deviation of returns
- **Sharpe Ratio**: Risk-adjusted return measure
- **Maximum Drawdown**: Worst peak-to-trough decline
- **Tracking Error**: Deviation from target return

## 🔧 How It Works

### 1. Data Input
The application accepts three types of data files:
- **Asset Mapping**: Contains asset metadata (name, class, ticker, etc.)
- **Historical Returns**: Monthly return data for each asset
- **FX Rates**: Currency conversion rates (optional)

### 2. Optimization Process
```python
# The optimization algorithm:
1. Calculate expected returns for each asset
2. Select high-quality assets based on Sharpe ratio
3. Apply institutional constraints
4. Optimize weights to achieve target return
5. Minimize volatility while meeting constraints
```

### 3. Constraint Application
The system applies multiple layers of constraints:
- **Portfolio Constraints**: Weights sum to 100%
- **Asset Limits**: Maximum allocation per asset
- **Class Limits**: Maximum allocation per asset class
- **Quality Filters**: Minimum Sharpe ratio thresholds

### 4. Results Generation
- **Portfolio Composition**: Optimal asset weights
- **Performance Metrics**: Comprehensive risk/return analytics
- **Export Options**: CSV downloads for further analysis

## 📚 Key Concepts Explained

### Portfolio Optimization
**What it is**: The process of finding the best combination of assets to achieve your investment goals.

**Learn More**: 
- [Portfolio Optimization Basics](https://www.investopedia.com/terms/p/portfolio-optimization.asp)
- [Modern Portfolio Theory](https://www.investopedia.com/terms/m/modernportfoliotheory.asp)

### Sharpe Ratio
**What it is**: A measure of risk-adjusted returns. Higher values mean better risk-adjusted performance.

**Formula**: `Sharpe Ratio = (Return - Risk-free Rate) / Volatility`

**Learn More**: 
- [Sharpe Ratio Explained](https://www.investopedia.com/terms/s/sharperatio.asp)
- [Risk-Adjusted Returns](https://www.investopedia.com/terms/r/riskadjustedreturn.asp)

### Compound Annual Growth Rate (CAGR)
**What it is**: The average annual growth rate over a specific time period.

**Formula**: `CAGR = (End Value / Start Value)^(1/n) - 1`

**Learn More**: 
- [CAGR Calculation](https://www.investopedia.com/terms/c/cagr.asp)
- [Time Value of Money](https://www.investopedia.com/terms/t/timevalueofmoney.asp)

### Maximum Drawdown
**What it is**: The largest peak-to-trough decline in portfolio value.

**Why it matters**: Measures the worst-case scenario for your portfolio.

**Learn More**: 
- [Drawdown in Investing](https://www.investopedia.com/terms/d/drawdown.asp)
- [Risk Management](https://www.investopedia.com/terms/r/riskmanagement.asp)

### Asset Allocation
**What it is**: The distribution of investments across different asset classes.

**Types**: Equity, Fixed Income, Alternative Investments

**Learn More**: 
- [Asset Allocation](https://www.investopedia.com/terms/a/assetallocation.asp)
- [Diversification](https://www.investopedia.com/terms/d/diversification.asp)

### Currency Conversion
**What it is**: Converting returns from different currencies to a base currency (USD).

**Why it matters**: Ensures all assets are compared on the same basis.

**Learn More**: 
- [Foreign Exchange](https://www.investopedia.com/terms/f/foreign-exchange.asp)
- [Currency Risk](https://www.investopedia.com/terms/c/currencyrisk.asp)

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- 4GB RAM minimum
- 1GB disk space

### Step-by-Step Installation

1. **Clone the repository**
```bash
git clone <your-repository-url>
cd portfolio_builder_03082025
```

2. **Create a virtual environment (recommended)**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run the application**
```bash
streamlit run app.py
```

5. **Access the application**
Open your browser and go to: `http://localhost:8501`

## 📖 Usage

### 1. Prepare Your Data

You need three Excel files:

#### Asset Mapping (`mapping.xlsx`)
| Column | Description | Example |
|--------|-------------|---------|
| id | Asset ID | 1, 2, 3... |
| name | Asset Name | "HSBC Global Investment Funds..." |
| asset_class | Asset Class | "Equity", "Fixed Income", "Alternative" |
| instrument_type | Instrument Type | "Fund", "ETF", "Bond" |
| geo | Geography | "Global", "Europe", "Asia" |
| sub_category | Sub Category | "Equity Emerging Markets Global" |
| ticker | Ticker Symbol | "HSBIEMP LX Equity" |
| currency | Currency | "USD", "EUR", "GBP" |

#### Historical Returns (`returns.xlsx`)
| Column | Description | Example |
|--------|-------------|---------|
| Date | Monthly Date | 2025-06-30 |
| [Ticker] | Monthly Return | 0.055437 (5.54%) |

#### FX Rates (`fx_rates.xlsx`) - Optional
| Column | Description | Example |
|--------|-------------|---------|
| Date | Monthly Date | 2025-06-30 |
| USD/EUR | Exchange Rate | 0.85 |

### 2. Configure Portfolio

1. **Set Target Return**: Choose your desired annual return (0.1% - 25.0%)
2. **Upload Data Files**: Upload your mapping and returns files
3. **Adjust Constraints**: Modify portfolio constraints as needed
4. **Build Portfolio**: Click "Build Portfolio" to run optimization

### 3. Review Results

- **Portfolio Composition**: See optimal asset allocations
- **Performance Metrics**: Review risk/return analytics
- **Export Data**: Download results for further analysis

## 📊 Data Requirements

### Input Data Specifications
- **Minimum Data**: 12 months of historical returns
- **Asset Count**: 3-50 assets recommended
- **File Format**: Excel (.xlsx) files
- **Currency**: All returns should be in USD or provide FX rates

### Data Quality Checks
- Consistent ticker symbols between files
- Complete asset metadata
- Valid return calculations
- Proper date formatting

## 🏗️ Technical Architecture

### Core Components

#### 1. PortfolioBuilder Class (`portfolio_builder.py`)
```python
class PortfolioBuilder:
    - load_data(): Load and validate input files
    - optimize_portfolio(): Run portfolio optimization
    - calculate_portfolio_metrics(): Compute performance metrics
    - apply_institutional_constraints(): Enforce risk controls
```

#### 2. Streamlit Application (`app.py`)
```python
- User interface and data visualization
- File upload and validation
- Results display and export
- Real-time analytics
```

### Optimization Algorithm

The application uses **Sequential Least Squares Programming (SLSQP)** with the following objective function:

```python
def objective_function(weights):
    volatility_penalty = annual_volatility ** 2
    return_penalty = (actual_return - target_return) ** 2 * 1000
    tracking_penalty = tracking_error ** 2 * 100
    constraint_penalty = constraint_violations * 1000
    return volatility_penalty + return_penalty + tracking_penalty + constraint_penalty
```

### Key Constraints

```python
# Portfolio Constraints
weights_sum_to_one = sum(weights) == 1.0
minimum_allocation = all(weight >= min_allocation for weight in weights)
asset_class_limits = all(weight <= max_per_asset for weight in weights)
quality_threshold = all(sharpe_ratio >= minimum_sharpe for selected_assets)
```

## 📈 Performance Metrics

### Calculation Methods

#### CAGR (Compound Annual Growth Rate)
```python
cagr = (1 + cumulative_return) ** (12/n_periods) - 1
```

#### Annualized Volatility
```python
annual_vol = np.std(monthly_returns) * np.sqrt(12)
```

#### Sharpe Ratio
```python
sharpe = cagr / annual_vol  # Risk-free rate = 0%
```

#### Maximum Drawdown
```python
cumulative_returns = (1 + monthly_returns).cumprod()
rolling_max = np.maximum.accumulate(cumulative_returns)
drawdowns = (cumulative_returns - rolling_max) / rolling_max
max_drawdown = drawdowns.min()
```

## 🎨 User Interface

### Modern Design Features
- **Gradient Design**: Beautiful gradient cards and styling
- **Professional Layout**: Clean, organized sections
- **Interactive Elements**: Enhanced buttons and inputs
- **Responsive Design**: Works on desktop, tablet, and mobile
- **Visual Feedback**: Color-coded status indicators

### UI Components
- **Metric Cards**: Large, prominent display of key metrics
- **Info Cards**: Color-coded information cards
- **Enhanced Tables**: Styled dataframes with shadows
- **Modern Buttons**: Gradient buttons with hover effects
- **Professional Forms**: Styled input fields

## 🔧 Dependencies

### Core Libraries
- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computations
- **scipy**: Scientific computing and optimization
- **streamlit**: Web application framework
- **plotly**: Interactive visualizations
- **openpyxl**: Excel file handling

### Installation
```bash
pip install pandas numpy scipy streamlit plotly openpyxl
```

## 🧪 Testing

### Validation
The application includes comprehensive validation:
- File format checking
- Data quality verification
- Constraint compliance testing
- Optimization convergence monitoring

### Error Handling
- Graceful handling of malformed files
- Clear error messages for users
- Fallback options for optimization failures

## 📋 Project Structure

```
portfolio_builder_03082025/
├── app.py                 # Main Streamlit application
├── portfolio_builder.py   # Core portfolio optimization logic
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── PRD.md               # Product requirements document
├── mapping.xlsx          # Asset mapping data
├── returns.xlsx          # Historical returns data
├── fx_rates.xlsx        # FX rates data
└── .gitignore           # Git ignore rules
```

## 🤝 Contributing

We welcome contributions! Here's how you can help:

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/amazing-feature`
3. **Make your changes**
4. **Add tests** for new functionality
5. **Submit a pull request**

### Development Guidelines
- Follow PEP 8 style guidelines
- Add comprehensive docstrings
- Include error handling
- Test with various data scenarios

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

### Getting Help
- **Documentation**: Check this README for usage instructions
- **Issues**: Create an issue in the repository for bugs
- **Questions**: Use GitHub Discussions for general questions

### Common Issues
1. **File Upload Errors**: Ensure Excel files are properly formatted
2. **Optimization Failures**: Try relaxing constraints or different target returns
3. **Memory Issues**: Reduce the number of assets or time period

## 🔮 Future Enhancements

### Planned Features
- **Monte Carlo Simulations**: Risk scenario analysis
- **Factor Attribution**: Performance decomposition
- **Multi-Period Optimization**: Dynamic rebalancing
- **Benchmark Comparison**: Relative performance analysis
- **Advanced Risk Metrics**: VaR, CVaR, Omega ratio

### Technical Improvements
- **Parallel Processing**: Multi-core optimization
- **GPU Acceleration**: CUDA-based computations
- **Real-time Data**: Live market data integration
- **API Integration**: External data sources

---

## 🎯 Quick Start Summary

1. **Install**: `pip install -r requirements.txt`
2. **Run**: `streamlit run app.py`
3. **Upload**: Your mapping and returns files
4. **Configure**: Set target return and constraints
5. **Optimize**: Click "Build Portfolio"
6. **Export**: Download results for analysis

**Built with ❤️ for quantitative finance professionals**

---

*For more information about portfolio optimization and quantitative finance, visit:*
- [Investopedia](https://www.investopedia.com/)
- [CFA Institute](https://www.cfainstitute.org/)
- [Quantitative Finance Stack Exchange](https://quant.stackexchange.com/) 
