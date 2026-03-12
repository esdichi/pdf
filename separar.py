import PyPDF2

def separar_pdf(archivo_entrada, pagina_inicio, pagina_fin, nombre_salida):
    with open(archivo_entrada, "rb") as pdf_file:
        lector = PyPDF2.PdfReader(pdf_file)
        escritor = PyPDF2.PdfWriter()

        for i in range(pagina_inicio - 1, pagina_fin):
            escritor.add_page(lector.pages[i])

        with open(nombre_salida, "wb") as salida:
            escritor.write(salida)

separar_pdf("documento.pdf", 1, 3, "parte_1.pdf")
separar_pdf("documento.pdf", 4, 5, "parte_2.pdf")
