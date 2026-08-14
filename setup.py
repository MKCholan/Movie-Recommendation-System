try:
    import importlib
    setuptools = importlib.import_module("setuptools")
    setup = setuptools.setup
except (ImportError, ModuleNotFoundError):
    raise ImportError("setuptools is required to run setup.py")

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

AUTHOR_NAME = 'M K Cholan'
SRC_REPO = 'src'
LIST_OF_REQUIREMENTS = ['streamlit']

setup(
    name = SRC_REPO,
    version = "0.0.1",
    author = AUTHOR_NAME,
    author_email = 'mkcholan1@gmail.com',
    description = 'A small example package for movies recommendation',
    long_description = long_description,
    long_description_content_type = "text/markdown",
    packages = [SRC_REPO],  
    python_requires = ">=3.7",
    install_requires = LIST_OF_REQUIREMENTS,
)