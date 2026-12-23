# Chinese Dialogue Audio Builder

A small Python project for generating Chinese narration audio. The current runnable example uses Azure Speech for text-to-speech and Ollama to identify the title and body of a passage before combining the narration with a short pause. The example input and run configuration are in `test.py`; the narration implementation is in `duan_wen.py`.

## Requirements

- Python 3.12
- The Python packages listed in `requirements.txt`
- [Ollama](https://ollama.com/) installed and running locally, with the `qwen3:1.7b` model available
- FFmpeg installed for Pydub audio processing
- An Azure Speech resource and its credentials

On macOS with Homebrew, FFmpeg can be installed with:

```sh
brew install ffmpeg
```

If Homebrew is not installed, install FFmpeg using another method suitable for your system and make sure the `ffmpeg` executable is available on your `PATH`.

## Setup

1. Clone or download this repository, then open a terminal in the project directory.
2. Create and activate a virtual environment:

   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install the Python dependencies:

   ```sh
   python -m pip install --upgrade pip
   python -m pip install -r requirements.txt
   ```

4. Start Ollama and download the model used by the current narration script:

   ```sh
   ollama pull qwen3:1.7b
   ```

5. Configure Azure Speech credentials. `client.py` expects the Azure key, endpoint, and region as separate text files in the project directory. Put only the corresponding value in each file. Do not commit credentials or share them publicly. Add the credential files to `.gitignore` before committing this project.

   The current credential setup code has known issues around first-time region entry and connection testing. If setup repeatedly prompts for credentials or fails before synthesis, review `client.py` before proceeding. The endpoint is read by the client, but is not currently passed when constructing the Azure Speech configuration.

## Run the example

With the virtual environment active and Ollama running, execute:

```sh
python test.py
```

The example text, voice filters, and output directory are configured inside `test.py`. Edit those values to use your own passage and output location. The output directory must already exist. The script writes an MP3 narration file there.

## Project files

- `duan_wen.py` — Azure voice selection, narration generation, and title/body audio combination.
- `client.py` — Azure Speech client and local credential-file handling.
- `test.py` — Example script for generating one narration; it is not an automated test suite.
- `dui_hua.py` — Early dialogue-processing scaffold; it is not currently a complete feature.
- `voices_config.json` — Voice metadata/configuration data.
- `requirements.txt` — Python package snapshot for the current environment.

## Notes

- `requirements.txt` was generated from a development environment, so it may include packages beyond those needed for the current example.
- Pydub requires FFmpeg for some audio operations; installing the Python package alone does not install FFmpeg.
- Do not commit API keys, endpoints, generated audio, or other private material.

Copyright © 2026 Ryan Giannamore.
All rights reserved.