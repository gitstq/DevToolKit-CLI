# -*- coding: utf-8 -*-
"""Tests for DevToolKit-CLI tools."""

import unittest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class TestJSONTools(unittest.TestCase):
    """Test JSON utility tools."""

    def test_format_json(self):
        from devtoolkit.tools.json_tools import format_json
        result = format_json('{"name":"test","value":123}')
        self.assertIn('"name"', result)
        self.assertIn('"value"', result)

    def test_minify_json(self):
        from devtoolkit.tools.json_tools import minify_json
        result = minify_json('{"name": "test", "value": 123}')
        self.assertEqual(result, '{"name":"test","value":123}')

    def test_validate_json_valid(self):
        from devtoolkit.tools.json_tools import validate_json
        result = validate_json('{"name":"test"}')
        self.assertTrue(result["valid"])
        self.assertEqual(result["type"], "dict")

    def test_validate_json_invalid(self):
        from devtoolkit.tools.json_tools import validate_json
        result = validate_json('{"invalid": }')
        self.assertFalse(result["valid"])

    def test_jsonpath_query(self):
        from devtoolkit.tools.json_tools import jsonpath_query
        result = jsonpath_query('{"data":{"name":"test"}}', 'data.name')
        self.assertIn("test", result)


class TestEncodeTools(unittest.TestCase):
    """Test encoding/decoding tools."""

    def test_base64_encode_decode(self):
        from devtoolkit.tools.encode_tools import base64_encode, base64_decode
        original = "Hello, DevToolKit!"
        encoded = base64_encode(original)
        decoded = base64_decode(encoded)
        self.assertEqual(decoded, original)

    def test_url_encode_decode(self):
        from devtoolkit.tools.encode_tools import url_encode, url_decode
        original = "hello world&test=1"
        encoded = url_encode(original)
        decoded = url_decode(encoded)
        self.assertEqual(decoded, original)

    def test_html_encode_decode(self):
        from devtoolkit.tools.encode_tools import html_encode, html_decode
        original = "<div>Hello & World</div>"
        encoded = html_encode(original)
        decoded = html_decode(encoded)
        self.assertEqual(decoded, original)

    def test_hex_encode_decode(self):
        from devtoolkit.tools.encode_tools import hex_encode, hex_decode
        original = "ABC"
        encoded = hex_encode(original)
        decoded = hex_decode(encoded)
        self.assertEqual(decoded, original)

    def test_rot13(self):
        from devtoolkit.tools.encode_tools import rot13
        result = rot13("Hello")
        self.assertEqual(rot13(result), "Hello")


class TestCryptoTools(unittest.TestCase):
    """Test hash and crypto tools."""

    def test_md5(self):
        from devtoolkit.tools.crypto_tools import md5_hash
        result = md5_hash("hello")
        self.assertEqual(len(result), 32)

    def test_sha256(self):
        from devtoolkit.tools.crypto_tools import sha256_hash
        result = sha256_hash("hello")
        self.assertEqual(len(result), 64)

    def test_all_hashes(self):
        from devtoolkit.tools.crypto_tools import all_hashes
        result = all_hashes("test")
        self.assertIn("MD5", result)
        self.assertIn("SHA-256", result)

    def test_generate_uuid(self):
        from devtoolkit.tools.crypto_tools import generate_uuid
        uuid1 = generate_uuid()
        uuid2 = generate_uuid()
        self.assertNotEqual(uuid1, uuid2)
        self.assertEqual(len(uuid1), 36)

    def test_generate_password(self):
        from devtoolkit.tools.crypto_tools import generate_password
        pwd = generate_password(16)
        self.assertEqual(len(pwd), 16)

    def test_generate_nanoid(self):
        from devtoolkit.tools.crypto_tools import generate_nanoid
        nid = generate_nanoid()
        self.assertEqual(len(nid), 21)


