#!/usr/bin/env python3
"""Join PDFs in the order given, for example a cover letter and then a resume.

usage: python3 merge_pdfs.py output.pdf first.pdf second.pdf [...]

Needs pypdf (pip install pypdf) or pymupdf.
"""
import sys


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    output, inputs = sys.argv[1], sys.argv[2:]
    if output in inputs:
        sys.exit("The output file can't also be an input.")
    try:
        from pypdf import PdfWriter
    except ImportError:
        try:
            import pymupdf
        except ImportError:
            sys.exit("Install pypdf first: pip install pypdf")
        merged = pymupdf.open()
        for path in inputs:
            with pymupdf.open(path) as part:
                merged.insert_pdf(part)
        pages = len(merged)
        merged.save(output)
    else:
        merged = PdfWriter()
        for path in inputs:
            merged.append(path)
        pages = len(merged.pages)
        merged.write(output)
    print("%s pages: %d" % (output, pages))


if __name__ == "__main__":
    main()
