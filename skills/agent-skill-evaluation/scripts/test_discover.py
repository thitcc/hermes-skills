"""Offline contract tests. No network or installs."""
import unittest
from pathlib import Path

if Path(__file__).with_name('discover.py').exists():
    import discover as d
else:
    d = None


class Discovery(unittest.TestCase):
    def test_search_only_and_bounds(self):
        import contextlib, io
        self.assertTrue(hasattr(d, 'parse'), 'Need a read-only CLI')
        args = d.parse(['plan interview', '--source', 'github'])
        self.assertEqual(d.command(args.queries[0], args.source[0], args.limit),
            ['hermes', 'skills', 'search', 'plan interview', '--source', 'github', '--limit', '5', '--json'])
        self.assertEqual(d.parse(['plan']).source, ['official', 'github'])
        self.assertEqual(d.parse(['plan', '--source', 'all']).source, ['all'])
        for argv in [['https://example.org'], [' '], ['a\nb'], ['--','--help'], ['x','--limit','0'], ['x','--limit','21'], ['x','--source','install'], ['x']*7]:
            with self.subTest(argv=argv), contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                d.parse(argv)

    def test_reject_retired_sources_before_search(self):
        import contextlib, io
        for source in ('skills-sh', 'skills.sh', 'clawhub'):
            with self.subTest(source=source), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as exc:
                    d.parse(['demo', '--source', source])
                self.assertEqual(exc.exception.code, 2)

    def test_same_slug_across_publishers(self):
        def search(*args):
            return [dict(identifier='demo', name='same', source=s) for s in ('one','two','one')]
        res = d.collect(['demo'], ['all'], 3, search)
        self.assertEqual([row['source'] for row in res['items']], ['one', 'two'])

    def test_partial_failure_and_empty(self):
        def search(q, source, limit):
            if q == 'timeout':
                raise TimeoutError('sensitive stderr')
            if q == 'broken':
                return [{}]
            return []
        self.assertTrue(hasattr(d, 'status'), 'Need distinct exit codes for partial and failed')
        res = d.collect(['timeout', 'broken', 'empty'], ['all'], 2, search)
        self.assertEqual((len(res['errors']), res['completed'], d.status(res)), (2, 1, 1))
        self.assertNotIn('sensitive', str(res))
        self.assertEqual(d.status(d.collect(['broken'], ['all'], 2, search)), 2)
        self.assertEqual(d.status(d.collect(['empty'], ['all'], 2, search)), 0)

    def test_identity_and_provenance(self):
        self.assertTrue(hasattr(d, 'collect'), 'Missing catalog aggregator')
        def search(q, source, limit):
            return [dict(identifier='official/dev/demo', name='demo', source='official'),
                    dict(identifier='acme/project/skills/demo', name='demo', source='github')]
        result = d.collect(['demo', 'deMo', 'review'], ['official', 'github'], 5, search)
        self.assertEqual(len(result['items']), 2)
        self.assertEqual(result['items'][0]['identifier'], 'official/dev/demo')
        self.assertEqual(result['items'][1]['source'], 'github')
        self.assertEqual(len(result['items'][1]['hits']), 4)
        self.assertEqual(result['items'][1]['hits'][-1], ['review', 'github'])


if __name__ == '__main__':
    unittest.main()
