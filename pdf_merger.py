import tkinter as tk
from tkinter import filedialog, messagebox

try:
    from pypdf import PdfWriter
    PDF_LIB = "pypdf"
except ImportError:
    try:
        from PyPDF2 import PdfMerger as PdfWriter
        PDF_LIB = "PyPDF2"
    except ImportError:
        PdfWriter = None
        PDF_LIB = None


def add_pdfs():
    files = filedialog.askopenfilenames(
        title="Select PDF files",
        filetypes=[("PDF files", "*.pdf")],
    )
    for file in files:
        if file not in pdf_list.get(0, tk.END):
            pdf_list.insert(tk.END, file)


def remove_selected():
    selected = list(pdf_list.curselection())
    for index in reversed(selected):
        pdf_list.delete(index)


def merge_pdfs():
    pdfs = pdf_list.get(0, tk.END)
    if not pdfs:
        messagebox.showwarning("No PDFs", "Please add PDF files to merge.")
        return

    output_file = filedialog.asksaveasfilename(
        defaultextension=".pdf",
        filetypes=[("PDF files", "*.pdf")],
        title="Save merged PDF as",
        initialfile="merged.pdf",
    )

    if not output_file:
        return

    if PdfWriter is None:
        messagebox.showerror(
            "PDF library missing",
            "Install pypdf or PyPDF2 to merge PDFs.\nRun: pip install pypdf or pip install PyPDF2",
        )
        return

    try:
        merger = PdfWriter()
        for pdf in pdfs:
            merger.append(pdf)
        with open(output_file, "wb") as out_stream:
            merger.write(out_stream)
        messagebox.showinfo("Success", f"Merged PDF saved to:\n{output_file}")
    except Exception as exc:
        messagebox.showerror("Error", f"Failed to merge PDFs:\n{exc}")


def move_up():
    selected = pdf_list.curselection()
    if not selected:
        return
    for index in selected:
        if index == 0:
            continue
        text = pdf_list.get(index)
        pdf_list.delete(index)
        pdf_list.insert(index - 1, text)
        pdf_list.selection_set(index - 1)


def move_down():
    selected = pdf_list.curselection()
    if not selected:
        return
    last = pdf_list.size() - 1
    for index in reversed(selected):
        if index == last:
            continue
        text = pdf_list.get(index)
        pdf_list.delete(index)
        pdf_list.insert(index + 1, text)
        pdf_list.selection_set(index + 1)


root = tk.Tk()
root.title("PDF Merger")
root.geometry("650x420")
root.resizable(False, False)

frame = tk.Frame(root, padx=10, pady=10)
frame.pack(fill=tk.BOTH, expand=True)

label = tk.Label(frame, text="PDF files to merge:", font=(None, 11, "bold"))
label.pack(anchor=tk.W)

pdf_list = tk.Listbox(frame, selectmode=tk.EXTENDED, width=90, height=14)
pdf_list.pack(fill=tk.BOTH, expand=True, pady=(4, 10))

button_frame = tk.Frame(frame)
button_frame.pack(fill=tk.X)

add_button = tk.Button(button_frame, text="Add PDFs", command=add_pdfs, width=12)
add_button.grid(row=0, column=0, padx=4, pady=4)
remove_button = tk.Button(button_frame, text="Remove", command=remove_selected, width=12)
remove_button.grid(row=0, column=1, padx=4, pady=4)
up_button = tk.Button(button_frame, text="Move Up", command=move_up, width=12)
up_button.grid(row=0, column=2, padx=4, pady=4)
down_button = tk.Button(button_frame, text="Move Down", command=move_down, width=12)
down_button.grid(row=0, column=3, padx=4, pady=4)
merge_button = tk.Button(button_frame, text="Merge PDFs", command=merge_pdfs, width=14, bg="#4caf50", fg="white")
merge_button.grid(row=0, column=4, padx=4, pady=4)

root.mainloop()