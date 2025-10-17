# Contributing

Thanks for your interest in contributing to this project! A few guidelines:

- Create issues for bugs or feature requests.
- Fork the repository and create feature branches for larger changes.
- Keep code style consistent (PEP8). Use black/isort if you like.
- Add tests for new functionality; run `pytest`.

Local dev setup:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Running the smoke test:

```bash
python smoke_test.py
```
