from my_advanced_lib.core.metaclasses import RegistryMeta, BasePlugin


def test_registry_dynamic_addition():
    assert "PluginC" not in RegistryMeta.registry

    class PluginC(BasePlugin):
        pass

    assert "PluginC" in RegistryMeta.registry
