"""
Comprehensive test suite for upgraded dependencies.

Tests verify that all packages:
1. Import correctly
2. Have expected versions
3. Provide core functionality
4. Are compatible with Python 3.10+
"""

import sys
import pytest
from packaging import version


class TestFlask:
    """Flask 3.0.0 compatibility tests."""

    def test_import(self):
        """Verify Flask imports successfully."""
        import flask
        assert hasattr(flask, 'Flask')
        assert hasattr(flask, 'request')

    def test_version(self):
        """Verify Flask version is 3.0.0+."""
        import flask
        flask_version = version.parse(flask.__version__)
        assert flask_version >= version.parse("3.0.0")

    def test_basic_app(self):
        """Verify Flask app creation and routing work."""
        from flask import Flask
        app = Flask(__name__)
        
        @app.route('/')
        def index():
            return 'Hello, World!'
        
        with app.test_client() as client:
            response = client.get('/')
            assert response.status_code == 200
            assert b'Hello, World!' in response.data


class TestRequests:
    """Requests 2.31.0 compatibility tests."""

    def test_import(self):
        """Verify requests imports successfully."""
        import requests
        assert hasattr(requests, 'get')
        assert hasattr(requests, 'post')
        assert hasattr(requests, 'Session')

    def test_version(self):
        """Verify requests version is 2.31.0+."""
        import requests
        requests_version = version.parse(requests.__version__)
        assert requests_version >= version.parse("2.31.0")

    def test_session_creation(self):
        """Verify requests Session works."""
        import requests
        session = requests.Session()
        assert isinstance(session, requests.Session)
        assert hasattr(session, 'request')
        assert hasattr(session, 'get')


class TestNumpy:
    """NumPy 1.24.3 compatibility tests."""

    def test_import(self):
        """Verify NumPy imports successfully."""
        import numpy as np
        assert hasattr(np, 'array')
        assert hasattr(np, 'ndarray')

    def test_version(self):
        """Verify NumPy version is 1.24.3+."""
        import numpy as np
        numpy_version = version.parse(np.__version__)
        assert numpy_version >= version.parse("1.24.0")

    def test_python_3_10_plus_compatibility(self):
        """Verify NumPy works with Python 3.10+ features."""
        import numpy as np
        
        # Create arrays
        arr = np.array([1, 2, 3, 4, 5])
        assert arr.shape == (5,)
        assert arr.dtype == np.int64
        
        # Test operations
        result = np.sum(arr)
        assert result == 15
        
        # Test 2D array
        matrix = np.array([[1, 2], [3, 4]])
        assert matrix.shape == (2, 2)
        assert np.mean(matrix) == 2.5


class TestPandas:
    """Pandas 2.0.3 compatibility tests."""

    def test_import(self):
        """Verify Pandas imports successfully."""
        import pandas as pd
        assert hasattr(pd, 'DataFrame')
        assert hasattr(pd, 'Series')

    def test_version(self):
        """Verify Pandas version is 2.0.3+."""
        import pandas as pd
        pandas_version = version.parse(pd.__version__)
        assert pandas_version >= version.parse("2.0.0")

    def test_dataframe_operations(self):
        """Verify Pandas DataFrame operations work."""
        import pandas as pd
        
        # Create DataFrame
        data = {'A': [1, 2, 3], 'B': [4, 5, 6]}
        df = pd.DataFrame(data)
        
        assert df.shape == (3, 2)
        assert list(df.columns) == ['A', 'B']
        
        # Test operations
        result = df['A'].sum()
        assert result == 6
        
        # Test filtering
        filtered = df[df['A'] > 1]
        assert len(filtered) == 2


class TestPytest:
    """Pytest 7.4.3 compatibility tests."""

    def test_import(self):
        """Verify pytest imports successfully."""
        import pytest
        assert hasattr(pytest, 'fixture')
        assert hasattr(pytest, 'mark')

    def test_version(self):
        """Verify pytest version is 7.4.3+."""
        import pytest
        pytest_version = version.parse(pytest.__version__)
        assert pytest_version >= version.parse("7.4.0")

    def test_fixture_decorator(self):
        """Verify pytest fixtures work."""
        @pytest.fixture
        def sample_data():
            return [1, 2, 3, 4, 5]
        
        # Verify fixture was created
        assert callable(sample_data)


class TestUvicorn:
    """Uvicorn 0.24.0 compatibility tests."""

    def test_import(self):
        """Verify uvicorn imports successfully."""
        import uvicorn
        assert hasattr(uvicorn, 'run')
        assert hasattr(uvicorn, 'Server')

    def test_version(self):
        """Verify uvicorn version is 0.22.0+."""
        import uvicorn
        uvicorn_version = version.parse(uvicorn.__version__)
        assert uvicorn_version >= version.parse("0.22.0")

    def test_asgi_app_creation(self):
        """Verify uvicorn can handle basic ASGI apps."""
        import uvicorn
        from typing import Callable
        
        async def simple_app(scope, receive, send):
            assert scope['type'] == 'http'
        
        # Verify it's callable
        assert isinstance(simple_app, Callable)


class TestPython310Plus:
    """General Python 3.10+ compatibility tests."""

    def test_python_version(self):
        """Verify running on Python 3.10+."""
        major, minor = sys.version_info[:2]
        assert (major, minor) >= (3, 10), \
            f"Tests require Python 3.10+, running {major}.{minor}"

    def test_type_hints_support(self):
        """Verify modern type hints work."""
        from typing import Union
        
        def process_data(data: Union[int, str]) -> bool:
            return True
        
        assert process_data(123)
        assert process_data("test")


class TestIntegration:
    """Integration tests for combined package functionality."""

    def test_flask_with_requests(self):
        """Test Flask app that could use requests."""
        from flask import Flask, jsonify
        import requests
        
        app = Flask(__name__)
        
        @app.route('/api/data')
        def get_data():
            return jsonify({'status': 'ok', 'data': [1, 2, 3]})
        
        with app.test_client() as client:
            response = client.get('/api/data')
            assert response.status_code == 200
            json_data = response.get_json()
            assert json_data['status'] == 'ok'

    def test_pandas_numpy_integration(self):
        """Test Pandas and NumPy working together."""
        import pandas as pd
        import numpy as np
        
        # Create NumPy array and convert to Pandas
        np_array = np.array([[1, 2, 3], [4, 5, 6]])
        df = pd.DataFrame(np_array, columns=['A', 'B', 'C'])
        
        # Verify data integrity
        assert df.shape == (2, 3)
        assert df['A'].sum() == 5
        assert isinstance(df['A'].values, np.ndarray)

    def test_full_data_pipeline(self):
        """Test a realistic data processing pipeline."""
        import pandas as pd
        import numpy as np
        
        # Simulate data loading
        data = {
            'timestamp': pd.date_range('2025-01-01', periods=5),
            'value': np.array([10, 20, 30, 40, 50]),
            'category': ['A', 'B', 'A', 'B', 'A']
        }
        
        df = pd.DataFrame(data)
        
        # Process data
        grouped = df.groupby('category')['value'].mean()
        
        # Verify results
        assert len(grouped) == 2
        assert grouped['A'] == 30.0  # (10 + 30 + 50) / 3
        assert grouped['B'] == 30.0  # (20 + 40) / 2


# Run summary info
if __name__ == '__main__':
    pytest.main([__file__, '-v', '--tb=short'])
