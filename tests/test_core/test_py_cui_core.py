import pytest # noqa

import py_cui
import py_cui.keys


def test_fit_text():
    out = py_cui.fit_text(7, 'Hello World')
    assert out == 'He...'


def test_fit_text_center():
    out = py_cui.fit_text(10, 'HI', center=True)
    assert out == '   HI    '


# Define a test CUI with a 30 by 100 simulated terminal
def test_create(PYCUI):
    test_cui = PYCUI(4, 5, 30, 100)
    assert test_cui._height == 26
    assert test_cui._width == 100
    assert test_cui.title_bar.get_text().strip() == 'PyCUI Window'
    assert test_cui._simulated_terminal == [30, 100]
    assert test_cui._exit_key == py_cui.keys.KEY_Q_LOWER


@pytest.mark.parametrize('reverse', [False, True])
def test_cycle_widgets_skips_unselectable_widgets(PYCUI, reverse):
    cui = PYCUI(1, 6, 30, 120)
    cui.add_label('Heading', 0, 0)
    first = cui.add_scroll_menu('First', 0, 1)
    cui.add_scroll_menu('Disabled', 0, 2).set_selectable(False)
    cui.add_label('Separator', 0, 3)
    middle = cui.add_scroll_menu('Middle', 0, 4)
    last = cui.add_scroll_menu('Last', 0, 5)

    cui.move_focus(first)
    order = [last, middle, first] if reverse else [middle, last, first]
    for expected in order:
        cui._cycle_widgets(reverse)
        assert cui.get_selected_widget() is expected


@pytest.mark.parametrize('reverse', [False, True])
def test_cycle_widgets_without_another_target(PYCUI, reverse):
    cui = PYCUI(1, 2, 30, 100)
    label = cui.add_label('Heading', 0, 0)
    menu = cui.add_scroll_menu('Menu', 0, 1)
    menu.set_selectable(False)
    cui._cycle_widgets(reverse)
    assert cui.get_selected_widget() is label
    assert not cui._in_focused_mode

    menu.set_selectable(True)
    cui._cycle_widgets(reverse)
    assert cui.get_selected_widget() is menu
    cui._cycle_widgets(reverse)
    assert cui.get_selected_widget() is menu


@pytest.mark.parametrize('reverse', [False, True])
def test_cycle_widgets_respects_focused_key_command(PYCUI, reverse):
    cui = PYCUI(1, 2, 30, 100)
    menu = cui.add_scroll_menu('Menu', 0, 0)
    cui.add_scroll_menu('Other', 0, 1)
    cui.set_widget_cycle_key(ord('n'), ord('p'))
    key = ord('p') if reverse else ord('n')
    calls = []
    menu.add_key_command(key, lambda: calls.append(key))
    cui.move_focus(menu)

    cui._cycle_widgets(reverse)
    cui._handle_key_presses(key)
    assert cui.get_selected_widget() is menu
    assert calls == [key]


def test_add_scroll_menu(PYCUI):
    test_cui = PYCUI(4, 5, 30, 100)
    test_cui.add_scroll_menu('Demo', 1, 1)
    assert len(test_cui.get_widgets().keys()) == 1
    for key in test_cui.get_widgets().keys():
        assert key == 0
        break
    widget = test_cui.get_widgets()[0]
    assert isinstance(widget, py_cui.widgets.ScrollMenu)
    assert widget.get_id() == 0
    row, col = widget.get_grid_cell()
    assert row == 1
    assert col == 1


def test_add_checkbox_menu(PYCUI):
    test_cui = PYCUI(4, 5, 30, 100)
    test_cui.add_checkbox_menu('Demo', 1, 1)
    assert len(test_cui.get_widgets().keys()) == 1
    for key in test_cui.get_widgets().keys():
        assert key == 0
        break
    widget = test_cui.get_widgets()[0]
    assert isinstance(widget, py_cui.widgets.CheckBoxMenu)
    assert widget.get_id() == 0
    row, col = widget.get_grid_cell()
    assert row == 1
    assert col == 1


def test_add_label(PYCUI):
    test_cui = PYCUI(4, 5, 30, 100)
    test_cui.add_label('Demo', 1, 1)
    assert len(test_cui.get_widgets().keys()) == 1
    for key in test_cui.get_widgets().keys():
        assert key == 0
        break
    widget = test_cui.get_widgets()[0]
    assert isinstance(widget, py_cui.widgets.Label)
    assert widget.get_id() == 0
    row, col = widget.get_grid_cell()
    assert row == 1
    assert col == 1


def test_add_block_label(PYCUI):
    test_cui = PYCUI(4, 5, 30, 100)
    test_cui.add_block_label('Demo', 1, 1)
    assert len(test_cui.get_widgets().keys()) == 1
    for key in test_cui.get_widgets().keys():
        assert key == 0
        break
    widget = test_cui.get_widgets()[0]
    assert isinstance(widget, py_cui.widgets.BlockLabel)
    assert widget.get_id() == 0
    row, col = widget.get_grid_cell()
    assert row == 1
    assert col == 1


def test_add_text_box(PYCUI):
    test_cui = PYCUI(4, 5, 30, 100)
    test_cui.add_text_box('Demo', 1, 1)
    assert len(test_cui.get_widgets().keys()) == 1
    for key in test_cui.get_widgets().keys():
        assert key == 0
        break
    widget = test_cui.get_widgets()[0]
    assert isinstance(widget, py_cui.widgets.TextBox)
    assert widget.get_id() == 0
    row, col = widget.get_grid_cell()
    assert row == 1
    assert col == 1


def test_add_button(PYCUI):
    test_cui = PYCUI(4, 5, 30, 100)
    test_cui.add_button('Demo', 1, 1)
    assert len(test_cui.get_widgets().keys()) == 1
    for key in test_cui.get_widgets().keys():
        assert key == 0
        break
    widget = test_cui.get_widgets()[0]
    assert isinstance(widget, py_cui.widgets.Button)
    assert widget.get_id() == 0
    row, col = widget.get_grid_cell()
    assert row == 1
    assert col == 1


def test_add_text_block(PYCUI):
    test_cui = PYCUI(4, 5, 30, 100)
    test_cui.add_text_block('Demo', 1, 1)
    assert len(test_cui.get_widgets().keys()) == 1
    for key in test_cui.get_widgets().keys():
        assert key == 0
        break
    widget = test_cui.get_widgets()[0]
    assert isinstance(widget, py_cui.widgets.ScrollTextBlock)
    assert widget.get_id() == 0
    row, col = widget.get_grid_cell()
    assert row == 1
    assert col == 1
