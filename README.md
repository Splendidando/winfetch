# winfetch

![Python](https://img.shields.io/badge/python-3.10+-blue.svg)
![Platform](https://img.shields.io/badge/platform-Windows-0078D6.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

A fast, lightweight system information CLI tool for Windows written in Python.

![winfetch preview](assets/preview.png)

## Features

* **Fast Registry Lookup:** Retrieves CPU, GPU, and motherboard/laptop info directly via `winreg` without slow WMI/PowerShell overhead.
* **Clean Terminal UI:** Styled dual-column layout powered by `rich`.
* **System Metrics:** Displays OS version, Host, Uptime, CPU, GPU, RAM, Disk usage, and Battery status (automatically hidden on desktop PCs).

## Installation

### Quick Install (PowerShell)
Download the latest standalone binary and add it to your user `PATH` automatically:
```powershell
irm https://raw.githubusercontent.com/Splendidando/winfetch/master/install.ps1 | iex
```

### Using `uv`

```bash
uv tool install git+https://github.com/Splendidando/winfetch
```

### Using `pip`

```bash
pip install git+https://github.com/Splendidando/winfetch
```

### Manual Download

Download `winfetch.exe` directly from the [Releases](https://github.com/Splendidando/winfetch/releases) page.

## Usage

Simply run the command in any terminal (Windows Terminal, PowerShell, or Command Prompt):

```bash
winfetch
```

## License

This project is licensed under the [MIT License](https://www.google.com/search?q=LICENSE).