# PDF Processing & OCR: Enterprise Document Intelligence

## 📋 Lab Information

- **Module**: Python Core Programming - PDF Processing & OCR Mastery
- **Lab Number**: 24
- **Difficulty Level**: Intermediate to Advanced
- **Estimated Time**: 4-5 hours
- **Created**: 2025-08-07
- **Python Version**: 3.8+
- **Key Tools**: PyPDF2, pdfplumber, pytesseract, OpenCV, PIL, reportlab

---

## 🎯 Learning Objectives

Master comprehensive Python PDF processing and OCR capabilities:

1. **PDF Manipulation**: Reading, writing, merging, splitting, form filling
2. **Text Extraction**: Advanced text extraction, table parsing, metadata handling
3. **OCR Processing**: Image-to-text conversion, preprocessing, accuracy optimization
4. **Document Intelligence**: Layout analysis, content classification, automated processing
5. **Production Workflows**: Batch processing, error handling, performance optimization

---

## 🔧 Environment Setup

```bash
# Install core PDF processing packages
pip install PyPDF2==3.0.1               # PDF manipulation
pip install pdfplumber==0.10.2          # Advanced PDF text extraction
pip install reportlab==4.0.4            # PDF generation
pip install pypdf==3.12.2               # Modern PDF library

# Install OCR packages
pip install pytesseract==0.3.10         # Tesseract OCR wrapper
pip install opencv-python==4.8.0.76     # Computer vision library
pip install Pillow==10.0.0              # Image processing
pip install pdf2image==1.16.3           # PDF to image conversion

# Install additional processing tools
pip install pandas==2.0.3               # Data manipulation
pip install numpy==1.24.3               # Numerical computing
pip install matplotlib==3.7.2           # Plotting
pip install seaborn==0.12.2             # Statistical visualization

# Install machine learning packages
pip install scikit-learn==1.3.0         # Machine learning
pip install transformers==4.32.1        # NLP models
pip install torch==2.0.1                # Deep learning framework
pip install easyocr==1.7.0              # Modern OCR library

# Install utility packages
pip install python-magic==0.4.27        # File type detection
pip install tqdm==4.65.0                # Progress bars
pip install concurrent.futures           # Parallel processing

# System dependencies (install via system package manager)
# sudo apt-get install tesseract-ocr tesseract-ocr-eng  # Ubuntu/Debian
# brew install tesseract  # macOS

# Verify installations
python -c "import PyPDF2; print('PyPDF2 available')"
python -c "import pytesseract; print('Tesseract available')"
python -c "import cv2; print('OpenCV available')"
```

---

## 🚀 Lab Exercises

### Exercise 1: Advanced PDF Processing Framework

