"""Public synthetic fixtures; no operational audio."""
import math
import os
import struct
import wave
from pathlib import Path
from tests import require_non_root_runtime


def native_cli_environment(home, profile, **extra):
    """Use the configured interpreter without lazy installs or dependency generations."""
    require_non_root_runtime()
    env = {key: os.environ[key] for key in ("PATH", "VIRTUAL_ENV", "LANG")
           if key in os.environ}
    env.update(HOME=str(home), HERMES_HOME=str(profile),
               HERMES_DISABLE_LAZY_INSTALLS="1",
               HERMES_INSTALL_STATE_DIR=str(Path(home).resolve() / "launcher-state"))
    env.update(extra)
    return env


def make_wave(path, seconds=0.1, rate=16000, channels=1, width=2):
    path = Path(path)
    with wave.open(str(path), "wb") as stream:
        stream.setnchannels(channels)
        stream.setsampwidth(width)
        stream.setframerate(rate)
        values = []
        for i in range(int(rate * seconds)):
            value = int(5000 * math.sin(2 * math.pi * 440 * i / rate))
            values.append(struct.pack("<h", value) * channels)
        stream.writeframes(b"".join(values))
    return path
