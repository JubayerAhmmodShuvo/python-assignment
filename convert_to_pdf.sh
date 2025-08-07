#!/bin/bash

# CYB810 Assignment PDF Conversion Script
# This script converts the markdown assignment to PDF format

echo "Converting CYB810 Assignment to PDF..."

# Check if pandoc is installed
if ! command -v pandoc &> /dev/null; then
    echo "Error: pandoc is not installed. Please install pandoc first."
    echo "Installation instructions:"
    echo "  - macOS: brew install pandoc"
    echo "  - Ubuntu/Debian: sudo apt-get install pandoc"
    echo "  - Windows: Download from https://pandoc.org/installing.html"
    exit 1
fi

# Check if the markdown file exists
if [ ! -f "CYB810_Assignment_PDF_Export.md" ]; then
    echo "Error: CYB810_Assignment_PDF_Export.md not found!"
    exit 1
fi

# Convert markdown to PDF
echo "Converting markdown to PDF..."
pandoc \
    --pdf-engine=xelatex \
    --variable geometry:margin=1in \
    --variable fontsize=11pt \
    --variable mainfont="Times New Roman" \
    --variable monofont="Courier New" \
    --variable colorlinks=true \
    --variable linkcolor=blue \
    --variable urlcolor=blue \
    --variable toccolor=gray \
    --toc \
    --number-sections \
    --highlight-style=tango \
    -o "CYB810_Lab_Activity_Week4_Assignment.pdf" \
    "CYB810_Assignment_PDF_Export.md"

# Check if conversion was successful
if [ $? -eq 0 ]; then
    echo "✅ PDF conversion successful!"
    echo "📄 Output file: CYB810_Lab_Activity_Week4_Assignment.pdf"
    echo ""
    echo "File details:"
    ls -lh "CYB810_Lab_Activity_Week4_Assignment.pdf"
else
    echo "❌ PDF conversion failed!"
    exit 1
fi

echo ""
echo "🎉 Assignment PDF is ready for submission!"
echo ""
echo "Next steps:"
echo "1. Review the PDF file"
echo "2. Add your name and student ID to the document"
echo "3. Include screenshots of terminal outputs and visualizations"
echo "4. Submit the PDF along with your Python files and generated images" 