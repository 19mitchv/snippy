```markdown
# Snippy — Simple, fast flashcards for learning

Snippy is a lightweight flashcard app written in Python. It helps you store short "snippets" of knowledge (questions + answers), review them quickly, and focus on what's due. Snippy is designed to be simple to use, scriptable, and easy to extend.

> Short, keyboard-friendly flashcards with sensible defaults and optional spaced-repetition support.

## Table of contents
- [Features](#features)
- [Installation](#installation)
- [Quick start](#quick-start)
- [Usage examples](#usage-examples)
- [Data & formats](#data--formats)
- [Configuration](#configuration)
- [Contributing](#contributing)
- [License](#license)
- [Support](#support)

## Features
- Create and manage decks of flashcards
- Rapid study sessions with simple keyboard UI
- Import/export support (CSV/JSON) for easy sharing and backups
- Optional spaced repetition scheduling
- CLI-first design so it can be scripted or used in terminal workflows
- Small, dependency-minimal Python codebase

## Installation

Prerequisites
- Python 3.8 or newer
- (Optional) virtualenv or venv for isolated install

Clone and install locally:
```bash
git clone https://github.com/19mitchv/snippy.git
cd snippy
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e .
```

If a requirements file or packaging exists (requirements.txt / pyproject), you can install dependencies with:
```bash
pip install -r requirements.txt
# or
pip install .
```

## Quick start

Create a new deck and add a few cards, then start a study session.

Example (CLI placeholders — replace with actual commands if they differ):
```bash
# create a deck
snippy create-deck "Japanese 101"

# add cards
snippy add "Japanese 101" --front "こんにちは" --back "Hello"
snippy add "Japanese 101" --front "ありがとう" --back "Thank you"

# study
snippy study "Japanese 101"
```

If the project exposes a python module entry point, you can also run:
```bash
python -m snippy
```

## Usage examples

- Start a study session for a deck:
  snippy study "Deck Name"

- List all decks:
  snippy list-decks

- Export a deck to CSV:
  snippy export "Deck Name" --format csv --out deck.csv

- Import from a CSV file:
  snippy import deck.csv --deck "Imported Deck"

Notes: The exact CLI switch names will depend on the implementation; the above examples show typical actions you may want to support.

## Data & formats

It's useful to store decks in a simple serialized format:
- CSV: columns like "front,back,tags,due"
- JSON: an array of card objects
- Folder-per-deck or a single sqlite/json file (implementation choice)

When importing, Snippy should map CSV/JSON fields into card front/back and optional metadata such as tags and review scheduling.

## Configuration

You can add a config file (e.g., ~/.config/snippy/config.yaml or .snippy.yaml in repo) to customize:
- default storage path
- study-session length
- enable/disable spaced repetition
- keyboard shortcuts

Example config skeleton:
```yaml
storage_path: "~/.local/share/snippy"
study:
  session_size: 20
  spaced_repetition: true
ui:
  show_timer: false
```

## Contributing

Contributions are welcome! A typical workflow:
1. Fork the repo
2. Create a feature branch
3. Add tests for new behavior
4. Open a pull request describing the change

Please add clear commit messages and keep PRs focused.

## Tests

If the repository contains tests, run them with:
```bash
pytest
```

Add tests for any new logic or bugfixes you contribute.

## License

Specify your license here (e.g., MIT). Replace this paragraph with the actual license used by the project.

## Support / Contact

For issues and feature requests, please open a GitHub Issue in this repository. For quick questions, tag me (19mitchv) in an issue or PR.

Happy studying — keep your snippets short and your reviews consistent!
```
