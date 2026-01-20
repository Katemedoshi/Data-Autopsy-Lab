# %% [markdown]
# # Data Autopsy Lab - Real-World Problem Analyzer
# A comprehensive data visualization tool for investigating real-world problems
# 
# ## Case Studies:
# 1. Healthcare Wait Times Analysis
# 2. Urban Traffic Congestion Study
# 3. E-commerce Customer Churn Investigation
# 4. Energy Consumption Patterns

# %% [markdown]
# ## Import Required Libraries

# %%
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (15, 10)
print("✅ Libraries imported successfully!")

# %% [markdown]
# ## Data Autopsy Lab Class Definition

# %%
class DataAutopsyLab:
    """Main class for conducting data autopsies on real-world problems"""
    
    def __init__(self):
        self.case_studies = {
            '1': 'Healthcare Wait Times Analysis',
            '2': 'Urban Traffic Congestion Study',
            '3': 'E-commerce Customer Churn Investigation',
            '4': 'Energy Consumption Patterns'
        }
        
    def generate_healthcare_data(self):
        """Generate synthetic healthcare wait time data"""
        np.random.seed(42)
        dates = pd.date_range(start='2024-01-01', end='2024-12-31', freq='D')
        
        data = {
            'date': dates,
            'emergency_wait_min': np.random.normal(45, 15, len(dates)) + 
                                  np.sin(np.arange(len(dates)) * 2 * np.pi / 365) * 10,
            'surgery_wait_days': np.random.normal(30, 10, len(dates)),
            'patient_satisfaction': np.random.normal(7.5, 1.5, len(dates)),
            'staff_shortage_pct': np.random.normal(15, 5, len(dates)),
            'num_patients': np.random.poisson(150, len(dates))
        }
        
        df = pd.DataFrame(data)
        df['emergency_wait_min'] = df['emergency_wait_min'].clip(10, 120)
        df['patient_satisfaction'] = df['patient_satisfaction'].clip(1, 10)
        df['staff_shortage_pct'] = df['staff_shortage_pct'].clip(0, 40)
        
        return df
    
    def generate_traffic_data(self):
        """Generate synthetic urban traffic data"""
        np.random.seed(42)
        hours = list(range(24)) * 30
        
        data = {
            'hour': hours,
            'avg_speed_kmh': [30 + 20*np.sin(h*np.pi/12 - np.pi/2) + np.random.normal(0, 5) 
                             for h in hours],
            'congestion_index': [0.6 - 0.3*np.sin(h*np.pi/12 - np.pi/2) + np.random.normal(0, 0.1) 
                                for h in hours],
            'accidents': np.random.poisson(2, len(hours)),
            'public_transport_usage': [50 + 30*np.sin(h*np.pi/12 - np.pi/2) + np.random.normal(0, 10) 
                                       for h in hours]
        }
        
        df = pd.DataFrame(data)
        df['avg_speed_kmh'] = df['avg_speed_kmh'].clip(10, 60)
        df['congestion_index'] = df['congestion_index'].clip(0, 1)
        df['public_transport_usage'] = df['public_transport_usage'].clip(0, 100)
        
        return df
    
    def generate_ecommerce_data(self):
        """Generate synthetic e-commerce customer data"""
        np.random.seed(42)
        n = 1000
        
        data = {
            'customer_id': range(1, n+1),
            'months_active': np.random.randint(1, 48, n),
            'total_purchases': np.random.poisson(8, n),
            'avg_order_value': np.random.normal(75, 30, n),
            'customer_service_calls': np.random.poisson(2, n),
            'days_since_last_purchase': np.random.exponential(30, n),
            'churned': np.random.binomial(1, 0.25, n)
        }
        
        df = pd.DataFrame(data)
        df['avg_order_value'] = df['avg_order_value'].clip(10, 200)
        df['days_since_last_purchase'] = df['days_since_last_purchase'].clip(0, 180)
        
        # Make churn more realistic
        churn_prob = (df['days_since_last_purchase'] / 180 * 0.3 + 
                     df['customer_service_calls'] / 10 * 0.2 +
                     (1 - df['total_purchases'] / 20) * 0.2)
        df['churned'] = (np.random.random(n) < churn_prob).astype(int)
        
        return df
    
    def generate_energy_data(self):
        """Generate synthetic energy consumption data"""
        np.random.seed(42)
        dates = pd.date_range(start='2024-01-01', periods=365, freq='D')
        
        data = {
            'date': dates,
            'temperature_c': [15 + 10*np.sin((i-80)*2*np.pi/365) + np.random.normal(0, 3) 
                             for i in range(len(dates))],
            'energy_kwh': [5000 + 2000*np.sin((i-80)*2*np.pi/365 + np.pi) + np.random.normal(0, 500) 
                          for i in range(len(dates))],
            'renewable_pct': np.random.normal(35, 10, len(dates)),
            'peak_demand_kw': np.random.normal(800, 150, len(dates))
        }
        
        df = pd.DataFrame(data)
        df['renewable_pct'] = df['renewable_pct'].clip(0, 100)
        df['energy_kwh'] = df['energy_kwh'].clip(2000, 10000)
        
        return df
    
    def autopsy_healthcare(self):
        """Conduct autopsy on healthcare wait times"""
        df = self.generate_healthcare_data()
        
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        fig.suptitle('Healthcare Wait Times Autopsy Report', fontsize=16, fontweight='bold')
        
        # 1. Wait times trend
        axes[0, 0].plot(df['date'], df['emergency_wait_min'], label='Emergency Wait', alpha=0.7)
        axes[0, 0].set_title('Emergency Wait Times Over Time')
        axes[0, 0].set_xlabel('Date')
        axes[0, 0].set_ylabel('Wait Time (minutes)')
        axes[0, 0].legend()
        axes[0, 0].grid(True, alpha=0.3)
        
        # 2. Staff shortage vs satisfaction
        axes[0, 1].scatter(df['staff_shortage_pct'], df['patient_satisfaction'], 
                          alpha=0.5, c=df['emergency_wait_min'], cmap='RdYlGn_r')
        axes[0, 1].set_title('Staff Shortage Impact on Patient Satisfaction')
        axes[0, 1].set_xlabel('Staff Shortage (%)')
        axes[0, 1].set_ylabel('Patient Satisfaction (1-10)')
        plt.colorbar(axes[0, 1].collections[0], ax=axes[0, 1], label='Wait Time (min)')
        
        # 3. Monthly patterns
        df['month'] = df['date'].dt.month
        monthly = df.groupby('month').agg({
            'emergency_wait_min': 'mean',
            'num_patients': 'sum'
        })
        
        ax3 = axes[1, 0]
        ax3_twin = ax3.twinx()
        ax3.bar(monthly.index, monthly['num_patients'], alpha=0.3, label='Total Patients')
        ax3_twin.plot(monthly.index, monthly['emergency_wait_min'], 'r-o', 
                     label='Avg Wait Time', linewidth=2)
        ax3.set_title('Monthly Patient Volume vs Wait Times')
        ax3.set_xlabel('Month')
        ax3.set_ylabel('Total Patients', color='b')
        ax3_twin.set_ylabel('Avg Wait Time (min)', color='r')
        ax3.legend(loc='upper left')
        ax3_twin.legend(loc='upper right')
        
        # 4. Key metrics summary
        axes[1, 1].axis('off')
        metrics_text = f"""
        KEY FINDINGS:
        
        Average Emergency Wait: {df['emergency_wait_min'].mean():.1f} min
        Peak Wait Time: {df['emergency_wait_min'].max():.1f} min
        
        Average Satisfaction: {df['patient_satisfaction'].mean():.1f}/10
        
        Average Staff Shortage: {df['staff_shortage_pct'].mean():.1f}%
        
        Total Patients (Year): {df['num_patients'].sum():,}
        
        RECOMMENDATIONS:
        • Focus on months with highest wait times
        • Address staff shortage (>20% critical)
        • Implement triage optimization
        • Consider seasonal staffing adjustments
        """
        axes[1, 1].text(0.1, 0.5, metrics_text, fontsize=11, 
                       verticalalignment='center', family='monospace',
                       bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.3))
        
        plt.tight_layout()
        plt.show()
        
        print("\n=== HEALTHCARE AUTOPSY COMPLETE ===")
        print(f"Correlation: Staff Shortage vs Satisfaction: {df['staff_shortage_pct'].corr(df['patient_satisfaction']):.3f}")
        print(f"Correlation: Wait Time vs Satisfaction: {df['emergency_wait_min'].corr(df['patient_satisfaction']):.3f}")
    
    def autopsy_traffic(self):
        """Conduct autopsy on urban traffic patterns"""
        df = self.generate_traffic_data()
        
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        fig.suptitle('Urban Traffic Congestion Autopsy Report', fontsize=16, fontweight='bold')
        
        # 1. Hourly speed patterns
        hourly_avg = df.groupby('hour').agg({
            'avg_speed_kmh': 'mean',
            'congestion_index': 'mean',
            'accidents': 'sum'
        })
        
        axes[0, 0].plot(hourly_avg.index, hourly_avg['avg_speed_kmh'], 'b-o', linewidth=2)
        axes[0, 0].axhline(y=30, color='r', linestyle='--', label='Critical Speed')
        axes[0, 0].fill_between(hourly_avg.index, hourly_avg['avg_speed_kmh'], 30, 
                                where=(hourly_avg['avg_speed_kmh'] < 30), alpha=0.3, color='red')
        axes[0, 0].set_title('Average Speed by Hour')
        axes[0, 0].set_xlabel('Hour of Day')
        axes[0, 0].set_ylabel('Speed (km/h)')
        axes[0, 0].legend()
        axes[0, 0].grid(True, alpha=0.3)
        
        # 2. Congestion heatmap
        axes[0, 1].bar(hourly_avg.index, hourly_avg['congestion_index'], 
                      color=plt.cm.RdYlGn_r(hourly_avg['congestion_index']))
        axes[0, 1].set_title('Congestion Index by Hour')
        axes[0, 1].set_xlabel('Hour of Day')
        axes[0, 1].set_ylabel('Congestion Index (0-1)')
        axes[0, 1].axhline(y=0.7, color='r', linestyle='--', label='High Congestion')
        axes[0, 1].legend()
        
        # 3. Accidents vs congestion
        axes[1, 0].scatter(df['congestion_index'], df['accidents'], alpha=0.5)
        axes[1, 0].set_title('Accidents vs Congestion Level')
        axes[1, 0].set_xlabel('Congestion Index')
        axes[1, 0].set_ylabel('Number of Accidents')
        
        # 4. Public transport usage
        axes[1, 1].plot(hourly_avg.index, hourly_avg['accidents'], 'r-s', 
                       label='Accidents', linewidth=2)
        axes[1, 1].set_title('Accident Hotspots by Hour')
        axes[1, 1].set_xlabel('Hour of Day')
        axes[1, 1].set_ylabel('Total Accidents')
        axes[1, 1].legend()
        axes[1, 1].grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.show()
        
        print("\n=== TRAFFIC AUTOPSY COMPLETE ===")
        rush_hours = hourly_avg[hourly_avg['congestion_index'] > 0.6].index.tolist()
        print(f"Peak congestion hours: {rush_hours}")
        print(f"Average speed during rush hour: {hourly_avg.loc[rush_hours, 'avg_speed_kmh'].mean():.1f} km/h")
    
    def autopsy_ecommerce(self):
        """Conduct autopsy on customer churn"""
        df = self.generate_ecommerce_data()
        
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        fig.suptitle('E-Commerce Customer Churn Autopsy Report', fontsize=16, fontweight='bold')
        
        # 1. Churn by recency
        axes[0, 0].hist([df[df['churned']==0]['days_since_last_purchase'],
                        df[df['churned']==1]['days_since_last_purchase']], 
                       bins=20, label=['Retained', 'Churned'], alpha=0.7)
        axes[0, 0].set_title('Days Since Last Purchase Distribution')
        axes[0, 0].set_xlabel('Days Since Last Purchase')
        axes[0, 0].set_ylabel('Number of Customers')
        axes[0, 0].legend()
        
        # 2. Churn by engagement
        axes[0, 1].scatter(df['total_purchases'], df['avg_order_value'], 
                          c=df['churned'], cmap='RdYlGn_r', alpha=0.6, s=50)
        axes[0, 1].set_title('Purchase Behavior: Churned vs Retained')
        axes[0, 1].set_xlabel('Total Purchases')
        axes[0, 1].set_ylabel('Average Order Value ($)')
        plt.colorbar(axes[0, 1].collections[0], ax=axes[0, 1], label='Churned')
        
        # 3. Service calls impact
        service_churn = df.groupby('customer_service_calls')['churned'].mean()
        axes[1, 0].bar(service_churn.index, service_churn.values, color='coral')
        axes[1, 0].set_title('Churn Rate by Customer Service Calls')
        axes[1, 0].set_xlabel('Number of Service Calls')
        axes[1, 0].set_ylabel('Churn Rate')
        axes[1, 0].grid(True, alpha=0.3)
        
        # 4. Customer lifetime value analysis
        df['customer_lifetime_value'] = df['total_purchases'] * df['avg_order_value']
        axes[1, 1].boxplot([df[df['churned']==0]['customer_lifetime_value'],
                           df[df['churned']==1]['customer_lifetime_value']],
                          labels=['Retained', 'Churned'])
        axes[1, 1].set_title('Customer Lifetime Value Comparison')
        axes[1, 1].set_ylabel('Lifetime Value ($)')
        axes[1, 1].grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.show()
        
        print("\n=== E-COMMERCE CHURN AUTOPSY COMPLETE ===")
        print(f"Overall Churn Rate: {df['churned'].mean()*100:.1f}%")
        print(f"Avg CLV (Retained): ${df[df['churned']==0]['customer_lifetime_value'].mean():.2f}")
        print(f"Avg CLV (Churned): ${df[df['churned']==1]['customer_lifetime_value'].mean():.2f}")
        
        high_risk = df[(df['days_since_last_purchase'] > 60) & (df['churned'] == 0)]
        print(f"\nHigh-risk customers to target: {len(high_risk)}")
    
    def autopsy_energy(self):
        """Conduct autopsy on energy consumption patterns"""
        df = self.generate_energy_data()
        
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        fig.suptitle('Energy Consumption Patterns Autopsy Report', fontsize=16, fontweight='bold')
        
        # 1. Temperature vs consumption
        axes[0, 0].scatter(df['temperature_c'], df['energy_kwh'], alpha=0.5, c=df['renewable_pct'],
                          cmap='YlGn')
        axes[0, 0].set_title('Temperature vs Energy Consumption')
        axes[0, 0].set_xlabel('Temperature (°C)')
        axes[0, 0].set_ylabel('Energy Consumption (kWh)')
        plt.colorbar(axes[0, 0].collections[0], ax=axes[0, 0], label='Renewable %')
        
        # 2. Seasonal patterns
        df['month'] = df['date'].dt.month
        monthly = df.groupby('month').agg({
            'energy_kwh': 'mean',
            'renewable_pct': 'mean',
            'temperature_c': 'mean'
        })
        
        ax2 = axes[0, 1]
        ax2_twin = ax2.twinx()
        ax2.plot(monthly.index, monthly['energy_kwh'], 'b-o', label='Energy', linewidth=2)
        ax2_twin.plot(monthly.index, monthly['temperature_c'], 'r-s', label='Temperature', linewidth=2)
        ax2.set_title('Seasonal Energy Consumption Pattern')
        ax2.set_xlabel('Month')
        ax2.set_ylabel('Energy (kWh)', color='b')
        ax2_twin.set_ylabel('Temperature (°C)', color='r')
        ax2.legend(loc='upper left')
        ax2_twin.legend(loc='upper right')
        ax2.grid(True, alpha=0.3)
        
        # 3. Renewable energy contribution
        axes[1, 0].hist(df['renewable_pct'], bins=30, color='green', alpha=0.7, edgecolor='black')
        axes[1, 0].axvline(df['renewable_pct'].mean(), color='red', linestyle='--', 
                          linewidth=2, label=f'Mean: {df["renewable_pct"].mean():.1f}%')
        axes[1, 0].set_title('Renewable Energy Distribution')
        axes[1, 0].set_xlabel('Renewable Energy (%)')
        axes[1, 0].set_ylabel('Frequency')
        axes[1, 0].legend()
        
        # 4. Peak demand analysis
        axes[1, 1].plot(df['date'], df['peak_demand_kw'], alpha=0.6)
        axes[1, 1].axhline(y=df['peak_demand_kw'].quantile(0.95), color='r', 
                          linestyle='--', label='95th Percentile')
        axes[1, 1].set_title('Peak Demand Over Time')
        axes[1, 1].set_xlabel('Date')
        axes[1, 1].set_ylabel('Peak Demand (kW)')
        axes[1, 1].legend()
        axes[1, 1].grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.show()
        
        print("\n=== ENERGY AUTOPSY COMPLETE ===")
        print(f"Average Daily Consumption: {df['energy_kwh'].mean():.0f} kWh")
        print(f"Average Renewable %: {df['renewable_pct'].mean():.1f}%")
        print(f"Correlation (Temp vs Energy): {df['temperature_c'].corr(df['energy_kwh']):.3f}")
        
        high_demand_days = df[df['peak_demand_kw'] > df['peak_demand_kw'].quantile(0.95)]
        print(f"\nHigh demand days: {len(high_demand_days)}")
        print(f"Avg temp on high demand days: {high_demand_days['temperature_c'].mean():.1f}°C")

