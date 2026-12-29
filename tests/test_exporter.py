"""
Tests for core/exporter.py
"""

import io
from unittest.mock import patch

import pytest
from PIL import Image

from core.exporter import export_jpg, export_pdf


def _sample_strip(size=(424, 900)) -> Image.Image:
    return Image.new("RGB", size, (240, 230, 220))


class TestExportJpg:
    def test_returns_bytes(self):
        result = export_jpg(_sample_strip())
        assert isinstance(result, bytes)

    def test_valid_jpeg(self):
        result = export_jpg(_sample_strip())
        # JPEG magic bytes
        assert result[:3] == b"\xff\xd8\xff"

    def test_decodable(self):
        result = export_jpg(_sample_strip())
        img = Image.open(io.BytesIO(result))
        assert img.width > 0

    def test_higher_quality_larger_file(self):
        strip = _sample_strip()
        low_q  = export_jpg(strip, quality=30)
        high_q = export_jpg(strip, quality=95)
        assert len(high_q) >= len(low_q)


class TestExportPdf:
    def test_returns_bytes(self):
        result = export_pdf(_sample_strip())
        assert isinstance(result, bytes)

    def test_pdf_header(self):
        result = export_pdf(_sample_strip())
        assert result.startswith(b"%PDF-")

    def test_non_empty(self):
        result = export_pdf(_sample_strip())
        assert len(result) > 500     # even a minimal PDF has overhead

    @pytest.mark.parametrize("size", [(424, 900), (2000, 400)])
    def test_fallback_xref_points_to_each_object(self, size):
        with patch("core.exporter._export_pdf_reportlab", side_effect=ImportError):
            pdf = export_pdf(_sample_strip(size))

        start = int(pdf.rsplit(b"startxref\n", 1)[1].splitlines()[0])
        table, trailer = pdf[start:].split(b"trailer\n", 1)
        marker, subsection, *entries = table.splitlines(keepends=True)
        assert marker == b"xref\n"
        assert subsection == b"0 6\n"
        assert b"/Size 6 " in trailer
        assert len(entries) == 6
        assert entries[0] == b"0000000000 65535 f \n"
        for number, entry in enumerate(entries[1:], start=1):
            assert len(entry) == 20
            offset, generation, status = entry.split()
            assert (generation, status) == (b"00000", b"n")
            assert pdf.startswith(f"{number} 0 obj\n".encode(), int(offset))

    def test_small_strip(self):
        small = Image.new("RGB", (50, 100), (255, 255, 255))
        result = export_pdf(small)
        assert result.startswith(b"%PDF-")

    def test_wide_strip(self):
        wide = Image.new("RGB", (2000, 400), (200, 200, 200))
        result = export_pdf(wide)
        assert result.startswith(b"%PDF-")
