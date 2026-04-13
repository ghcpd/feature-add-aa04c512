"""Regression tests for bytes handling with encoding=None.

When encoding=None is passed to simplejson.dumps(), bytes objects should
not be silently serialized. Instead, they should be routed through the
default handler (if provided) or raise TypeError.
"""
import simplejson as json
import pytest


class TestBytesWithEncodingNone:
    """Verify that bytes objects are properly rejected when encoding=None."""

    def test_valid_utf8_bytes_raises_type_error(self):
        """Valid UTF-8 bytes with encoding=None must raise TypeError,
        not silently produce output."""
        with pytest.raises(TypeError):
            json.dumps(b'\xe2\x82\xac', encoding=None)

    def test_invalid_utf8_bytes_raises_type_error(self):
        """Invalid UTF-8 bytes with encoding=None must raise TypeError,
        not UnicodeDecodeError."""
        with pytest.raises(TypeError):
            json.dumps(b'\xa4', encoding=None)

    def test_ascii_bytes_raises_type_error(self):
        """Even simple ASCII bytes with encoding=None must raise TypeError."""
        with pytest.raises(TypeError):
            json.dumps(b'hello', encoding=None)

    def test_default_handler_receives_bytes_when_encoding_none(self):
        """When encoding=None, bytes should reach the default handler
        so users can implement custom serialization."""
        def bytes_handler(obj):
            if isinstance(obj, bytes):
                return obj.decode('iso-8859-15')
            raise TypeError(repr(obj) + " is not JSON serializable")

        result = json.dumps(b'\xa4', encoding=None, default=bytes_handler)
        assert result == r'"\u20ac"'

    def test_bytes_with_explicit_encoding_still_works(self):
        """Bytes with an explicit encoding should still serialize correctly."""
        assert json.dumps(b'\xe2\x82\xac', encoding='utf-8') == r'"\u20ac"'
        assert json.dumps(b'\xa4', encoding='iso-8859-15') == r'"\u20ac"'

    def test_bytes_with_default_encoding_still_works(self):
        """Bytes with the default encoding (utf-8) should still work."""
        assert json.dumps(b'\xe2\x82\xac') == r'"\u20ac"'
