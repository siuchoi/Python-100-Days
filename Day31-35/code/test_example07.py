from io import BytesIO
from unittest import TestCase

from example07 import StreamHasher


class TestStreamHasher(TestCase):

    def test_md5_digest(self):
        hasher = StreamHasher('md5')
        data = BytesIO(b'hello, world!')
        digest = hasher.digest(data)
        self.assertEqual(32, len(digest))
        self.assertTrue(all(c in '0123456789abcdef' for c in digest))

    def test_sha1_digest(self):
        hasher = StreamHasher('sha1')
        data = BytesIO(b'hello, world!')
        digest = hasher.digest(data)
        self.assertEqual(40, len(digest))

    def test_sha256_digest(self):
        hasher = StreamHasher('sha256')
        data = BytesIO(b'hello, world!')
        digest = hasher.digest(data)
        self.assertEqual(64, len(digest))

    def test_callable(self):
        hasher = StreamHasher()
        data = BytesIO(b'test data')
        digest = hasher(data)
        self.assertIsInstance(digest, str)
        self.assertGreater(len(digest), 0)

    def test_empty_data(self):
        hasher = StreamHasher('md5')
        data = BytesIO(b'')
        digest = hasher.digest(data)
        self.assertEqual(32, len(digest))
