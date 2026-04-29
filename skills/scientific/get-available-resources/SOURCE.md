# Source

**Skill:** `get-available-resources`

**Description:** This skill should be used at the start of any computationally intensive scientific task to detect and report available system resources (CPU cores, GPUs, memory, disk space). It creates a JSON file with resource information and strategic recommendations that inform computational approach decisions such as whether to use parallel processing (joblib, multiprocessing), out-of-core computing (Dask, Zarr), GPU acceleration (PyTorch, JAX), or memory-efficient strategies. Use this skill before running analyses, training models, processing large datasets, or any task where resource constraints matter.

**Collection:** K-Dense-AI Scientific Skills

**Upstream repository:** https://github.com/K-Dense-AI/claude-scientific-skills

**Upstream path:** `scientific-skills/get-available-resources`

This skill was imported from its upstream source. Refer to the upstream
repository's LICENSE for the terms under which this skill may be used,
modified, and redistributed. The original LICENSE file (if present in
the upstream) has been included alongside this SOURCE.md.
