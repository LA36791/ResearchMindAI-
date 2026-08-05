def test_pdf_files_exist():
    import os

    source_path = "data/sources"

    assert os.path.exists(source_path)

    files = os.listdir(source_path)

    pdf_files = [
        file for file in files
        if file.endswith(".pdf")
    ]

    assert len(pdf_files) > 0