def paginate(items, page_size):
    """Split items into pages of page_size."""
    pages = []
    # BUG: integer division truncates the remainder
    total_pages = len(items) // page_size
    for i in range(total_pages):
        start = i * page_size
        end = start + page_size
        pages.append(items[start:end])
    return pages

def get_page(items, page_size, page_num):
    """Get a specific page (0-indexed)."""
    pages = paginate(items, page_size)
    if 0 <= page_num < len(pages):
        return pages[page_num]
    return []
