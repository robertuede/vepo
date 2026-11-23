from datetime import datetime
import os

try:
    from fpdf import FPDF
except ImportError:
    FPDF = None


class CorteQuincenalPDFController:

    @staticmethod
    def _texto_latin1(texto):
        """Evita errores de codificación en fuentes PDF estándar."""
        s = str(texto or "")
        s = s.replace("—", "-").replace("–", "-").replace("ª", "a")
        return s.encode("latin-1", errors="replace").decode("latin-1")

    @staticmethod
    def _escapar_pdf_str(texto):
        limpio = CorteQuincenalPDFController._texto_latin1(texto)
        return limpio.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")

    @classmethod
    def _generar_pdf_basico(cls, ruta_pdf, datos_corte):
        """Genera un PDF válido sin dependencias externas como respaldo."""
        pt = datos_corte.get("por_tipo", {})
        lineas = [
            "VEPO - AGUA INMACULADA",
            "REPORTE DE CORTE QUINCENAL DE INGRESOS",
            f"Generado: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}",
            "--------------------------------------------------",
            f"Periodo: {datos_corte.get('etiqueta', '')}",
            f"Total de registros: {datos_corte.get('cantidad_registros', 0)}",
            "--------------------------------------------------",
            "Desglose por tipo de venta:",
            f"  Ventana:    ${pt.get('Ventana', 0.0):,.2f}",
            f"  Ruta:       ${pt.get('Ruta', 0.0):,.2f}",
            f"  Garrafones: ${pt.get('Garrafones', 0.0):,.2f}",
            "--------------------------------------------------",
            f"TOTAL DEL CORTE: ${datos_corte.get('total', 0.0):,.2f}",
        ]

        contenido_stream = ["BT", "/F1 12 Tf", "50 740 Td", "18 TL"]
        for i, linea in enumerate(lineas):
            escapada = cls._escapar_pdf_str(linea)
            if i == 0:
                contenido_stream.append(f"/F1 14 Tf ({escapada}) Tj")
                contenido_stream.append("/F1 11 Tf T*")
            else:
                contenido_stream.append(f"({escapada}) Tj T*")
        contenido_stream.append("ET")
        stream_bytes = "\n".join(contenido_stream).encode("latin-1", errors="replace")

        objetos = []
        objetos.append(b"1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n")
        objetos.append(b"2 0 obj\n<< /Type /Pages /Kids [3 0 R] /Count 1 >>\nendobj\n")
        objetos.append(
            b"3 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] "
            b"/Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>\nendobj\n"
        )
        objetos.append(
            b"4 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>\nendobj\n"
        )
        objetos.append(
            f"5 0 obj\n<< /Length {len(stream_bytes)} >>\nstream\n".encode("ascii")
            + stream_bytes
            + b"\nendstream\nendobj\n"
        )

        pdf = bytearray(b"%PDF-1.4\n")
        offsets = [0]
        for obj in objetos:
            offsets.append(len(pdf))
            pdf.extend(obj)

        xref_pos = len(pdf)
        pdf.extend(f"xref\n0 {len(objetos) + 1}\n".encode("ascii"))
        pdf.extend(b"0000000000 65535 f \n")
        for off in offsets[1:]:
            pdf.extend(f"{off:010d} 00000 n \n".encode("ascii"))

        pdf.extend(
            f"trailer\n<< /Size {len(objetos) + 1} /Root 1 0 R >>\n"
            f"startxref\n{xref_pos}\n%%EOF\n".encode("ascii")
        )

        with open(ruta_pdf, "wb") as archivo:
            archivo.write(bytes(pdf))

    @classmethod
    def exportar_corte_pdf(cls, ruta_archivo, datos_corte):
        """Exporta el diccionario de datos del corte quincenal a un archivo PDF."""
        if not datos_corte:
            return False, "Primero calcula un corte quincenal antes de exportar."

        if not ruta_archivo:
            return False, "No se seleccionó una ruta de destino."

        if not ruta_archivo.lower().endswith(".pdf"):
            ruta_archivo += ".pdf"

        carpeta = os.path.dirname(ruta_archivo)
        if carpeta and not os.path.exists(carpeta):
            os.makedirs(carpeta, exist_ok=True)

        try:
            if FPDF is not None:
                pt = datos_corte.get("por_tipo", {})
                pdf = FPDF()
                pdf.add_page()
                pdf.set_auto_page_break(auto=True, margin=15)

                pdf.set_font("Helvetica", "B", 16)
                pdf.cell(0, 10, cls._texto_latin1("VEPO - Corte Quincenal de Ingresos"), ln=True)

                pdf.set_font("Helvetica", "", 10)
                pdf.cell(
                    0,
                    7,
                    cls._texto_latin1(
                        f"Fecha de emisión: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}"
                    ),
                    ln=True,
                )
                pdf.ln(4)

                pdf.set_font("Helvetica", "B", 11)
                pdf.cell(
                    0,
                    8,
                    cls._texto_latin1(f"Periodo: {datos_corte.get('etiqueta', '')}"),
                    ln=True,
                )
                pdf.set_font("Helvetica", "", 11)
                pdf.cell(
                    0,
                    8,
                    cls._texto_latin1(
                        f"Registros incluidos: {datos_corte.get('cantidad_registros', 0)}"
                    ),
                    ln=True,
                )
                pdf.ln(4)

                pdf.set_font("Helvetica", "B", 11)
                pdf.cell(90, 8, "Tipo de Venta", border=1)
                pdf.cell(50, 8, "Total", border=1, ln=True, align="R")

                pdf.set_font("Helvetica", "", 11)
                for tipo_nombre in ("Ventana", "Ruta", "Garrafones"):
                    monto = pt.get(tipo_nombre, 0.0)
                    pdf.cell(90, 8, cls._texto_latin1(tipo_nombre), border=1)
                    pdf.cell(50, 8, f"${monto:,.2f}", border=1, ln=True, align="R")

                pdf.set_font("Helvetica", "B", 12)
                pdf.cell(90, 9, "TOTAL CORTE", border=1)
                pdf.cell(
                    50,
                    9,
                    f"${datos_corte.get('total', 0.0):,.2f}",
                    border=1,
                    ln=True,
                    align="R",
                )

                pdf.output(ruta_archivo)
            else:
                cls._generar_pdf_basico(ruta_archivo, datos_corte)

            return True, f"Corte quincenal exportado a PDF en:\n{ruta_archivo}"
        except Exception as error:
            return False, f"No se pudo generar el PDF: {error}"