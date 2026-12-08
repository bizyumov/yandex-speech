"""Hermes 1.0.0 plugin loading and explicit release compatibility.

Uses the installed stock host; never supplies replacement Hermes modules.
"""
from pathlib import Path
import unittest
from unittest.mock import patch

import hermes_yaml as yaml
from packaging.specifiers import SpecifierSet

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "integrations" / "hermes"


class HermesCompatibilityTests(unittest.TestCase):
    def test_release_metadata_accepts_only_the_declared_host(self):
        manifest = yaml.safe_load((PLUGIN / "plugin.yaml").read_text())
        self.assertEqual(str(manifest["version"]), (ROOT / "VERSION").read_text().strip())
        versions = SpecifierSet(manifest["requires_hermes"])
        self.assertIn("1.0.0", versions)
        for unsupported in ("0.23.0", "0.23.4", "0.23.5", "0.23.6", "1.0.1"):
            with self.subTest(version=unsupported):
                self.assertNotIn(unsupported, versions)

    def test_real_native_loader_registers_both_speech_providers_and_streaming(self):
        from hermes_cli.plugin_dev import doctor_plugin
        from hermes_cli.plugins import PluginManager
        from hermes_cli.plugins_loader import _plugin_home_scope
        from agent.transcription_registry import get_provider as get_stt
        from agent.tts_registry import get_provider as get_tts

        captured = {}
        original = PluginManager._load_plugin

        def observe(manager, manifest):
            result = original(manager, manifest)
            if manifest.name == "yandex-speech":
                with _plugin_home_scope(manager.owner_home):
                    captured["stt"] = get_stt("yandex")
                    captured["tts"] = get_tts("yandex")
            return result

        config = {"stt": {"provider": "yandex", "streaming": True},
                  "tts": {"provider": "yandex"}}
        with patch("hermes_cli.config.load_config_readonly", return_value=config), \
             patch.object(PluginManager, "_load_plugin", observe):
            report = doctor_plugin(PLUGIN)
        self.assertTrue(report.ok, report.format_text())
        self.assertIsNotNone(captured.get("stt"), report.format_text())
        self.assertIsNotNone(captured.get("tts"), report.format_text())
        self.assertEqual(captured["stt"].name, "yandex")
        self.assertEqual(captured["tts"].name, "yandex")
        self.assertIn("yandex_speech_ssml", report.registered_tools)
        self.assertIn("pre_transcription", report.registered_hooks)
        self.assertIn("post_gateway_admission", report.registered_hooks)

    def test_missing_speech_dependency_cannot_pass_native_doctor(self):
        from hermes_cli.plugin_dev import doctor_plugin
        original = __import__

        def deny_streaming(name, *args, **kwargs):
            if name == "speech.transcription.streaming":
                raise ModuleNotFoundError("isolated missing speech dependency", name=name)
            return original(name, *args, **kwargs)

        with patch("builtins.__import__", side_effect=deny_streaming):
            report = doctor_plugin(PLUGIN)
        self.assertFalse(report.ok)
        self.assertTrue(any("isolated missing speech dependency" in x.message
                            for x in report.findings), report.format_text())


if __name__ == "__main__":
    unittest.main()
