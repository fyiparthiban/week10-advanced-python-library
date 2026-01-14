from my_advanced_lib.core.metaclasses import RegistryMeta

def test_registry():
    assert "PluginA" in RegistryMeta.registry
    assert "PluginB" in RegistryMeta.registry

