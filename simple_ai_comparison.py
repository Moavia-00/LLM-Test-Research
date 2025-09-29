#!/usr/bin/env python3
"""
Simple AI Tool Comparison Analysis

This script reads the CSV data and provides a text-based analysis
of AI coding tools performance using only built-in Python libraries.
"""

import csv
import statistics
from collections import defaultdict
from pathlib import Path

def load_csv_data():
    """Load and parse the CSV data."""
    csv_path = Path("results/main_results_summary.csv")
    if not csv_path.exists():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")
    
    data = []
    with open(csv_path, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            data.append(row)
    
    print(f"Loaded {len(data)} records from {csv_path}")
    return data

def analyze_tools(data):
    """Analyze performance metrics for each AI tool."""
    
    # Group data by tool
    tools_data = defaultdict(list)
    for row in data:
        tool = row['LLM_Tool']
        tools_data[tool].append(row)
    
    print(f"\nFound {len(tools_data)} AI tools: {list(tools_data.keys())}")
    
    # Key metrics to analyze
    metrics = {
        'Reliability_Score': {'higher_better': True, 'format': '.2f'},
        'Code_Quality_Score': {'higher_better': True, 'format': '.2f'},
        'Line_Coverage_Percent': {'higher_better': True, 'format': '.1f'},
        'Edge_Case_Coverage_Percent': {'higher_better': True, 'format': '.1f'},
        'Maintainability_Index': {'higher_better': True, 'format': '.1f'},
        'Tests_Total': {'higher_better': True, 'format': '.0f'},
        'Execution_Time_Seconds': {'higher_better': False, 'format': '.2f'},
        'Style_Violations': {'higher_better': False, 'format': '.1f'},
        'Generated_Test_Comments': {'higher_better': True, 'format': '.1f'}
    }
    
    # Calculate statistics for each tool and metric
    results = {}
    for tool, tool_data in tools_data.items():
        results[tool] = {}
        for metric, config in metrics.items():
            values = []
            for row in tool_data:
                try:
                    value = float(row[metric])
                    values.append(value)
                except (ValueError, KeyError):
                    continue
            
            if values:
                results[tool][metric] = {
                    'mean': statistics.mean(values),
                    'stdev': statistics.stdev(values) if len(values) > 1 else 0,
                    'count': len(values),
                    'min': min(values),
                    'max': max(values)
                }
    
    return results, metrics

def print_detailed_analysis(results, metrics):
    """Print detailed analysis for each tool."""
    
    print("\n" + "="*80)
    print("DETAILED AI TOOLS PERFORMANCE ANALYSIS")
    print("="*80)
    
    for tool, tool_results in results.items():
        print(f"\n{tool.upper()}:")
        print("-" * 50)
        
        for metric, config in metrics.items():
            if metric in tool_results:
                stats = tool_results[metric]
                mean_val = stats['mean']
                std_val = stats['stdev']
                count = stats['count']
                
                format_str = config['format']
                print(f"{metric:30}: {mean_val:{format_str}} ± {std_val:{format_str}} (n={count})")

def find_best_performers(results, metrics):
    """Find the best performing tool for each metric."""
    
    print(f"\n{'BEST PERFORMERS BY METRIC':^80}")
    print("="*80)
    
    best_performers = {}
    
    for metric, config in metrics.items():
        tool_scores = {}
        
        for tool, tool_results in results.items():
            if metric in tool_results:
                tool_scores[tool] = tool_results[metric]['mean']
        
        if tool_scores:
            if config['higher_better']:
                best_tool = max(tool_scores, key=tool_scores.get)
                best_score = tool_scores[best_tool]
                direction = "(higher is better)"
            else:
                best_tool = min(tool_scores, key=tool_scores.get)
                best_score = tool_scores[best_tool]
                direction = "(lower is better)"
            
            best_performers[metric] = (best_tool, best_score)
            format_str = config['format']
            print(f"{metric:30}: {best_tool:12} ({best_score:{format_str}}) {direction}")
    
    return best_performers

def create_ranking_summary(results, metrics):
    """Create an overall ranking of AI tools."""
    
    print(f"\n{'OVERALL TOOL RANKING':^80}")
    print("="*80)
    
    # Calculate normalized scores for ranking
    tool_scores = defaultdict(list)
    
    for metric, config in metrics.items():
        # Get all values for this metric
        all_values = []
        for tool, tool_results in results.items():
            if metric in tool_results:
                all_values.append((tool, tool_results[metric]['mean']))
        
        if not all_values:
            continue
        
        # Normalize scores to 0-1 range
        values = [score for _, score in all_values]
        min_val, max_val = min(values), max(values)
        
        if max_val == min_val:
            continue
        
        for tool, score in all_values:
            if config['higher_better']:
                normalized = (score - min_val) / (max_val - min_val)
            else:
                normalized = (max_val - score) / (max_val - min_val)
            
            tool_scores[tool].append(normalized)
    
    # Calculate average normalized scores
    final_scores = {}
    for tool, scores in tool_scores.items():
        final_scores[tool] = statistics.mean(scores)
    
    # Sort by score (descending)
    ranked_tools = sorted(final_scores.items(), key=lambda x: x[1], reverse=True)
    
    print(f"{'Rank':<6}{'Tool':<15}{'Score':<10}{'Performance'}")
    print("-" * 50)
    
    for i, (tool, score) in enumerate(ranked_tools, 1):
        percentage = score * 100
        if percentage >= 80:
            performance = "Excellent"
        elif percentage >= 70:
            performance = "Very Good"
        elif percentage >= 60:
            performance = "Good"
        elif percentage >= 50:
            performance = "Average"
        else:
            performance = "Below Average"
        
        print(f"{i:<6}{tool:<15}{percentage:6.1f}%   {performance}")
    
    return ranked_tools

def print_key_insights(results, best_performers, ranked_tools):
    """Print key insights and recommendations."""
    
    print(f"\n{'KEY INSIGHTS & RECOMMENDATIONS':^80}")
    print("="*80)
    
    if ranked_tools:
        winner = ranked_tools[0][0]
        print(f"\n🏆 OVERALL WINNER: {winner.upper()}")
        print(f"   {winner} shows the best overall performance across all metrics.")
    
    # Count wins per tool
    wins_count = defaultdict(int)
    for metric, (best_tool, score) in best_performers.items():
        wins_count[best_tool] += 1
    
    print(f"\n📊 METRIC LEADERSHIP:")
    for tool, wins in sorted(wins_count.items(), key=lambda x: x[1], reverse=True):
        print(f"   {tool}: {wins} metrics where it performs best")
    
    # Specific insights
    print(f"\n💡 SPECIFIC INSIGHTS:")
    
    # Reliability analysis
    reliability_scores = {}
    for tool, tool_results in results.items():
        if 'Reliability_Score' in tool_results:
            reliability_scores[tool] = tool_results['Reliability_Score']['mean']
    
    if reliability_scores:
        most_reliable = max(reliability_scores, key=reliability_scores.get)
        print(f"   • Most Reliable: {most_reliable} (avg score: {reliability_scores[most_reliable]:.2f}/5.0)")
    
    # Code quality analysis
    quality_scores = {}
    for tool, tool_results in results.items():
        if 'Code_Quality_Score' in tool_results:
            quality_scores[tool] = tool_results['Code_Quality_Score']['mean']
    
    if quality_scores:
        highest_quality = max(quality_scores, key=quality_scores.get)
        print(f"   • Best Code Quality: {highest_quality} (avg score: {quality_scores[highest_quality]:.2f}/5.0)")
    
    # Coverage analysis
    coverage_scores = {}
    for tool, tool_results in results.items():
        if 'Line_Coverage_Percent' in tool_results:
            coverage_scores[tool] = tool_results['Line_Coverage_Percent']['mean']
    
    if coverage_scores:
        best_coverage = max(coverage_scores, key=coverage_scores.get)
        print(f"   • Best Test Coverage: {best_coverage} (avg: {coverage_scores[best_coverage]:.1f}%)")
    
    # Speed analysis
    speed_scores = {}
    for tool, tool_results in results.items():
        if 'Execution_Time_Seconds' in tool_results:
            speed_scores[tool] = tool_results['Execution_Time_Seconds']['mean']
    
    if speed_scores:
        fastest = min(speed_scores, key=speed_scores.get)
        print(f"   • Fastest Execution: {fastest} (avg: {speed_scores[fastest]:.2f} seconds)")

def main():
    """Main function to run the analysis."""
    
    print("🔍 AI Coding Tools Performance Analysis")
    print("=" * 50)
    
    try:
        # Load data
        data = load_csv_data()
        
        # Analyze tools
        results, metrics = analyze_tools(data)
        
        # Print detailed analysis
        print_detailed_analysis(results, metrics)
        
        # Find best performers
        best_performers = find_best_performers(results, metrics)
        
        # Create ranking
        ranked_tools = create_ranking_summary(results, metrics)
        
        # Print insights
        print_key_insights(results, best_performers, ranked_tools)
        
        print(f"\n✅ Analysis complete!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())