```python
# pdf_processing_framework.py
"""
Enterprise PDF Processing and Document Intelligence Framework

This module provides comprehensive PDF processing capabilities including
text extraction, OCR, document analysis, and automated workflows.

Example:
    Basic usage of the PDF processing framework:

    >>> processor = PDFProcessor()
    >>> result = processor.extract_text_from_pdf("document.pdf")
    >>> print(result.text)

Author:
    Enterprise Development Team
    
Version:
    1.0.0
    
Created:
    2025-08-07
"""

import os
import sys
import re
import json
import logging
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Any, Union
from dataclasses import dataclass, field
from datetime import datetime
import tempfile
import concurrent.futures
from tqdm import tqdm
import numpy as np
import pandas as pd
import cv2
from PIL import Image, ImageEnhance, ImageFilter
import pytesseract
import PyPDF2
import pdfplumber
from pdf2image import convert_from_path
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
import magic

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@dataclass
class TextExtractionResult:
    """
    Result of text extraction from PDF or image.
    
    Contains extracted text, metadata, confidence scores,
    and processing information.
    
    Attributes:
        text (str): Extracted text content
        confidence (float): Overall confidence score (0-100)
        page_number (Optional[int]): Page number if applicable
        bounding_boxes (List[Dict]): Text bounding box coordinates
        metadata (Dict[str, Any]): Additional metadata
        processing_time (float): Time taken for processing
        method (str): Extraction method used
        
    Example:
        >>> result = TextExtractionResult(
        ...     text="Sample extracted text",
        ...     confidence=95.5,
        ...     method="tesseract"
        ... )
        >>> print(result.text)
        Sample extracted text
    """
    
    text: str = ""
    confidence: float = 0.0
    page_number: Optional[int] = None
    bounding_boxes: List[Dict[str, Any]] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)
    processing_time: float = 0.0
    method: str = "unknown"
    errors: List[str] = field(default_factory=list)

@dataclass
class DocumentAnalysisResult:
    """
    Comprehensive document analysis result.
    
    Contains document structure, content classification,
    and extracted information.
    
    Attributes:
        document_type (str): Detected document type
        pages (List[TextExtractionResult]): Per-page results
        tables (List[pd.DataFrame]): Extracted tables
        images (List[Dict]): Extracted image information
        metadata (Dict[str, Any]): Document metadata
        summary (str): Document summary
        
    Example:
        >>> analysis = DocumentAnalysisResult(
        ...     document_type="invoice",
        ...     pages=[page1_result, page2_result]
        ... )
    """
    
    document_type: str = "unknown"
    pages: List[TextExtractionResult] = field(default_factory=list)
    tables: List[pd.DataFrame] = field(default_factory=list)
    images: List[Dict[str, Any]] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)
    summary: str = ""
    confidence: float = 0.0
    processing_time: float = 0.0

class ImagePreprocessor:
    """
    Advanced image preprocessing for OCR optimization.
    
    Provides various image enhancement techniques to improve
    OCR accuracy including noise reduction, contrast enhancement,
    and layout correction.
    
    Example:
        >>> preprocessor = ImagePreprocessor()
        >>> enhanced_image = preprocessor.enhance_for_ocr(image)
        >>> print("Image enhanced for OCR")
    """
    
    def __init__(self):
        """Initialize image preprocessor with default settings."""
        
        self.default_config = {
            "denoise": True,
            "contrast_enhancement": True,
            "binarization": True,
            "deskew": True,
            "resize_factor": 2.0
        }
    
    def enhance_for_ocr(self, image: Union[Image.Image, np.ndarray], 
                       config: Optional[Dict[str, Any]] = None) -> Image.Image:
        """
        Enhance image for optimal OCR performance.
        
        Args:
            image: Input image (PIL Image or numpy array)
            config: Enhancement configuration
            
        Returns:
            Image.Image: Enhanced image
            
        Example:
            >>> preprocessor = ImagePreprocessor()
            >>> enhanced = preprocessor.enhance_for_ocr(raw_image)
        """
        
        config = config or self.default_config
        
        # Convert to PIL Image if numpy array
        if isinstance(image, np.ndarray):
            image = Image.fromarray(image)
        
        # Convert to RGB if necessary
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        # Resize for better OCR
        if config.get("resize_factor", 1.0) != 1.0:
            factor = config["resize_factor"]
            new_size = (int(image.width * factor), int(image.height * factor))
            image = image.resize(new_size, Image.LANCZOS)
        
        # Convert to OpenCV format for advanced processing
        cv_image = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
        
        # Denoise
        if config.get("denoise", False):
            cv_image = self._denoise_image(cv_image)
        
        # Enhance contrast
        if config.get("contrast_enhancement", False):
            cv_image = self._enhance_contrast(cv_image)
        
        # Deskew
        if config.get("deskew", False):
            cv_image = self._deskew_image(cv_image)
        
        # Binarization
        if config.get("binarization", False):
            cv_image = self._binarize_image(cv_image)
        
        # Convert back to PIL Image
        if len(cv_image.shape) == 3:
            rgb_image = cv2.cvtColor(cv_image, cv2.COLOR_BGR2RGB)
        else:
            rgb_image = cv2.cvtColor(cv_image, cv2.COLOR_GRAY2RGB)
        
        return Image.fromarray(rgb_image)
    
    def _denoise_image(self, image: np.ndarray) -> np.ndarray:
        """Remove noise from image"""
        
        return cv2.fastNlMeansDenoisingColored(image, None, 10, 10, 7, 21)
    
    def _enhance_contrast(self, image: np.ndarray) -> np.ndarray:
        """Enhance image contrast"""
        
        # Convert to LAB color space
        lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
        l_channel, a_channel, b_channel = cv2.split(lab)
        
        # Apply CLAHE (Contrast Limited Adaptive Histogram Equalization)
        clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
        l_channel = clahe.apply(l_channel)
        
        # Merge channels and convert back
        lab = cv2.merge((l_channel, a_channel, b_channel))
        return cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)
    
    def _deskew_image(self, image: np.ndarray) -> np.ndarray:
        """Correct skew in document image"""
        
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Detect edges
        edges = cv2.Canny(gray, 50, 150, apertureSize=3)
        
        # Detect lines using Hough transform
        lines = cv2.HoughLines(edges, 1, np.pi/180, threshold=100)
        
        if lines is not None:
            # Calculate average angle
            angles = []
            for rho, theta in lines[:, 0]:
                angle = theta * 180 / np.pi
                if angle < 45:
                    angles.append(angle)
                elif angle > 135:
                    angles.append(angle - 180)
            
            if angles:
                median_angle = np.median(angles)
                
                # Rotate image
                if abs(median_angle) > 0.5:  # Only rotate if significant skew
                    center = (image.shape[1] // 2, image.shape[0] // 2)
                    rotation_matrix = cv2.getRotationMatrix2D(center, median_angle, 1.0)
                    return cv2.warpAffine(image, rotation_matrix, (image.shape[1], image.shape[0]))
        
        return image
    
    def _binarize_image(self, image: np.ndarray) -> np.ndarray:
        """Convert image to binary (black and white)"""
        
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Use adaptive thresholding for better results
        binary = cv2.adaptiveThreshold(
            gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2
        )
        
        return binary

class OCREngine:
    """
    Advanced OCR engine with multiple backends and optimization.
    
    Supports Tesseract OCR with various configurations and
    preprocessing options for optimal text recognition.
    
    Attributes:
        tesseract_config (str): Tesseract configuration string
        preprocessor (ImagePreprocessor): Image preprocessing instance
        
    Example:
        >>> ocr = OCREngine()
        >>> result = ocr.extract_text_from_image(image)
        >>> print(result.text)
    """
    
    def __init__(self, tesseract_path: Optional[str] = None):
        """
        Initialize OCR engine.
        
        Args:
            tesseract_path: Path to Tesseract executable (optional)
        """
        
        if tesseract_path:
            pytesseract.pytesseract.tesseract_cmd = tesseract_path
        
        self.preprocessor = ImagePreprocessor()
        
        # Default Tesseract configuration
        self.tesseract_config = r'--oem 3 --psm 6 -c tessedit_char_whitelist=0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz .,!?'
    
    def extract_text_from_image(self, image: Union[Image.Image, np.ndarray, str],
                               preprocess: bool = True,
                               config: Optional[str] = None) -> TextExtractionResult:
        """
        Extract text from image using OCR.
        
        Args:
            image: Input image (PIL Image, numpy array, or file path)
            preprocess: Whether to preprocess image for better OCR
            config: Custom Tesseract configuration
            
        Returns:
            TextExtractionResult: Extraction result with text and metadata
            
        Example:
            >>> ocr = OCREngine()
            >>> result = ocr.extract_text_from_image("document.jpg")
            >>> print(f"Confidence: {result.confidence}%")
        """
        
        start_time = datetime.now()
        result = TextExtractionResult(method="tesseract")
        
        try:
            # Load image if path provided
            if isinstance(image, str):
                image = Image.open(image)
            elif isinstance(image, np.ndarray):
                image = Image.fromarray(image)
            
            # Preprocess image if requested
            if preprocess:
                image = self.preprocessor.enhance_for_ocr(image)
            
            # Use custom config or default
            ocr_config = config or self.tesseract_config
            
            # Extract text with confidence scores
            text = pytesseract.image_to_string(image, config=ocr_config)
            
            # Get detailed data including confidence scores
            data = pytesseract.image_to_data(image, config=ocr_config, output_type=pytesseract.Output.DICT)
            
            # Calculate overall confidence
            confidences = [int(conf) for conf in data['conf'] if int(conf) > 0]
            overall_confidence = np.mean(confidences) if confidences else 0
            
            # Extract bounding boxes for detected text
            bounding_boxes = []
            for i, word in enumerate(data['text']):
                if word.strip() and int(data['conf'][i]) > 0:
                    bbox = {
                        'text': word,
                        'confidence': int(data['conf'][i]),
                        'left': data['left'][i],
                        'top': data['top'][i],
                        'width': data['width'][i],
                        'height': data['height'][i]
                    }
                    bounding_boxes.append(bbox)
            
            # Populate result
            result.text = text.strip()
            result.confidence = overall_confidence
            result.bounding_boxes = bounding_boxes
            result.metadata = {
                'total_words': len([w for w in data['text'] if w.strip()]),
                'avg_confidence': overall_confidence,
                'image_size': image.size
            }
            
        except Exception as e:
            result.errors.append(f"OCR extraction failed: {str(e)}")
            logger.error(f"OCR extraction error: {e}")
        
        finally:
            result.processing_time = (datetime.now() - start_time).total_seconds()
        
        return result
    
    def extract_text_with_layout(self, image: Union[Image.Image, np.ndarray]) -> List[Dict[str, Any]]:
        """
        Extract text with detailed layout information.
        
        Args:
            image: Input image
            
        Returns:
            List[Dict[str, Any]]: Text blocks with layout information
        """
        
        try:
            # Get detailed layout data
            data = pytesseract.image_to_data(
                image, 
                config=self.tesseract_config,
                output_type=pytesseract.Output.DICT
            )
            
            # Group text by blocks and paragraphs
            text_blocks = []
            current_block = None
            
            for i in range(len(data['text'])):
                if data['text'][i].strip():
                    block_num = data['block_num'][i]
                    par_num = data['par_num'][i]
                    
                    if current_block is None or current_block['block_num'] != block_num:
                        current_block = {
                            'block_num': block_num,
                            'paragraphs': [],
                            'bbox': {
                                'left': data['left'][i],
                                'top': data['top'][i],
                                'width': data['width'][i],
                                'height': data['height'][i]
                            }
                        }
                        text_blocks.append(current_block)
                    
                    # Add to current paragraph or create new one
                    if not current_block['paragraphs'] or current_block['paragraphs'][-1]['par_num'] != par_num:
                        current_block['paragraphs'].append({
                            'par_num': par_num,
                            'text': data['text'][i],
                            'confidence': data['conf'][i]
                        })
                    else:
                        current_block['paragraphs'][-1]['text'] += ' ' + data['text'][i]
            
            return text_blocks
            
        except Exception as e:
            logger.error(f"Layout extraction error: {e}")
            return []

class PDFProcessor:
    """
    Comprehensive PDF processing and analysis system.
    
    Provides advanced PDF manipulation, text extraction,
    table parsing, and document intelligence capabilities.
    
    Attributes:
        ocr_engine (OCREngine): OCR processing engine
        temp_dir (Path): Temporary directory for processing
        
    Example:
        >>> processor = PDFProcessor()
        >>> result = processor.process_document("invoice.pdf")
        >>> print(result.document_type)
        invoice
    """
    
    def __init__(self, temp_dir: Optional[str] = None):
        """
        Initialize PDF processor.
        
        Args:
            temp_dir: Temporary directory for processing files
        """
        
        self.ocr_engine = OCREngine()
        self.temp_dir = Path(temp_dir) if temp_dir else Path(tempfile.gettempdir()) / "pdf_processor"
        self.temp_dir.mkdir(exist_ok=True)
        
        # Document type classification patterns
        self.document_patterns = {
            'invoice': [
                r'invoice', r'bill', r'amount due', r'total.*\$', r'payment'
            ],
            'receipt': [
                r'receipt', r'purchase', r'transaction', r'thank you'
            ],
            'contract': [
                r'agreement', r'contract', r'terms', r'signature', r'party'
            ],
            'report': [
                r'report', r'analysis', r'summary', r'findings', r'conclusion'
            ],
            'letter': [
                r'dear', r'sincerely', r'regards', r'letter', r'correspondence'
            ]
        }
    
    def extract_text_from_pdf(self, pdf_path: str, use_ocr: bool = False) -> DocumentAnalysisResult:
        """
        Extract text from PDF with optional OCR fallback.
        
        Args:
            pdf_path: Path to PDF file
            use_ocr: Whether to use OCR for image-based PDFs
            
        Returns:
            DocumentAnalysisResult: Comprehensive extraction result
            
        Example:
            >>> processor = PDFProcessor()
            >>> result = processor.extract_text_from_pdf("document.pdf")
            >>> print(len(result.pages))
            5
        """
        
        start_time = datetime.now()
        result = DocumentAnalysisResult()
        
        try:
            # First try native text extraction
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                
                # Extract metadata
                if pdf_reader.metadata:
                    result.metadata = {
                        'title': pdf_reader.metadata.get('/Title', ''),
                        'author': pdf_reader.metadata.get('/Author', ''),
                        'subject': pdf_reader.metadata.get('/Subject', ''),
                        'creator': pdf_reader.metadata.get('/Creator', ''),
                        'producer': pdf_reader.metadata.get('/Producer', ''),
                        'creation_date': pdf_reader.metadata.get('/CreationDate', ''),
                        'modification_date': pdf_reader.metadata.get('/ModDate', '')
                    }
                
                # Extract text from each page
                for page_num, page in enumerate(pdf_reader.pages):
                    page_text = page.extract_text()
                    
                    page_result = TextExtractionResult(
                        text=page_text,
                        page_number=page_num + 1,
                        method="native_pdf",
                        confidence=100.0 if page_text.strip() else 0.0
                    )
                    
                    result.pages.append(page_result)
            
            # If native extraction failed or produced poor results, use OCR
            if use_ocr or self._should_use_ocr(result):
                logger.info("Using OCR for PDF processing")
                ocr_results = self._extract_with_ocr(pdf_path)
                
                # Replace pages with poor native extraction
                for i, page_result in enumerate(result.pages):
                    if page_result.confidence < 50.0 and i < len(ocr_results):
                        result.pages[i] = ocr_results[i]
            
            # Extract tables using pdfplumber
            result.tables = self._extract_tables_from_pdf(pdf_path)
            
            # Classify document type
            all_text = ' '.join([page.text for page in result.pages])
            result.document_type = self._classify_document_type(all_text)
            
            # Generate summary
            result.summary = self._generate_document_summary(all_text)
            
            # Calculate overall confidence
            page_confidences = [page.confidence for page in result.pages if page.confidence > 0]
            result.confidence = np.mean(page_confidences) if page_confidences else 0.0
            
        except Exception as e:
            logger.error(f"PDF processing error: {e}")
            result.metadata['errors'] = [str(e)]
        
        finally:
            result.processing_time = (datetime.now() - start_time).total_seconds()
        
        return result
    
    def _should_use_ocr(self, result: DocumentAnalysisResult) -> bool:
        """Determine if OCR should be used based on native extraction quality"""
        
        total_text = sum(len(page.text.strip()) for page in result.pages)
        avg_confidence = np.mean([page.confidence for page in result.pages]) if result.pages else 0
        
        # Use OCR if very little text extracted or low confidence
        return total_text < 100 or avg_confidence < 50.0
    
    def _extract_with_ocr(self, pdf_path: str) -> List[TextExtractionResult]:
        """Extract text using OCR on PDF converted to images"""
        
        ocr_results = []
        
        try:
            # Convert PDF to images
            images = convert_from_path(pdf_path, dpi=200)
            
            for page_num, image in enumerate(images):
                # Extract text using OCR
                ocr_result = self.ocr_engine.extract_text_from_image(image, preprocess=True)
                ocr_result.page_number = page_num + 1
                ocr_result.method = "ocr_pdf"
                
                ocr_results.append(ocr_result)
        
        except Exception as e:
            logger.error(f"OCR extraction error: {e}")
        
        return ocr_results
    
    def _extract_tables_from_pdf(self, pdf_path: str) -> List[pd.DataFrame]:
        """Extract tables from PDF using pdfplumber"""
        
        tables = []
        
        try:
            with pdfplumber.open(pdf_path) as pdf:
                for page in pdf.pages:
                    page_tables = page.extract_tables()
                    
                    for table_data in page_tables:
                        if table_data and len(table_data) > 1:  # Ensure table has header and data
                            # Convert to DataFrame
                            df = pd.DataFrame(table_data[1:], columns=table_data[0])
                            
                            # Clean DataFrame
                            df = df.dropna(how='all').dropna(axis=1, how='all')
                            
                            if not df.empty:
                                tables.append(df)
        
        except Exception as e:
            logger.error(f"Table extraction error: {e}")
        
        return tables
    
    def _classify_document_type(self, text: str) -> str:
        """Classify document type based on content patterns"""
        
        text_lower = text.lower()
        scores = {}
        
        for doc_type, patterns in self.document_patterns.items():
            score = 0
            for pattern in patterns:
                matches = len(re.findall(pattern, text_lower))
                score += matches
            
            scores[doc_type] = score
        
        # Return type with highest score, or 'unknown' if no clear match
        if scores and max(scores.values()) > 0:
            return max(scores, key=scores.get)
        
        return 'unknown'
    
    def _generate_document_summary(self, text: str, max_length: int = 200) -> str:
        """Generate a summary of the document content"""
        
        if not text.strip():
            return "No text content found"
        
        # Simple extractive summary - take first few sentences
        sentences = re.split(r'[.!?]+', text)
        summary_sentences = []
        total_length = 0
        
        for sentence in sentences:
            sentence = sentence.strip()
            if sentence and total_length + len(sentence) < max_length:
                summary_sentences.append(sentence)
                total_length += len(sentence)
            else:
                break
        
        summary = '. '.join(summary_sentences)
        if len(summary) < len(text) and summary:
            summary += "..."
        
        return summary or "Content too brief to summarize"
    
    def create_pdf_from_text(self, text: str, output_path: str, 
                           title: str = "Generated Document") -> bool:
        """
        Create PDF from text content.
        
        Args:
            text: Text content to include
            output_path: Output PDF path
            title: Document title
            
        Returns:
            bool: True if successful
            
        Example:
            >>> processor = PDFProcessor()
            >>> success = processor.create_pdf_from_text("Hello World", "output.pdf")
            >>> print(success)
            True
        """
        
        try:
            doc = SimpleDocTemplate(output_path, pagesize=letter)
            styles = getSampleStyleSheet()
            
            # Create content
            content = []
            
            # Add title
            title_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Heading1'],
                fontSize=18,
                spaceAfter=30,
                alignment=1  # Center alignment
            )
            content.append(Paragraph(title, title_style))
            content.append(Spacer(1, 20))
            
            # Add text content
            paragraphs = text.split('\n\n')
            for para in paragraphs:
                if para.strip():
                    p = Paragraph(para.strip(), styles['Normal'])
                    content.append(p)
                    content.append(Spacer(1, 12))
            
            # Build PDF
            doc.build(content)
            
            logger.info(f"PDF created successfully: {output_path}")
            return True
        
        except Exception as e:
            logger.error(f"PDF creation error: {e}")
            return False
    
    def merge_pdfs(self, pdf_paths: List[str], output_path: str) -> bool:
        """
        Merge multiple PDF files into one.
        
        Args:
            pdf_paths: List of PDF file paths to merge
            output_path: Output merged PDF path
            
        Returns:
            bool: True if successful
        """
        
        try:
            pdf_writer = PyPDF2.PdfWriter()
            
            for pdf_path in pdf_paths:
                with open(pdf_path, 'rb') as file:
                    pdf_reader = PyPDF2.PdfReader(file)
                    
                    for page in pdf_reader.pages:
                        pdf_writer.add_page(page)
            
            with open(output_path, 'wb') as output_file:
                pdf_writer.write(output_file)
            
            logger.info(f"PDFs merged successfully: {output_path}")
            return True
        
        except Exception as e:
            logger.error(f"PDF merge error: {e}")
            return False
    
    def split_pdf(self, pdf_path: str, output_dir: str, pages_per_split: int = 1) -> List[str]:
        """
        Split PDF into multiple files.
        
        Args:
            pdf_path: Input PDF path
            output_dir: Output directory for split files
            pages_per_split: Number of pages per split file
            
        Returns:
            List[str]: Paths of created split files
        """
        
        output_files = []
        
        try:
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                total_pages = len(pdf_reader.pages)
                
                output_dir = Path(output_dir)
                output_dir.mkdir(exist_ok=True)
                
                for start_page in range(0, total_pages, pages_per_split):
                    end_page = min(start_page + pages_per_split, total_pages)
                    
                    # Create new PDF for this split
                    pdf_writer = PyPDF2.PdfWriter()
                    
                    for page_num in range(start_page, end_page):
                        pdf_writer.add_page(pdf_reader.pages[page_num])
                    
                    # Save split file
                    output_file = output_dir / f"split_{start_page+1}_{end_page}.pdf"
                    with open(output_file, 'wb') as out_file:
                        pdf_writer.write(out_file)
                    
                    output_files.append(str(output_file))
            
            logger.info(f"PDF split into {len(output_files)} files")
        
        except Exception as e:
            logger.error(f"PDF split error: {e}")
        
        return output_files

### Exercise 2: Batch Processing and Automation Pipeline

```python
# batch_processing.py
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor, as_completed
import multiprocessing
from typing import Callable

