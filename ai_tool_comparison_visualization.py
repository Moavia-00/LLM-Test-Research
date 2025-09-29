#!/usr/bin/env python3
"""
AI Tool Comparison Visualization Script

This script reads the CSV data from the enhanced evaluation results and creates
comprehensive visualizations to compare AI coding tools performance.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from pathlib import Path

def load_data():
    """Load the main results CSV file."""
    csv_path = Path("results/main_results_summary.csv")
    if not csv_path.exists():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")
    
    df = pd.read_csv(csv_path)
    print(f"Loaded {len(df)} records from {csv_path}")
    print(f"AI Tools: {df['LLM_Tool'].unique()}")
    print(f"Problems: {len(df['Problem_Name'].unique())} unique problems")
    return df

def create_reliability_chart(df):
    plt.figure(figsize=(10, 6))
    data = df.groupby('LLM_Tool')['Reliability_Score'].agg(['mean', 'std']).reset_index()
    bars = plt.bar(data['LLM_Tool'], data['mean'], yerr=data['std'], capsize=5, alpha=0.8, color='steelblue')
    plt.title('AI Tools Reliability Score Comparison', fontsize=14, fontweight='bold')
    plt.ylabel('Reliability Score (0-5)')
    plt.ylim(0, 5.5)
    for bar, mean_val in zip(bars, data['mean']):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1, f'{mean_val:.2f}', ha='center')
    plt.tight_layout()
    plt.savefig('results/reliability_comparison.png', dpi=300, bbox_inches='tight')
    plt.close()

def create_coverage_chart(df):
    plt.figure(figsize=(10, 6))
    data = df.groupby('LLM_Tool')['Line_Coverage_Percent'].agg(['mean', 'std']).reset_index()
    bars = plt.bar(data['LLM_Tool'], data['mean'], yerr=data['std'], capsize=5, alpha=0.8, color='orange')
    plt.title('Test Coverage Comparison', fontsize=14, fontweight='bold')
    plt.ylabel('Line Coverage %')
    plt.ylim(0, 100)
    for bar, mean_val in zip(bars, data['mean']):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 2, f'{mean_val:.1f}%', ha='center')
    plt.tight_layout()
    plt.savefig('results/coverage_comparison.png', dpi=300, bbox_inches='tight')
    plt.close()

def create_quality_chart(df):
    plt.figure(figsize=(10, 6))
    data = df.groupby('LLM_Tool')['Code_Quality_Score'].agg(['mean', 'std']).reset_index()
    bars = plt.bar(data['LLM_Tool'], data['mean'], yerr=data['std'], capsize=5, alpha=0.8, color='green')
    plt.title('Code Quality Score Comparison', fontsize=14, fontweight='bold')
    plt.ylabel('Quality Score (0-5)')
    plt.ylim(0, 5.5)
    for bar, mean_val in zip(bars, data['mean']):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1, f'{mean_val:.2f}', ha='center')
    plt.tight_layout()
    plt.savefig('results/quality_comparison.png', dpi=300, bbox_inches='tight')
    plt.close()

def create_edge_case_chart(df):
    plt.figure(figsize=(10, 6))
    data = df.groupby('LLM_Tool')['Edge_Case_Coverage_Percent'].agg(['mean', 'std']).reset_index()
    bars = plt.bar(data['LLM_Tool'], data['mean'], yerr=data['std'], capsize=5, alpha=0.8, color='red')
    plt.title('Edge Case Coverage Comparison', fontsize=14, fontweight='bold')
    plt.ylabel('Edge Case Coverage %')
    plt.ylim(0, 110)
    for bar, mean_val in zip(bars, data['mean']):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 2, f'{mean_val:.1f}%', ha='center')
    plt.tight_layout()
    plt.savefig('results/edge_case_comparison.png', dpi=300, bbox_inches='tight')
    plt.close()

def create_execution_time_chart(df):
    plt.figure(figsize=(10, 6))
    data = df.groupby('LLM_Tool')['Execution_Time_Seconds'].agg(['mean', 'std']).reset_index()
    bars = plt.bar(data['LLM_Tool'], data['mean'], yerr=data['std'], capsize=5, alpha=0.8, color='purple')
    plt.title('Execution Time Comparison (Lower = Better)', fontsize=14, fontweight='bold')
    plt.ylabel('Execution Time (Seconds)')
    for bar, mean_val in zip(bars, data['mean']):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.05, f'{mean_val:.2f}s', ha='center')
    plt.tight_layout()
    plt.savefig('results/execution_time_comparison.png', dpi=300, bbox_inches='tight')
    plt.close()

def create_tests_count_chart(df):
    plt.figure(figsize=(10, 6))
    data = df.groupby('LLM_Tool')['Tests_Total'].agg(['mean', 'std']).reset_index()
    bars = plt.bar(data['LLM_Tool'], data['mean'], yerr=data['std'], capsize=5, alpha=0.8, color='brown')
    plt.title('Average Tests Generated Comparison', fontsize=14, fontweight='bold')
    plt.ylabel('Number of Tests')
    for bar, mean_val in zip(bars, data['mean']):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, f'{mean_val:.0f}', ha='center')
    plt.tight_layout()
    plt.savefig('results/tests_count_comparison.png', dpi=300, bbox_inches='tight')
    plt.close()

def create_success_rate_chart(df):
    plt.figure(figsize=(10, 6))
    success_rate = df.groupby('LLM_Tool')['Execution_Success'].mean() * 100
    bars = plt.bar(success_rate.index, success_rate.values, alpha=0.8, color='lightblue')
    plt.title('Test Execution Success Rate', fontsize=14, fontweight='bold')
    plt.ylabel('Success Rate %')
    plt.ylim(0, 105)
    for bar, val in zip(bars, success_rate.values):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, f'{val:.1f}%', ha='center')
    plt.tight_layout()
    plt.savefig('results/success_rate_comparison.png', dpi=300, bbox_inches='tight')
    plt.close()

def create_maintainability_chart(df):
    plt.figure(figsize=(10, 6))
    data = df.groupby('LLM_Tool')['Maintainability_Index'].agg(['mean', 'std']).reset_index()
    bars = plt.bar(data['LLM_Tool'], data['mean'], yerr=data['std'], capsize=5, alpha=0.8, color='lightgreen')
    plt.title('Code Maintainability Index', fontsize=14, fontweight='bold')
    plt.ylabel('Maintainability Index (0-100)')
    for bar, mean_val in zip(bars, data['mean']):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 2, f'{mean_val:.1f}', ha='center')
    plt.tight_layout()
    plt.savefig('results/maintainability_comparison.png', dpi=300, bbox_inches='tight')
    plt.close()

def create_style_violations_chart(df):
    plt.figure(figsize=(10, 6))
    data = df.groupby('LLM_Tool')['Style_Violations'].agg(['mean', 'std']).reset_index()
    bars = plt.bar(data['LLM_Tool'], data['mean'], yerr=data['std'], capsize=5, alpha=0.8, color='salmon')
    plt.title('Style Violations (Lower = Better)', fontsize=14, fontweight='bold')
    plt.ylabel('Number of Violations')
    for bar, mean_val in zip(bars, data['mean']):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5, f'{mean_val:.1f}', ha='center')
    plt.tight_layout()
    plt.savefig('results/style_violations_comparison.png', dpi=300, bbox_inches='tight')
    plt.close()

def create_documentation_chart(df):
    plt.figure(figsize=(10, 6))
    data = df.groupby('LLM_Tool')['Generated_Test_Comments'].agg(['mean', 'std']).reset_index()
    bars = plt.bar(data['LLM_Tool'], data['mean'], yerr=data['std'], capsize=5, alpha=0.8, color='gold')
    plt.title('Generated Test Comments', fontsize=14, fontweight='bold')
    plt.ylabel('Number of Comments')
    for bar, mean_val in zip(bars, data['mean']):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, f'{mean_val:.1f}', ha='center')
    plt.tight_layout()
    plt.savefig('results/documentation_comparison.png', dpi=300, bbox_inches='tight')
    plt.close()

def create_radar_chart(df):
    metrics = ['Reliability_Score', 'Code_Quality_Score', 'Edge_Case_Coverage_Percent', 
               'Line_Coverage_Percent', 'Maintainability_Index']
    
    tool_scores = df.groupby('LLM_Tool')[metrics].mean()
    normalized_scores = tool_scores.copy()
    normalized_scores['Reliability_Score'] *= 20
    normalized_scores['Code_Quality_Score'] *= 20
    
    fig, ax = plt.subplots(figsize=(12, 10), subplot_kw=dict(projection='polar'))
    angles = np.linspace(0, 2 * np.pi, len(metrics), endpoint=False).tolist()
    angles += angles[:1]
    
    colors = ['blue', 'red', 'green', 'orange']
    
    for i, (tool, scores) in enumerate(normalized_scores.iterrows()):
        values = scores.tolist()
        values += values[:1]
        ax.plot(angles, values, 'o-', linewidth=3, label=tool, color=colors[i])
        ax.fill(angles, values, alpha=0.25, color=colors[i])
    
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(['Reliability', 'Code Quality', 'Edge Cases', 'Coverage', 'Maintainability'], fontsize=12)
    ax.set_ylim(0, 100)
    ax.set_title('AI Tools Performance Radar Chart', size=16, fontweight='bold', pad=30)
    ax.legend(loc='upper right', bbox_to_anchor=(1.3, 1.0), fontsize=12)
    ax.grid(True)
    
    plt.tight_layout()
    plt.savefig('results/radar_chart.png', dpi=300, bbox_inches='tight')
    plt.close()

def create_summary_table(df):
    """Create a summary table with key statistics."""
    
    summary_metrics = [
        'Reliability_Score', 'Code_Quality_Score', 'Line_Coverage_Percent',
        'Edge_Case_Coverage_Percent', 'Maintainability_Index', 'Tests_Total',
        'Execution_Time_Seconds', 'Style_Violations'
    ]
    
    summary = df.groupby('LLM_Tool')[summary_metrics].agg(['mean', 'std']).round(2)
    
    print("\n" + "="*80)
    print("AI TOOLS PERFORMANCE SUMMARY")
    print("="*80)
    
    for tool in df['LLM_Tool'].unique():
        print(f"\n{tool.upper()}:")
        print("-" * 40)
        tool_data = summary.loc[tool]
        
        for metric in summary_metrics:
            mean_val = tool_data[(metric, 'mean')]
            std_val = tool_data[(metric, 'std')]
            print(f"{metric:25}: {mean_val:6.2f} ± {std_val:5.2f}")
    
    # Find the best tool for each metric
    print(f"\n{'BEST PERFORMERS BY METRIC':^80}")
    print("="*80)
    
    best_performers = {}
    for metric in summary_metrics:
        if metric in ['Execution_Time_Seconds', 'Style_Violations']:
            # Lower is better
            best_tool = summary[(metric, 'mean')].idxmin()
            best_score = summary.loc[best_tool, (metric, 'mean')]
            best_performers[metric] = (best_tool, best_score, 'lower')
        else:
            # Higher is better
            best_tool = summary[(metric, 'mean')].idxmax()
            best_score = summary.loc[best_tool, (metric, 'mean')]
            best_performers[metric] = (best_tool, best_score, 'higher')
    
    for metric, (tool, score, direction) in best_performers.items():
        direction_text = "(lower is better)" if direction == 'lower' else "(higher is better)"
        print(f"{metric:25}: {tool:12} ({score:6.2f}) {direction_text}")

def main():
    """Main function to run all visualizations."""
    
    print("🔍 AI Coding Tools Performance Analysis")
    print("=" * 50)
    
    try:
        # Load data
        df = load_data()
        
        # Create individual charts
        print("\n📊 Creating reliability chart...")
        create_reliability_chart(df)
        
        print("📊 Creating coverage chart...")
        create_coverage_chart(df)
        
        print("📊 Creating quality chart...")
        create_quality_chart(df)
        
        print("📊 Creating edge case chart...")
        create_edge_case_chart(df)
        
        print("📊 Creating execution time chart...")
        create_execution_time_chart(df)
        
        print("📊 Creating tests count chart...")
        create_tests_count_chart(df)
        
        print("📊 Creating success rate chart...")
        create_success_rate_chart(df)
        
        print("📊 Creating maintainability chart...")
        create_maintainability_chart(df)
        
        print("📊 Creating style violations chart...")
        create_style_violations_chart(df)
        
        print("📊 Creating documentation chart...")
        create_documentation_chart(df)
        
        print("🎯 Creating radar chart...")
        create_radar_chart(df)
        
        print("\n📋 Generating summary statistics...")
        create_summary_table(df)
        
        print(f"\n✅ Analysis complete! Individual charts saved in 'results/' directory:")
        print(f"   - reliability_comparison.png")
        print(f"   - coverage_comparison.png")
        print(f"   - quality_comparison.png")
        print(f"   - edge_case_comparison.png")
        print(f"   - execution_time_comparison.png")
        print(f"   - tests_count_comparison.png")
        print(f"   - success_rate_comparison.png")
        print(f"   - maintainability_comparison.png")
        print(f"   - style_violations_comparison.png")
        print(f"   - documentation_comparison.png")
        print(f"   - radar_chart.png")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())