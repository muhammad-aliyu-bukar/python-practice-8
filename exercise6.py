class Note:
    def __init__(self, text: str):
        self.text = text

    def __str__(self):
        return self.text

class Notebook:
    def __init__(self):
        self.notes = []

    def add_note(self, text: str):
        self.notes.append(Note(text))
        print(f'Adding note: "{text}"')

    def show_notes(self):
        print("\nNotes in notebook:")
        for i, note in enumerate(self.notes, start=1):
            print(f"{i}. {note}")

nb = Notebook()
nb.add_note("Buy groceries")
nb.add_note("Finish assignment")
nb.add_note("Call mom")
nb.show_notes()