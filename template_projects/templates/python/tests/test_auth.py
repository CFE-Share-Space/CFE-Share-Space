import unittest
import time
from oauth_bridge import validate_callback

class AuthTests(unittest.TestCase):
    def test_valid_callback(self):
        result = validate_callback(dict(state="expected", access_token="test", token_type="Bearer", expires_in="3600"), "expected", time.time())
        self.assertEqual(result["token"], "test")
        self.assertGreater(result["token_expires"], time.time())

    def test_invalid_callback(self):
        valid = dict(state="expected", access_token="test", token_type="Bearer", expires_in="3600")
        for changes in ({"state":"wrong"}, {"access_token":""}, {"token_type":"other"}, {"expires_in":"nan"}, {"expires_in":"-1"}, {"error":"denied"}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                validate_callback(valid | changes, "expected", time.time())
        with self.assertRaises(ValueError):
            validate_callback(valid, "expected", time.time()-601)

    def test_login_finishes_without_second_button(self):
        from unittest.mock import Mock, patch
        from streamlit.testing.v1 import AppTest
        bridge = Mock()
        bridge.consume.return_value = {'token': 'test-token', 'token_expires': time.time()+3600}
        app = AppTest.from_string("""
from auth import authenticate
authenticate({'environment':'production', 'oauthClientId':'test-client', 'oauthRedirectUri':'http://localhost:3002/', 'oauthScope':'public', 'oauthFlow':'implicit-localhost'})
""")
        with patch('auth.callback_bridge', return_value=bridge):
            app.run()
        self.assertFalse(app.exception)
        self.assertEqual(app.session_state['token'], 'test-token')
        self.assertIn('Signed in with Zooniverse', [c.value for c in app.caption])
        self.assertEqual([b.label for b in app.button], ['Sign out'])
        bridge.register.assert_called_once()
        bridge.consume.assert_called_once()

    def test_authorization_code_callback_keeps_state_validation(self):
        from unittest.mock import patch
        from streamlit.testing.v1 import AppTest
        app = AppTest.from_string("""
from auth import authenticate
authenticate({'environment':'production', 'oauthClientId':'fixture-client', 'oauthRedirectUri':'https://example.invalid/', 'oauthScope':'public', 'oauthFlow':'authorization-code'})
""")
        app.query_params.update(code='fixture-code', state='unbound-state')
        with patch('auth.requests.post') as post:
            app.run()
        self.assertFalse(app.exception)
        self.assertIn('state expired', app.error[0].value)
        post.assert_not_called()
