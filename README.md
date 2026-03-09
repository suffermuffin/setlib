# Setlib

`setlib` is a Python library designed to simplify the setup of environment paths and logging configurations. It leverages `pydantic` for settings management and provides a flexible logging setup with options for both file and console logging.

## Features

- **Environment Path Setup**: Easily add custom paths to the Python path.
- **Logging Configuration**: Configure logging to file and/or console with customizable formats and levels.
- **Quiet Noisy Loggers**: Suppress verbose logging from specific libraries like `minio`, `pika`, and `matplotlib`.
- **Environment Variable Support**: Load settings from environment variables using `.env` files.

## Installation

To install `setlib`, you can use `pip`:

```sh
pip install -e . setlib
```

## Usage

### Basic Setup

1. **Create a `.env` file** (optional) to override default settings:

    ```env
    PYTHONPATH=/path/to/your/code
    LOG_LEVEL=DEBUG
    LOG_FILE=logs/myapp.log
    LOG_TO_FILE=true
    LOG_TO_CONSOLE=true

2. **Either use default settings**
    ```env
    PYTHONPATH=.
    LOG_LEVEL=INFO
    LOG_FILE=logs/app.log
    LOG_CONFIG=None
    LOG_TO_FILE=true
    LOG_TO_CONSOLE=true
    ```

3. **Or use your own config**
    ```env
    LOG_CONFIG="<path/to/your/config.json>"
    ```

    Note: `LOG_CONFIG` is optional. If provided, it should be a path to a JSON file containing logging configuration.