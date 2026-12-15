import unittest
from copy import deepcopy
from scripts.verify_classification import validate_record


class ReadbackTests(unittest.TestCase):
    def setUp(self):
        self.config = {'projectId': '1', 'workflowId': '2'}
        self.record = {'id': '3', 'annotations': [{'task': 'cfe', 'value': {'answer': 'yes', 'schema_version': 1}}],
                       'links': {'project': '1', 'workflow': '2', 'subjects': ['4'], 'user': '5'},
                       'metadata': {'workflow_version': '6.7'}}

    def test_response_without_completed_and_exact_account(self):
        evidence = validate_record(self.record, 3, self.config, {'id': '5', 'login': 'fixture'}, 'yes')
        self.assertNotIn('completed', evidence)
        self.assertEqual(evidence['verified_account']['id'], '5')
        self.assertEqual(evidence['workflow_version'], '6.7')

    def test_anonymous_or_other_account_rejected_when_required(self):
        for user in (None, '6'):
            record = deepcopy(self.record)
            record['links']['user'] = user
            with self.assertRaisesRegex(ValueError, 'different account'):
                validate_record(record, 3, self.config, {'id': '5'})
        self.record['links']['user'] = None
        self.assertEqual(validate_record(self.record, 3, self.config)['id'], '3')

    def test_wrong_record_links_answer_or_incomplete_rejected(self):
        for section, key, value in [(None, 'id', '9'), ('links', 'project', '9'),
                                    ('links', 'workflow', '9'), ('links', 'subjects', []),
                                    (None, 'completed', False)]:
            record = deepcopy(self.record)
            target = record[section] if section else record
            target[key] = value
            with self.assertRaises(ValueError):
                validate_record(record, 3, self.config)
        with self.assertRaisesRegex(ValueError, 'expected answer'):
            validate_record(self.record, 3, self.config, answer='no')

    def test_unknown_annotation_schema_rejected(self):
        self.record['annotations'][0]['value']['schema_version'] = 2
        with self.assertRaisesRegex(ValueError, 'schema'):
            validate_record(self.record, 3, self.config)


if __name__ == '__main__':
    unittest.main()
