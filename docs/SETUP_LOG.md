# Project setup log
If you wish to reproduce, debug, or simply gain deeper understand of the project, then this document might give you insight into how this project is managed in terms of resources and dependencies. By reading this document you will be able to seamlessly build upon and tailor it to you needs.

## Create repository | 2025-11-14
Created empty repository on GitHub with visibility set to private. Then I cloned the repository on my machine (WSL) using ssh. I later added a basic directory structure - this may change in the future. The figure bellow shows the project's initial structure:

```ruby
.
├── README.md
├── backend
├── docs
│   ├── SETUP_LOG.csv
│   └── SETUP_LOG.md
└── frontend

```

## Dependency management | 2025-11-14
As we decided to build the backend using **Django** we need a framework to manage Python dependencies and virtual environments. There are several alternatives, but I found **Python Poetry** the simplest, as it provides a detailed, human-readable documentation.

### Poetry capabilities
TODO

### Required installations
Installing `peotry` required `pipx`. You can find instructions on: [pipx.pypa.io](https://pipx.pypa.io/latest/installation/). After installing `pipx` follow the [instructions](https://python-poetry.org/docs/) for installing `poetry`. Now that I had the required setup I started to initialize the backend.


