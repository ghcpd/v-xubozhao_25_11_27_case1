import importlib

import pytest


def test_import_core_packages():
    # Flask
    flask = importlib.import_module("flask")
    from flask import Flask
    app = Flask(__name__)
    assert app.name == __name__

    # Requests
    requests = importlib.import_module("requests")
    assert hasattr(requests, "get"), "requests.get missing"

    # Numpy
    numpy = importlib.import_module("numpy")
    arr = numpy.array([1, 2, 3])
    assert int(arr.sum()) == 6

    # Pandas
    pandas = importlib.import_module("pandas")
    df = pandas.DataFrame({"col": [1, 2, 3]})
    assert int(df["col"].sum()) == 6

    # uvicorn
    uvicorn = importlib.import_module("uvicorn")
    assert hasattr(uvicorn, "run")


def test_pytest_running():
    # self-check that pytest is importable and provides expected fixture function
    pytest_module = importlib.import_module("pytest")
    assert hasattr(pytest_module, "mark")
