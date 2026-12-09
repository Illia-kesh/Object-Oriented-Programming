"""Tests for task 11.4."""
import pytest

from task_11_4_data import ReportData
from task_11_4_formatters import CsvFormatter, Formatter, TextFormatter
from task_11_4_publish import publish
from task_11_4_savers import FileSaver, MemorySaver


def test_statistics():
    data = ReportData([1, 2, 3, 6])
    assert data.total() == 12
    assert data.average() == 3


def test_behaviour_is_preserved_text():
    saver = MemorySaver()
    publish(ReportData([1, 2, 3]), TextFormatter(), saver)
    assert saver.saved == ["Sum: 6\nAverage: 2.00"]


def test_csv_formatter():
    saver = MemorySaver()
    publish(ReportData([1, 2, 3]), CsvFormatter(), saver)
    assert saver.saved == ["sum,average\n6,2.00"]


def test_new_formatter_without_changing_old_code():
    class UpperFormatter(Formatter):
        def format(self, data):
            return f"TOTAL {data.total()}"

    saver = MemorySaver()
    publish(ReportData([4, 5]), UpperFormatter(), saver)
    assert saver.saved == ["TOTAL 9"]


def test_file_saver(tmp_path):
    path = tmp_path / "report.txt"
    publish(ReportData([2, 4]), TextFormatter(), FileSaver(path))
    assert path.read_text(encoding="utf-8") == "Sum: 6\nAverage: 3.00"


def test_empty_data():
    with pytest.raises(ValueError):
        publish(ReportData([]), TextFormatter(), MemorySaver())
