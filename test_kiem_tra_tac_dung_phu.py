from kiem_tra_tac_dung_phu import (
    ai_cheapest,
    ai_first,
    ai_merge,
    ai_restock,
    check_input,
    total,
)


def test_total_does_not_mutate_prices():
    assert check_input(total, ([30, 10, 20],)) == "giữ nguyên dữ liệu"


def test_detects_mutation_of_first_argument():
    assert check_input(ai_cheapest, ([30, 10, 20], 2)) == (
        "sửa tham số thứ 1: [30, 10, 20] → [10, 20, 30]"
    )


def test_detects_second_argument_after_first_is_unchanged():
    def second_edited(first, second):
        second.append(3)

    assert check_input(second_edited, ([1], [2])) == (
        "sửa tham số thứ 2: [2] → [2, 3]"
    )


def test_reports_first_of_two_mutated_arguments():
    def both_edited(first, second):
        first.append(3)
        second.append(4)

    assert check_input(both_edited, ([1], [2])) == (
        "sửa tham số thứ 1: [1] → [1, 3]"
    )


def test_detects_dict_mutation():
    assert check_input(ai_restock, ({"SP01": 5}, "SP02", 3)) == (
        "sửa tham số thứ 1: {'SP01': 5} → {'SP01': 5, 'SP02': 3}"
    )


def test_reports_error_after_checking_arguments():
    assert check_input(ai_first, ([],)) == "giữ nguyên dữ liệu (hàm báo IndexError)"


def test_no_arguments_and_non_mutating_round_trip():
    def no_args():
        return None

    def restore(values):
        values.append(2)
        values.pop()

    assert check_input(no_args, ()) == "giữ nguyên dữ liệu"
    assert check_input(restore, ([1],)) == "giữ nguyên dữ liệu"
