"""Tests for task 7.2."""
import pytest

from task_7_2_report import InventoryReport, Report, SalesReport

BAD_DATA = [{"a": -1}, {"a": "x"}, {"a": None}, {"a": True}]


def test_template_cannot_be_instantiated():
    with pytest.raises(TypeError):
        Report()


def test_subclass_without_body_stays_abstract():
    class HeaderOnly(Report):
        def header(self):
            return "title"

    with pytest.raises(TypeError):
        HeaderOnly()


def test_sales_report_layout_and_total():
    report = SalesReport({"apple": 10, "pear": 5.5})
    expected = "Sales report\napple: 10.00\npear: 5.50\nTotal: 15.50"
    assert report.build() == expected


def test_inventory_report_uses_default_footer():
    report = InventoryReport({"apple": 40, "pear": 12})
    expected = (
        "Inventory report\napple: 40 pcs\npear: 12 pcs\n-- end of report --"
    )
    assert report.build() == expected


def test_build_is_not_overridden():
    assert SalesReport.build is Report.build
    assert InventoryReport.build is Report.build


def test_empty_data_gives_header_and_footer_only():
    assert SalesReport({}).build() == "Sales report\nTotal: 0.00"
    expected = "Inventory report\n-- end of report --"
    assert InventoryReport({}).build() == expected


@pytest.mark.parametrize("bad", BAD_DATA)
def test_invalid_values(bad):
    with pytest.raises(ValueError):
        SalesReport(bad)
    with pytest.raises(ValueError):
        InventoryReport(bad)


def test_non_dict_data():
    with pytest.raises(TypeError):
        SalesReport([("a", 1)])


def test_report_does_not_share_the_callers_dict():
    sales = {"apple": 1}
    report = SalesReport(sales)
    sales["pear"] = 2
    assert "pear" not in report.build()
