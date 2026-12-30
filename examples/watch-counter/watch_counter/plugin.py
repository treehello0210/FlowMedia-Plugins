from flowmedia_plugin import FlowMediaPlugin


class Plugin(FlowMediaPlugin):
    def run(self, event=None):
        count = self.get_data("count", 0) + self.config.get("step", 1)
        self.save_data("count", count)
        if self.config.get("show_log", True):
            self.notify("success")
        return {"count": count}
