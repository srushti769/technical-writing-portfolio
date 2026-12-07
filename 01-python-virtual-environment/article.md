# How to Create and Use a Python Virtual Environment on Windows

Have you ever installed a package for one Python project and broken another? A virtual environment prevents this. It gives each project its own set of packages, so projects never clash.

In this tutorial, you will create, activate, and use a virtual environment on Windows. It takes about 10 minutes, and you do not need any prior experience.

## What You Will Learn

By the end of this tutorial, you will know how to:

- Create a virtual environment with one command.
- Activate it and confirm that it works.
- Install a package inside it.
- Save your project's packages to a file.
- Deactivate the environment when you finish.

## What Is a Virtual Environment?

A virtual environment is an isolated folder that holds its own copy of Python tools and packages. Think of it as a separate toolbox for each project. Your web scraper gets one toolbox, your data project gets another, and the tools never get mixed up.

Two terms appear throughout this tutorial:

- **Package:** a bundle of code written by someone else that you can add to your project, such as `requests`.
- **Dependency:** a package your project needs in order to run.

> **Using macOS or Linux?** The activation command is different on those systems. This tutorial covers Windows only.

## Prerequisites

Before you start, make sure you have:

- Python installed on your computer
- Visual Studio Code (VS Code), or any other terminal you like
- An empty project folder

To set up your project folder in VS Code:

1. Create a new folder on your computer, for example `venv-demo`.
2. Open VS Code and select **File → Open Folder**.
3. Choose your new folder and click **Select Folder**.
4. Open the terminal by pressing **Ctrl + `** (the backtick key, above Tab).

On Windows, the VS Code terminal uses PowerShell by default. The commands in this tutorial also work in Command Prompt.

## Step 1: Check Your Python Version

In your terminal, run this command:

```powershell
python --version
```

This tells you which version of Python is installed. You should see output similar to this:

```
Python 3.14.6
```

Your version number may be different, and that is fine. If you see an error instead, Python is not installed or is not added to your system PATH. See the Troubleshooting section at the end of this tutorial.

![Terminal showing the Python version](images/01-check-python-version.png)

## Step 2: Create the Virtual Environment

Run this command inside your project folder:

```powershell
python -m venv venv
```

This command tells Python to run its built-in `venv` module and create an environment in a folder named `venv`. The command takes a few seconds and prints nothing when it finishes. Look at the Explorer panel in VS Code, and you will see a new `venv` folder.

![The new venv folder in the project](images/02-create-venv.png)

## Step 3: Activate the Environment

Activating the environment tells your terminal to use the Python and packages inside the `venv` folder. Run:

```powershell
venv\Scripts\activate
```

Look at the start of your terminal line. You should now see `(venv)` before the folder path. This label tells you the environment is active.

![Terminal showing (venv) after activation](images/03-activate-venv.png)

If you see an error about scripts being disabled, go to the Troubleshooting section at the end of this tutorial.

## Step 4: Install a Package

With the environment active, install a package. This tutorial uses `requests`, a popular library for working with web APIs:

```powershell
pip install requests
```

Pip downloads `requests` and the other packages it needs. You will see several lines of output. When it finishes, the last line begins with "Successfully installed" and lists the packages.

These packages are installed inside your `venv` folder only. Your system-wide Python stays clean.

![Output of pip install requests](images/04-install-requests.png)

## Step 5: View Installed Packages

To see everything installed in your environment, run:

```powershell
pip list
```

You will see a table of package names and versions. It includes `requests`, the packages it needs, and `pip` itself.

![Output of pip list](images/05-pip-list.png)

## Step 6: Save Your Dependencies

Other people (and your future self) need to know which packages your project uses. Save them to a file with this command:

```powershell
pip freeze > requirements.txt
```

This creates a file named `requirements.txt` in your project folder. Open it, and you will see a list of packages with exact version numbers. Mine looks like this:

```
certifi==2026.11.20
charset-normalizer==3.5.3
idna==3.21
requests==2.34.2
urllib3==2.8.0
```

Your version numbers may be different, depending on when you install the packages.

Anyone can recreate your environment later by running `pip install -r requirements.txt`.

![The requirements.txt file](images/06-requirements-file.png)

## Step 7: Deactivate the Environment

When you finish working, leave the environment by running:

```powershell
deactivate
```

The `(venv)` label disappears from your terminal line. Your terminal now uses your system-wide Python again.

![Terminal after deactivating](images/08-deactivate.png)

To work on the project again later, run the activate command from Step 3. If you no longer need the environment, you can delete the `venv` folder. Your `requirements.txt` file lets you rebuild it at any time.

## Tip: Keep the venv Folder Out of GitHub

If you upload your project to GitHub, do not upload the `venv` folder. It contains thousands of files that anyone can recreate from `requirements.txt`. Create a file named `.gitignore` in your project folder and add this line:

```
venv/
```

Git will now ignore the `venv` folder. Share `requirements.txt` instead.

## Troubleshooting

### Error: "running scripts is disabled on this system"

Some Windows computers show this error when you activate the environment.

**What it means:** By default, Windows PowerShell blocks scripts from running. The activation command uses a script, so PowerShell may refuse it.

**Fix:** Run this command, then try activating again:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

If PowerShell asks you to confirm, type `Y` and press Enter. This changes the setting for your user account only.

### Error: "python is not recognized as a command"

**What it means:** Windows cannot find Python.

**Fix:** Try `py --version` first. If that works, use `py` in place of `python` in this tutorial. If it does not work, reinstall Python from python.org and tick **Add Python to PATH** on the first setup screen. Then close and reopen your terminal.

## Summary

You learned how to:

1. Check your Python version
2. Create a virtual environment with `python -m venv venv`
3. Activate it and confirm with the `(venv)` label
4. Install a package with `pip install`
5. Save dependencies with `pip freeze > requirements.txt`
6. Deactivate the environment

Every new Python project should start with its own virtual environment. It is a small habit that prevents big problems.

## Next Steps

Try creating a second virtual environment in a different folder and install a different package there. Then compare the `pip list` output of both. You will see that each environment is completely separate.