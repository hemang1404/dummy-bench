def extract_hashtags(text):
    '''Extracts hashtags from text. Fails if text is None, and misses some logic.'''
    # BUG: text.split() will crash if text is None.
    words = text.split()
    return [w for w in words if w.startswith('#')]
