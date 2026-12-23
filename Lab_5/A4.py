# Задание A4. Генетический поиск
# Входные файлы: sequences.txt и commands.txt
# Результат: genedata.txt


def decode_rle(sequence):
    """Расшифровывает RLE: например, 4A означает AAAA."""
    result = []
    i = 0

    while i < len(sequence):
        if sequence[i].isdigit():
            j = i
            while j < len(sequence) and sequence[j].isdigit():
                j += 1
            count = int(sequence[i:j])
            if j < len(sequence):
                result.append(sequence[j] * count)
                i = j + 1
            else:
                i = j
        else:
            result.append(sequence[i])
            i += 1

    return "".join(result)


def load_sequences(filename):
    """Читает строки: название белка<TAB>организм<TAB>цепочка."""
    proteins = []

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            line = line.rstrip("\n")
            if not line.strip() or line.lstrip().startswith("#"):
                continue

            parts = line.split("\t")
            if len(parts) < 3:
                continue

            protein_name = parts[0].strip()
            organism = parts[1].strip()
            amino_acids = decode_rle(parts[2].strip())

            proteins.append({
                "name": protein_name,
                "organism": organism,
                "sequence": amino_acids
            })

    return proteins


def find_protein(proteins, name):
    """Ищет белок по точному названию."""
    for protein in proteins:
        if protein["name"].casefold() == name.casefold():
            return protein
    return None


def process_commands(proteins, commands_filename, output_filename, student_name):
    with open(commands_filename, "r", encoding="utf-8") as commands_file:
        commands = [line.rstrip("\n") for line in commands_file if line.strip() and not line.lstrip().startswith("#")]

    with open(output_filename, "w", encoding="utf-8") as output:
        output.write(student_name + "\n")
        output.write("Генетический поиск\n")

        for number, line in enumerate(commands, start=1):
            parts = line.split("\t")
            operation = parts[0].strip().lower()
            output.write("-" * 70 + "\n")
            output.write(f"{number:03d}  {line.replace(chr(9), '    ')}\n")

            if operation == "search" and len(parts) >= 2:
                target = decode_rle(parts[1].strip())
                matches = [
                    protein for protein in proteins
                    if target in protein["sequence"]
                ]

                if not matches:
                    output.write("NOT FOUND\n")
                else:
                    output.write("organism\t\tprotein\n")
                    for protein in matches:
                        output.write(
                            protein["organism"] + "\t" + protein["name"] + "\n"
                        )

            elif operation == "diff" and len(parts) >= 3:
                first_name = parts[1].strip()
                second_name = parts[2].strip()
                first = find_protein(proteins, first_name)
                second = find_protein(proteins, second_name)
                output.write("amino-acids difference:\n")

                missing = []
                if first is None:
                    missing.append(first_name)
                if second is None:
                    missing.append(second_name)

                if missing:
                    output.write("MISSING: " + ", ".join(missing) + "\n")
                else:
                    seq1 = first["sequence"]
                    seq2 = second["sequence"]
                    differences = abs(len(seq1) - len(seq2))
                    differences += sum(
                        a != b for a, b in zip(seq1, seq2)
                    )
                    output.write(str(differences) + "\n")

            elif operation == "mode" and len(parts) >= 2:
                protein_name = parts[1].strip()
                protein = find_protein(proteins, protein_name)
                output.write("amino-acid occurs:\n")

                if protein is None:
                    output.write("MISSING: " + protein_name + "\n")
                elif not protein["sequence"]:
                    output.write("NO DATA\n")
                else:
                    counts = {}
                    for amino_acid in protein["sequence"]:
                        counts[amino_acid] = counts.get(amino_acid, 0) + 1

                    # При равенстве выбирается буква, первая по алфавиту.
                    most_common = sorted(
                        counts.items(), key=lambda item: (-item[1], item[0])
                    )[0]
                    output.write(f"{most_common[0]}\t{most_common[1]}\n")

            else:
                output.write("UNKNOWN COMMAND OR INCORRECT PARAMETERS\n")

        output.write("-" * 70 + "\n")


if __name__ == "__main__":
    name = input("Введите имя и фамилию для выходного файла: ").strip()
    if not name:
        name = "Student Name"

    try:
        proteins_data = load_sequences("sequences.txt")
        process_commands(
            proteins_data, "commands.txt", "genedata.txt", name
        )
        print("Готово! Результат записан в genedata.txt")
    except FileNotFoundError as error:
        print("Не найден файл:", error.filename)
        print("Положите sequences.txt и commands.txt рядом с task_A4.py.")