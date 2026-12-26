from tools.oeis import matches

ROWS = ["A000045 ,0,1,1,2,3,5,8,13,", "A000027 ,1,2,3,4,5,", "A999999 ,-1,12,3,"]


def test_finds_a_consecutive_run():
    assert matches(ROWS, ["2", " 3", "5"]) == ["A000045"]


def test_does_not_match_part_of_a_number():
    assert matches(ROWS, [2, 3]) == ["A000045", "A000027"]
    assert matches(ROWS, [1, 12]) == []
