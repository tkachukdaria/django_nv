import os
import tempfile

from django.test import TestCase, Client
from django.conf import settings
from django.core.exceptions import SuspiciousOperation

from taskManager import misc

BASE = os.path.dirname(os.path.realpath(__file__))
TPL = os.path.join(BASE, 'templates', 'taskManager')


def _tpl(name):
    with open(os.path.join(TPL, name), encoding='utf-8') as fh:
        return fh.read()


class SecurityRegressionTests(TestCase):

    def test_sql_injection_query_parameterized(self):
        src = open(os.path.join(BASE, 'views.py'), encoding='utf-8').read()
        self.assertNotIn("values ('%s','%s',%s)", src)
        self.assertIn("[name, upload_path, project_id]", src)

    def test_os_command_injection_removed(self):
        src = open(os.path.join(BASE, 'misc.py'), encoding='utf-8').read()
        self.assertNotIn("os.system", src)
        self.assertIn("shutil.move", src)

    def test_upload_path_traversal_blocked(self):
        class _Tmp(object):
            def __init__(self, p):
                self._p = p

            def temporary_file_path(self):
                return self._p

        fd, tmp = tempfile.mkstemp()
        os.close(fd)
        with self.assertRaises(SuspiciousOperation):
            misc.store_uploaded_file('../../evil.txt', _Tmp(tmp))

    def test_xss_safe_filter_removed(self):
        for name in ('task_details.html', 'search.html',
                     'settings.html', 'base_backend.html'):
            self.assertNotIn('|safe', _tpl(name))

    def test_open_redirect_blocked(self):
        r = Client().get('/taskManager/logout/?redirect=//evil.example')
        self.assertNotIn('evil.example', r['Location'])

    def test_session_serializer_is_json(self):
        self.assertIn('JSONSerializer', settings.SESSION_SERIALIZER)