# %% [markdown]
# ## Initialize the Data Autopsy Lab

# %%
# Create an instance of the lab
lab = DataAutopsyLab()
print("🔬 Data Autopsy Lab initialized successfully!")
print("\nAvailable Case Studies:")
for key, value in lab.case_studies.items():
    print(f"  {key}. {value}")

# %% [markdown]
# ## Case Study 1: Healthcare Wait Times Analysis
# 
# This analysis investigates:
# - Emergency room wait time trends
# - Impact of staff shortages on patient satisfaction
# - Seasonal patterns in patient volume
# - Key performance metrics

# %%
print("🔬 Investigating healthcare wait times...\n")
lab.autopsy_healthcare()

# %% [markdown]
# ## Case Study 2: Urban Traffic Congestion Study
# 
# This analysis examines:
# - Hourly speed patterns throughout the day
# - Congestion index variations
# - Accident hotspots correlation
# - Rush hour identification

# %%
print("🔬 Investigating urban traffic patterns...\n")
lab.autopsy_traffic()

# %% [markdown]
# ## Case Study 3: E-commerce Customer Churn Investigation
# 
# This analysis explores:
# - Customer recency and its impact on churn
# - Purchase behavior patterns
# - Customer service interaction effects
# - Customer lifetime value analysis

# %%
print("🔬 Investigating customer churn...\n")
lab.autopsy_ecommerce()

