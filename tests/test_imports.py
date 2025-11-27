import sys


def test_imports_and_basic_operations():
    # Flask
    import flask
    from flask import Flask
    app = Flask(__name__)
    assert callable(app.route)

    # Requests
    import requests
    assert requests.__version__.startswith("2.32")

    # NumPy
    import numpy as np
    arr = np.array([1, 2, 3])
    assert int(arr.sum()) == 6
    assert arr.dtype is not None

    # pandas
    import pandas as pd
    df = pd.DataFrame({"a": [1, 2]})
    assert int(df["a"].sum()) == 3

    # pytest module available
    import pytest as _pytest
    assert _pytest.__version__.startswith("9.")

    # uvicorn
    import uvicorn
    assert hasattr(uvicorn, 'run')

    # sanity check: python version
    assert sys.version_info >= (3, 10)
