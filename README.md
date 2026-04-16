# mlflow-inhouse

A minimal Python project to demonstrate MLflow experiment tracking and OpenAI autologging.

## Project Overview

This project sets up an MLflow experiment named `my-experiment` and enables autologging for OpenAI models using MLflow. It is intended as a starting point for tracking machine learning experiments in-house.

## Features
- Uses MLflow for experiment tracking
- Sets up an experiment called `my-experiment`
- Enables OpenAI autologging via MLflow

## Requirements
- Python >= 3.12
- mlflow >= 3.11.1

## Installation

1. Clone the repository:
   ```bash
   git clone <repo-url>
   cd mlflow-inhouse
   ```
2. (Recommended) Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   # or, if using pyproject.toml:
   pip install .
   ```

## Usage

Run the main script to initialize the experiment and enable autologging:

```bash
python main.py
```

## File Structure
- `main.py`: Sets up MLflow experiment and OpenAI autologging
- `pyproject.toml`: Project metadata and dependencies
- `README.md`: Project documentation

## License
Add your license information here.
