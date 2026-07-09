def read_words(file_path):

    words = []

    with open(
        file_path,
        "r",
        encoding="utf-8"
    ) as file:

        lines = [
            line.strip()
            for line in file.readlines()
            if line.strip()
        ]


    if len(lines) % 2 != 0:
        raise Exception(
            "Неверный формат файла. Количество строк должно быть четным"
        )


    for i in range(0, len(lines), 2):

        word = lines[i]
        translate = lines[i+1]

        words.append(
            {
                "front": word,
                "back": translate
            }
        )


    return words