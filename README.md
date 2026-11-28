# Text Deduplicator

Remove repeated lines while preserving the order and spelling of each first occurrence. Optional comparison modes collapse whitespace or use Unicode case folding; `--counts` reports how often each retained line appeared.

## Requirements

- Python 3.11 or later
- No dependencies or network access

## Usage

```powershell
py text_deduplicator.py input.txt
py text_deduplicator.py input.txt --ignore-case --normalize-whitespace --counts
Get-Content input.txt | py text_deduplicator.py -
```

By default, lines are compared exactly. Normalization changes comparison only; output preserves the first original line. Blank lines are retained once. Missing or unreadable files return exit code `2`.

## Tests

```powershell
py -3.12 -m unittest discover -s tests -v
py -3.11 -m unittest discover -s tests -v
```

## License

MIT. See [LICENSE](LICENSE).
