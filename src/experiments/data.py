"""MNIST / Fashion-MNIST loading, preprocessed the way Q-DIBA does it.

28x28 images -> 16x16 by average pooling -> flattened to 256 values in [0, 1]
(amplitude encoding into 8 qubits happens inside the model).

Files are downloaded once into `data/<name>/` and read with a small IDX parser,
so torchvision is not needed. If every mirror fails (e.g. offline), download
the four .gz files by hand and put them in that folder.
"""
from __future__ import annotations

import gzip
import os
import urllib.request

import numpy as np
import torch
import torch.nn.functional as F

FILES = {
    "train_x": "train-images-idx3-ubyte.gz",
    "train_y": "train-labels-idx1-ubyte.gz",
    "test_x": "t10k-images-idx3-ubyte.gz",
    "test_y": "t10k-labels-idx1-ubyte.gz",
}
MIRRORS = {
    "mnist": [
        "https://ossci-datasets.s3.amazonaws.com/mnist/",
        "https://storage.googleapis.com/cvdf-datasets/mnist/",
        "https://raw.githubusercontent.com/fgnt/mnist/master/",
    ],
    "fmnist": [
        "http://fashion-mnist.s3-website.eu-central-1.amazonaws.com/",
        "https://raw.githubusercontent.com/zalandoresearch/fashion-mnist/master/data/fashion/",
    ],
}


def _download(name: str, root: str) -> str:
    folder = os.path.join(root, name)
    os.makedirs(folder, exist_ok=True)
    for fname in FILES.values():
        path = os.path.join(folder, fname)
        if os.path.exists(path):
            continue
        last_err = None
        for base in MIRRORS[name]:
            try:
                urllib.request.urlretrieve(base + fname, path)
                break
            except Exception as e:  # try the next mirror
                last_err = e
                if os.path.exists(path):
                    os.remove(path)
        else:
            raise RuntimeError(f"Could not download {fname} for {name}: {last_err}. "
                               f"Put the file in {folder} by hand.")
    return folder


def _read_idx(path: str) -> np.ndarray:
    with gzip.open(path, "rb") as f:
        data = f.read()
    ndim = data[3]
    dims = [int.from_bytes(data[4 + 4 * i: 8 + 4 * i], "big") for i in range(ndim)]
    return np.frombuffer(data, dtype=np.uint8, offset=4 + 4 * ndim).reshape(dims).copy()


def pool_images(x: np.ndarray, side: int = 16) -> np.ndarray:
    """(N, 28, 28) uint8 -> (N, side*side) float32 in [0, 1] via average pooling."""
    t = torch.as_tensor(x, dtype=torch.float32).unsqueeze(1) / 255.0
    t = F.adaptive_avg_pool2d(t, side)
    return t.reshape(len(x), -1).numpy()


def load_dataset(name: str = "mnist", root: str = "data", side: int = 16,
                 n_train: int | None = None, n_test: int | None = None, seed: int = 0):
    """Returns Xtr, ytr, Xte, yte as numpy arrays (X float32 (N, side*side), y int64).

    n_train / n_test take a random stratified-ish subset (random permutation).
    """
    if name not in MIRRORS:
        raise ValueError(f"dataset must be one of {list(MIRRORS)}")
    folder = _download(name, root)
    xtr = _read_idx(os.path.join(folder, FILES["train_x"]))
    ytr = _read_idx(os.path.join(folder, FILES["train_y"])).astype(np.int64)
    xte = _read_idx(os.path.join(folder, FILES["test_x"]))
    yte = _read_idx(os.path.join(folder, FILES["test_y"])).astype(np.int64)
    rng = np.random.default_rng(seed)
    if n_train is not None and n_train < len(xtr):
        idx = rng.permutation(len(xtr))[:n_train]
        xtr, ytr = xtr[idx], ytr[idx]
    if n_test is not None and n_test < len(xte):
        idx = rng.permutation(len(xte))[:n_test]
        xte, yte = xte[idx], yte[idx]
    return pool_images(xtr, side), ytr, pool_images(xte, side), yte
