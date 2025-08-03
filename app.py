import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
from portfolio_builder import PortfolioBuilder
import base64
from io import BytesIO

# Page configuration
st.set_page_config(
    page_title="Intelligent Portfolio Builder",
    page_icon="��",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for modern, professional styling
st.markdown("""
<style>
    /* Global Styles */
    .main {
        padding: 2rem 1rem;
    }
    
    /* Header Styles */
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-size: 3rem;
        font-weight: 800;
        text-align: center;
        margin-bottom: 1rem;
        text-shadow: 0 4px 8px rgba(0,0,0,0.1);
    }
    
    .subtitle {
        text-align: center;
        color: #6b7280;
        font-size: 1.2rem;
        margin-bottom: 3rem;
        font-weight: 400;
    }
    
    /* Card Styles */
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin: 0.5rem 0;
        box-shadow: 0 8px 32px rgba(102, 126, 234, 0.3);
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    
    .metric-value {
        font-size: 2.5rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
        text-shadow: 0 2px 4px rgba(0,0,0,0.2);
    }
    
    .metric-label {
        font-size: 1rem;
        opacity: 0.9;
        font-weight: 500;
    }
    
    .info-card {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        padding: 1.5rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin: 0.5rem 0;
        box-shadow: 0 8px 32px rgba(240, 147, 251, 0.3);
    }
    
    .success-card {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        padding: 1.5rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin: 0.5rem 0;
        box-shadow: 0 8px 32px rgba(79, 172, 254, 0.3);
    }
    
    .warning-card {
        background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);
        padding: 1.5rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin: 0.5rem 0;
        box-shadow: 0 8px 32px rgba(250, 112, 154, 0.3);
    }
    
    /* Section Headers */
    .section-header {
        font-size: 1.8rem;
        font-weight: 700;
        color: #1f2937;
        margin: 2rem 0 1rem 0;
        padding-bottom: 0.5rem;
        border-bottom: 3px solid #667eea;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    /* Button Styles */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border: none;
        border-radius: 10px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        font-size: 1.1rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.6);
    }
    
    /* Input Styles */
    .stNumberInput > div > div > input {
        border-radius: 8px;
        border: 2px solid #e5e7eb;
        padding: 0.5rem;
        font-weight: 500;
    }
    
    .stNumberInput > div > div > input:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
    }
    
    /* File Uploader Styles */
    .stFileUploader > div {
        border: 2px dashed #667eea;
        border-radius: 10px;
        padding: 2rem;
        text-align: center;
        background: linear-gradient(135deg, rgba(102, 126, 234, 0.05) 0%, rgba(118, 75, 162, 0.05) 100%);
    }
    
    /* Slider Styles */
    .stSlider > div > div > div > div {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Dataframe Styles */
    .dataframe {
        border-radius: 10px;
        overflow: hidden;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    
    /* Success/Error Messages */
    .success-message {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #10b981;
        margin: 1rem 0;
    }
    
    .error-message {
        background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #ef4444;
        margin: 1rem 0;
    }
    
    /* Divider */
    .divider {
        height: 3px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 2px;
        margin: 2rem 0;
    }
    
    /* Responsive Design */
    @media (max-width: 768px) {
        .main-header {
            font-size: 2rem;
        }
        .metric-value {
            font-size: 2rem;
        }
    }
</style>
""", unsafe_allow_html=True)

def create_metric_card(title, value, subtitle=""):
    """Create a styled metric card"""
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-value">{value}</div>
        <div class="metric-label">{title}</div>
        {f'<div style="font-size: 0.8rem; opacity: 0.8; margin-top: 0.5rem;">{subtitle}</div>' if subtitle else ''}
    </div>
    """, unsafe_allow_html=True)

def create_info_card(title, content, card_type="info"):
    """Create a styled info card"""
    card_class = {
        "info": "info-card",
        "success": "success-card", 
        "warning": "warning-card"
    }.get(card_type, "info-card")
    
    st.markdown(f"""
    <div class="{card_class}">
        <div style="font-weight: 600; margin-bottom: 0.5rem;">{title}</div>
        <div style="font-size: 0.9rem; opacity: 0.9;">{content}</div>
    </div>
    """, unsafe_allow_html=True)

def main():
    # Header with modern design
    st.markdown('<h1 class="main-header">🏦 Intelligent Portfolio Builder</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Institutional-grade portfolio construction using advanced optimization with comprehensive risk management</p>', unsafe_allow_html=True)
    
    # Initialize portfolio builder
    if 'portfolio_builder' not in st.session_state:
        st.session_state.portfolio_builder = PortfolioBuilder()
    
    # Main configuration section
    st.markdown('<h2 class="section-header">📋 Portfolio Configuration</h2>', unsafe_allow_html=True)
    
    # Create three columns for better organization
    col1, col2, col3 = st.columns([1, 1, 1])
    
    with col1:
        st.markdown("### 🎯 Target Parameters")
        
        # Target return with enhanced slider
        target_return = st.slider(
            "Target Annual Return (%)",
            min_value=0.1,
            max_value=25.0,
            value=12.0,
            step=0.1,
            help="Specify your target annual return between 0.1% and 25.0%"
        )
        
        # Show target return card
        create_metric_card("Target Return", f"{target_return:.1f}%", "Annual Target")
        
        # Show achievable return range with better styling
        if hasattr(st.session_state, 'portfolio_builder') and st.session_state.portfolio_builder.returns_data is not None:
            pb = st.session_state.portfolio_builder
            asset_returns = []
            
            for asset_id in pb.mapping_data.index:
                ticker = pb.mapping_data.loc[asset_id, 'ticker']
                if ticker in pb.returns_data.columns:
                    returns = pb.returns_data[ticker]
                    cagr = (1 + returns).prod() ** (12/len(returns)) - 1
                    asset_returns.append(cagr * 100)
            
            max_achievable = max(asset_returns) if asset_returns else 0
            min_achievable = min(asset_returns) if asset_returns else 0
            
            create_info_card(
                "Achievable Range", 
                f"{min_achievable:.1f}% - {max_achievable:.1f}%",
                "success" if target_return <= max_achievable else "warning"
            )
            
            if target_return > max_achievable:
                create_info_card(
                    "Optimization Warning",
                    f"Target ({target_return}%) exceeds maximum achievable ({max_achievable:.1f}%)",
                    "warning"
                )
        else:
            create_info_card(
                "Data Required", 
                "Load data to see achievable range (typically 2-20%)",
                "info"
            )
    
    with col2:
        st.markdown("### 📁 Data Upload")
        
        # Enhanced file uploaders with better styling
        mapping_file = st.file_uploader(
            "📊 Asset Mapping",
            type=['xlsx'],
            help="Upload the asset mapping file (mapping.xlsx)"
        )
        
        returns_file = st.file_uploader(
            "📈 Returns Data", 
            type=['xlsx'],
            help="Upload the historical returns data (returns.xlsx)"
        )
        
        fx_rates_file = st.file_uploader(
            "💱 FX Rates (Optional)",
            type=['xlsx'],
            help="Upload FX rates for currency conversion (fx_rates.xlsx)"
        )
        
        # Show upload status
        if mapping_file and returns_file:
            create_info_card("✅ Files Ready", "All required files uploaded", "success")
        elif mapping_file or returns_file:
            create_info_card("⚠️ Incomplete", "Please upload both mapping and returns files", "warning")
        else:
            create_info_card("📁 No Files", "Upload your data files to begin", "info")
    
    with col3:
        st.markdown("### ⚙️ Portfolio Constraints")
        
        # Enhanced constraint inputs with better organization
        min_allocation = st.number_input(
            "Minimum Allocation per Asset (%)",
            min_value=0.0,
            max_value=20.0,
            value=st.session_state.get('min_allocation', 0.0),
            step=0.1,
            help="Minimum allocation percentage per asset (0% = allow any allocation)",
            key='min_allocation_input'
        )
        
        fixed_income_max = st.number_input(
            "Max Fixed Income per Asset (%)",
            min_value=1.0,
            max_value=100.0,
            value=st.session_state.get('fixed_income_max', 50.0),
            step=1.0,
            help="Maximum allocation percentage for fixed income assets",
            key='fixed_income_max_input'
        )
        
        non_fixed_income_max = st.number_input(
            "Max Non-Fixed Income per Asset (%)",
            min_value=1.0,
            max_value=100.0,
            value=st.session_state.get('non_fixed_income_max', 20.0),
            step=1.0,
            help="Maximum allocation percentage for non-fixed income assets",
            key='non_fixed_income_max_input'
        )
        
        min_meaningful_allocation = st.number_input(
            "Min Meaningful Allocation (%)",
            min_value=1.0,
            max_value=50.0,
            value=st.session_state.get('min_meaningful_allocation', 5.0),
            step=0.5,
            help="If an asset is included, it must have at least this allocation",
            key='min_meaningful_allocation_input'
        )
        
        max_assets = st.number_input(
            "Maximum Number of Assets",
            min_value=3,
            max_value=12,
            value=st.session_state.get('max_assets', 8),
            step=1,
            help="Maximum number of assets to include in the portfolio",
            key='max_assets_input'
        )
    
    # Build portfolio button with enhanced styling
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🚀 Build Portfolio", type="primary", use_container_width=True):
            if mapping_file and returns_file:
                # Create custom constraints dictionary
                custom_constraints = {
                    'min_allocation': min_allocation / 100,
                    'fixed_income_max': fixed_income_max / 100,
                    'non_fixed_income_max': non_fixed_income_max / 100,
                    'min_meaningful_allocation': min_meaningful_allocation / 100,
                    'max_assets': max_assets
                }
                build_portfolio(mapping_file, returns_file, fx_rates_file, target_return, custom_constraints)
            else:
                st.markdown('<div class="error-message">❌ Please upload both mapping and returns files.</div>', unsafe_allow_html=True)

def build_portfolio(mapping_file, returns_file, fx_rates_file, target_return, custom_constraints=None):
    """Build and display portfolio results with enhanced UI."""
    
    with st.spinner("🔄 Loading data and optimizing portfolio..."):
        # Load data
        success = st.session_state.portfolio_builder.load_data(mapping_file, returns_file, fx_rates_file)
        
        if not success:
            st.markdown('<div class="error-message">❌ Failed to load data. Please check your file formats.</div>', unsafe_allow_html=True)
            return
        
        # Optimize portfolio with custom constraints
        result = st.session_state.portfolio_builder.optimize_portfolio(target_return, custom_constraints)
        
        if result['success']:
            display_portfolio_results(result, target_return)
        else:
            st.markdown('<div class="error-message">❌ Portfolio optimization failed. Please try different parameters.</div>', unsafe_allow_html=True)

def display_portfolio_results(result, target_return):
    """Display portfolio results with enhanced UI."""
    
    st.markdown('<h2 class="section-header">📊 Portfolio Results</h2>', unsafe_allow_html=True)
    
    # Key metrics in cards
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        create_metric_card("Target Return", f"{target_return:.1f}%", "Goal")
    
    with col2:
        create_metric_card("Actual Return", f"{result['actual_return']:.2f}%", "Achieved")
    
    with col3:
        tracking_error = abs(result['actual_return'] - target_return)
        quality = "✅ Good" if tracking_error < 2 else "⚠️ Limited" if tracking_error < 4 else "❌ Poor"
        create_metric_card("Quality", quality, f"±{tracking_error:.1f}%")
    
    with col4:
        create_metric_card("Assets Used", f"{len([w for w in result['weights'] if w > 0.01])}", "Portfolio Size")
    
    # Portfolio composition with enhanced styling
    st.markdown('<h3 class="section-header">📋 Portfolio Composition</h3>', unsafe_allow_html=True)
    
    # Create composition dataframe with better styling
    composition_data = []
    for item in result['composition']:
        if item['allocation'] > 0.01:  # Only show assets with >1% allocation
            composition_data.append({
                'Asset': item['name'],
                'Class': item['asset_class'],
                'Allocation (%)': f"{item['allocation']:.1f}%",
                'Expected Return (%)': f"{item['expected_return']:.1f}%"
            })
    
    if composition_data:
        df = pd.DataFrame(composition_data)
        st.dataframe(df, use_container_width=True, hide_index=True)
    
    # Performance metrics
    st.markdown('<h3 class="section-header">📈 Performance Metrics</h3>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        metrics = result['metrics']
        create_metric_card("CAGR", f"{metrics['cagr']*100:.2f}%", "Compound Annual Growth")
        create_metric_card("Volatility", f"{metrics['volatility']*100:.2f}%", "Annualized Risk")
    
    with col2:
        create_metric_card("Sharpe Ratio", f"{metrics['sharpe_ratio']:.2f}", "Risk-Adjusted Return")
        create_metric_card("Max Drawdown", f"{metrics['max_drawdown']*100:.2f}%", "Worst Decline")
    
    # Export functionality with enhanced styling
    st.markdown('<h3 class="section-header">💾 Export Results</h3>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("📊 Export Portfolio Composition", use_container_width=True):
            # Generate CSV data
            composition_df = pd.DataFrame(composition_data)
            csv = composition_df.to_csv(index=False)
            
            # Create download button
            st.download_button(
                label="⬇️ Download CSV",
                data=csv,
                file_name="portfolio_composition.csv",
                mime="text/csv",
                key="composition_download"
            )
            st.markdown('<div class="success-message">✅ Portfolio composition exported successfully!</div>', unsafe_allow_html=True)
    
    with col2:
        if st.button("📈 Export Performance Data", use_container_width=True):
            # Generate performance data
            performance_data = {
                'Metric': ['CAGR', 'Volatility', 'Sharpe Ratio', 'Max Drawdown', 'Tracking Error'],
                'Value': [
                    f"{metrics['cagr']*100:.2f}%",
                    f"{metrics['volatility']*100:.2f}%", 
                    f"{metrics['sharpe_ratio']:.2f}",
                    f"{metrics['max_drawdown']*100:.2f}%",
                    f"{abs(result['actual_return'] - target_return):.2f}%"
                ]
            }
            perf_df = pd.DataFrame(performance_data)
            csv = perf_df.to_csv(index=False)
            
            st.download_button(
                label="⬇️ Download CSV",
                data=csv,
                file_name="performance_metrics.csv",
                mime="text/csv",
                key="performance_download"
            )
            st.markdown('<div class="success-message">✅ Performance data exported successfully!</div>', unsafe_allow_html=True)
    
    # Optimization insights with enhanced styling
    st.markdown('<h3 class="section-header">🔍 Optimization Insights</h3>', unsafe_allow_html=True)
    
    # Show asset selection information
    if hasattr(st.session_state.portfolio_builder, '_calculate_asset_returns'):
        asset_returns = st.session_state.portfolio_builder._calculate_asset_returns()
        max_assets = custom_constraints.get('max_assets', 8)
        selected_assets = st.session_state.portfolio_builder._select_top_assets(asset_returns, max_assets)
        
        col1, col2 = st.columns(2)
        
        with col1:
            create_info_card(
                "Asset Selection",
                f"{len(selected_assets)} assets selected from {len(st.session_state.portfolio_builder.mapping_data)} available",
                "success"
            )
        
        with col2:
            create_info_card(
                "Selection Criteria", 
                "Risk-adjusted returns (Sharpe ratio) with diversification",
                "info"
            )
        
        # Show selected assets in a nice table
        if selected_assets:
            selected_info = []
            for asset_idx in selected_assets:
                asset_id = asset_idx + 1
                if asset_id in asset_returns:
                    asset_data = asset_returns[asset_id]
                    selected_info.append({
                        'Asset': st.session_state.portfolio_builder.asset_names[asset_id],
                        'Class': asset_data['asset_class'],
                        'CAGR (%)': f"{asset_data['cagr']:.2f}",
                        'Sharpe': f"{asset_data['sharpe']:.2f}"
                    })
            
            if selected_info:
                st.markdown("#### 📊 Selected Assets")
                st.dataframe(pd.DataFrame(selected_info), use_container_width=True, hide_index=True)

if __name__ == "__main__":
    main() 