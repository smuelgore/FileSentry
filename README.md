# FileSentry

A small, cross-platform Python tool for finding empty and large files.

## Features

- Find empty files.
- Find files at or above a configurable size threshold.
- Report filesystem access errors when possible.
- Read-only scanning: no files are deleted or modified.
- Works on Windows and Linux; requires Python 3.10 or newer.
- Uses only the Python standard library.

## Usage

From the repository root, run:

```powershell
py FileSentry/filesentry.py "C:\path\to\folder"
```

On Linux or macOS:

```bash
python3 FileSentry/filesentry.py "/path/to/folder"
```

Set a custom size threshold in megabytes (default: 100 MB):

```powershell
py FileSentry/filesentry.py .\test-data --min-size-mb 0.000001
```

The threshold is inclusive: a file exactly that size is reported. Empty files are listed separately.

## Run the tests

From the repository root:

```powershell
py -m unittest discover -s tests -v
```

## Limitations

FileSentry is an early-stage project. It skips symbolic links, and files may change during a scan. Filesystem permissions or other errors may prevent complete inspection. Review the output before making storage decisions.

## Contributing

Bug reports, suggestions, documentation improvements, and tested code contributions are welcome. Please describe the problem and the steps needed to reproduce it.

## License

This project is distributed under the MIT License. See [LICENSE](FileSentry/LICENSE).
