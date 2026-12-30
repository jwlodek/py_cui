from unittest.mock import Mock

import pytest # noqa

import py_cui

elems = ["Elem0", "Elem1", "Elem2", "Elem3", "Elem4"]


def test_is_empty(CHECKBOXMENU):
    scroll = CHECKBOXMENU
    assert scroll.is_empty()
    scroll.add_item_list(elems)
    assert not scroll.is_empty()
    scroll.clear()


def test_add_item_list(CHECKBOXMENU):
    scroll = CHECKBOXMENU
    scroll.add_item_list(elems)
    counter = 0
    for item in scroll.get_item_list():
        assert item == elems[counter]
        counter = counter + 1
    assert scroll.get_selected_item_index() == 0
    assert scroll.get() == "Elem0"
    assert scroll.get_checked_items() == []
    scroll.clear()


def test_mark_item(CHECKBOXMENU):
    scroll = CHECKBOXMENU
    scroll.add_item_list(elems)
    scroll.set_selected_item_index(1)
    assert scroll.get() == "Elem1"
    scroll.mark_item_as_checked(scroll.get())
    assert scroll.get_checked_items() == ["Elem1"]
    scroll.clear()


def test_equal_rows_toggle_independently(CHECKBOXMENU):
    menu = CHECKBOXMENU
    menu.add_item_list(["same", "same"])
    menu.set_selected_item_index(1)
    menu._handle_key_press(py_cui.keys.KEY_ENTER)
    menu._renderer = Mock()
    menu._draw()
    lines = [call[0][1] for call in menu._renderer.draw_text.call_args_list]
    assert lines == ["[ ] - same", "[X] - same"]
    menu.set_selected_item("renamed")
    assert menu.get_checked_items() == ["renamed"]
    menu.set_item_index("same", 1)
    menu.set_selected_item_index(0)
    menu._handle_key_press(py_cui.keys.KEY_ENTER)
    assert menu.get_checked_items() == ["same", "same"]
    menu.mark_item_as_not_checked(menu.get())
    menu.remove_selected_item()
    assert menu.get_checked_items() == ["same"]


def test_unhashable_rows_and_removal(CHECKBOXMENU):
    menu = CHECKBOXMENU
    menu.add_item_list([["a"], ["b"], ["c"]])
    menu.mark_item_as_checked(["c"])
    menu.remove_item(["a"])
    assert menu.get_checked_items() == [["c"]]
    menu.remove_item(["c"])
    menu.add_item(["d"])
    assert menu.get_checked_items() == []


def test_mouse_checks_only_clicked_row(CHECKBOXMENU):
    menu = CHECKBOXMENU
    menu.add_item_list(["same", "same"])
    y = menu._start_y + menu._pady + 2
    menu._handle_mouse_press(1, y, py_cui.keys.LEFT_MOUSE_CLICK)
    menu.set_item_index("other", 0)
    assert menu.get_checked_items() == ["same"]
    menu._handle_mouse_press(1, y + 1, py_cui.keys.LEFT_MOUSE_CLICK)
    assert menu.get_checked_items() == ["same"]
    menu.clear()
    menu._handle_key_press(py_cui.keys.KEY_ENTER)
    menu.add_item_list(["first", "second"])
    assert menu.get_checked_items() == []


def test_radio_selection_moves_between_equal_rows(GRID, LOGGER):
    menu = py_cui.widgets.RadioMenu('1', 'Radio', GRID(10, 10, 100, 100),
                                    0, 0, 1, 1, 1, 0, LOGGER, 'X')
    menu.add_item_list(["same", "same"])
    menu.mark_item_as_checked(menu.get())
    menu.set_selected_item_index(1)
    menu._handle_key_press(py_cui.keys.KEY_ENTER)
    menu.set_selected_item("second")
    assert menu.get_checked_items() == ["second"]
