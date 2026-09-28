import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest


FAKE_CLI = '''#!/usr/bin/env python3
import json, os, sys
from pathlib import Path
args = sys.argv[1:]
root = Path(os.environ['TEST_ROOT'])
tool = Path(sys.argv[0]).name
with (root / 'calls.jsonl').open('a') as log:
    log.write(json.dumps([tool, *args]) + '\\n')
if tool == 'docker':
    if args[0] == 'save': sys.stdout.buffer.write(b'fixture image archive')
    elif args[0] != 'build': raise AssertionError(args)
    sys.exit(0)
if args[:2] == ['s3api', 'head-object']:
    key = args[args.index('--key') + 1]
    status = json.loads(os.environ['TEST_HEAD']).get(key, os.environ['TEST_DEFAULT_HEAD'])
    if status == '200': print('{}'); sys.exit(0)
    print(status, file=sys.stderr)
    sys.exit(254)
if args[:2] == ['s3api', 'put-object']:
    source = args[args.index('--body') + 1]
    target = 's3://' + args[args.index('--bucket') + 1] + '/' + args[args.index('--key') + 1]
else:
    assert args[:2] == ['s3', 'cp'], args
    source, target = args[2:4]
if source.startswith('s3://'):
    Path(target).write_text(os.environ['TEST_METADATA'])
else:
    out = root / 'uploaded' / target.removeprefix('s3://')
    out.parent.mkdir(parents=True, exist_ok=True)
    if target.endswith('/' + os.environ.get('TEST_RACE_KEY', 'no-race')):
        out.write_text('{"winner": true}')
    if '--if-none-match' in args:
        assert args[args.index('--if-none-match') + 1] == '*'
        try:
            with out.open('xb') as stream: stream.write(Path(source).read_bytes())
        except FileExistsError:
            print('An error occurred (PreconditionFailed): condition did not hold', file=sys.stderr)
            sys.exit(254)
    else:
        out.write_bytes(Path(source).read_bytes())
'''


