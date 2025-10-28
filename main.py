#!/usr/bin/env python3
"""
Entry point for the SearXNG data analysis project.

This script serves as the main entry point for the project. It initializes
the analysis pipeline which includes:
- Fetching data from SearXNG
- Performing sentiment analysis
- Generating visualizations
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from analyse_data_searxng.main import main as run_analysis

if __name__ == "__main__":
    print("SearXNG Data Analysis Pipeline")
    print("=" * 40)
    run_analysis()