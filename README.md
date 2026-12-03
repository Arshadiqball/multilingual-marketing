# Multilingual Marketing

A glossary adapter for marketing lines. Longer approved terms replace shorter ones first.

Adapt a campaign line with your glossary so approved terms stay consistent for another audience.

## Features

- The glossary is required.
- The audience label is required.
- A longer source term wins over a shorter one.
- Words outside the glossary stay as written.

## Quick start

```bash
python multilingual_marketing.py
python test_multilingual_marketing.py
```

## Example

```python
from multilingual_marketing import adapt\nprint(adapt('Book airport parking', {'airport parking':'aparcamiento'}, 'es-ES')['text'])
```

## How it fits together

Replacement is case-insensitive and uses word boundaries. This keeps a product name you translated once from drifting across campaigns.

## Limits

This is glossary replacement, not a neural translation of a whole site. A native speaker should still read the line.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys, and it does not promise revenue.

## License

MIT