# %% [markdown]
# ## Case Study 4: Energy Consumption Patterns
# 
# This analysis studies:
# - Temperature vs energy consumption correlation
# - Seasonal consumption patterns
# - Renewable energy contribution
# - Peak demand analysis

# %%
print("🔬 Investigating energy consumption...\n")
lab.autopsy_energy()

# %% [markdown]
# ## Run Custom Analysis
# 
# You can also generate and explore individual datasets:

# %%
# Example: Generate and explore healthcare data
healthcare_df = lab.generate_healthcare_data()
print("Healthcare Data Sample:")
print(healthcare_df.head())
print(f"\nDataset shape: {healthcare_df.shape}")
print(f"\nSummary Statistics:")
print(healthcare_df.describe())

# %%
# Example: Generate and explore traffic data
traffic_df = lab.generate_traffic_data()
print("Traffic Data Sample:")
print(traffic_df.head())
print(f"\nAverage speed by hour:")
print(traffic_df.groupby('hour')['avg_speed_kmh'].mean().round(2))

# %%
# Example: Generate and explore e-commerce data
ecommerce_df = lab.generate_ecommerce_data()
print("E-commerce Data Sample:")
print(ecommerce_df.head())
print(f"\nChurn distribution:")
print(ecommerce_df['churned'].value_counts())
print(f"\nChurn rate: {ecommerce_df['churned'].mean()*100:.2f}%")

# %%
# Example: Generate and explore energy data
energy_df = lab.generate_energy_data()
print("Energy Data Sample:")
print(energy_df.head())
print(f"\nMonthly average consumption:")
energy_df['month'] = energy_df['date'].dt.month
print(energy_df.groupby('month')['energy_kwh'].mean().round(2))

# %% [markdown]
# ## Conclusion
# 
# The Data Autopsy Lab provides comprehensive analysis of real-world problems:
# 
# - **Healthcare**: Identified correlations between staff shortages and patient satisfaction
# - **Traffic**: Mapped congestion patterns and accident hotspots by hour
# - **E-commerce**: Highlighted customer churn risk factors and high-value segments
# - **Energy**: Revealed seasonal patterns and renewable energy opportunities
# 
# ### Next Steps:
# 1. Export insights to reports
# 2. Implement recommended interventions
# 3. Monitor KPIs over time
# 4. Iterate based on results
