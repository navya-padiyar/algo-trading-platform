"""
View Backtest Output - Display backtesting results
"""
import pandas as pd
import os

def view_backtest_results():
    """Display backtest results from portfolio_vs_qqq.csv"""
    
    if not os.path.exists("portfolio_vs_qqq.csv"):
        print("=" * 60)
        print("ERROR: portfolio_vs_qqq.csv not found!")
        print("=" * 60)
        print("\nPlease run the backtest first:")
        print("  python compare_vs_nasdaq.py")
        print("  OR")
        print("  Double-click: RUN_BACKTEST.bat")
        return
    
    df = pd.read_csv("portfolio_vs_qqq.csv", parse_dates=["date"])
    
    print("\n" + "=" * 70)
    print("BACKTEST OUTPUT: Portfolio vs QQQ Benchmark")
    print("=" * 70)
    
    # Summary Statistics
    print("\n📊 SUMMARY STATISTICS")
    print("-" * 70)
    print(f"Date Range:     {df['date'].min().strftime('%Y-%m-%d')} to {df['date'].max().strftime('%Y-%m-%d')}")
    print(f"Total Days:     {len(df)}")
    print(f"Trading Days:   {len(df)}")
    
    # Final Returns
    portfolio_final = df['portfolio_eq'].iloc[-1]
    qqq_final = df['qqq_eq'].iloc[-1]
    portfolio_return = (portfolio_final - 1) * 100
    qqq_return = (qqq_final - 1) * 100
    outperformance = portfolio_return - qqq_return
    
    print("\n💰 FINAL PERFORMANCE")
    print("-" * 70)
    print(f"Portfolio Equity:  {portfolio_final:.4f} ({portfolio_return:+.2f}%)")
    print(f"QQQ Equity:        {qqq_final:.4f} ({qqq_return:+.2f}%)")
    print(f"Outperformance:     {outperformance:+.2f}%")
    
    # Risk Metrics
    portfolio_returns = df['portfolio_eq'].pct_change().dropna()
    qqq_returns = df['qqq_eq'].pct_change().dropna()
    
    portfolio_vol = portfolio_returns.std() * (252 ** 0.5) * 100  # Annualized
    qqq_vol = qqq_returns.std() * (252 ** 0.5) * 100
    
    portfolio_sharpe = (portfolio_return / portfolio_vol) if portfolio_vol > 0 else 0
    qqq_sharpe = (qqq_return / qqq_vol) if qqq_vol > 0 else 0
    
    print("\n📈 RISK METRICS")
    print("-" * 70)
    print(f"Portfolio Volatility:  {portfolio_vol:.2f}% (annualized)")
    print(f"QQQ Volatility:        {qqq_vol:.2f}% (annualized)")
    print(f"Portfolio Sharpe:      {portfolio_sharpe:.2f}")
    print(f"QQQ Sharpe:            {qqq_sharpe:.2f}")
    
    # Drawdown
    portfolio_dd = ((df['portfolio_eq'] / df['portfolio_eq'].cummax()) - 1) * 100
    qqq_dd = ((df['qqq_eq'] / df['qqq_eq'].cummax()) - 1) * 100
    
    max_dd_portfolio = portfolio_dd.min()
    max_dd_qqq = qqq_dd.min()
    
    print("\n📉 DRAWDOWN")
    print("-" * 70)
    print(f"Max Drawdown (Portfolio):  {max_dd_portfolio:.2f}%")
    print(f"Max Drawdown (QQQ):        {max_dd_qqq:.2f}%")
    
    # Recent Performance
    print("\n📅 RECENT PERFORMANCE (Last 10 Days)")
    print("-" * 70)
    recent = df[['date', 'portfolio_eq', 'qqq_eq']].tail(10)
    recent['date'] = recent['date'].dt.strftime('%Y-%m-%d')
    print(recent.to_string(index=False))
    
    # Best/Worst Days
    print("\n🏆 BEST/WORST DAYS")
    print("-" * 70)
    daily_returns = df['portfolio_eq'].pct_change().dropna()
    best_day = daily_returns.idxmax()
    worst_day = daily_returns.idxmin()
    print(f"Best Day:   {df.loc[best_day, 'date'].strftime('%Y-%m-%d')} ({daily_returns.loc[best_day]*100:+.2f}%)")
    print(f"Worst Day:  {df.loc[worst_day, 'date'].strftime('%Y-%m-%d')} ({daily_returns.loc[worst_day]*100:+.2f}%)")
    
    print("\n" + "=" * 70)
    print("✅ Backtest results displayed above")
    print("📊 View graph on Analytics page: http://localhost:3000/dashboard/analytics")
    print("=" * 70 + "\n")

if __name__ == "__main__":
    view_backtest_results()



