from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest
from docx import Document
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

SRC_ROOT = Path(__file__).resolve().parent.parent
FIX_SCRIPT = SRC_ROOT / "skills" / "_property_drafting_base" / "fix_docx_tables.py"


def _load_fix_module():
    spec = importlib.util.spec_from_file_location("fix_docx_tables", FIX_SCRIPT)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_usable_width_matches_reference_docx():
    mod = _load_fix_module()
    assert mod.USABLE_WIDTH_CM == pytest.approx(16.0)


def test_fix_docx_file_applies_dynamic_width_and_12pt_header(tmp_path: Path):
    mod = _load_fix_module()

    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.left_margin = Cm(2.5)
    sec.right_margin = Cm(2.5)

    t5 = doc.add_table(rows=2, cols=5)
    for col, label in enumerate(["Sr.No", "Annx", "Particulars", "Date", "Pgs"]):
        t5.cell(0, col).text = label

    in_path = tmp_path / "sample.docx"
    doc.save(str(in_path))

    count = mod.fix_docx_file(in_path)
    assert count == 1

    fixed = Document(str(in_path))
    tbl = fixed.tables[0]
    tbl_grid = tbl._tbl.find(qn("w:tblGrid"))
    assert tbl_grid is not None
    grid_widths = [int(el.get(qn("w:w"))) for el in tbl_grid.findall(qn("w:gridCol"))]
    assert len(grid_widths) == 5
    assert sum(grid_widths) == pytest.approx(16.0 * 567, abs=10)

    for cell in tbl.rows[0].cells:
        for para in cell.paragraphs:
            for run in para.runs:
                assert run.bold is True
                assert run.font.size == Pt(12)


def test_get_usable_width_cm_custom_margins():
    mod = _load_fix_module()
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.left_margin = Cm(2.0)
    sec.right_margin = Cm(2.0)
    assert mod.get_usable_width_cm(doc) == pytest.approx(17.0, abs=1e-3)  # EMU rounding
