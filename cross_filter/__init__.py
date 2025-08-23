"""
Cross-Filtering Dashboard Component for Streamlit
"""

from .core import (
    cross_filter_dashboard,
    create_scatter_chart,
    create_bar_chart,
    reset_selections
)

# Version information
__version__ = "0.1.0"
__author__ = "Your Name"
__email__ = "your.email@example.com"

# Export public API
__all__ = [
    "cross_filter_dashboard",
    "create_scatter_chart",
    "create_bar_chart",
    "reset_selections",
    "__version__"
]

# Package metadata
def get_version():
    """Return the current version of the package."""
    return __version__

def get_author_info():
    """Return author information."""
    return {
        "author": __author__,
        "email": __email__
    }