# -*- coding: utf-8 -*-
"""Tools package initialization."""

from devtoolkit.tools.json_tools import (
    format_json, minify_json, validate_json, jsonpath_query, json_to_csv, json_diff
)
from devtoolkit.tools.encode_tools import (
    base64_encode, base64_decode, url_encode, url_decode,
    html_encode, html_decode, hex_encode, hex_decode,
    unicode_encode, unicode_decode, rot13, binary_encode, binary_decode
)
from devtoolkit.tools.crypto_tools import (
    md5_hash, sha1_hash, sha256_hash, sha512_hash, all_hashes,
    generate_password, generate_uuid, generate_bulk_uuids,
    generate_random_string, generate_nanoid, generate_totp_secret
)
from devtoolkit.tools.text_tools import (
    word_count, to_uppercase, to_lowercase, to_titlecase,
    to_camelcase, to_pascalcase, to_snakecase, to_kebabcase,
    remove_duplicates_lines, sort_lines, reverse_text, reverse_lines,
    trim_lines, remove_empty_lines, extract_emails, extract_urls,
    extract_numbers, slugify, text_diff
)
from devtoolkit.tools.color_tools import (
    hex_to_rgb, rgb_to_hex, rgb_to_hsl, hsl_to_rgb,
    hex_to_hsl, hsl_to_hex, color_info, generate_palette, contrast_ratio
)
from devtoolkit.tools.time_tools import (
    current_timestamp, timestamp_to_date, date_to_timestamp,
    date_diff, countdown, format_duration
)
from devtoolkit.tools.regex_tools import (
    test_regex, extract_with_regex, replace_with_regex, common_regex_patterns
)
from devtoolkit.tools.network_tools import (
    get_local_ip, get_hostname, dns_lookup, reverse_dns,
    ip_info, port_scan, network_info, validate_ip
)
from devtoolkit.tools.number_tools import (
    dec_to_bin, bin_to_dec, dec_to_hex, hex_to_dec,
    dec_to_oct, oct_to_dec, any_to_all, ascii_table
)

__all__ = [
    "format_json", "minify_json", "validate_json", "jsonpath_query", "json_to_csv", "json_diff",
    "base64_encode", "base64_decode", "url_encode", "url_decode",
    "html_encode", "html_decode", "hex_encode", "hex_decode",
    "unicode_encode", "unicode_decode", "rot13", "binary_encode", "binary_decode",
    "md5_hash", "sha1_hash", "sha256_hash", "sha512_hash", "all_hashes",
    "generate_password", "generate_uuid", "generate_bulk_uuids",
    "generate_random_string", "generate_nanoid", "generate_totp_secret",
    "word_count", "to_uppercase", "to_lowercase", "to_titlecase",
    "to_camelcase", "to_pascalcase", "to_snakecase", "to_kebabcase",
    "remove_duplicates_lines", "sort_lines", "reverse_text", "reverse_lines",
    "trim_lines", "remove_empty_lines", "extract_emails", "extract_urls",
    "extract_numbers", "slugify", "text_diff",
    "hex_to_rgb", "rgb_to_hex", "rgb_to_hsl", "hsl_to_rgb",
    "hex_to_hsl", "hsl_to_hex", "color_info", "generate_palette", "contrast_ratio",
    "current_timestamp", "timestamp_to_date", "date_to_timestamp",
    "date_diff", "countdown", "format_duration",
    "test_regex", "extract_with_regex", "replace_with_regex", "common_regex_patterns",
    "get_local_ip", "get_hostname", "dns_lookup", "reverse_dns",
    "ip_info", "port_scan", "network_info", "validate_ip",
    "dec_to_bin", "bin_to_dec", "dec_to_hex", "hex_to_dec",
    "dec_to_oct", "oct_to_dec", "any_to_all", "ascii_table",
]
