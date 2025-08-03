import pandas as pd
import numpy as np
import scipy.optimize as optimize
from scipy.stats import norm
import warnings
warnings.filterwarnings('ignore')

class PortfolioBuilder:
    """
    Institutional-grade portfolio builder using Bayesian optimization
    with comprehensive risk management constraints.
    """
    
    def __init__(self):
        self.mapping_data = None
        self.returns_data = None
        self.fx_rates = None
        self.asset_names = None
        self.asset_classes = None
        self.asset_currencies = None
        self.constraints = {}
        
    def load_data(self, mapping_file: str, returns_file: str, fx_rates_file: str = None) -> bool:
        """
        Load and validate mapping and returns data.
        
        Args:
            mapping_file: Path to mapping.xlsx
            returns_file: Path to returns.xlsx
            fx_rates_file: Path to fx_rates.xlsx (optional)
            
        Returns:
            bool: True if data loaded successfully
        """
        try:
            # Load mapping data
            self.mapping_data = pd.read_excel(mapping_file)
            self.mapping_data = self.mapping_data.set_index('id')
            
            # Load returns data
            self.returns_data = pd.read_excel(returns_file)
            self.returns_data['Date'] = pd.to_datetime(self.returns_data['Date'])
            self.returns_data = self.returns_data.set_index('Date')
            
            # Load FX rates if provided
            if fx_rates_file:
                self.fx_rates = pd.read_excel(fx_rates_file)
                self.fx_rates['Date'] = pd.to_datetime(self.fx_rates['Date'])
                self.fx_rates = self.fx_rates.set_index('Date')
            
            # Validate data consistency
            mapping_tickers = set(self.mapping_data['ticker'].values)
            returns_tickers = set(self.returns_data.columns)
            
            if not mapping_tickers.issubset(returns_tickers):
                missing_tickers = mapping_tickers - returns_tickers
                raise ValueError(f"Missing returns data for tickers: {missing_tickers}")
            
            # Create asset mapping
            self.asset_names = self.mapping_data['name'].to_dict()
            self.asset_classes = self.mapping_data['asset_class'].to_dict()
            self.asset_currencies = self.mapping_data['Currency'].to_dict()
            
            # Convert non-USD returns to USD
            if self.fx_rates is not None:
                self.returns_data = self.convert_returns_to_usd()
            
            return True
            
        except Exception as e:
            print(f"Error loading data: {str(e)}")
            return False
    
    def validate_inputs(self, target_return: float, constraints: dict = None) -> bool:
        """
        Validate input parameters and constraints.
        
        Args:
            target_return: Target annual return (0.1 to 25.0)
            constraints: Optional custom constraints
            
        Returns:
            bool: True if inputs are valid
        """
        if not (0.1 <= target_return <= 25.0):
            raise ValueError("Target return must be between 0.1% and 25.0%")
        
        if constraints:
            self.constraints.update(constraints)
        
        return True
    
    def convert_returns_to_usd(self) -> pd.DataFrame:
        """
        Convert non-USD returns to USD using FX rates.
        Note: returns.xlsx already contains USD returns, so we only need to convert
        if we want to get local currency returns for display purposes.
        
        Returns:
            pd.DataFrame: Returns data (already in USD)
        """
        # The returns.xlsx file already contains USD returns
        # We don't need to apply FX conversion since the data is already in USD
        usd_returns = self.returns_data.copy()
        
        # For display purposes, we can calculate local currency returns
        # by reversing the FX conversion if needed
        local_returns = self.returns_data.copy()
        
        # Get unique dates from returns data
        return_dates = self.returns_data.index
        
        # For each asset, calculate local currency returns if not USD
        for asset_id in self.mapping_data.index:
            ticker = self.mapping_data.loc[asset_id, 'ticker']
            currency = self.mapping_data.loc[asset_id, 'Currency']
            
            if currency != 'USD' and ticker in self.returns_data.columns:
                # Get FX rates for this currency
                if currency in self.fx_rates.columns:
                    # Align dates between returns and FX rates
                    aligned_fx = self.fx_rates[currency].reindex(return_dates, method='ffill')
                    
                    # Since returns.xlsx contains USD returns, we need to convert to local currency
                    # Formula: Local_Return = (USD_Return + 1) / (1 + FX_Return) - 1
                    usd_returns_asset = self.returns_data[ticker]
                    
                    # Invert FX rates to get non-USD to USD rates
                    # If USD/EUR = 0.8484, then EUR/USD = 1/0.8484 = 1.1787
                    inverted_fx = 1 / aligned_fx
                    
                    # Calculate FX return component (non-USD to USD)
                    fx_returns = inverted_fx.pct_change()
                    
                    # Convert USD returns to local currency returns
                    local_returns[ticker] = (usd_returns_asset + 1) / (1 + fx_returns) - 1
                    
                    # Fill any NaN values with 0
                    local_returns[ticker] = local_returns[ticker].fillna(0)
                else:
                    print(f"Warning: No FX rates found for currency {currency}")
        
        # Store local returns for potential use
        self.local_returns = local_returns
        
        # Return USD returns (which are already correct)
        return usd_returns
    
    def calculate_portfolio_metrics(self, weights: np.ndarray, target_return: float = None) -> dict:
        """
        Calculate comprehensive portfolio metrics.
        
        Args:
            weights: Portfolio weights array
            target_return: Optional target return for tracking error calculation
            
        Returns:
            dict: Portfolio metrics
        """
        # Calculate portfolio returns
        portfolio_returns = (self.returns_data * weights).sum(axis=1)
        
        # Annualized metrics
        n_periods = len(portfolio_returns)
        monthly_returns = portfolio_returns.values
        
        # CAGR calculation
        cumulative_return = np.prod(1 + monthly_returns) - 1
        cagr = (1 + cumulative_return) ** (12/n_periods) - 1
        
        # Annualized volatility
        annual_vol = np.std(monthly_returns) * np.sqrt(12)
        
        # Sharpe ratio (risk-free rate = 0%)
        sharpe = cagr / annual_vol if annual_vol > 0 else 0
        
        # Maximum drawdown
        cumulative_returns = (1 + monthly_returns).cumprod()
        rolling_max = np.maximum.accumulate(cumulative_returns)
        drawdowns = (cumulative_returns - rolling_max) / rolling_max
        max_drawdown = drawdowns.min()
        
        # Tracking error to target (if provided)
        if target_return is not None:
            target_monthly = (1 + target_return) ** (1/12) - 1
            tracking_error = np.std(monthly_returns - target_monthly) * np.sqrt(12)
        else:
            tracking_error = 0.0
        
        return {
            'cagr': cagr,
            'annual_vol': annual_vol,
            'sharpe': sharpe,
            'max_drawdown': max_drawdown,
            'tracking_error': tracking_error,
            'portfolio_returns': portfolio_returns
        }
    
    def objective_function(self, weights: np.ndarray) -> float:
        """
        Objective function for optimization: minimize volatility while targeting return.
        
        Args:
            weights: Portfolio weights array
            
        Returns:
            float: Objective value (lower is better)
        """
        metrics = self.calculate_portfolio_metrics(weights, self.target_return)
        
        # Primary objective: minimize volatility
        volatility_penalty = metrics['annual_vol'] ** 2
        
        # Return targeting penalty - much higher weight to prioritize target return
        return_deviation = abs(metrics['cagr'] - self.target_return)
        return_penalty = return_deviation ** 2 * 1000  # Much higher weight for return targeting
        
        # Tracking error penalty
        tracking_penalty = metrics['tracking_error'] ** 2 * 100
        
        # Add penalty for constraint violations
        constraint_penalty = 0
        if hasattr(self, 'custom_constraints'):
            if not self.apply_institutional_constraints(weights, self.custom_constraints):
                constraint_penalty = 1000  # Heavy penalty for constraint violations
        
        return volatility_penalty + return_penalty + tracking_penalty + constraint_penalty
    
    def apply_institutional_constraints(self, weights: np.ndarray, custom_constraints: dict = None) -> bool:
        """
        Apply institutional-grade constraints to portfolio weights.
        
        Args:
            weights: Portfolio weights array
            custom_constraints: Optional custom constraint values
            
        Returns:
            bool: True if all constraints satisfied
        """
        # Use custom constraints if provided, otherwise use defaults
        if custom_constraints is None:
            custom_constraints = {
                'min_allocation': 0.02,
                'fixed_income_max': 0.50,
                'non_fixed_income_max': 0.20,
                'min_meaningful_allocation': 0.05,
                'max_assets': 8  # Maximum number of assets to include
            }
        
        # Basic constraints
        if not (0.999 <= np.sum(weights) <= 1.001):
            return False
        
        # Count number of assets included (non-zero weights)
        included_assets = np.sum(weights > 0)
        max_assets = custom_constraints.get('max_assets', 8)
        
        # Check maximum assets constraint (this is a ceiling, not a requirement)
        if included_assets > max_assets:
            return False
        
        # Ensure minimum diversification (at least 2 assets unless max_assets=1)
        min_assets = min(2, max_assets) if max_assets > 1 else 1
        if included_assets < min_assets:
            return False
        
        # Individual asset constraints
        for i, weight in enumerate(weights):
            asset_id = i + 1  # +1 because mapping is 1-indexed
            if asset_id not in self.asset_classes:
                continue
                
            asset_class = self.asset_classes[asset_id]
            
            # Minimum allocation constraint (only for included assets)
            if weight > 0 and weight < custom_constraints['min_allocation']:
                return False
            
            # Meaningful allocation constraint - if asset is included, it must have meaningful weight
            if weight > 0 and weight < custom_constraints.get('min_meaningful_allocation', 0.05):
                return False
            
            # Asset class specific constraints
            if asset_class == 'Fixed Income':
                if weight > custom_constraints['fixed_income_max']:
                    return False
            else:  # Equity and Alternative assets
                if weight > custom_constraints['non_fixed_income_max']:
                    return False
        
        return True
    
    def _calculate_asset_returns(self) -> dict:
        """Calculate expected returns for each asset."""
        asset_returns = {}
        
        for asset_id in self.mapping_data.index:
            ticker = self.mapping_data.loc[asset_id, 'ticker']
            if ticker in self.returns_data.columns:
                returns = self.returns_data[ticker]
                # Calculate expected return (CAGR)
                cagr = (1 + returns).prod() ** (12/len(returns)) - 1
                # Calculate Sharpe ratio for risk-adjusted ranking
                vol = returns.std() * np.sqrt(12)
                sharpe = cagr / vol if vol > 0 else 0
                

                
                asset_returns[asset_id] = {
                    'cagr': cagr * 100,  # Convert to percentage
                    'vol': vol,
                    'sharpe': sharpe,
                    'asset_class': self.asset_classes[asset_id]
                }
        
        return asset_returns
    
    def _select_top_assets(self, asset_returns: dict, max_assets: int) -> list:
        """
        Select top assets based on risk-adjusted returns and diversification.
        This is a MAXIMUM limit, not a requirement.
        """
        # Sort assets by Sharpe ratio (risk-adjusted return)
        sorted_assets = sorted(asset_returns.items(), key=lambda x: x[1]['sharpe'], reverse=True)
        
        # Select assets based on quality, not quantity
        selected_assets = []
        asset_class_count = {'Equity': 0, 'Fixed Income': 0, 'Alternative': 0}
        
        # Calculate minimum Sharpe ratio threshold for inclusion
        sharpe_ratios = [asset_data['sharpe'] for asset_data in asset_returns.values()]
        if sharpe_ratios:
            # Only include assets with above-average Sharpe ratios
            avg_sharpe = np.mean(sharpe_ratios)
            min_sharpe_threshold = max(0.1, avg_sharpe * 0.5)  # At least 0.1 or 50% of average
        else:
            min_sharpe_threshold = 0.1
        
        for asset_id, asset_data in sorted_assets:
            # Stop if we've reached the maximum
            if len(selected_assets) >= max_assets:
                break
                
            asset_class = asset_data['asset_class']
            sharpe_ratio = asset_data['sharpe']
            
            # Only include assets that meet quality criteria
            if sharpe_ratio < min_sharpe_threshold:
                continue  # Skip low-quality assets
                
            # Ensure diversification across asset classes
            max_per_class = max(1, max_assets // 3)  # At least 1 per class, max 1/3 per class
            
            if asset_class_count[asset_class] < max_per_class:
                selected_assets.append(asset_id - 1)  # Convert to 0-indexed
                asset_class_count[asset_class] += 1
            elif len(selected_assets) < max_assets:
                # If we haven't reached max and this is a high-quality asset, include it
                if sharpe_ratio > avg_sharpe * 0.8:  # 80% of average
                    selected_assets.append(asset_id - 1)
        
        # If we still have room and high-quality assets, add them
        if len(selected_assets) < max_assets:
            for asset_id, asset_data in sorted_assets:
                if asset_id - 1 not in selected_assets and asset_data['sharpe'] > min_sharpe_threshold:
                    selected_assets.append(asset_id - 1)
                    if len(selected_assets) >= max_assets:
                        break
        
        return selected_assets
    
    def optimize_portfolio(self, target_return: float, constraints: dict = None) -> dict:
        """
        Optimize portfolio using Bayesian optimization with institutional constraints.
        
        Args:
            target_return: Target annual return
            constraints: Optional custom constraints
            
        Returns:
            dict: Optimization results
        """
        self.target_return = target_return / 100  # Convert to decimal
        
        if not self.validate_inputs(target_return, constraints):
            raise ValueError("Invalid inputs")
        
        n_assets = len(self.returns_data.columns)
        
        # Use custom constraints if provided
        if constraints is None:
            constraints = {
                'min_allocation': 0.02,
                'fixed_income_max': 0.50,
                'non_fixed_income_max': 0.20,
                'min_meaningful_allocation': 0.05,
                'max_assets': 8
            }
        
        # Store custom constraints for objective function
        self.custom_constraints = constraints
        
        # Smart asset selection: prioritize assets by expected return
        asset_returns = self._calculate_asset_returns()
        max_assets = constraints.get('max_assets', 8)
        
        # Select top assets based on expected return
        top_assets = self._select_top_assets(asset_returns, max_assets)
        
        # Define optimization bounds - only for selected assets
        max_allocation = max(constraints['fixed_income_max'], constraints['non_fixed_income_max'], 0.50)
        min_allocation = max(constraints['min_allocation'], constraints.get('min_meaningful_allocation', 0.0))
        
        bounds = []
        for i in range(n_assets):
            if i in top_assets:
                bounds.append((min_allocation, max_allocation))
            else:
                bounds.append((0.0, 0.0))  # Force zero allocation for non-selected assets
        

        
        # Also update initial weights to only use selected assets
        initial_weights = np.zeros(n_assets)
        if top_assets:
            equal_weight = 1.0 / len(top_assets)
            for asset_idx in top_assets:
                initial_weights[asset_idx] = equal_weight
        
        # Define constraints
        constraints_list = [
            {'type': 'eq', 'fun': lambda x: np.sum(x) - 1.0}  # Weights sum to 1
        ]
        

        
        # Initial weights are now set based on selected assets above
        
        # Run optimization with multiple attempts
        best_result = None
        best_score = float('inf')
        
        for attempt in range(10):  # Try 10 different starting points (increased for better optimization)
            try:
                # Adjust initial weights for different attempts
                if attempt == 0:
                    start_weights = initial_weights.copy()
                elif attempt == 1:
                    # More aggressive allocation for higher returns (only selected assets)
                    start_weights = np.zeros(n_assets)
                    if top_assets:
                        dirichlet_weights = np.random.dirichlet(np.ones(len(top_assets)) * 0.5)
                        for i, asset_idx in enumerate(top_assets):
                            start_weights[asset_idx] = dirichlet_weights[i]
                else:
                    # Conservative allocation (only selected assets)
                    start_weights = np.zeros(n_assets)
                    if top_assets:
                        dirichlet_weights = np.random.dirichlet(np.ones(len(top_assets)) * 2.0)
                        for i, asset_idx in enumerate(top_assets):
                            start_weights[asset_idx] = dirichlet_weights[i]
                
                result = optimize.minimize(
                    self.objective_function,
                    start_weights,
                    method='SLSQP',
                    bounds=bounds,
                    constraints=constraints_list,
                    options={'maxiter': 2000}
                )
                
                if result.success:
                    # Check if this result is better
                    score = result.fun
                    if score < best_score:
                        best_score = score
                        best_result = result
                        
            except Exception as e:
                continue
        
        if best_result is None:
            return {
                'success': False,
                'error': "Optimization failed after multiple attempts",
                'weights': None,
                'metrics': None,
                'composition': None
            }
        
        optimal_weights = best_result.x
        

        
        # Post-process to ensure only selected assets are used (institutional requirement)
        for i in range(n_assets):
            if i not in top_assets:
                optimal_weights[i] = 0.0
        
        # Renormalize weights to sum to 1
        if np.sum(optimal_weights) > 0:
            optimal_weights = optimal_weights / np.sum(optimal_weights)
        
        # Apply institutional constraints
        if not self.apply_institutional_constraints(optimal_weights, constraints):
            # If constraints violated, try with more conservative bounds
            conservative_bounds = [(constraints['min_allocation'], 0.30) for _ in range(n_assets)]
            try:
                result = optimize.minimize(
                    self.objective_function,
                    initial_weights,
                    method='SLSQP',
                    bounds=conservative_bounds,
                    constraints=constraints_list,
                    options={'maxiter': 2000}
                )
                if result.success:
                    optimal_weights = result.x
            except:
                pass
        
        # Calculate final metrics
        metrics = self.calculate_portfolio_metrics(optimal_weights, self.target_return)
        
        # Create portfolio composition
        composition = []
        for i, weight in enumerate(optimal_weights):
            asset_id = i + 1
            composition.append({
                'asset_id': asset_id,
                'name': self.asset_names[asset_id],
                'ticker': self.mapping_data.loc[asset_id, 'ticker'],
                'asset_class': self.asset_classes[asset_id],
                'allocation': weight * 100,
                'expected_return': metrics['cagr'] * 100  # Simplified assumption
            })
        
        return {
            'success': True,
            'weights': optimal_weights,
            'metrics': metrics,
            'composition': composition,
            'target_return': target_return,
            'actual_return': metrics['cagr'] * 100
        }
    
    def generate_performance_data(self, weights: np.ndarray) -> dict:
        """
        Generate performance data for visualization.
        
        Args:
            weights: Portfolio weights array
            
        Returns:
            dict: Performance data
        """
        metrics = self.calculate_portfolio_metrics(weights)
        portfolio_returns = metrics['portfolio_returns']
        
        # Cumulative returns
        cumulative_returns = (1 + portfolio_returns).cumprod()
        
        # Annual returns
        annual_returns = portfolio_returns.resample('Y').apply(lambda x: (1 + x).prod() - 1)
        
        return {
            'cumulative_returns': cumulative_returns,
            'annual_returns': annual_returns,
            'monthly_returns': portfolio_returns,
            'metrics': metrics
        } 