import json

from PIL import Image

from engine import settings
from engine.gif_loader import load_gif
from interactive_shell import layout_size
from manage_animations import main


def test_scale_persists_without_changing_animation(tmp_path, monkeypatch):
    monkeypatch.setattr(settings, "CONFIG_DIR", tmp_path)
    monkeypatch.setattr(settings, "SETTINGS_FILE", tmp_path / "settings.json")
    settings.set_default_animation("builtin", "starfield")
    assert layout_size(160, 52) == (82, 76)
    assert layout_size(90, 26) == (41, 38)
    assert main(["scale", "1.5"]) == 0
    assert settings.animation_scale() == 1.5
    assert layout_size(160, 52) == (62, 56)
    assert settings.get_default_animation()["identifier"] == "starfield"
    settings.SETTINGS_FILE.write_text(json.dumps({"scale": "invalid"}))
    assert settings.animation_scale() == 2


def test_small_gif_enlarges_proportionally(tmp_path):
    path = tmp_path / "wide.gif"
    Image.new("RGB", (8, 4), "red").save(path, duration=120)
    (frame, duration), = load_gif(path, 82, 76, (0, 0, 0))
    assert frame.size == (82, 41)
    assert duration == 0.12
