# Python Core and Advanced Handbook

A beginner-to-intermediate Python learning resource organized as a modular textbook, notebooks, scripts, exercises, and small capstone examples.

The material progresses from Python setup and built-in types through control flow, sequences, collections, functions, reliable programs, data structures, and introductory data workflows.

## What is included

- Chapter-based Markdown textbook.
- Python scripts and Jupyter notebooks.
- Practice exercises and source examples.
- Data-library examples and introductory data-science learning paths.
- Small capstone project guides.

The repository distinguishes existing source material from proposed future learning topics. Read the chapter notes and inspect the linked source notebooks to understand which examples are implemented.

## Chapter map

1. Python Basics
2. Control Flow
3. Text and Sequences
4. Collections
5. Functions and Reusable Code
6. Reliable Programs
7. Data Structures
8. Data Libraries
9. Data Science Roadmap
10. Practice and Assessment
11. Capstone Projects

The canonical chapter content is stored under `PYTHON_TEXTBOOK/`.

## Read the textbook

No Python installation is required to read the Markdown chapters.

1. Open `PYTHON_TEXTBOOK/Chapter_01_Python_Basics/01_Introduction_and_Setup.md`.
2. Continue through the chapter folders in order.
3. Work through the exercises and compare explanations with the included source scripts and notebooks.

## Run scripts and notebooks

1. Open the extracted project folder in VS Code or another Python editor.
2. Select a Python interpreter.
3. For notebooks, select a matching Jupyter kernel.
4. Run a `.py` script with the selected interpreter or execute notebook cells in order.

There is no single project-wide dependency installation command in this package. Some data-library notebooks use packages such as pandas, NumPy, Matplotlib, Seaborn, and an Excel writer. Install only the packages required by the specific notebook you plan to run, in the environment selected for that notebook.

Example environment setup:

```bash
python -m venv .venv
```

**Windows PowerShell**
```powershell
.\.venv\Scripts\Activate.ps1
```

**Git Bash**
```bash
source .venv/Scripts/activate
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

For a notebook that requires Jupyter:

```bash
python -m pip install jupyter
```

Install the relevant data libraries only when needed, for example:

```bash
python -m pip install pandas numpy matplotlib seaborn openpyxl
```

Then launch Jupyter:

```bash
jupyter lab
```

## Repository structure

```text
PYTHON_TEXTBOOK/
├── Chapter_01_Python_Basics/
├── Chapter_02_Control_Flow/
├── Chapter_03_Text_and_Sequences/
├── Chapter_04_Collections/
├── Chapter_05_Functions_and_Reusable_Code/
├── Chapter_06_Reliable_Programs/
├── Chapter_07_Data_Structures/
├── Chapter_08_Data_Libraries/
├── Chapter_09_Data_Science_Roadmap/
├── Chapter_10_Practice_and_Assessment/
└── Chapter_11_Capstone_Projects/
```

The package also includes source-material folders such as `Python_101_Crash_Course_Codanic/`, `college_work/`, and `unithana_python/`.

## Visualizer note

Some older documentation referenced graph and trie HTML visualizers that are not present in the supplied project files. Those links are intentionally not repeated here; no replacement files are assumed to exist.

## License

See the included `LICENSE` file.
