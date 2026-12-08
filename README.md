# ask-docs

Answers a question from a folder of notes, using the prompt in `prompt.txt`.

## Install

    python3 -m venv venv && source venv/bin/activate
    pip install -r requirements.txt

## Keys

Copy `.env.example` to `.env` and fill in `OPENAI_API_KEY`.

## Run

    python3 src/answer.py "what is a chunk?"

## Data

`data/sample/` holds two notes so the command above runs. The full set of notes is
not in this repository.

## License

[License](ask-docs/licencse)
[Installation](README.md#install)