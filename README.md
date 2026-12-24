# Glenda Maid

**Glenda Maid** It helps clean temporary files

## Features

- Clean temporary files and folders.
- Skip files that are locked or inaccessible.
- Handle file deletion errors without stopping the entire process.
- Command-line interface (CLI).
- Lightweight and easy to use.

## Requirements

- Windows 10 / Windows 11
- Python 3
- [uv – Python Package Manager](https://docs.astral.sh/uv/)

## Installation

### 1. Install uv

Download and install uv from:

https://docs.astral.sh/uv/getting-started/installation/

Verify the installation:

```powershell
uv --version
```

### 2. Install project dependencies

Open PowerShell in the project directory:

```powershell
uv sync
```

### 3. Build executable

Run the following command:

```powershell
uv run pyinstaller `
  --onedir `
  --clean `
  --name "Glenda Maid" `
  --noconfirm `
  --icon "assets\maid.ico" `
  --version-file "version_info.txt" `
  --paths src `
  --collect-submodules glenda_mic_lock `
  --collect-submodules comtypes `
  src/glenda_maid/main.py
```

**Note:** Ensure that all required source files, assets, and `version_info.txt` are available before building.

### 4. Build output

After a successful build, the executable will be located in:

```text
dist/
└── Glenda Maid/
    ├── Glenda Maid.exe
    └── _internal/
```

Keep the entire `Glenda Maid` folder together. Do not move the EXE out of its `_internal` directory structure.

## Installation & Startup

To make Glenda Maid launch automatically when Windows starts:

1. Build the executable using the command above.
2. Open the `dist` folder.
3. Copy the entire `Glenda Maid` folder to your preferred permanent location, for example:

```text
C:\Program Files\Glenda Maid\
```

4. Press `Win + R`.
5. Type:

```text
shell:startup
```

6. Press Enter.
7. Right-click inside the Startup folder and select **New → Shortcut**.
8. Browse to the executable:

```text
C:\Program Files\Glenda Maid\Glenda Maid.exe
```

9. Name the shortcut `Glenda Maid`.
10. Click Finish.

Glenda Maid will now launch automatically when you sign in to Windows.

**Important:** Copy the entire application folder to its permanent location before creating the Startup shortcut. Do not create the shortcut pointing to a temporary build directory.

## Uninstallation

To stop Glenda Maid from launching automatically:

1. Press `Win + R`.
2. Type `shell:startup`.
3. Delete the Glenda Maid shortcut.

To uninstall the application, delete the `Glenda Maid` application folder from its installation location.

## Notes

- Glenda Maid does not require forced Administrator privileges.
- Some Windows temporary files may not be accessible without elevated permissions.
- Files currently in use by Windows or other applications may be skipped.
- Keep the application files together to ensure proper operation.

---

**Glenda Maid**  
*Windows Maintenance Utility*