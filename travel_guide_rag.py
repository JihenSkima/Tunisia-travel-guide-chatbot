from pathlib import Path

from ollama import chat, embed

CHAT_MODEL = "llama3.2:1b"   # writes the answer
SEARCH_MODEL = "all-minilm"  # finds the right notes
NOTES_FILE = Path(__file__).with_name("tunisia.txt")


def similarity(a, b):
    # cosine similarity: higher means closer in meaning
    dot = sum(x * y for x, y in zip(a, b))
    size_a = sum(x * x for x in a) ** 0.5
    size_b = sum(y * y for y in b) ** 0.5
    return dot / (size_a * size_b)


def search(question, notes, vectors, top=3):
    question_vector = embed(model=SEARCH_MODEL, input=question).embeddings[0]
    scored = [(similarity(question_vector, v), note) for note, v in zip(notes, vectors)]
    scored.sort(reverse=True)
    return [note for _, note in scored[:top]]


def main():
    text = NOTES_FILE.read_text(encoding="utf-8")
    notes = [line.strip() for line in text.splitlines() if line.strip()]
    vectors = embed(model=SEARCH_MODEL, input=notes).embeddings

    print("Marhba! Ask me about Tunisia. Type 'quit' to exit.")
    while True:
        question = input("\nYou: ").strip()
        if question.lower() in ["quit", "exit", "bye"]:
            break
        if not question:
            continue
        if "hotel" in question.lower() and "hotel" not in text.lower():
            print("Guide: I don't have hotel information yet.")
            continue

        found = search(question, notes, vectors)
        print("(notes used:", " | ".join(found) + ")")

        system = (
            "You are a travel guide for Tunisia. Answer briefly using only these notes. "
            "If the answer is not there, say you don't know.\n" + "\n".join(found)
        )
        response = chat(
            model=CHAT_MODEL,
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": question},
            ],
            options={"temperature": 0.2},
        )
        print("Guide:", response.message.content)


if __name__ == "__main__":
    main()
