from krita import *
import os

input_folder = r"C:\bgtest\input"
output_folder = r"C:\bgtest\output"

app = Krita.instance()

png_options = InfoObject()
png_options.setProperty("alpha", True)
png_options.setProperty("compression", 9)

files = [f for f in os.listdir(input_folder) if f.lower().endswith((".png", ".jpg", ".jpeg"))]
total = len(files)
print(f"Found {total} image(s) in {input_folder}")

for i, file in enumerate(files, 1):

        path = os.path.join(input_folder, file)
        print(f"[{i}/{total}] Processing: {file}")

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
        print(f"[{i}/{total}] Saved: {output}")

        doc.close()

print(f"Done! {total} image(s) processed.")
app.createDocument(1280, 720, "Untitled", "RGBA", "U8", "", 100)