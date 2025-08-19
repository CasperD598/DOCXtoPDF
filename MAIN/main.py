import docx2pdf
from tkinter import filedialog

def main():
    folder_p = filedialog.askdirectory(title="Choose folder containing docx")
    try:
        docx2pdf.convert(folder_p)
    except Exception as e:
        print(e)
        return                

if __name__ == "__main__":
    main()
    input("Press ENTER to close")