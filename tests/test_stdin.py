import os
from io import StringIO

import pytest

from pyrpo import pyrpo


@pytest.mark.parametrize('options, data, expected', [
    ([], u'ignored', ['.']),
    (['--input-from-stdin'], u'', []),
    (['-s', '-'], u'one\r\n\ntwo words', ['one', 'two words']),
    (['-0', '-s', '-'], u'one\ntwo\0three \0', ['one\ntwo', 'three ']),
])
def test_scan_input(monkeypatch, options, data, expected):
    scanned = []

    def find(path):
        scanned.append(path)
        return []

    monkeypatch.setattr(pyrpo, 'find_unique_repos', find)
    monkeypatch.setattr(pyrpo.sys, 'stdin', StringIO(data))
    monkeypatch.setenv('GIT_CONFIG_PARAMETERS', '')
    assert pyrpo.main(options) == 0
    assert scanned == [os.path.abspath(p) if options else p for p in expected]


def test_scan_order(monkeypatch):
    scanned = []

    def find(path):
        scanned.append(path)
        return []

    monkeypatch.setattr(pyrpo, 'find_unique_repos', find)
    monkeypatch.setattr(pyrpo.sys, 'stdin', StringIO(u'middle\n'))
    monkeypatch.setenv('GIT_CONFIG_PARAMETERS', '')
    pyrpo.main(['-s', 'first', '--input-from-stdin', '-s', 'last',
                '-r', 'path'])
    assert scanned == ['first', os.path.abspath('middle'), 'last']


@pytest.mark.skipif(os.name != 'posix', reason='requires POSIX find')
def test_find_preserves_newline_in_scan_root(tmpdir):
    root = tmpdir.mkdir('two\nlines')
    root.mkdir('.git')
    repos = list(pyrpo.find_find_repos(str(root)))
    assert [str(repo.fpath) for repo in repos] == [str(root)]
