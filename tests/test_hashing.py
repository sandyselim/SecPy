import hashlib

from secpy.hashing import calculate_hash

def test_calculate_hash(tmp_path):
  file = tmp_path / "test.txt"
  file.write_text(
    "hello",
    encoding="utf-8"
  )
  expected = hashlib.sha256(
    b"hello"
    ).hexdigest()
  assert calculate_hash(file) == expected
