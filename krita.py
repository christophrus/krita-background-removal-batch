from krita import *
import os

input_folder = r"C:\bgtest\input"
output_folder = r"C:\bgtest\output"

app = Krita.instance()

png_options = InfoObject()
png_options.setProperty("alpha", True)
png_options.setProperty("compression", 9)

for file in os.listdir(input_folder):
    if file.lower().endswith((".png", ".jpg", ".jpeg")):

        path = os.path.join(input_folder, file)

        doc = app.openDocument(path)
        doc.setBatchmode(True)
        app.activeWindow().addView(doc)

        node = doc.topLevelNodes()[0]
        doc.setActiveNode(node)

        filt = app.filter("background_removal")

        if filt:
            filt.apply(node, 0, 0, doc.width(), doc.height())
            doc.refreshProjection()
            doc.waitForDone()

        output = os.path.join(
            output_folder,
            os.path.splitext(file)[0] + ".png"
        )

        doc.exportImage(output, png_options)

        doc.close()

app.createDocument(1280, 720, "Untitled", "RGBA", "U8", "", 100)