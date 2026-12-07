# Toulouse Business School

Nicolas Vannson, PhD

Toulouse, October 2026

This repo contains two folders:

* PYTHON_101 is an introduction to Python.
* PYTHON_102 covers data visualisation, SQL databases, a small web application
  (Streamlit), a REST API (Flask) and a pre-trained model (Hugging Face).

This repo will also contain all the courses in PDF.

## Getting started & prerequisites

Please complete the following steps before the first class:

1. **Install an IDE**: download and install [Visual Studio Code](https://code.visualstudio.com).
2. **Install Python**: download Python [VERSION TO FILL] from [python.org](https://www.python.org/downloads/).
   *⚠️ **Windows users:** check the box **"Add python.exe to PATH"** at the bottom of the installer window before clicking "Install Now".*
3. **Install the Python extension**: in VS Code, open the Extensions tab (`Ctrl+Shift+X` or `Cmd+Shift+X`), search for **Python** (by Microsoft) and click Install.
4. **Install [Git](https://git-scm.com/downloads)** and check it with `git --version` in a terminal.
5. **Clone this repo**: `git clone https://github.com/MEMAUDATA/tbs_python.git`
6. **Create and activate a virtual environment** in the `tbs_python` folder:
   * macOS: `python3 -m venv .venv` then `source .venv/bin/activate`
   * Windows: `py -m venv .venv` then `.venv\Scripts\Activate.ps1`

   `(.venv)` must appear at the beginning of the terminal line.
7. **Install the packages** (with the virtual environment activated, in the `tbs_python` folder):
   * `pip install -r requirements.txt`
   * `pip install -r requirements_model.txt` (needed for the last exercise of PYTHON_102: large download, do it before day 3)
8. **Check your installation**: create a file `hello.py` containing `print("Hello world!")`,
   save it and click the play button (top right). You should see `Hello world!` in the terminal.

## License & terms of use

Two licenses apply, depending on the type of file:

* **Code & exercises (`.py`, `.ipynb`)**: [MIT License](LICENSE). You are free to reuse, modify and distribute the code, provided the copyright notice is included.
* **Course materials (`.ppt`, `.pdf`, docs)**: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
  * **Attribution (BY):** credit *Nicolas Vannson, PhD* if you share or reference these materials.
  * **NonCommercial (NC):** no commercial use or resale.
  * **ShareAlike (SA):** if you remix or build upon the material, distribute your contributions under the same license.

Third-party images and data keep their own licenses.