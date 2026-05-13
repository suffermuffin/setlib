# Setlib

`setlib` is a Python library designed to simplify the setup of environment paths and logging configurations. It leverages `pydantic` for settings management and provides a flexible logging setup with options for both file and console logging.

## Features

- **Environment Path Setup**: Easily add custom paths to the Python path.
- **Format Presets**: Choose from `simple`, `rich` (with ANSI colors), `minimal`, or `default` logging formats.
- **Separate Log Levels**: Configure different log levels for file and console handlers independently.
- **Flexible Logging**: Configure logging to file and/or console with rotating file handler support.
- **Environment Variable Support**: Load settings from environment variables using `.env` files.

## Installation

To install `setlib`, you can use `pip`:

```sh
pip install -e . setlib
```

## Usage

### Basic Setup

```python
from setlib import setup_environment

# This will set up both the Python path and logging
setup_environment()
```

### Configuration

Settings are loaded from environment variables or a `.env` file. Create a `.env` file to customize:

```env
PYTHONPATH=/path/to/your/code

# Console logging settings
LOG_FMT=rich              # Options: simple, rich, default, minimal
LOG_LEVEL=INFO            # Log level: DEBUG, INFO, WARNING, ERROR, CRITICAL
LOG_TO_FILE=true          # Enable file logging
LOG_TO_CONSOLE=true       # Enable console logging

# Rotating file handler settings
RFH_FMT=simple            # Format for file logs
RFH_LEVEL=DEBUG           # File log level
RFH_FILENAME=logs/app.log # Log file path
RFH_MAXBYTES=5000000      # Max file size in bytes before rotation
RFH_BACKUPCOUNT=3         # Number of backup files to keep
RFH_ENCODING=utf8         # File encoding
RFH_MODE=a                # File mode (a = append)
RFH_DELAY=false           # Delay file handler creation
RFH_ERRORS=null           # Error handling strategy
```

### Functions

- **`setup_environment()`** - Sets up both Python path and logging
- **`setup_path()`** - Adds `PYTHONPATH` to `sys.path`
- **`setup_logging()`** - Configures logging for console and/or file
- **`setup_file_logging(logger)`** - Add rotating file handler to a logger
- **`setup_console_logging(logger)`** - Add console handler to a logger
- **`set_logger_level(name, level)`** - Set log level for a specific logger
- **`remove_handlers(logger)`** - Clear all handlers from a logger

### Format Options

- **`simple`** - `"%(asctime)s | %(levelname)-8s | %(name)-25s | %(message)s"`
- **`rich`** - `simple` format with ANSI color codes
- **`minimal`** - `"%(asctime)s : %(levelname)s : %(name)s : %(message)s"`
- **`default`** - Standard Python logging format