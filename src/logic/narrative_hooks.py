# Simple Event Hook Registry for TQfAI
class NarrativeHookSystem:
    def __init__(self):
        self.hooks = {}

    def register_hook(self, event_name: str, callback_func):
        """Registers a trigger point (hook) for a specific narrative event."""
        if event_name not in self.hooks:
            self.hooks[event_name] = []
        self.hooks[event_name].append(callback_func)

    def trigger_event(self, event_name: str, context: dict):
        """Fires all hooks associated with an event when tripped."""
        if event_name in self.hooks:
            for callback in self.hooks[event_name]:
                callback(context)

# Example Hook Action: Responding to an Archetype Shift or Empathy Delta
def on_archetype_shift(context):
    print(f"[HOOK FIRED] Archetype transition detected: {context.get('old_state')} -> {context.get('new_state')}")
    print("Executing adaptive biocentric alignment check...")

# Wiring the hook up
hook_system = NarrativeHookSystem()
hook_system.register_hook("archetype_changed", on_archetype_shift)
