from ttt_evo.core import TicTacToe


def test_initial_board():

    game = TicTacToe()

    assert len(game.board) == 9
    assert game.current_player == "X"
    assert game.get_legal_actions() == list(range(9))


def test_make_move():

    game = TicTacToe()

    game.make_move(0)

    assert game.board[0] == "X"
    assert game.current_player == "O"


def test_invalid_move():

    game = TicTacToe()

    game.make_move(0)

    try:
        game.make_move(0)
        assert False, "Expected ValueError"

    except ValueError:
        pass


def test_winner():

    game = TicTacToe()

    game.make_move(0)  # X
    game.make_move(3)  # O
    game.make_move(1)  # X
    game.make_move(4)  # O
    game.make_move(2)  # X

    assert game.check_winner() == "X"
    assert game.is_terminal()