class PublishImagesTest(unittest.TestCase):
    component = os.environ.get('ONPREM_COMPONENT', 'lambda-sast-iac')
    missing = 'An error occurred (404) when calling the HeadObject operation: Not Found'

    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        self.commit = '1' * 40
        self.image_key = f'images/{self.component}/commits/{self.commit}/image.tar.gz'
        self.commit_key = self.image_key.replace('image.tar.gz', 'image.json')
        self.metadata = {'component': self.component, 'source_commit': self.commit,
                         'image_key': self.image_key, 'image_sha256': 'sha256:fixture'}
        for name in ['aws', 'docker']:
            file = self.root / name
            file.write_text(FAKE_CLI)
            file.chmod(0o755)
        source = Path(__file__).with_name('publish-images.sh').read_text()
        self.script = self.root / 'publish.sh'
        self.script.write_text(source.replace('/tmp/onprem-release/', str(self.root / 'output') + '/'))

    def run_publish(self, *, default=None, heads=None, production=False, race_key=""):
        tag = 'onprem-prod-v1' if production else 'onprem-dev-v1'
        env = {'PATH': str(self.root) + os.pathsep + os.environ['PATH'],
               'CIRCLE_TAG': tag, 'CIRCLE_SHA1': self.commit,
               'ONPREM_COMPONENT': self.component, 'TEST_ROOT': str(self.root),
               'TEST_HEAD': json.dumps(heads or {}),
               'TEST_DEFAULT_HEAD': default or self.missing,
               'TEST_METADATA': json.dumps(self.metadata), 'TEST_RACE_KEY': race_key}
        result = subprocess.run(['bash', str(self.script)], env=env, capture_output=True, text=True, timeout=20)
        self.calls = [json.loads(line) for line in (self.root / 'calls.jsonl').read_text().splitlines()]
        self.writes = [call for call in self.calls if call[:3] == ['aws', 's3api', 'put-object'] or (call[:3] == ['aws', 's3', 'cp'] and not call[3].startswith('s3://'))]
        return result

    def assert_stopped_before_build_or_upload(self, result):
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(self.writes, [])
        self.assertFalse(any(call[0] == 'docker' for call in self.calls))

    def test_only_missing_object_allows_new_build(self):
        result = self.run_publish()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(len(self.writes), 3)
        bucket = self.root / 'uploaded/aikido-box-releases-staging'
        metadata = json.loads((bucket / self.commit_key).read_text())
        image = (bucket / metadata['image_key']).read_bytes()
        self.assertEqual(metadata['image_sha256'], 'sha256:' + hashlib.sha256(image).hexdigest())
        self.assertEqual(metadata['image_size_bytes'], len(image))
        self.assertEqual(metadata['source_commit'], self.commit)
        self.assertIn('/' + hashlib.sha256(image).hexdigest() + '/', metadata['image_key'])
        self.assertTrue(any(call[:3] == ['aws', 's3', 'cp'] and call[3].endswith('image.tar.gz') for call in self.writes))

    def test_forbidden_head_counts_as_missing(self):
        result = self.run_publish(default='An error occurred (403): Forbidden')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(self.writes)

    def test_head_failures_do_not_allow_build_or_upload(self):
        for error in ['An error occurred (500): Internal Server Error',
                      'Could not connect to the endpoint URL']:
            with self.subTest(error=error):
                self.assert_stopped_before_build_or_upload(self.run_publish(default=error))

    def test_failure_checking_metadata_does_not_allow_rebuild(self):
        result = self.run_publish(heads={self.image_key: '200', self.commit_key: 'An error occurred (500): Internal Server Error'})
        self.assert_stopped_before_build_or_upload(result)

    def test_existing_commit_is_reused(self):
        result = self.run_publish(heads={self.image_key: '200', self.commit_key: '200'})
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(len(self.writes), 1)
        self.assertFalse(any(call[0] == 'docker' for call in self.calls))
        tag = json.loads(next((self.root / 'uploaded').rglob('image.json')).read_text())
        self.assertEqual(tag['image_key'], self.image_key)
        self.assertEqual(tag['source_commit'], self.commit)

    def test_existing_production_tag_is_not_overwritten(self):
        heads = {self.image_key: '200', self.commit_key: '200',
                 f'images/{self.component}/tags/onprem-prod-v1/image.json': '200'}
        self.assert_stopped_before_build_or_upload(self.run_publish(heads=heads, production=True))

    def test_partial_production_commit_is_not_overwritten(self):
        self.assert_stopped_before_build_or_upload(self.run_publish(heads={self.image_key: '200'}, production=True))

    def test_existing_commit_with_missing_image_does_not_publish(self):
        result = self.run_publish(heads={self.commit_key: '200'})
        self.assert_stopped_before_build_or_upload(result)

    def test_concurrent_commit_publication_keeps_first_writer(self):
        result = self.run_publish(race_key=self.commit_key)
        self.assertNotEqual(result.returncode, 0)
        bucket = self.root / 'uploaded/aikido-box-releases-staging'
        self.assertEqual(json.loads((bucket / self.commit_key).read_text()), {'winner': True})
        self.assertFalse((bucket / f'images/{self.component}/tags/onprem-dev-v1/image.json').exists())

    def test_concurrent_production_tag_publication_keeps_first_writer(self):
        key = f'images/{self.component}/tags/onprem-prod-v1/image.json'
        result = self.run_publish(production=True, race_key=key)
        self.assertNotEqual(result.returncode, 0)
        bucket = self.root / 'uploaded/aikido-box-releases'
        self.assertEqual(json.loads((bucket / key).read_text()), {'winner': True})

    def test_production_metadata_writes_are_conditional(self):
        result = self.run_publish(production=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        metadata = [call for call in self.writes if call[:3] == ['aws', 's3api', 'put-object']]
        self.assertEqual(len(metadata), 2)
        self.assertTrue(all('--if-none-match' in call for call in metadata))


if __name__ == '__main__':
    unittest.main()
