import pytest
import pandas as pd
from unittest.mock import patch, MagicMock
from cross_filter.core import cross_filter_dashboard

@patch('streamlit.session_state', {})
@patch('streamlit.columns')
@patch('streamlit.plotly_chart')
def test_integration_basic(mock_plotly_chart, mock_columns, sample_data, sample_charts_config):
    """Test basic integration."""
    # Create proper mock context managers
    mock_col1 = MagicMock()
    mock_col2 = MagicMock()

    # Set up context manager behavior
    mock_col1.__enter__ = MagicMock(return_value=mock_col1)
    mock_col1.__exit__ = MagicMock(return_value=None)
    mock_col2.__enter__ = MagicMock(return_value=mock_col2)
    mock_col2.__exit__ = MagicMock(return_value=None)

    # Mock the columns to return our context managers
    mock_columns.return_value = [mock_col1, mock_col2]

    # Mock plotly_chart to return a mock with selection attribute
    mock_selection = MagicMock()
    mock_selection.selection = None  # No selection by default
    mock_plotly_chart.return_value = mock_selection

    result = cross_filter_dashboard(sample_data, sample_charts_config)

    # Verify the function completed without error
    assert isinstance(result, pd.DataFrame)

    # Verify plotly_chart was called for each chart
    assert mock_plotly_chart.call_count == len(sample_charts_config)

    # Verify columns were called for each chart
    assert mock_columns.call_count == len(sample_charts_config)