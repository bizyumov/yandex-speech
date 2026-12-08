"""Skill tests must use the declared non-root consuming profile principal."""
import os


def require_non_root_runtime():
    if hasattr(os, "geteuid") and os.geteuid() == 0:
        raise RuntimeError(
            "Hermes-loading skill tests require the declared non-root profile principal; "
            "an isolated HOME or expected refusal does not authorize root execution.")


require_non_root_runtime()
