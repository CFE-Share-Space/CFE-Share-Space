"""Read a classification using local project-owner login; never sends classifications.

Install panoptes-client in a virtual environment, then run --help.
Credentials are prompted locally and are never written to evidence files.
"""
import argparse
import getpass
import json
from pathlib import Path


def validate_record(record, classification_id, config, account=None, answer=None):
    """Validate only serialized fields; Panoptes normally omits completed."""
    links = record['links']
    checks = [
        (str(record['id']) == str(classification_id), 'Classification ID mismatch'),
        (str(links['project']) == config['projectId'], 'Project mismatch'),
        (str(links['workflow']) == config['workflowId'], 'Workflow mismatch'),
        (bool(links['subjects']), 'Missing subject link'),
        ('completed' not in record or record['completed'] is True, 'Classification incomplete'),
    ]
    annotations = record['annotations']
    checks.append((len(annotations) == 1 and annotations[0]['task'] == 'cfe', 'Unexpected task'))
    for valid, message in checks:
        if not valid:
            raise ValueError(message)
    value = annotations[0]['value']
    if value['schema_version'] != 1 or value['answer'] not in ('yes', 'no'):
        raise ValueError('Unexpected annotation schema or answer')
    if answer and value['answer'] != answer:
        raise ValueError('Saved answer does not match the expected answer')
    if account and str(links.get('user')) != str(account['id']):
        raise ValueError('Classification is anonymous or belongs to a different account')
    evidence = {key: record[key] for key in ('id', 'created_at', 'annotations', 'completed') if key in record}
    evidence['links'] = {key: links[key] for key in ('project', 'workflow', 'subjects', 'user') if key in links}
    evidence['workflow_version'] = record.get('metadata', {}).get('workflow_version')
    if account:
        evidence['verified_account'] = {'id': str(account['id']), 'login': account.get('login')}
    return evidence


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('classification_id', type=int)
    parser.add_argument('--verify-account', action='store_true', help='Require submission user to match the account used for readback; omit for anonymous submissions.')
    parser.add_argument('--answer', choices=('yes', 'no'), help='Expected saved answer')
    root = Path(__file__).resolve().parent.parent
    default_config = root / 'config.local.json'
    if not default_config.exists():
        default_config = root / 'config.example.json'
    parser.add_argument('--config', type=Path, default=default_config)
    args = parser.parse_args()
    config = json.loads(args.config.read_text())
    if config['environment'] not in ('production', 'staging'):
        raise SystemExit('Environment must be production or staging')
    if not config['projectId'] or not config['workflowId']:
        raise SystemExit('Configure numeric projectId and workflowId as strings')
    try:
        from panoptes_client import Panoptes
    except ImportError:
        raise SystemExit('Install the official client: python -m pip install panoptes-client') from None
    endpoint = 'https://panoptes-staging.zooniverse.org' if config['environment'] == 'staging' else 'https://panoptes.zooniverse.org'
    stage = 'Account login'
    try:
        username = input('Zooniverse username: ').strip()
        password = getpass.getpass('Zooniverse password (hidden): ')
        try:
            client = Panoptes.connect(username=username, password=password, endpoint=endpoint)
        finally:
            del password
        print('Account login succeeded.')
        stage = 'API authorization'
        if not client.get_bearer_token():
            raise ValueError('No token returned')
        print('API authorization succeeded.')
        stage = 'Account lookup'
        response = client.http_request('GET', '/me')
        response.raise_for_status()
        account = response.json()['users'][0]
        stage = 'Project classification readback'
        # The individual route only exposes records created by the signed-in user.
        # Project scope also exposes anonymous submissions to project editors.
        response = client.http_request('GET', '/classifications/project', params={
            'project_id': config['projectId'],
            'last_id': str(args.classification_id - 1), 'page_size': 10})
        response.raise_for_status()
        record = next((item for item in response.json()['classifications']
                       if str(item['id']) == str(args.classification_id)), None)
    except Exception as error:
        response = getattr(error, 'response', None)
        status = f' HTTP {response.status_code}.' if response is not None else ''
        # No exception strings, bodies, request headers, or tokens are printed.
        raise SystemExit(f'{stage} failed: {type(error).__name__}.{status}') from None
    if record is None:
        raise SystemExit('Record not returned. Check the receipt ID, environment and project-editor permissions.')
    try:
        evidence = validate_record(record, args.classification_id, config,
                                   account if args.verify_account else None, args.answer)
    except (ValueError, KeyError, TypeError) as error:
        raise SystemExit(f'Record validation failed: {error}') from None
    output = root / f'readback-evidence-{args.classification_id}.json'
    output.write_text(json.dumps(evidence, indent=2) + '\n')
    print(json.dumps(evidence, indent=2))
    print(f'Backend readback verified. Evidence saved to {output}')
    if args.verify_account:
        print(f'Account association verified: {account.get("login")} (user {account["id"]}).')


if __name__ == '__main__':
    main()
