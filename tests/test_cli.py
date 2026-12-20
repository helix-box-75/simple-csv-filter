from csv_filter.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_41c7e6():
    raw = [" cobalt ", "vertex\n", "  ", "foxtrot"]
    assert process_data(raw) == ["cobalt", "vertex", "foxtrot"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ","
    assert run_diagnostic(verbose=False) == 0
