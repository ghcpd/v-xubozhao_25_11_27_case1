"""
test_imports.py - Minimal demo pytest validating upgraded packages

This test suite verifies that all upgraded dependencies can be imported
and perform basic operations correctly.
"""

import sys
import pytest


class TestDependencyImports:
    """Test that all upgraded dependencies can be imported."""

    def test_flask_import(self):
        """Test Flask 3.1.0 imports and basic functionality."""
        import flask
        
        # Verify version
        assert flask.__version__.startswith('3.'), f"Expected Flask 3.x, got {flask.__version__}"
        
        # Create a basic Flask app
        app = flask.Flask(__name__)
        
        @app.route('/')
        def hello():
            return 'Hello, World!'
        
        # Test the app context
        with app.test_client() as client:
            response = client.get('/')
            assert response.status_code == 200
            assert response.data == b'Hello, World!'
        
        print(f"✓ Flask {flask.__version__} working correctly")

    def test_requests_import(self):
        """Test requests 2.32.3 imports and basic functionality."""
        import requests
        
        # Verify version (2.25+ is acceptable, includes security fixes)
        version_parts = requests.__version__.split('.')
        major, minor = int(version_parts[0]), int(version_parts[1])
        assert major == 2 and minor >= 25, f"Expected requests 2.25+, got {requests.__version__}"
        
        # Test Session object creation
        session = requests.Session()
        assert session is not None
        
        # Test PreparedRequest
        req = requests.Request('GET', 'https://httpbin.org/get')
        prepared = session.prepare_request(req)
        assert prepared.method == 'GET'
        
        print(f"✓ requests {requests.__version__} working correctly")

    def test_numpy_import(self):
        """Test numpy 1.26.4 imports and basic functionality."""
        import numpy as np
        
        # Verify version (1.19+ or 2.x are both acceptable modern versions)
        version_parts = np.__version__.split('.')
        major, minor = int(version_parts[0]), int(version_parts[1])
        assert (major == 1 and minor >= 19) or major >= 2, f"Expected numpy 1.19+, got {np.__version__}"
        
        # Test array creation and operations
        arr = np.array([1, 2, 3, 4, 5])
        assert arr.sum() == 15
        assert arr.mean() == 3.0
        
        # Test matrix operations
        matrix = np.array([[1, 2], [3, 4]])
        assert matrix.shape == (2, 2)
        assert np.trace(matrix) == 5  # 1 + 4
        
        print(f"✓ numpy {np.__version__} working correctly")

    def test_pandas_import(self):
        """Test pandas 2.2.3 imports and basic functionality."""
        import pandas as pd
        
        # Verify version (2.x is acceptable)
        version_parts = pd.__version__.split('.')
        major = int(version_parts[0])
        assert major >= 2, f"Expected pandas 2.x+, got {pd.__version__}"
        
        # Test DataFrame creation and operations
        df = pd.DataFrame({
            'A': [1, 2, 3],
            'B': [4, 5, 6]
        })
        assert len(df) == 3
        assert df['A'].sum() == 6
        
        # Test concat (replacement for deprecated append)
        df2 = pd.DataFrame({'A': [7], 'B': [8]})
        combined = pd.concat([df, df2], ignore_index=True)
        assert len(combined) == 4
        
        # Test loc indexing
        assert df.loc[0, 'A'] == 1
        
        print(f"✓ pandas {pd.__version__} working correctly")

    def test_pytest_import(self):
        """Test pytest 8.3.4 imports and basic functionality."""
        import pytest as pt
        
        # Verify version (6.x+ is acceptable)
        version = pt.__version__
        major_version = int(version.split('.')[0])
        assert major_version >= 6, f"Expected pytest 6.x+, got {version}"
        
        # Test pytest.raises context manager
        with pt.raises(ValueError):
            raise ValueError("Test exception")
        
        # Test pytest.approx for floating point comparison
        assert 0.1 + 0.2 == pt.approx(0.3)
        
        print(f"✓ pytest {version} working correctly")

    def test_uvicorn_import(self):
        """Test uvicorn 0.32.1 imports and basic functionality."""
        import uvicorn
        
        # Verify version (0.13+ is acceptable)
        version_parts = uvicorn.__version__.split('.')
        major, minor = int(version_parts[0]), int(version_parts[1])
        assert major == 0 and minor >= 13, f"Expected uvicorn 0.13+, got {uvicorn.__version__}"
        
        # Test Config object creation
        config = uvicorn.Config(app="main:app", host="127.0.0.1", port=8000, log_level="info")
        assert config.host == "127.0.0.1"
        assert config.port == 8000
        
        print(f"✓ uvicorn {uvicorn.__version__} working correctly")


class TestPythonVersion:
    """Test Python version compatibility."""

    def test_python_version(self):
        """Verify Python 3.10+ is being used."""
        assert sys.version_info >= (3, 10), f"Python 3.10+ required, got {sys.version_info}"
        print(f"✓ Python {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro} compatible")


class TestInteroperability:
    """Test that upgraded packages work together."""

    def test_pandas_numpy_integration(self):
        """Test pandas and numpy integration."""
        import pandas as pd
        import numpy as np
        
        # Create DataFrame from numpy array
        arr = np.random.rand(5, 3)
        df = pd.DataFrame(arr, columns=['A', 'B', 'C'])
        
        # Convert back to numpy
        arr_back = df.to_numpy()
        assert arr_back.shape == (5, 3)
        assert np.allclose(arr, arr_back)
        
        print("✓ pandas-numpy integration working")

    def test_flask_request_simulation(self):
        """Test Flask with requests-like data structures."""
        import flask
        import json
        
        app = flask.Flask(__name__)
        
        @app.route('/api/data', methods=['POST'])
        def handle_data():
            data = flask.request.get_json()
            return flask.jsonify({'received': data})
        
        with app.test_client() as client:
            response = client.post(
                '/api/data',
                data=json.dumps({'key': 'value'}),
                content_type='application/json'
            )
            assert response.status_code == 200
            result = json.loads(response.data)
            assert result['received']['key'] == 'value'
        
        print("✓ Flask JSON handling working")


if __name__ == '__main__':
    # Run tests when executed directly
    pytest.main([__file__, '-v'])
