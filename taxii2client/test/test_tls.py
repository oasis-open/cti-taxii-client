from unittest.mock import patch

import pytest
from requests.adapters import HTTPAdapter
from requests.exceptions import SSLError

from taxii2client import v20, v21


@pytest.mark.parametrize("server_class", [v20.Server, v21.Server])
def test_discovery_uses_custom_ca_bundle(server_class, monkeypatch, tmpdir):
    monkeypatch.delenv("REQUESTS_CA_BUNDLE", raising=False)
    monkeypatch.delenv("CURL_CA_BUNDLE", raising=False)
    bundle = str(tmpdir.join("taxii-ca.pem"))
    with server_class("https://example.com/taxii2/", verify=bundle) as server:
        with patch.object(HTTPAdapter, "send", side_effect=SSLError) as send:
            with pytest.raises(SSLError):
                server.refresh()
    assert send.call_args[1]["verify"] == bundle
