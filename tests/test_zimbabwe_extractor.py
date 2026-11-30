from datetime import datetime
from pathlib import Path

from mailingester.models import Email
from mailingester.extractors import ZimbabweExtractor
from tests.factories import Attachment, create_message


def test_extract_pdf_attachments_only():
    ex = ZimbabweExtractor(allowed=[], path_prefix="zw")
    email = Email(
        create_message(
            attachments=[
                Attachment(
                    content=bytes("Content", "utf-8"),
                    filename="Rb02_04-11-26_sharing.pdf",
                    content_type="application/pdf",
                ),
                Attachment(
                    content=bytes("Ignored content", "utf-8"),
                    filename="ignored.docx",
                ),
                Attachment(
                    content=bytes("Extra PDF", "utf-8"),
                    filename="extra.pdf",
                ),
            ],
            dt=datetime(2026, 11, 30),
        )
    )

    items = ex.extract(email)

    assert len(items) == 2
    assert items[0].filename == Path(
        "zw/20261130/rb02-04-11-26-sharing.pdf"
    )
    assert items[0].data == "Content".encode("utf-8")
    assert items[1].filename == Path("zw/20261130/extra.pdf")
    assert items[1].data == "Extra PDF".encode("utf-8")