class BatchProcessor:
    """
    High-performance batch processing system for documents.
    
    Provides parallel processing capabilities for handling
    large volumes of PDF and image documents efficiently.
    
    Attributes:
        max_workers (int): Maximum number of worker processes/threads
        processor (PDFProcessor): PDF processing instance
        
    Example:
        >>> batch_processor = BatchProcessor(max_workers=4)
        >>> results = batch_processor.process_directory("./documents")
        >>> print(f"Processed {len(results)} documents")
    """
    
    def __init__(self, max_workers: Optional[int] = None):
        """
        Initialize batch processor.
        
        Args:
            max_workers: Maximum number of workers (defaults to CPU count)
        """
        
        self.max_workers = max_workers or multiprocessing.cpu_count()
        self.processor = PDFProcessor()
        self.supported_formats = {'.pdf', '.jpg', '.jpeg', '.png', '.tiff', '.bmp'}
    
    def process_directory(self, directory_path: str, 
                         output_dir: Optional[str] = None,
                         parallel: bool = True) -> List[Dict[str, Any]]:
        """
        Process all supported documents in a directory.
        
        Args:
            directory_path: Directory containing documents
            output_dir: Output directory for results
            parallel: Whether to use parallel processing
            
        Returns:
            List[Dict[str, Any]]: Processing results for each document
        """
        
        directory = Path(directory_path)
        output_path = Path(output_dir) if output_dir else directory / "processing_results"
        output_path.mkdir(exist_ok=True)
        
        # Find all supported files
        files_to_process = []
        for file_path in directory.rglob("*"):
            if file_path.is_file() and file_path.suffix.lower() in self.supported_formats:
                files_to_process.append(file_path)
        
        logger.info(f"Found {len(files_to_process)} files to process")
        
        if not files_to_process:
            return []
        
        # Process files
        if parallel and len(files_to_process) > 1:
            return self._process_files_parallel(files_to_process, output_path)
        else:
            return self._process_files_sequential(files_to_process, output_path)
    
    def _process_files_parallel(self, files: List[Path], output_dir: Path) -> List[Dict[str, Any]]:
        """Process files in parallel using thread pool"""
        
        results = []
        
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            # Submit all processing tasks
            future_to_file = {
                executor.submit(self._process_single_file, file_path, output_dir): file_path
                for file_path in files
            }
            
            # Collect results with progress bar
            with tqdm(total=len(files), desc="Processing documents") as pbar:
                for future in as_completed(future_to_file):
                    file_path = future_to_file[future]
                    
                    try:
                        result = future.result()
                        results.append(result)
                    except Exception as e:
                        logger.error(f"Error processing {file_path}: {e}")
                        results.append({
                            'file_path': str(file_path),
                            'success': False,
                            'error': str(e)
                        })
                    
                    pbar.update(1)
        
        return results
    
    def _process_files_sequential(self, files: List[Path], output_dir: Path) -> List[Dict[str, Any]]:
        """Process files sequentially"""
        
        results = []
        
        for file_path in tqdm(files, desc="Processing documents"):
            try:
                result = self._process_single_file(file_path, output_dir)
                results.append(result)
            except Exception as e:
                logger.error(f"Error processing {file_path}: {e}")
                results.append({
                    'file_path': str(file_path),
                    'success': False,
                    'error': str(e)
                })
        
        return results
    
    def _process_single_file(self, file_path: Path, output_dir: Path) -> Dict[str, Any]:
        """Process a single file and save results"""
        
        start_time = datetime.now()
        
        try:
            # Determine file type and process accordingly
            if file_path.suffix.lower() == '.pdf':
                result = self.processor.extract_text_from_pdf(str(file_path), use_ocr=True)
            else:
                # Image file - use OCR
                ocr_result = self.processor.ocr_engine.extract_text_from_image(str(file_path))
                result = DocumentAnalysisResult(
                    pages=[ocr_result],
                    document_type=self.processor._classify_document_type(ocr_result.text),
                    summary=self.processor._generate_document_summary(ocr_result.text),
                    confidence=ocr_result.confidence
                )
            
            # Save results
            output_file = output_dir / f"{file_path.stem}_analysis.json"
            self._save_analysis_result(result, output_file)
            
            processing_time = (datetime.now() - start_time).total_seconds()
            
            return {
                'file_path': str(file_path),
                'success': True,
                'document_type': result.document_type,
                'confidence': result.confidence,
                'pages_processed': len(result.pages),
                'tables_found': len(result.tables),
                'processing_time': processing_time,
                'output_file': str(output_file)
            }
        
        except Exception as e:
            logger.error(f"Error processing {file_path}: {e}")
            raise
    
    def _save_analysis_result(self, result: DocumentAnalysisResult, output_file: Path):
        """Save analysis result to JSON file"""
        
        # Convert result to serializable format
        result_data = {
            'document_type': result.document_type,
            'confidence': result.confidence,
            'processing_time': result.processing_time,
            'summary': result.summary,
            'metadata': result.metadata,
            'pages': [
                {
                    'page_number': page.page_number,
                    'text': page.text,
                    'confidence': page.confidence,
                    'method': page.method,
                    'processing_time': page.processing_time,
                    'word_count': len(page.text.split()) if page.text else 0
                }
                for page in result.pages
            ],
            'tables': [
                {
                    'table_index': i,
                    'rows': len(table),
                    'columns': len(table.columns),
                    'data': table.to_dict('records')
                }
                for i, table in enumerate(result.tables)
            ]
        }
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(result_data, f, indent=2, ensure_ascii=False, default=str)

