"""Extracción de texto de archivos PDF."""

import PyPDF2
from io import BytesIO

def extraer_texto_pdf(archivo_pdf):
    """Extrae el texto de un PDF, separado por páginas.

    Args:
        archivo_pdf: Archivo PDF abierto en modo binario.

    Returns:
        El texto extraído, o un mensaje que empieza por "Error" si falla.
    """
    try:
        pdf_reader = PyPDF2.PdfReader(BytesIO(archivo_pdf.read()))
        texto_completo = ""

        for numero_pagina, pagina in enumerate(pdf_reader.pages, 1):
            texto_pagina = pagina.extract_text()
            if texto_pagina.strip():
                texto_completo += f"\n--- PÁGINA {numero_pagina} ---\n"
                texto_completo += texto_pagina + "\n"
        
        texto_completo = texto_completo.strip()

        if not texto_completo:
            return "Error: El PDF parece estar vacío o contener solo imágenes."
        
        return texto_completo
    
    except Exception as e:
        return f"Error al procesar el archivo PDF: {str(e)}"