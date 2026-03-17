import genanki


def parse_qa_file(path):
    with open(path, "r") as f:
        content = f.read()

    blocks = content.strip().split("\n-")
    qa_pairs = []
    for b in blocks:
        question, answer = b.split("\n\n", maxsplit=1)
        question = question.strip().lstrip("-")
        answer = answer.strip()
        assert answer, f"question: '{question}' has no answer"
        question = question.replace("\n", "<br>")
        answer = answer.replace("\n", "<br>")
        qa_pairs.append([question, answer])
    return qa_pairs


def create_anki_deck(path, deck_name="cusu", output_path="../Desktop/notes.apkg"):
    deck_id = 1
    model_id = 1
    deck = genanki.Deck(deck_id, deck_name)

    model = genanki.Model(
        model_id,
        "Simple Q&A",
        fields=[
            {"name": "Question"},
            {"name": "Answer"},
        ],
        templates=[
            {
                "name": "Card 1",
                "qfmt": "{{Question}}",  # Front
                "afmt": '{{FrontSide}}<hr id="answer">{{Answer}}',  # Back
            },
        ],
    )
    deck = genanki.Deck(deck_id, deck_name)
    qa_pairs = parse_qa_file(path)
    for q, a in qa_pairs:
        note = genanki.Note(model=model, fields=[q, a])
        deck.add_note(note)

    genanki.Package(deck).write_to_file(output_path)
    print(f"Created {output_path} with {len(qa_pairs)} cards")


if __name__ == "__main__":
    path = "../Desktop/notes.txt"
    create_anki_deck(path)
