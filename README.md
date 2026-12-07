# torch-spyre

[![PyPI version](https://img.shields.io/pypi/v/torch-spyre.svg?style=flat-square)](https://pypi.org/project/torch-spyre/)
[![Python version](https://img.shields.io/pypi/pyversions/torch-spyre.svg?style=flat-square)](https://pypi.org/project/torch-spyre/)
[![License](https://img.shields.io/github/license/samyalderson/torch-spyre?style=flat-square)](https://github.com/samyalderson/torch-spyre/blob/main/LICENSE)
[![Build Status](https://img.shields.io/github/actions/workflow/status/samyalderson/torch-spyre/ci.yml?branch=main&style=flat-square)](https://github.com/samyalderson/torch-spyre/actions)
[![Downloads](https://img.shields.io/pypi/dm/torch-spyre?style=flat-square)](https://pypistats.org/packages/torch-spyre)

> **torch-spyre** – A lightweight, high‑performance library that extends PyTorch with a set of utilities for fast prototyping, research, and production‑grade deep‑learning pipelines.

---

## Table of Contents

- [Features](#features)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Documentation](#documentation)
- [Architecture Overview](#architecture-overview)
- [Contributing](#contributing)
- [License](#license)
- [Contact & Support](#contact--support)

---

## Features

- **Improved Documentation** – Comprehensive API reference, tutorials, and best‑practice guides.
- **Better Examples** – Ready‑to‑run notebooks covering common use‑cases (vision, NLP, reinforcement learning).
- **Clear Usage** – Intuitive, PyTorch‑native APIs with type hints and minimal boilerplate.
- **Modular Design** – Plug‑and‑play components for data loading, model building, training loops, and logging.
- **Performance‑Focused** – Optimised CUDA kernels and native PyTorch ops for speed‑critical workloads.

---

## Installation

torch-spyre is distributed via PyPI and can be installed with `pip` or `conda`.

```bash
# Using pip (recommended)
pip install torch-spyre

# Or, install the latest development version from GitHub
pip install git+https://github.com/samyalderson/torch-spyre.git
```

**Optional dependencies**

| Feature | Extra | Install command |
|---------|-------|-----------------|
| Distributed training | `dist` | `pip install torch-spyre[dist]` |
| Visualization (TensorBoard, Matplotlib) | `viz` | `pip install torch-spyre[viz]` |
| ONNX export | `onnx` | `pip install torch-spyre[onnx]` |

torch-spyre requires **Python ≥3.9** and **PyTorch ≥2.0**.

---

## Quick Start

Below is a minimal example that demonstrates the typical workflow:

```python
import torch
from torch_spyre import Trainer, ModelBuilder, DataModule

# 1️⃣ Define a simple model
class Net(torch.nn.Module):
    def __init__(self, hidden_dim: int = 128):
        super().__init__()
        self.net = torch.nn.Sequential(
            torch.nn.Flatten(),
            torch.nn.Linear(28 * 28, hidden_dim),
            torch.nn.ReLU(),
            torch.nn.Linear(hidden_dim, 10),
        )

    def forward(self, x):
        return self.net(x)

# 2️⃣ Prepare data (MNIST in this case)
datamodule = DataModule.from_torchvision(
    name="MNIST",
    batch_size=64,
    num_workers=4,
    transform=torchvision.transforms.ToTensor(),
)

# 3️⃣ Build a trainer
trainer = Trainer(
    max_epochs=5,
    accelerator="gpu",      # or "cpu"
    precision=16,           # mixed‑precision training
    log_dir="./logs",
)

# 4️⃣ Train!
trainer.fit(model=Net(), datamodule=datamodule)
```

### Running the Example

```bash
python examples/mnist_classification.py
```

All example scripts are located in the [`examples/`](https://github.com/samyalderson/torch-spyre/tree/main/examples) directory and are fully documented.

---

## Documentation

The full documentation, including API reference, tutorials, and FAQ, is hosted on **Read the Docs**:

➡️ <https://torch-spyre.readthedocs.io/>

Key sections:

- **Getting Started** – Step‑by‑step guide for newcomers.
- **API Reference** – Detailed description of every class, function, and module.
- **Tutorials** – End‑to‑end notebooks for vision, NLP, and reinforcement learning.
- **Best Practices** – Tips on scaling, profiling, and deploying models.

---

## Architecture Overview

torch-spyre follows a **modular, layered architecture** that mirrors PyTorch’s design while adding higher‑level abstractions.

```
┌─────────────────────────────────────┐
│            torch_spyre               │
│   ┌───────────────────────────────┐ │
│   │   Core (torch_spyre.core)       │ │
│   │   • Trainer                     │ │
│   │   • Callback system             │ │
│   └───────────────────────────────┘ │
│   ┌───────────────────────────────┐ │
│   │   Data (torch_spyre.data)       │ │
│   │   • DataModule (torchvision,   │ │
│   │       custom datasets)          │ │
│   └───────────────────────────────┘ │
│   ┌───────────────────────────────┐ │
│   │   Models (torch_spyre.models)   │ │
│   │   • ModelBuilder                │ │
│   │   • Pre‑built architectures     │ │
│   └───────────────────────────────┘ │
│   ┌───────────────────────────────┐ │
│   │   Utils (torch_spyre.utils)     │ │
│   │   • Logging, Checkpointing      │ │
│   │   • Mixed‑precision helpers     │ │
│   └───────────────────────────────┘ │
└─────────────────────────────────────┘
```

- **Core** – Orchestrates training loops, integrates callbacks (early stopping, learning‑rate schedulers, etc.), and abstracts device handling.
- **Data** – Provides a unified `DataModule` API that works with native PyTorch `Dataset`s, `torchvision`, and custom pipelines.
- **Models** – Offers a `ModelBuilder` for rapid prototyping and a collection of reference architectures (ResNet, Transformer, etc.).
- **Utils** – Logging (TensorBoard, CSV), checkpointing, and helper utilities for reproducibility.

All components are **type‑annotated** and **fully test‑covered** (≥95% coverage).

---

## Contributing

Contributions are welcome! Please read our guidelines before getting started.

### Development Setup

```bash
# Clone the repo
git clone https://github.com/samyalderson/torch-spyre.git
cd torch-spyre

# Create a virtual environment
python -m venv .venv
source .venv/bin/activate   # on Windows: .venv\Scripts\activate

# Install the package in editable mode with dev dependencies
pip install -e ".[dev]"
```

### Workflow

1. **Fork** the repository and create a new branch (`git checkout -b feature/awesome-feature`).
2. Write **unit tests** for any new functionality (tests live in `tests/`).
3. Ensure **style compliance** with `ruff` and **type checking** with `mypy`:
   ```bash
   ruff check .
   mypy torch_spyre
   ```
4. Run the full test suite:
   ```bash
   pytest -v --cov=torch_spyre
   ```
5. Open a **Pull Request** targeting `main`. Include a concise description, reference any related issues, and ensure CI passes.

### Code of Conduct

We adhere to the **Contributor Covenant v2.0**. By participating, you agree to uphold a respectful and inclusive community.

---

## License

`torch-spyre` is licensed under the **MIT License**. See the full license text in the [LICENSE](https://github.com/samyalderson/torch-spyre/blob/main/LICENSE) file.

```
MIT License

Copyright (c) 2026 Samy Alderson

Permission is hereby granted, free of charge, to any person obtaining a copy...
```

---

## Contact & Support

- **Author**: Samy Alderson – [GitHub](https://github.com/samyalderson) • [Twitter @samyalder](https://twitter.com/samyalder)
- **Issues & Feature Requests**: Use the GitHub [Issues](https://github.com/samyalderson/torch-spyre/issues) tracker.
- **Discussion**: Join the community on the `#torch-spyre` channel of the PyTorch Discord server.

---

*Happy coding with torch‑spyre!*