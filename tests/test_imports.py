import flask
import requests
import numpy as np
import pandas as pd
import uvicorn


def test_flask_numpy_pandas_integration():
    app = flask.Flask(__name__)

    @app.get("/ping")
    def ping():
        arr = np.array([1, 2, 3], dtype=np.int64)
        df = pd.DataFrame({"a": arr})
        return {"ok": True, "sum": int(df["a"].sum())}

    client = app.test_client()
    resp = client.get("/ping")
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["ok"] is True
    assert data["sum"] == 6


def test_requests_prepared_request():
    req = requests.Request("GET", "https://example.com", params={"q": "x"})
    prepped = req.prepare()
    assert prepped.url.endswith("?q=x")
    assert prepped.method == "GET"


def test_uvicorn_config_instantiation():
    async def app(scope, receive, send):
        if scope["type"] == "http":
            await send(
                {
                    "type": "http.response.start",
                    "status": 200,
                    "headers": [(b"content-type", b"text/plain")],
                }
            )
            await send({"type": "http.response.body", "body": b"ok"})

    config = uvicorn.Config(app, host="127.0.0.1", port=0, loop="asyncio", lifespan="off")
    server = uvicorn.Server(config)
    assert server is not None
    assert config.app == app
