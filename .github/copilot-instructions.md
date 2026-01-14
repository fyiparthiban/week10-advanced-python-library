# Copilot Instructions for Advanced Python Library

## Overview
This project is an advanced Python library that demonstrates key concepts such as decorators, generators, and type hints. It is structured to facilitate easy understanding and usage of these concepts through practical examples.

## Architecture
- **Core Components**: The main functionalities are encapsulated in the `my_advanced_lib.core` module, which includes:
  - **Decorators**: Implemented in `decorators.py`, providing retry mechanisms and other utilities.
  - **Generators**: Implemented in `generators.py`, offering efficient data handling through generator functions.

## Developer Workflows
- **Testing**: Use `pytest` to run tests located in the `tests` directory. The tests cover both decorators and generators, ensuring functionality and reliability.
  - Run tests with the command:
    ```bash
    pytest
    ```

## Project-Specific Conventions
- **Decorators**: The `retry` decorator is a key feature, allowing functions to be retried on failure. It is defined in `decorators.py` and can be used as follows:
  ```python
  @retry(max_attempts=3)
  def my_function():
      # function logic
  ```

- **Generators**: The library includes a Fibonacci generator and a batch generator, which can be utilized for efficient data processing. Example usage:
  ```python
  for number in fibonacci():
      print(number)
  ```

## Integration Points
- The library is designed to be modular, allowing integration with other Python projects. The core components can be imported and used independently.

## External Dependencies
- Ensure that `pytest` is installed for testing. This can be done via the `requirements-dev.txt` file.

## Key Files/Directories
- **Core Logic**: `src/my_advanced_lib/core/`
- **Tests**: `tests/`
- **Documentation**: `README.md` provides an overview of the project and its features.

---

This document serves as a guide for AI coding agents to understand and navigate the codebase effectively. Please provide feedback on any unclear or incomplete sections to iterate further.