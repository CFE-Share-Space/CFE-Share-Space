import unittest
from pathlib import Path
from unittest.mock import patch
from streamlit.testing.v1 import AppTest


ROOT = Path(__file__).resolve().parents[1]
LIVE_CONFIG = {"mode": "live", "environment": "production", "projectId": "1", "workflowId": "2", "subjectSetId": "3", "allowLiveSubmission": True}


def live_app():
    source = (ROOT / 'app.py').read_text()
    source = source.replace('config = json.loads((config_path if config_path.exists() else ROOT / "config.example.json").read_text())', 'config = ' + repr(LIVE_CONFIG))
    return AppTest.from_string(source)


class TaskInteractionTests(unittest.TestCase):
    def app_context(self, fail=False, next_queue="repeat"):
        self.calls = []
        self.queue = 0
        def request(api, path, payload=None):
            self.calls.append((path, payload))
            if payload is not None:
                if fail:
                    raise RuntimeError('Uncertain outcome')
                return {'classifications': [{'id': 'receipt-fixture'}]}
            if path.startswith('projects/'):
                return {'projects': [{'id': '1'}]}
            if path.startswith('workflows/'):
                return {'workflows': [{'id': '2', 'version': '4.7', 'links': {'project': '1'}}]}
            if path.startswith('subject_sets/'):
                return {'subject_sets': [{'id': '3', 'links': {'project': '1'}}]}
            self.queue += 1
            if self.queue > 1:
                if next_queue == "error":
                    raise RuntimeError("Fixture queue failure")
                if next_queue == "empty":
                    return {'subjects': []}
            return {'subjects': [{'id': 'same-fixture-subject', 'locations': []}]}
        return patch('core.Panoptes.request', request)

    def test_answer_changes_skip_network_and_success_clears_selection(self):
        with patch('auth.authenticate'), self.app_context():
            app = live_app().run()
            self.assertFalse(app.exception)
            self.assertIsNone(app.radio[0].value)
            initial_calls = len(self.calls)
            app.radio[0].set_value('yes').run()
            self.assertFalse(app.exception)
            self.assertEqual(len(self.calls), initial_calls)
            app.radio[0].set_value('no').run()
            self.assertEqual(len(self.calls), initial_calls)
            app.button[0].click().run()
            self.assertFalse(app.exception)
            self.assertIsNone(app.radio[0].value)
            self.assertTrue(app.button[0].disabled)
            posts = [payload for path, payload in self.calls if payload is not None]
            self.assertEqual(len(posts), 1)
            self.assertEqual(posts[0]['classifications']['annotations'][0]['value']['answer'], 'no')
            self.assertEqual(self.queue, 2)

    def test_failed_submission_keeps_answer_and_prevents_retry(self):
        with patch('auth.authenticate'), self.app_context(fail=True):
            app = live_app().run()
            app.radio[0].set_value('yes').run()
            app.button[0].click().run()
            self.assertFalse(app.exception)
            self.assertEqual(app.radio[0].value, 'yes')
            self.assertEqual(sum(payload is not None for _, payload in self.calls), 1)
            self.assertTrue(next(b for b in app.button if b.label == 'Submit answer').disabled)

    def test_receipt_survives_empty_or_failed_next_queue(self):
        for next_queue in ('empty', 'error'):
            with self.subTest(next_queue=next_queue), patch('auth.authenticate'), self.app_context(next_queue=next_queue):
                app = live_app().run()
                app.radio[0].set_value('yes').run()
                app.button[0].click().run()
                self.assertFalse(app.exception)
                self.assertTrue(any('receipt-fixture' in item.value for item in app.json))
                self.assertEqual(sum(payload is not None for _, payload in self.calls), 1)

    def test_demo_submit_stays_offline_and_resets_selection(self):
        with patch('core.requests.request') as request, patch('auth.callback_bridge') as bridge:
            app = AppTest.from_file(str(ROOT / 'app.py')).run()
            self.assertFalse(app.exception)
            app.radio[0].set_value('yes').run()
            app.button[0].click().run()
            self.assertFalse(app.exception)
            self.assertIsNone(app.radio[0].value)
            self.assertEqual(app.session_state['last_payload']['classifications']['annotations'][0]['value']['answer'], 'yes')
            request.assert_not_called()
            bridge.assert_not_called()
