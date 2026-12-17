# bd-phone-normalizer

[![CI](https://github.com/rahmatanik/bd-phone-normalizer/actions/workflows/ci.yml/badge.svg)](https://github.com/rahmatanik/bd-phone-normalizer/actions/workflows/ci.yml) ![Python](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white) ![Stdlib only](https://img.shields.io/badge/dependencies-stdlib%20only-brightgreen) ![License](https://img.shields.io/badge/license-MIT-blue)

Phone numbers in Bangladeshi forms, CRMs and WooCommerce orders arrive in every format imaginable —
`01712345678`, `+880 1712-345678`, `8801712345678`, `1712345678`. SMS gateways, WhatsApp APIs and CRMs
like GoHighLevel want **E.164** (`+8801712345678`). This library fixes that.

- Parse/validate any common format → `+8801XXXXXXXXX`
- Operator prefix lookup (Grameenphone, Banglalink, Robi, Teletalk)
- Masking for logs/receipts (`01712****78`)
- Extract numbers from free text
- CLI to clean a CSV column and flag invalid rows

## Usage

```python
from bd_phone import parse, normalize, extract_all

normalize("+880 1712-345678")            # '+8801712345678'
normalize("8801712345678", "national")   # '01712345678'
parse("01812345678").operator            # 'Robi'
extract_all("call me 01712345678 or 01912-345678")
```

```bash
bd-phone check 01712345678 +8801812345678 0123
bd-phone csv orders.csv orders_clean.csv --column billing_phone --add-operator
```

> Operator is based on the original prefix; numbers can be ported between operators (MNP), so treat it as a hint.

## Development

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e .
python -m unittest discover -s tests -v
```

## License

MIT © Rahmat Ullah
