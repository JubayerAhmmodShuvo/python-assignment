#!/bin/bash

# CYB810 Assignment PDF Conversion Script (Simple Version)
# This script converts the markdown assignment to PDF format

echo "Converting CYB810 Assignment to PDF..."

# Check if pandoc is installed
if ! command -v pandoc &> /dev/null; then
    echo "Error: pandoc is not installed. Please install pandoc first."
    exit 1
fi

# Check if the markdown file exists
if [ ! -f "CYB810_Assignment_PDF_Export.md" ]; then
    echo "Error: CYB810_Assignment_PDF_Export.md not found!"
    exit 1
fi

# Convert markdown to PDF using basic settings
echo "Converting markdown to PDF..."
pandoc \
    --pdf-engine=wkhtmltopdf \
    --variable geometry:margin=1in \
    --variable fontsize=11pt \
    --toc \
    --number-sections \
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
    echo "❌ PDF conversion failed! Trying alternative method..."
    
    # Try converting to HTML first, then to PDF
    echo "Converting to HTML first..."
    pandoc \
        --to=html \
        --standalone \
        --css=style.css \
        -o "CYB810_Lab_Activity_Week4_Assignment.html" \
        "CYB810_Assignment_PDF_Export.md"
    
    if [ $? -eq 0 ]; then
        echo "✅ HTML conversion successful!"
        echo "📄 HTML file: CYB810_Lab_Activity_Week4_Assignment.html"
        echo ""
        echo "You can now:"
        echo "1. Open the HTML file in a web browser"
        echo "2. Print to PDF using browser's print function"
        echo "3. Or use online HTML to PDF converters"
    else
        echo "❌ HTML conversion also failed!"
        exit 1
    fi
fi

echo ""
echo "🎉 Assignment document is ready!"
echo ""
echo "Next steps:"
echo "1. Review the generated file"
echo "2. Add your name and student ID to the document"
echo "3. Include screenshots of terminal outputs and visualizations"
echo "4. Submit the document along with your Python files and generated images" 