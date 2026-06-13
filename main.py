import pdfplumber
from gtts import gTTS


def get_pdf_file():
    file_path="text.pdf"
    with pdfplumber.PDF(open(file_path, mode='rb')) as pdf_file:
        pages = ''.join([page.extract_text() for page in pdf_file.pages]).replace('\n', ' ')
        return pages


def get_media_file(pdf_file):
    my_text = pdf_file
    language = 'ru'
    phrase = gTTS(text=my_text, lang=language, slow=False)
    phrase.save("welcome.mp3")


def main():
    pdf_text = get_pdf_file()
    print(pdf_text)
    get_media_file(pdf_text)


if __name__ == '__main__':
    main()

