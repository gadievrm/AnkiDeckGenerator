import customtkinter as ctk

from tkinter import filedialog


from txt_reader import read_words

from anki_generator import generate_anki



class App(ctk.CTk):


    def __init__(self):

        super().__init__()


        self.title(
            "TXT To Anki"
        )


        self.geometry(
            "700x500"
        )


        self.file_path = None



        self.create_widgets()



    def create_widgets(self):


        self.label = ctk.CTkLabel(

            self,

            text="Создание Anki колоды"

        )

        self.label.pack(
            pady=20
        )



        self.choose_button = ctk.CTkButton(

            self,

            text="Выбрать TXT файл",

            command=self.choose_file

        )


        self.choose_button.pack(
            pady=10
        )



        self.file_label = ctk.CTkLabel(

            self,

            text="Файл не выбран"

        )


        self.file_label.pack()



        self.create_button = ctk.CTkButton(

            self,

            text="Создать Anki",

            command=self.create_deck

        )


        self.create_button.pack(
            pady=20
        )



        self.status = ctk.CTkTextbox(

            self,

            width=500,

            height=150

        )


        self.status.pack()



    def log(self,text):

        self.status.insert(
            "end",
            text+"\n"
        )



    def choose_file(self):


        path = filedialog.askopenfilename(

            filetypes=[
                (
                    "Text files",
                    "*.txt"
                )
            ]

        )


        if path:

            self.file_path = path


            self.file_label.configure(

                text=path

            )


            self.log(
                "Выбран файл:"
            )

            self.log(path)



    def create_deck(self):


        if not self.file_path:

            self.log(
                "Сначала выберите файл"
            )

            return



        try:


            self.log(
                "Чтение слов..."
            )


            words = read_words(

                self.file_path

            )


            self.log(

                f"Найдено слов: {len(words)}"

            )


            generate_anki(words)


            self.log(

                "Готово!"

            )


            self.log(

                "Создан файл Vocabulary.apkg"

            )


        except Exception as e:


            self.log(

                "Ошибка:"

            )


            self.log(

                str(e)

            )