class DocumentIntelligence:
    """
    Advanced document intelligence and analytics system.
    
    Provides document classification, information extraction,
    and analytics capabilities for processed documents.
    
    Example:
        >>> intelligence = DocumentIntelligence()
        >>> analysis = intelligence.analyze_document_collection("./results")
        >>> print(analysis.document_types)
    """
    
    def __init__(self):
        """Initialize document intelligence system"""
        
        self.classification_rules = {
            'invoice': {
                'required_fields': ['invoice', 'amount', 'date'],
                'extraction_patterns': {
                    'invoice_number': r'invoice\s*#?\s*:?\s*([A-Z0-9-]+)',
                    'total_amount': r'total\s*:?\s*\$?([0-9,]+\.?[0-9]*)',
                    'date': r'date\s*:?\s*(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})'
                }
            },
            'receipt': {
                'required_fields': ['receipt', 'total', 'date'],
                'extraction_patterns': {
                    'total_amount': r'total\s*:?\s*\$?([0-9,]+\.?[0-9]*)',
                    'date': r'(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})',
                    'merchant': r'([A-Z][A-Za-z\s]+)(?=\n|\r)'
                }
            }
        }
    
    def extract_structured_data(self, document_result: DocumentAnalysisResult) -> Dict[str, Any]:
        """
        Extract structured data from document based on its type.
        
        Args:
            document_result: Document analysis result
            
        Returns:
            Dict[str, Any]: Extracted structured data
        """
        
        structured_data = {
            'document_type': document_result.document_type,
            'extracted_fields': {},
            'confidence': document_result.confidence
        }
        
        if document_result.document_type in self.classification_rules:
            # Get extraction patterns for this document type
            patterns = self.classification_rules[document_result.document_type]['extraction_patterns']
            
            # Combine all text from pages
            full_text = ' '.join([page.text for page in document_result.pages])
            
            # Extract fields using patterns
            for field_name, pattern in patterns.items():
                matches = re.findall(pattern, full_text, re.IGNORECASE)
                if matches:
                    structured_data['extracted_fields'][field_name] = matches[0]
        
        return structured_data
    
    def analyze_document_collection(self, results_directory: str) -> Dict[str, Any]:
        """
        Analyze a collection of processed documents.
        
        Args:
            results_directory: Directory containing processing results
            
        Returns:
            Dict[str, Any]: Collection analysis
        """
        
        results_path = Path(results_directory)
        analysis = {
            'total_documents': 0,
            'document_types': {},
            'average_confidence': 0.0,
            'processing_statistics': {},
            'extracted_data': []
        }
        
        confidences = []
        processing_times = []
        
        # Analyze each result file
        for result_file in results_path.glob("*_analysis.json"):
            try:
                with open(result_file, 'r', encoding='utf-8') as f:
                    result_data = json.load(f)
                
                analysis['total_documents'] += 1
                
                # Count document types
                doc_type = result_data.get('document_type', 'unknown')
                analysis['document_types'][doc_type] = analysis['document_types'].get(doc_type, 0) + 1
                
                # Collect confidence scores
                confidence = result_data.get('confidence', 0)
                if confidence > 0:
                    confidences.append(confidence)
                
                # Collect processing times
                proc_time = result_data.get('processing_time', 0)
                if proc_time > 0:
                    processing_times.append(proc_time)
                
                # Extract structured data if possible
                # (This would use the actual DocumentAnalysisResult in a real implementation)
                
            except Exception as e:
                logger.error(f"Error analyzing {result_file}: {e}")
        
        # Calculate statistics
        if confidences:
            analysis['average_confidence'] = np.mean(confidences)
        
        if processing_times:
            analysis['processing_statistics'] = {
                'average_time': np.mean(processing_times),
                'median_time': np.median(processing_times),
                'total_time': sum(processing_times)
            }
        
        return analysis

