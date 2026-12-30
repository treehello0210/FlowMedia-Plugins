import json
from pathlib import Path
import sys
from types import ModuleType

source = Path(__file__).resolve().parent / "watch_counter"
manifest = json.loads((source / "manifest.json").read_text(encoding="utf-8"))
defaults = {
    key: field["default"]
    for key, field in manifest["config_schema"]["properties"].items()
}


class LocalPlugin:
    def get_data(self, key, default=None):
        return self.data.get(key, default)

    def save_data(self, key, value):
        self.data[key] = value

    def notify(self, template):
        self.messages.append(template)


sdk = ModuleType("flowmedia_plugin")
sdk.FlowMediaPlugin = LocalPlugin
sys.modules["flowmedia_plugin"] = sdk
sys.path.insert(0, str(source))
from plugin import Plugin


def run(data, **changes):
    instance = Plugin()
    instance.config = {**defaults, **changes}
    instance.data = data.copy()
    instance.messages = []
    result = instance.run({"type": "plugin.manual"})
    assert result["count"] == instance.data["count"]
    return instance.data, instance.messages


state, logs = run({})
assert state == {"count": 1} and logs == ["success"]
state, logs = run(state, step=3, show_log=False)
assert state == {"count": 4} and logs == []
print("通过，两次执行后累计 4 部")
