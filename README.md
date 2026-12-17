# Happy Kostadin

[![PyPI Downloads](https://static.pepy.tech/personalized-badge/happy-kostadin?period=total&units=INTERNATIONAL_SYSTEM&left_color=BLACK&right_color=GREEN&left_text=downloads)](https://pepy.tech/projects/happy-kostadin)
[![Python 3.9](https://img.shields.io/badge/python-3.9-blue.svg)](https://www.python.org/downloads/release/python-390/)
[![Python 3.10](https://img.shields.io/badge/python-3.10-blue.svg)](https://www.python.org/downloads/release/python-3100/)
[![Python 3.11](https://img.shields.io/badge/python-3.11-blue.svg)](https://www.python.org/downloads/release/python-3110/)
[![Python 3.12](https://img.shields.io/badge/python-3.12-blue.svg)](https://www.python.org/downloads/release/python-3120/)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/downloads/release/python-3130/)
[![Python 3.14](https://img.shields.io/badge/python-3.14-blue.svg)](https://www.python.org/downloads/release/python-3140/)
[![Python 3.15](https://img.shields.io/badge/python-3.15-blue.svg)](https://www.python.org/downloads/release/python-3150/)

If you have files with CRLF line endings it can create problems. 

## Install

```bash
uv tool install happy-kostadin
```

## Use as check

Happy_kostadin is a CLI tool. Navigate to the project you want to check and run the following:

```bash
happy_kostadin
```

If you want to specify a path you can specify it

```bash
happy_kostadin your\path\here
```

For legacy reasons you can also do this with the `-p` and `--path` flag.

```bash
happy_kostadin -p your\path\here
happy_kostadin --path your\path\here
```

## Use as formatter

Happy_kostadin can also be used as formatter with the flag `-f` or `--fix`

```bash
happy_kostadin your\path\here --fix
```

### Select what files to include

happy_kostadin uses the `pyproject.toml` in the folder it ran from.
If in there there is the following it will only look for files ending the allowed post-fixes.

```toml
[tool.happy_kostadin]
allowed-post-fixes = [
  ".py",
  ".md",
  ".gitignore",
]
```

If this not present all files will scanned.

# Credits

- Tom Nijhof-Verhees
