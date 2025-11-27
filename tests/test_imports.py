import importlib

import pytest


def test_flask_import_and_app():
    flask = importlib.import_module('flask')
    assert flask.__name__ == 'flask'

    app = flask.Flask(__name__)

    @app.route('/')
    def hello():
        return 'hello'

    client = app.test_client()
    resp = client.get('/')
    assert resp.status_code == 200
    assert resp.data.decode('utf-8') == 'hello'


def test_requests_import_and_session():
    requests = importlib.import_module('requests')
    assert 'requests' in requests.__name__

    sess = requests.Session()
    req = requests.Request('GET', 'https://example.org')
    prepared = sess.prepare_request(req)
    assert prepared.method == 'GET'
    assert 'example.org' in prepared.url


def test_numpy_and_pandas_basic_ops():
    np = importlib.import_module('numpy')
    pd = importlib.import_module('pandas')

    arr = np.array([[1, 2], [3, 4]])
    assert arr.shape == (2, 2)

    df = pd.DataFrame(arr, columns=['a', 'b'])
    assert list(df.columns) == ['a', 'b']
    assert df.values.shape == (2, 2)


def test_uvicorn_and_pytest_import():
    uvicorn = importlib.import_module('uvicorn')
    _ = importlib.import_module('pytest')

    assert hasattr(uvicorn, 'run') or hasattr(uvicorn, 'Server')
    assert callable(getattr(uvicorn, 'run', getattr(uvicorn, 'Server', None)))


# Run these inline checks so `python -m pytest` will show them
if __name__ == '__main__':
    pytest.main(['-q'])
