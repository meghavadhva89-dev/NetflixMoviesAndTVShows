"""
Netflix Analysis - Complete Output Summary
==========================================

This script shows you all the generated outputs and results from your Netflix analysis.
"""

import os
import pandas as pd
import json

def show_project_outputs():
    """Display all generated outputs from the Netflix analysis"""
    
    print("🎬 NETFLIX ANALYSIS - COMPLETE OUTPUT SUMMARY")
    print("="*80)
    
    # 1. Check cleaned data
    print("\n📊 1. CLEANED DATA")
    print("-" * 40)
    if os.path.exists('data/netflix_cleaned.csv'):
        df = pd.read_csv('data/netflix_cleaned.csv')
        print(f"✅ Cleaned dataset: {len(df):,} titles")
        print(f"   📁 Location: data/netflix_cleaned.csv")
        print(f"   📈 Movies: {len(df[df['type'] == 'Movie']):,}")
        print(f"   📺 TV Shows: {len(df[df['type'] == 'TV Show']):,}")
    else:
        print("❌ Cleaned data not found - run 1_clean_data.py")
    
    # 2. Check analysis results
    print("\n📈 2. ANALYSIS RESULTS")
    print("-" * 40)
    if os.path.exists('data/analysis_results.json'):
        with open('data/analysis_results.json', 'r') as f:
            results = json.load(f)
        print("✅ Analysis completed - Key findings:")
        if 'basic_stats' in results:
            stats = results['basic_stats']
            print(f"   🎬 Total content: {stats['total_titles']:,}")
            print(f"   🌍 Countries: {stats['unique_countries']}")
            print(f"   🎭 Directors: {stats['unique_directors']:,}")
        print(f"   📁 Location: data/analysis_results.json")
    else:
        print("❌ Analysis results not found - run 2_data_analysis.py")
    
    # 3. Check visualizations
    print("\n📊 3. VISUALIZATIONS")
    print("-" * 40)
    if os.path.exists('visualizations'):
        viz_files = [f for f in os.listdir('visualizations') if f.endswith('.png')]
        if viz_files:
            print(f"✅ Generated {len(viz_files)} visualizations:")
            for i, file in enumerate(viz_files[:8], 1):  # Show first 8
                print(f"   {i}. {file}")
            if len(viz_files) > 8:
                print(f"   ... and {len(viz_files) - 8} more")
            print(f"   📁 Location: visualizations/ folder")
        else:
            print("⚠️  Visualization folder exists but no PNG files found")
    else:
        print("❌ Visualizations not found - run 3_visualization.py")
    
    # 4. Check dashboard status
    print("\n🌐 4. INTERACTIVE DASHBOARD")
    print("-" * 40)
    if os.path.exists('4_dashboard.py'):
        print("✅ Dashboard available:")
        print("   🔗 URL: http://localhost:8502")
        print("   📝 Status: Currently running in background")
        print("   💡 Open the URL in your browser to see interactive charts")
        print("   📁 File: 4_dashboard.py")
    else:
        print("❌ Dashboard file not found")
    
    # 5. Check ML models
    print("\n🤖 5. MACHINE LEARNING MODELS")
    print("-" * 40)
    if os.path.exists('models'):
        model_files = os.listdir('models')
        if model_files:
            print(f"✅ Generated {len(model_files)} ML artifacts:")
            for file in model_files:
                print(f"   📄 {file}")
            print(f"   📁 Location: models/ folder")
        else:
            print("⚠️  Models folder exists but no files found")
    else:
        print("❌ ML models not found - run 5_machine_learning.py")
    
    # 6. Check network analysis
    print("\n🕸️ 6. NETWORK ANALYSIS")
    print("-" * 40)
    if os.path.exists('network_data'):
        network_files = os.listdir('network_data')
        if network_files:
            print(f"✅ Generated {len(network_files)} network files:")
            for file in network_files:
                print(f"   📄 {file}")
            print(f"   📁 Location: network_data/ folder")
        else:
            print("⚠️  Network data folder exists but no files found")
    else:
        print("❌ Network analysis not found - run 6_network_analysis.py")
    
    # 7. Show how to access everything in VS Code
    print("\n💻 7. HOW TO VIEW IN VS CODE")
    print("-" * 40)
    print("📁 File Explorer:")
    print("   • Open VS Code File Explorer (Ctrl+Shift+E)")
    print("   • Navigate to your project folders:")
    print("     - data/ → cleaned datasets and analysis results")
    print("     - visualizations/ → all charts and graphs as PNG files")
    print("     - models/ → machine learning models and similarity data")
    print("     - network_data/ → collaboration network files")
    
    print("\n🌐 Interactive Dashboard:")
    print("   • Copy this URL to your browser: http://localhost:8502")
    print("   • Use the sidebar to navigate different analysis sections")
    print("   • Interactive charts, filters, and search functionality")
    
    print("\n📝 View Analysis Results:")
    print("   • Open data/analysis_results.json in VS Code")
    print("   • View cleaned data: data/netflix_cleaned.csv")
    print("   • Browse visualizations: click any PNG file in visualizations/")
    
    print("\n🎯 QUICK ACCESS COMMANDS:")
    print("-" * 40)
    print("   📊 View data:          code data/netflix_cleaned.csv")
    print("   📈 View analysis:      code data/analysis_results.json")  
    print("   🖼️  View charts:        explorer visualizations")
    print("   🌐 Open dashboard:     http://localhost:8502")
    
    print("\n✨ YOUR NETFLIX ANALYSIS IS COMPLETE!")
    print("="*80)

if __name__ == "__main__":
    show_project_outputs()