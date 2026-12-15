"""Offline loopback tests; no requests are sent to Zooniverse."""
import time
import unittest
import requests
from oauth_bridge import Bridge


class BridgeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.bridge = Bridge(port=0)
        cls.url = f"http://localhost:{cls.bridge.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.bridge.close()

    def callback(self, state, origin=None):
        return requests.post(self.url + '/callback', json={
            'state': state, 'access_token': 'fixture-token', 'token_type': 'Bearer', 'expires_in': '3600'
        }, headers={'Origin': origin or self.url}, timeout=5)

    def test_state_binding_single_delivery_and_replay_rejection(self):
        self.bridge.register('fixture-state')
        self.assertEqual(self.callback('unknown-state').status_code, 400)
        self.assertIsNone(self.bridge.consume('fixture-state'))
        self.assertEqual(self.callback('fixture-state').status_code, 200)
        self.assertEqual(self.callback('fixture-state').status_code, 400)
        self.assertEqual(self.bridge.consume('fixture-state')['token'], 'fixture-token')
        self.assertIsNone(self.bridge.consume('fixture-state'))
        self.assertEqual(self.callback('fixture-state').status_code, 400)

    def test_foreign_origin_cannot_deliver(self):
        self.bridge.register('origin-state')
        self.assertEqual(self.callback('origin-state', 'https://example.invalid').status_code, 403)
        self.assertIsNone(self.bridge.consume('origin-state'))

    def test_expired_state_is_rejected_and_removed(self):
        self.bridge.register('expired-state')
        self.bridge.pending['expired-state']['created'] = time.time()-601
        self.assertEqual(self.callback('expired-state').status_code, 400)
        self.assertIsNone(self.bridge.consume('expired-state'))
        self.assertNotIn('expired-state', self.bridge.pending)

    def test_page_does_not_cache_callback(self):
        response = requests.get(self.url, timeout=5)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.headers['Cache-Control'], 'no-store')
        self.assertEqual(response.headers['Referrer-Policy'], 'no-referrer')
