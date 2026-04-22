from paginator import paginate, get_page

def test_paginate_even_split():
    result = paginate([1,2,3,4], 2)
    assert result == [[1,2], [3,4]]

def test_get_page_first():
    assert get_page([1,2,3,4], 2, 0) == [1, 2]

def test_paginate_remainder():
    result = paginate([1,2,3,4,5], 2)
    assert len(result) == 3
    assert result[-1] == [5]

def test_paginate_single_item_page():
    result = paginate([1,2,3], 2)
    assert [1,2] in result
    assert [3] in result
