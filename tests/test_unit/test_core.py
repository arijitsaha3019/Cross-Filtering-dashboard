import pytest
import pandas as pd
from unittest.mock import Mock, patch
from cross_filter.core import cross_filter_dashboard

def test_cross_filter_dashboard_basic(sample_data, sample_charts_config):
    """Test basic functionality."""
    result = cross_filter_dashboard(sample_data, sample_charts_config)
    assert isinstance(result, pd.DataFrame)

def test_cross_filter_dashboard_with_different_key(sample_data, sample_charts_config):
    """Test with custom key."""
    result = cross_filter_dashboard(sample_data, sample_charts_config, key="custom_key")
    assert isinstance(result, pd.DataFrame)

@patch('streamlit.session_state', {})
@patch('streamlit.columns')
@patch('streamlit.plotly_chart')
def test_dashboard_rendering(mock_plotly_chart, mock_columns, sample_data, sample_charts_config):
    """Test that dashboard renders without errors."""
    mock_columns.return_value = [Mock(), Mock()]
    mock_plotly_chart.return_value = Mock()

    result = cross_filter_dashboard(sample_data, sample_charts_config)
    assert isinstance(result, pd.DataFrame)