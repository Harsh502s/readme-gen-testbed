import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from wordcount import count


def test_count():
    assert count("a b\nc") == (2, 3, 5)


def test_empty():
    assert count("") == (0, 0, 0)