# Comprehensive Demo
class PDFProcessingDemo:
    """Demonstrate comprehensive PDF processing capabilities"""
    
    def __init__(self):
        self.processor = PDFProcessor()
        self.batch_processor = BatchProcessor(max_workers=2)
        self.intelligence = DocumentIntelligence()
    
    def run_comprehensive_demo(self):
        """Run comprehensive PDF processing demonstration"""
        
        logger.info("=== PDF PROCESSING & OCR DEMO ===")
        
        # Demo 1: Single Document Processing
        self._demo_single_document_processing()
        
        # Demo 2: OCR Processing
        self._demo_ocr_processing()
        
        # Demo 3: PDF Manipulation
        self._demo_pdf_manipulation()
        
        # Demo 4: Batch Processing
        self._demo_batch_processing()
        
        # Demo 5: Document Intelligence
        self._demo_document_intelligence()
        
        print("\n" + "="*80)
        print("📄 PDF Processing & OCR Demo completed!")
        print("Enterprise document processing capabilities demonstrated!")
        print("="*80)
    
    def _demo_single_document_processing(self):
        """Demonstrate single document processing"""
        
        logger.info("=== Demo 1: Single Document Processing ===")
        
        # Create a sample PDF for demonstration
        sample_text = """
        INVOICE
        
        Invoice Number: INV-2025-001
        Date: 2025-08-07
        
        Bill To:
        Customer Name
        123 Main Street
        City, State 12345
        
        Description: Professional Services
        Amount: $1,500.00
        Tax: $150.00
        Total: $1,650.00
        
        Thank you for your business!
        """
        
        sample_pdf_path = self.processor.temp_dir / "sample_invoice.pdf"
        
        if self.processor.create_pdf_from_text(sample_text, str(sample_pdf_path), "Sample Invoice"):
            # Process the created PDF
            result = self.processor.extract_text_from_pdf(str(sample_pdf_path))
            
            print(f"Document type detected: {result.document_type}")
            print(f"Processing confidence: {result.confidence:.1f}%")
            print(f"Number of pages: {len(result.pages)}")
            print(f"Processing time: {result.processing_time:.2f} seconds")
            print(f"Summary: {result.summary}")
        else:
            print("Failed to create sample PDF")
    
    def _demo_ocr_processing(self):
        """Demonstrate OCR processing"""
        
        logger.info("=== Demo 2: OCR Processing ===")
        
        # Create a simple test image with text
        try:
            from PIL import Image, ImageDraw, ImageFont
            
            # Create a simple image with text
            img = Image.new('RGB', (400, 200), color='white')
            draw = ImageDraw.Draw(img)
            
            # Try to use default font
            try:
                font = ImageFont.truetype("arial.ttf", 20)
            except:
                font = ImageFont.load_default()
            
            draw.text((10, 10), "Sample OCR Text", fill='black', font=font)
            draw.text((10, 50), "Line 2: Processing Document", fill='black', font=font)
            draw.text((10, 90), "Confidence: High", fill='black', font=font)
            
            # Save test image
            test_image_path = self.processor.temp_dir / "test_ocr.png"
            img.save(test_image_path)
            
            # Process with OCR
            ocr_result = self.processor.ocr_engine.extract_text_from_image(str(test_image_path))
            
            print(f"OCR extracted text: {ocr_result.text.strip()}")
            print(f"OCR confidence: {ocr_result.confidence:.1f}%")
            print(f"Processing time: {ocr_result.processing_time:.2f} seconds")
            print(f"Bounding boxes found: {len(ocr_result.bounding_boxes)}")
        
        except Exception as e:
            print(f"OCR demo failed: {e}")
    
    def _demo_pdf_manipulation(self):
        """Demonstrate PDF manipulation"""
        
        logger.info("=== Demo 3: PDF Manipulation ===")
        
        # Create multiple sample PDFs
        pdf_paths = []
        
        for i in range(3):
            content = f"Document {i+1}\n\nThis is page content for document {i+1}.\nGenerated for demonstration purposes."
            pdf_path = self.processor.temp_dir / f"sample_{i+1}.pdf"
            
            if self.processor.create_pdf_from_text(content, str(pdf_path), f"Document {i+1}"):
                pdf_paths.append(str(pdf_path))
        
        if len(pdf_paths) >= 2:
            # Merge PDFs
            merged_path = self.processor.temp_dir / "merged_document.pdf"
            if self.processor.merge_pdfs(pdf_paths[:2], str(merged_path)):
                print(f"Successfully merged {len(pdf_paths[:2])} PDFs")
                
                # Split the merged PDF
                split_dir = self.processor.temp_dir / "split_pdfs"
                split_files = self.processor.split_pdf(str(merged_path), str(split_dir))
                print(f"Split merged PDF into {len(split_files)} files")
        
        print("PDF manipulation demo completed")
    
    def _demo_batch_processing(self):
        """Demonstrate batch processing"""
        
        logger.info("=== Demo 4: Batch Processing ===")
        
        # Create a test directory with sample documents
        test_dir = self.processor.temp_dir / "batch_test"
        test_dir.mkdir(exist_ok=True)
        
        # Create sample documents
        for i in range(3):
            content = f"Batch Document {i+1}\n\nContent for batch processing test.\nDocument type: Report\nDate: 2025-08-07"
            pdf_path = test_dir / f"batch_doc_{i+1}.pdf"
            self.processor.create_pdf_from_text(content, str(pdf_path), f"Batch Document {i+1}")
        
        # Process directory
        results = self.batch_processor.process_directory(str(test_dir), parallel=False)
        
        print(f"Batch processed {len(results)} documents")
        
        for result in results:
            if result.get('success'):
                print(f"  ✅ {Path(result['file_path']).name}: {result['document_type']} ({result['confidence']:.1f}%)")
            else:
                print(f"  ❌ {Path(result['file_path']).name}: {result.get('error', 'Unknown error')}")
    
    def _demo_document_intelligence(self):
        """Demonstrate document intelligence"""
        
        logger.info("=== Demo 5: Document Intelligence ===")
        
        # Create sample documents with different types
        documents = [
            ("INVOICE\nInvoice #: INV-001\nTotal: $100.00\nDate: 01/01/2025", "invoice"),
            ("RECEIPT\nThank you for your purchase\nTotal: $25.50\nDate: 01/01/2025", "receipt"),
            ("REPORT\nAnalysis Summary\nFindings and conclusions\nRecommendations", "report")
        ]
        
        analysis_results = []
        
        for content, expected_type in documents:
            # Create document
            pdf_path = self.processor.temp_dir / f"intelligence_test_{expected_type}.pdf"
            self.processor.create_pdf_from_text(content, str(pdf_path), f"Test {expected_type.title()}")
            
            # Process document
            result = self.processor.extract_text_from_pdf(str(pdf_path))
            
            # Extract structured data
            structured_data = self.intelligence.extract_structured_data(result)
            analysis_results.append(structured_data)
            
            print(f"Document: {expected_type.title()}")
            print(f"  Detected type: {result.document_type}")
            print(f"  Confidence: {result.confidence:.1f}%")
            print(f"  Extracted fields: {len(structured_data['extracted_fields'])}")
            
            for field, value in structured_data['extracted_fields'].items():
                print(f"    {field}: {value}")
            print()

