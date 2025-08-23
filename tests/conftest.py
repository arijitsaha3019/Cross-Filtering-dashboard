import pytest
import pandas as pd
import sys
import os

# Add the project root to Python path so we can import cross_filter
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

@pytest.fixture
def sample_data():
    """Sample test data fixture."""
    return pd.DataFrame({
        'sales': [100, 200, 150, 300, 250],
        'profit': [20, 40, 30, 60, 50],
        'region': ['North', 'South', 'East', 'West', 'Central']
    })

@pytest.fixture
def sample_charts_config():
    """Sample charts configuration fixture."""
    return [
        {"type": "scatter", "x": "sales", "y": "profit"},
        {"type": "bar", "x": "region", "y": "sales"}
    ]