# Client Server App
Very simple client-server application demonstrating real-time communication, via a slider use.

Example use cases of the slider :
- **Smart home control**: a user adjusts a slider to change the brightness of a lamp or the target temperature of a thermostat
- **Video game parameter control**: a player adjusts a slider to change a character attribute (e.g. movement speed, power level, or camera sensitivity)

## Configuration

1. Create a virtual environment :
    ```
    python -m venv venv
    venv/Scripts/activate
    ```

   * You can check installed dependencies with : `pip list`
   * For deactivate virtual environment : `deactivate`

2. Install requirements:

    ```
    pip install -r requirements.txt
    ```

## Execution

1. Execute with : `python app.py`
2. Check results @ :
   - indicated port (to test : move the slider)
   - logs in terminal