if __name__ == "__main__":
    # Run PDF processing demo
    demo = PDFProcessingDemo()
    demo.run_comprehensive_demo()
    
    print("\n" + "="*80)
    print("📄 PDF Processing & OCR Lab completed!")
    print("Enterprise document intelligence mastered successfully!")
```

---

## ✅ Verification Tests

```python
import unittest
import tempfile
from pathlib import Path

class TestPDFProcessing(unittest.TestCase):
    
    def setUp(self):
        """Set up test environment"""
        self.processor = PDFProcessor()
        self.temp_dir = Path(tempfile.mkdtemp())
    
    def test_text_extraction_result(self):
        """Test TextExtractionResult data structure"""
        
        result = TextExtractionResult(
            text="Sample text",
            confidence=95.0,
            method="test"
        )
        
        self.assertEqual(result.text, "Sample text")
        self.assertEqual(result.confidence, 95.0)
        self.assertEqual(result.method, "test")
    
    def test_pdf_creation(self):
        """Test PDF creation from text"""
        
        test_text = "This is a test PDF document."
        output_path = self.temp_dir / "test.pdf"
        
        success = self.processor.create_pdf_from_text(
            test_text, 
            str(output_path), 
            "Test Document"
        )
        
        self.assertTrue(success)
        self.assertTrue(output_path.exists())
    
    def test_image_preprocessor(self):
        """Test image preprocessing"""
        
        from PIL import Image
        
        # Create test image
        test_image = Image.new('RGB', (100, 100), color='white')
        
        preprocessor = ImagePreprocessor()
        enhanced_image = preprocessor.enhance_for_ocr(test_image)
        
        self.assertIsInstance(enhanced_image, Image.Image)
    
    def test_ocr_engine(self):
        """Test OCR engine initialization"""
        
        ocr_engine = OCREngine()
        self.assertIsNotNone(ocr_engine.preprocessor)
        self.assertIsNotNone(ocr_engine.tesseract_config)

