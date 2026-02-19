# Artemis - Moon Rover Simulator

A Python application that simulates Moon rovers navigating on a moon surface based on command sequences. Inspired by the Mars Rover Kata.

## Description

Artemis is a command-line application that reads rover positions and movement commands from a file, simulates their
movements on a defined moon surface, and outputs their final positions. The project uses dependency injection (wireup)
and follows clean architecture principles with a clear domain model.

## Installation

```bash
# Install dependencies using uv
uv sync --all-extras
```

## Usage

```bash
# Run the application using uv
uv run artemis ./src/input.txt 
```

## Tests

```bash
# Run unit tests using uv
uv run pytest
```
