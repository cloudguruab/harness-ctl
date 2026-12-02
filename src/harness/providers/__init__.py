"""Client providers.

The base/local/cloud layout follows the modsysML convention: one folder per
capability, a contract in `base.py`, a fake in `local.py`, and a real client in
`cloud.py`. Callers load the class through an environment-configured path.
"""

from __future__ import annotations

from harness.providers import llm, store

__all__ = ["llm", "store"]
