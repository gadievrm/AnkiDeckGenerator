import genanki

from settings import (
    DECK_NAME,
    OUTPUT_FILE,
    MODEL_ID
)


def create_model():

    model = genanki.Model(
        MODEL_ID,

        "Vocabulary Model",

        fields=[
            {
                "name": "Front"
            },
            {
                "name": "Back"
            }
        ],


        templates=[
            {

                "name": "Card 1",

                "qfmt":
                """
                <div class="front">
                {{Front}}
                </div>
                """,


                "afmt":
                """
                {{FrontSide}}

                <hr>

                <div class="back">
                {{Back}}
                </div>
                """
            }
        ],


        css="""

        .card {

            font-family:
            Arial;

            font-size:
            30px;

            text-align:
            center;

            direction:
            rtl;

        }


        .back {

            direction:
            ltr;

        }

        """
    )


    return model



def generate_anki(words):


    model = create_model()


    deck = genanki.Deck(

        2059400110,

        DECK_NAME

    )


    for item in words:


        note = genanki.Note(

            model=model,


            fields=[

                item["front"],

                item["back"]

            ]

        )


        deck.add_note(note)



    genanki.Package(deck).write_to_file(
        OUTPUT_FILE
    )


    return OUTPUT_FILE