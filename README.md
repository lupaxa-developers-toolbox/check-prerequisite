<p align="center">
  <a href="https://github.com/lupaxa-developers-toolbox">
    <img src="https://raw.githubusercontent.com/the-lupaxa-project/brand-assets/master/logos/organisations/developers-toolbox/readme-logo.png" alt="Developers Toolbox" />
  </a>
</p>

<h1 align="center">Check Prerequisite</h1>

Check Prerequisite looks up a list of commands before a tool starts work. It returns the full path of each command, or reports every name that is not installed.

The PyPI name is `lupaxa-check-prerequisite`. The import path is `lupaxa.check_prerequisite`.

A command is found with `PATH`. An entry that starts with `~` is expanded to the user directory first. The check uses `shutil.which`, so the path is the same binary a later subprocess would start when it searches `PATH`.

## Install

```bash
pip install lupaxa-check-prerequisite
```

Requires Python 3.11 or newer.

From a checkout of this repository:

```bash
pip install -e .
```

## Usage

```python
import sys

from lupaxa.check_prerequisite import PrerequisiteCheckError, check_prerequisite

try:
    paths = check_prerequisite(["python", "git"])
except PrerequisiteCheckError as err:
    print("Prerequisite check failed:")
    print(err)
    for error in err.errors:
        print(error)
    sys.exit(1)

print(paths["python"])
```

`paths` maps each command name to its full path, in the order the names were given. Use that path when you start a subprocess so the binary you run is the one that was checked.

## Success

When every name is installed, `check_prerequisite` returns a dictionary and does not raise.

```python
paths = check_prerequisite(["python", "git"])
```

The keys are the names you passed. The values are the full paths found on this machine:

```text
{
    "python": "/usr/bin/python",
    "git": "/usr/bin/git",
}
```

Those paths are an example. On another machine `git` might be `/opt/homebrew/bin/git`.

An empty list is a success and returns `{}`.

```python
check_prerequisite([])  # {}
```

## Failure Messages

When any name is missing, `check_prerequisite` raises `PrerequisiteCheckError`. It does not return the paths it already found.

`errors` lists one message per missing command, in the order the names were given. A command that was found is omitted from that list.

`str(err)` is the count, then the same messages joined with a comma.

One missing command, with the rest of the list still checked:

```python
check_prerequisite(["python", "git", "curl"])
```

If `python` and `curl` exist and `git` does not:

```text
git is not installed
```

```text
1 error(s) found: git is not installed
```

The first line is `err.errors[0]`. The second line is `str(err)`.

Two missing commands:

```python
check_prerequisite(["python", "git"])
```

If neither name is installed:

```text
python is not installed
git is not installed
```

```text
2 error(s) found: python is not installed, git is not installed
```

## Fail Fast

`fail_fast` defaults to `False`, which checks the whole list. Pass `fail_fast=True` to stop at the first missing command. Later names are not looked up, and `errors` contains only that one message.

The message ends with `(fail fast)`. A single error then means the check stopped early, so the rest of the list was not examined.

```python
check_prerequisite(["python", "git", "curl", "make"], fail_fast=True)
```

If `python` exists and `git` does not, `curl` and `make` are not checked:

```text
git is not installed (fail fast)
```

```text
1 error(s) found: git is not installed (fail fast)
```

<a href="https://github.com/the-lupaxa-project">
  <img src="https://raw.githubusercontent.com/the-lupaxa-project/brand-assets/master/logos/components/footer-for-child-orgs.svg" alt="The Lupaxa Project Footer" width="100%" />
</a>
