# Secret message decoder

Reads a published Google Doc that lists Unicode characters and their `(x, y)`
positions in a table, then prints them on a grid so they spell out a message
in uppercase letters.

There are two copies of the same program:

- `decode_message.py` – the normal version, with only the comments a developer
  would actually write.
- `decode_message_explained.py` – the same code, but commented step by step so
  you can follow exactly what each line does.

## Setup

```bash
pip install -r requirements.txt
```

## Run it

```bash
python decode_message.py
```

This draws the example document. To use a different document, call the function
with another published-doc URL:

```python
from decode_message import print_secret_message

print_secret_message("https://docs.google.com/document/d/e/XXXX/pub")
```
