#     _  _                        __   __
#  __| |(_)__ _ _ _  __ _ ___   _ \ \ / /
# / _` || / _` | ' \/ _` / _ \_| ' \ V /
# \__,_|/ \__,_|_||_\__, \___(_)_||_\_/
#     |__/          |___/
#
#			INSECURE APPLICATION WARNING
#
# django.nV is a PURPOSELY INSECURE web-application
# meant to demonstrate Django security problems
# UNDER NO CIRCUMSTANCES should you take any code
# from django.nV for use in another web application!
#
""" misc.py contains miscellaneous functions

    Functions that are used in multiple places in the
    rest of the application, but are not tied to a
    specific area are stored in misc.py
"""

import os
import shutil

from django.core.exceptions import SuspiciousOperation


def store_uploaded_file(title, uploaded_file):
    """ Stores a temporary uploaded file on disk """
    upload_dir_path = '%s/static/taskManager/uploads' % (
        os.path.dirname(os.path.realpath(__file__)))
    if not os.path.exists(upload_dir_path):
        os.makedirs(upload_dir_path)

    safe_name = os.path.basename(title)
    dest_path = os.path.realpath(os.path.join(upload_dir_path, safe_name))
    allowed_root = os.path.realpath(upload_dir_path) + os.sep
    if safe_name != title or not dest_path.startswith(allowed_root):
        raise SuspiciousOperation("Invalid upload file name")

    shutil.move(uploaded_file.temporary_file_path(), dest_path)

    return '/static/taskManager/uploads/%s' % (safe_name)
