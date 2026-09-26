import unittest
import tiktoken
from token_lab import analyze, tail_window


class TokenLabTests(unittest.TestCase):
    def test_roundtrip_multilingual(self):
        for text in ['', 'hello world', '안녕하세요', 'AI와 데이터', '<|endoftext|>', '🙂']:
            with self.subTest(text=text):
                result = analyze(text)
                self.assertTrue(result['roundtrip'])
                self.assertEqual(result['tokens'], len(result['token_bytes_hex']))

    def test_empty_window(self):
        result = tail_window('hello world', 0, 0)
        self.assertEqual(result['kept_token_ids'], [])
        self.assertEqual(result['display_text'], '')

    def test_full_reserve(self):
        self.assertEqual(tail_window('hello world', 2, 2)['kept_token_count'], 0)

    def test_tail_ids(self):
        enc = tiktoken.get_encoding('cl100k_base')
        ids = enc.encode('alpha beta gamma delta')
        self.assertEqual(tail_window('alpha beta gamma delta', 2, 1)['kept_token_ids'], ids[-1:])

    def test_no_truncation(self):
        result = tail_window('안녕하세요', 100, 10)
        self.assertEqual(result['display_text'], '안녕하세요')
        self.assertEqual(result['dropped_token_count'], 0)

    def test_invalid_limits(self):
        for window, reserve in [(-1, 0), (2, -1), (2, 3)]:
            with self.assertRaises(ValueError):
                tail_window('test', window, reserve)

    def test_unknown_encoding(self):
        with self.assertRaises(ValueError):
            analyze('test', 'not_an_encoding')

    def test_unicode_boundary_is_display_only(self):
        result = tail_window('안녕하세요🙂', 1, 0)
        self.assertEqual(result['kept_token_count'], 1)
        self.assertIn('partial UTF-8', result['note'])


if __name__ == '__main__':
    unittest.main()
