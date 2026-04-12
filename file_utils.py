def count_lines(filepath):
    '''Reads a file and counts lines. BUG: Does not close the file handle.'''
    # BUG: File is opened but never closed. Should use 'with open(...)'.
    f = open(filepath, 'r')
    lines = f.readlines()
    return len(lines)
