# FileSentry

A small, cross-platform Python tool for finding empty and large files.

## Features

- Find empty files.
- Find files above a configurable size threshold.
- Report filesystem access errors when possible.
- Read-only scanning: no files are deleted or modified.
- Works on Windows and Linux.

## Requirements

Python 3.10 or newer. No third-party packages required.

## Usage

On Windows:

```powershell
py filesentry.py "C:\path\to\folder"
```

On Linux:

```bash
python3 filesentry.py "/path/to/folder"
```

Set a custom size threshold in MB:

```bash
python3 filesentry.py ./my-folder --min-size-mb 50
```

The default threshold is 100 MB.

## Limitations

FileSentry is an early-stage project. Files may change during a scan,
and some filesystem errors may prevent complete inspection.
Always review the output before making storage decisions.

## Contributing

Bug reports, suggestions, documentation improvements, and tested
code contributions are welcome. Please describe the problem and
the steps needed to reproduce it.

## License

This project is distributed under the MIT License.
See the LICENSE file.
