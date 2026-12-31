from io import StringIO
import json

import pytest

from studylog.cli import main
from studylog.core import summarize


@pytest.fixture
def records():
    return "subject,minutes\n B ,15\nA,40\nB,25\nپایتون,۳۰\n"


def test_sum_before_filter_and_ties(records):
    assert summarize(StringIO(records), 40) == [("A", 40), ("B", 40)]
    assert summarize(StringIO(records), 41) == []


@pytest.mark.parametrize("row", ["A,0", "A,-1", "A,x", " ,20", "A,3,4", "A", "A,0.2"])
def test_bad_row(row):
    with pytest.raises(ValueError, match="2"):
        summarize(StringIO("subject,minutes\n" + row))


def test_header():
    with pytest.raises(ValueError):
        summarize(StringIO("wrong,columns\n"))
    assert summarize(StringIO("subject,minutes\n")) == []


def test_json(tmp_path, capsys, records):
    path = tmp_path / "sample.csv"
    path.write_text(records, encoding="utf-8-sig")
    assert main([str(path), "--json"]) == 0
    output = capsys.readouterr()
    assert json.loads(output.out)[-1] == {"subject": "پایتون", "minutes": 30}
    assert not output.err


def test_missing(tmp_path, capsys):
    assert main([str(tmp_path / "missing.csv")]) == 1
    output = capsys.readouterr()
    assert output.err and not output.out


def test_invalid_minimum():
    with pytest.raises(SystemExit) as exc:
        main(["input.csv", "--minimum", "-1"])
    assert exc.value.code == 2
