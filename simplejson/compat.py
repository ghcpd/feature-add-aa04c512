"""Python 2/3 compatibility shims

Provides unified type aliases and utility functions for cross-version
compatibility. In particular, ``string_types`` includes both text and
binary string types to match Python 2's ``basestring`` semantics, while
``text_types`` is available when only true text types are needed.
"""
import sys

def is_gil_enabled():
    """Return True if the CPython runtime currently has the GIL enabled."""
    getter = getattr(sys, "_is_gil_enabled", None)
    if getter is None:
        return True
    try:
        return bool(getter())
    except RuntimeError:
        # Some runtimes may raise if called before fully initialized.
        return True

if sys.version_info[0] < 3:
    PY3 = False
    def b(s):
        return s
    try:
        from cStringIO import StringIO
    except ImportError:
        from StringIO import StringIO
    BytesIO = StringIO
    text_type = unicode
    binary_type = str
    string_types = (basestring,)
    text_types = (unicode,)
    integer_types = (int, long)
    unichr = unichr
    reload_module = reload
else:
    PY3 = True
    if sys.version_info[:2] >= (3, 4):
        from importlib import reload as reload_module
    else:
        from imp import reload as reload_module
    def b(s):
        return bytes(s, 'latin1')
    from io import StringIO, BytesIO
    text_type = str
    binary_type = bytes
    # Include both str and bytes for unified string-like type checking,
    # consistent with Python 2 where basestring covers both str and unicode.
    # The encoder already handles bytes-to-text conversion internally.
    string_types = (str, bytes)
    text_types = (str,)
    integer_types = (int,)
    unichr = chr

long_type = integer_types[-1]