class TestTextTools(unittest.TestCase):
    """Test text processing tools."""

    def test_word_count(self):
        from devtoolkit.tools.text_tools import word_count
        result = word_count("Hello World Test")
        self.assertIn("3", result)

    def test_uppercase(self):
        from devtoolkit.tools.text_tools import to_uppercase
        self.assertEqual(to_uppercase("hello"), "HELLO")

    def test_lowercase(self):
        from devtoolkit.tools.text_tools import to_lowercase
        self.assertEqual(to_lowercase("HELLO"), "hello")

    def test_camelcase(self):
        from devtoolkit.tools.text_tools import to_camelcase
        self.assertEqual(to_camelcase("hello_world"), "helloWorld")

    def test_snakecase(self):
        from devtoolkit.tools.text_tools import to_snakecase
        self.assertEqual(to_snakecase("helloWorld"), "hello_world")

    def test_kebabcase(self):
        from devtoolkit.tools.text_tools import to_kebabcase
        self.assertEqual(to_kebabcase("helloWorld"), "hello-world")

    def test_remove_duplicates(self):
        from devtoolkit.tools.text_tools import remove_duplicates_lines
        result = remove_duplicates_lines("a\nb\na\nc")
        self.assertEqual(result, "a\nb\nc")

    def test_slugify(self):
        from devtoolkit.tools.text_tools import slugify
        result = slugify("Hello World! This is a Test")
        self.assertEqual(result, "hello-world-this-is-a-test")

    def test_extract_emails(self):
        from devtoolkit.tools.text_tools import extract_emails
        result = extract_emails("Contact us at test@example.com or admin@site.org")
        self.assertIn("test@example.com", result)
        self.assertIn("admin@site.org", result)


class TestColorTools(unittest.TestCase):
    """Test color conversion tools."""

    def test_hex_to_rgb(self):
        from devtoolkit.tools.color_tools import hex_to_rgb
        result = hex_to_rgb("#FF5733")
        self.assertIn("255", result)
        self.assertIn("87", result)
        self.assertIn("51", result)

    def test_rgb_to_hex(self):
        from devtoolkit.tools.color_tools import rgb_to_hex
        result = rgb_to_hex("255, 87, 51")
        self.assertEqual(result, "#ff5733")

    def test_color_info(self):
        from devtoolkit.tools.color_tools import color_info
        result = color_info("#FF5733")
        self.assertIn("HEX", result)
        self.assertIn("RGB", result)
        self.assertIn("HSL", result)


class TestTimeTools(unittest.TestCase):
    """Test time utility tools."""

    def test_current_timestamp(self):
        from devtoolkit.tools.time_tools import current_timestamp
        result = current_timestamp()
        self.assertIn("Unix Timestamp", result)
        self.assertIn("ISO 8601", result)

    def test_timestamp_to_date(self):
        from devtoolkit.tools.time_tools import timestamp_to_date
        result = timestamp_to_date("1700000000")
        self.assertIn("2023", result)

    def test_date_to_timestamp(self):
        from devtoolkit.tools.time_tools import date_to_timestamp
        result = date_to_timestamp("2025-01-01")
        self.assertIn("1735689600", result)

    def test_format_duration(self):
        from devtoolkit.tools.time_tools import format_duration
        result = format_duration("3661")
        self.assertIn("1h", result)
        self.assertIn("1m", result)


class TestRegexTools(unittest.TestCase):
    """Test regex tools."""

    def test_common_patterns(self):
        from devtoolkit.tools.regex_tools import common_regex_patterns
        result = common_regex_patterns()
        self.assertIn("Email", result)
        self.assertIn("URL", result)

    def test_extract_with_regex(self):
        from devtoolkit.tools.regex_tools import extract_with_regex
        result = extract_with_regex(r'\d+', "abc 123 def 456")
        self.assertIn("123", result)
        self.assertIn("456", result)


class TestNetworkTools(unittest.TestCase):
    """Test network tools."""

    def test_validate_ip_valid(self):
        from devtoolkit.tools.network_tools import validate_ip
        result = validate_ip("192.168.1.1")
        self.assertIn("Valid", result)

    def test_validate_ip_invalid(self):
        from devtoolkit.tools.network_tools import validate_ip
        result = validate_ip("999.999.999.999")
        self.assertIn("Invalid", result)

    def test_network_info(self):
        from devtoolkit.tools.network_tools import network_info
        result = network_info()
        self.assertIn("Hostname", result)
        self.assertIn("Local IP", result)


class TestNumberTools(unittest.TestCase):
    """Test number conversion tools."""

    def test_any_to_all_decimal(self):
        from devtoolkit.tools.number_tools import any_to_all
        result = any_to_all("255")
        self.assertIn("ff", result.lower())
        self.assertIn("11111111", result)

    def test_any_to_all_hex(self):
        from devtoolkit.tools.number_tools import any_to_all
        result = any_to_all("0xFF")
        self.assertIn("255", result)

    def test_any_to_all_binary(self):
        from devtoolkit.tools.number_tools import any_to_all
        result = any_to_all("1010")
        self.assertIn("10", result)


if __name__ == "__main__":
    unittest.main()
