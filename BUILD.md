# Building the Standalone Application

To create a single, standalone executable file that works without requiring Python or any dependencies to be installed on the target machine, use **PyInstaller**.

## Prerequisites

You must have the dependencies installed in your development environment:

```bash
pip install -r requirements.txt
pip install pyinstaller
```

## Important Note on Cross-Platform Building

PyInstaller creates executables for the **operating system it is currently running on**. 

- To create a **Windows `.exe`**, you must run the build command on a **Windows** machine.
- To create a **macOS `.app`**, you must run the build command on a **macOS** machine.
- This tool cannot "cross-compile" (e.g., you cannot create a Windows `.exe` from Linux).

  ## Build Commands

### For Windows (Run in PowerShell or Command Prompt)
```bash
pyinstaller --noconsole --onefile --add-data "customtkinter;customtkinter" password-generator-gui.py
```

### For macOS (Run in Terminal)
```bash
pyinstaller --noconsole --onefile --add-data "customtkinter:customtkinter" password-generator-gui.py
```

## What the flags mean:
- `--noconsole` (or `--windowed`): Prevents a terminal/command prompt window from opening in the background when you launch the application.
- `--onefile`: Bundles everything (the Python interpreter, your code, and all libraries like `customtkinter`) into a single, portable executable file.

 ## Where to find your app
Once the build process completes, your standalone application will be located in the newly created `dist/` directory.
- **Windows**: `dist/password-generator-gui.exe`
- **macOS**: `dist/password-generator-gui.app` (or just `password-generator-gui` executable)

## Important: customtkinter Data Files
The `--add-data` flag is crucial for bundling `customtkinter` theme files. Without it, the application may fail to launch or display incorrectly on other machines.
