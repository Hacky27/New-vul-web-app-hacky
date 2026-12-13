"""Standalone static-analysis sample. The web app does not import this module."""

import hashlib


def sample_digest():
    """Compute a checksum of a fixed label solely to exercise hash rules."""
    return hashlib.md5(b"scanner-validation-sample").hexdigest()
