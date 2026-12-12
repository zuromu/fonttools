import pytest

from fontTools.misc.testTools import getXML, parseXML
from fontTools.ttLib.tables.T_S_I_V_ import table_T_S_I_V_


def toXML(table):
    return "\n".join(getXML(table.toXML))


def test_toXML_non_ascii():
    table = table_T_S_I_V_()
    table.data = "SOURCE aßé".encode("utf-8")

    assert "SOURCE aßé" in toXML(table)


@pytest.mark.parametrize(
    "text",
    ["SOURCE abc", "SOURCE aßé", "line one\rline two"],
    ids=["ascii", "non-ascii", "multi-line"],
)
def test_toXML_fromXML_roundtrip(text):
    table = table_T_S_I_V_()
    table.data = text.encode("utf-8")

    newTable = table_T_S_I_V_()
    for name, attrs, content in parseXML(toXML(table)):
        newTable.fromXML(name, attrs, content, None)

    assert newTable.data == table.data
