import os

def parse_questions(filename):
    questions = []
    with open(filename, "r", encoding="utf-8") as f:
        content = f.read().strip()

    blocks = content.split("\n\n")  # split by blank lines
    for block in blocks:
        lines = [l.strip() for l in block.strip().split("\n") if l.strip()]
        if not lines:
            continue

        question = lines[0].strip()
        options = [line[3:].strip() for line in lines[1:5]]  

        # find ANSWER line more flexibly
        answer_line = None
        for line in lines:
            if line.upper().startswith("ANSWER:"):
                answer_line = line
                break

        if not answer_line:
            print(f"⚠️ Skipping question (no ANSWER line found):\n{block}\n")
            continue

        correct_letter = answer_line.split(":")[1].strip().upper()
        questions.append((question, options, correct_letter))
    return questions


def letter_to_index(letter):
    return ord(letter.upper()) - ord("A")


def export_blackboard(questions, output_file, append=False):
    mode = "a" if append else "w"
    with open(output_file, mode, encoding="utf-8") as f:
        for q, options, correct_letter in questions:
            row = ["MC", q]
            correct_idx = letter_to_index(correct_letter)
            for i, opt in enumerate(options):
                correctness = "correct" if i == correct_idx else "incorrect"
                row.append(opt)
                row.append(correctness)
            f.write("\t".join(row) + "\n")
    print(f"✅ Blackboard file updated: {output_file}")


def get_next_filename(base_name="mcq_bbl", ext=".txt"):
    i = 1
    while True:
        filename = f"{base_name}_{i}{ext}"
        if not os.path.exists(filename):
            return filename
        i += 1


if __name__ == "__main__":
    filename = input("📂 Enter the path of your questions file (.txt): ").strip()

    if not os.path.exists(filename):
        print(f"  {filename}")
    else:
        questions = parse_questions(filename)

        # find the next available file name
        output_file = get_next_filename()

        # if previous files exist, append to the last one
        if output_file.endswith("_1.txt"):
            # no previous files, create new
            export_blackboard(questions, output_file, append=False)
        else:
            # previous file exists, append to the last one
            prev_file = f"mcq_bbl_{int(output_file.split('_')[-1].split('.')[0]) - 1}.txt"
            export_blackboard(questions, prev_file, append=True)
