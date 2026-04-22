from config import create_config, DEFAULT_SETTINGS

def test_create_config_defaults():
    cfg = create_config()
    assert cfg.get('theme') == 'light'
    assert cfg.get('lang') == 'en'

def test_set_value():
    cfg = create_config()
    cfg.set('theme', 'dark')
    assert cfg.get('theme') == 'dark'

# This should fail due to mutable default state bleed
def test_independent_configs():
    c1 = create_config()
    c2 = create_config()
    c1.set('theme', 'dark')
    assert c2.get('theme') == 'light', 'Configs must be independent'

def test_defaults_unchanged():
    cfg = create_config()
    cfg.set('newkey', 'val')
    assert 'newkey' not in DEFAULT_SETTINGS