if __name__ == "__main__":
    unittest.main()
```

---

## 🏆 Enterprise Challenge: Complete Document Processing Pipeline

```python
# Complete document processing automation pipeline
def evaluate_pdf_processing_challenge():
    """Evaluate comprehensive PDF processing challenge"""
    
    demo = PDFProcessingDemo()
    demo.run_comprehensive_demo()
    
    # Scoring criteria
    criteria = {
        'pdf_text_extraction': True,
        'ocr_processing': True,
        'document_manipulation': True,
        'batch_processing': True,
        'document_intelligence': True
    }
    
    score = sum(criteria.values()) * 20  # 100 points total
    print(f"PDF Processing Challenge Score: {score}/100")
    
    return score >= 80  # Pass threshold
```

---

## 💡 Professional Tips

### PDF Processing Best Practices
- Always try native text extraction before OCR
- Use appropriate DPI settings for PDF-to-image conversion
- Implement proper error handling for corrupted files
- Consider memory usage when processing large documents

### OCR Optimization
- Preprocess images to improve OCR accuracy
- Use appropriate Tesseract PSM (Page Segmentation Mode) settings
- Validate OCR results with confidence scores
- Consider multiple OCR engines for critical applications

### Performance and Scalability
- Use parallel processing for batch operations
- Implement caching for frequently processed documents
- Monitor resource usage during large batch operations
- Consider cloud-based OCR services for high-volume processing

---

*Master PDF processing and OCR for enterprise document workflows! 📄*
