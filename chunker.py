def chunk_list(lst, chunk_size):
    '''Splits a list into chunks. Contains an off-by-one logic bug.'''
    chunks = []
    # BUG: uses range(0, len(lst) - 1, chunk_size) instead of len(lst)
    for i in range(0, len(lst) - 1, chunk_size):
        chunks.append(lst[i:i + chunk_size])
    return chunks
