# Code structure: how the user lays out ML code

Measured from `~/Research/ripe`: `main` (Dec 2026) and the six orphan branches `convolution`, `diffusion`, `gan`, `normalizing-flow`, `transformer`, `vae` (Jan 2026), each a separate codebase built from the same template. Read it before implementing, improving, or explaining code in one of the user's ML repos. **When `main` and an older branch differ, `main` is the current convention.** In a repo with its own established structure, match that repo; this file is the default for the user's own projects and the yardstick for judging structure.

The two priorities behind everything below: **a clean module graph** (each part has one job and one entry point, so the whole thing reads as a small directed graph) and **replicable over clever** (every run is reproducible from one config file and a seed, with explicit code over abstraction).

## 1. The module graph

```
setup/cfg/<family>_<dataset>.yml ──▶ Config ──┬──▶ Logger  (saved/<run>/: cfg.yml, stdout.txt, <epoch>/metrics.json, checkpoints)
                                              │      ▲
                                              ▼      │ logger.save(trainer)
┌──────────────────────────── Trainer ─────────────────────────────┐
│  Dataset ──batch {x, y, …}──▶ Model ──outputs──▶ Loss            │
│                                 ▲                   │ scalar     │
│                                 └── step() ── Optimizer ◀─┘      │
│  metrics {train, val, test}: dicts on the Trainer                │
└──────────────────────────────────────────────────────────────────┘
```

| Module | Lives in | Entry point | Reads |
|---|---|---|---|
| Config | `setup/cfg/__init__.py` | `Config(path, resume)` | the YAML; fills `name`, `log.savedir`, seed |
| Dataset | `src/dataset/<dataset>.py` | `init_dataloader(cfg["dataset"])` | `run.dataset` |
| Model | `src/model/<family>.py` | `init_model(cfg["model"])` | `run.model` |
| Loss | `src/loss/loss.py` (+ `regularization.py`) | `init_loss(cfg["loss"])` | `run.loss` |
| Optimizer | `src/optimizer/__init__.py` | `init_optimizer(cfg["optimizer"], model)` | `run.optimizer` |
| Trainer | `src/trainer/<family>.py` | `Trainer(**cfg["run"])`, dispatched in `Trainer.__new__` | `run.*` |
| Logger | `src/logger.py` | `Logger(cfg)` | top-level `log` |

**Adding a model family touches exactly:** a model file, a trainer file, a config, and three registrations: a `case` in `init_model`, a branch in `Trainer.__new__`, and a `case` in `init_loss` if the loss is new. Nothing else should need editing; if it does, say why.

## 2. Config is the only interface

- **Every hyperparameter lives in the YAML.** `main.py` takes only `--cfg` (plus `--resume`, `--profile`), which is what lets `sweep.py` generate one config per trial. A value hardcoded in Python is a value no sweep can reach.
- **Config nesting mirrors object nesting.** `model.generator` / `model.discriminator` (GAN), `model.encoder` / `model.decoder` (VAE), `model.coupling_layer.mlp` (NICE), `model.attention_block` (GPT-2). Each constructor receives its section as keyword arguments: `self.generator = self.Generator(**kwargs["generator"])`.
- **Factories are `match name:` blocks.** Each pops `name` (and `checkpoint`), prints `Loading Model: <Name>`, constructs from the rest, loads the checkpoint if one is set, and raises on an unknown name. No registries, decorators, or reflection.
- **Every key carries a comment** saying what it is and its valid values (`n_gpus: 0  # 0 = cpu, 1 = cuda:0, >1 = multi-gpu`).
- **Coupled fields are asserted, not trusted.** GPT-2's trainer asserts `model.block_size == dataset.block_size` and `model.vocab_size == dataset.vocab_size` in `__init__`, so a mismatch fails at construction rather than partway through training.
- **Shapes come from the config** (`input_shape: [1, 28, 28]`), never from a literal in the code.

## 3. Data

- **A batch is a dict:** `{"x": …, "y": …}`, plus extra keys for paired data (`"gen"` for a barcode); unlabeled datasets omit `"y"`. Trainers read keys, never tuple positions, so a dataset with more inputs needs no trainer change.
- **A dataset factory returns `(splits, collate)`:** a dict with `train`, `val`, `test` (extra splits allowed) and the collate that builds the dict. `init_dataset` applies subsampling; `init_dataloader` builds the loaders.
- **Splits:** keep a published split when there is one. Otherwise carve val out of train, stratified by label (`src/dataset/split.py`, seeded from the top-level `seed`). The older branches used `random_split`; `main` replaced it with stratification.
- **Augmentation is online and train-only**, configured under `run.dataset.augmentation`, with `0` disabling a step.
- Data lives under `./data`, so code runs from the repo root.

## 4. Models

- **One `nn.Module` per family, with its parts as nested classes:** `GAN.Generator` / `GAN.Discriminator`, `VAE.Encoder` / `VAE.Decoder`, `NICE.CouplingLayer` (with its own nested `MLP`), `GPT2.AttentionBlock.MultiHeadAttention`. A reader finds the whole model in one file, top-down.
- **`forward` handles its own reshaping:** flatten with `torch.flatten(x, start_dim=1)` inside `forward`, never in the dataset or trainer, and reshape outputs from `self.input_shape`.
- **`forward` returns what the loss needs:** `(x_recon, mu, logvar)` for a VAE, `(z, log_likelihood)` for a flow, logits for a classifier.
- **Generative models expose `sample(n)`** under `torch.no_grad()`, returning data-shaped tensors.
- **MLP stacks are built from three parallel lists,** `dimensions`, `normalizations`, `activations`, looping `Linear` → optional `BatchNorm1d` → `activation(name)` from `src/utils.py` (`""` is `Identity`).
- **Docstrings state the math and its source:** "Eq (10) in Kingma's paper", "Simplest finite normalizing flow model by Dinh 2014", the steps of `forward` as a numbered list.
- Fixed tensors are `register_buffer`s (NICE's masks, GPT-2's causal mask); alternating training uses a `toggle_grad(enable)` method.

## 5. Losses

- **A loss is a class in `src/loss/loss.py`** subclassing `Loss`, chosen by a `case` in `init_loss`, with a docstring giving the formula and its source (`ELBO`: "-ELBO = NLL + KL, Eq (10)").
- **Multi-term objectives: one function or module per term,** each a literal transcription with its sign as written; the trainer reads the coefficients from `run.loss.<term>` and does the weighting.
- **The reduction is a decision, stated where it's made.** `loss.py` defaults to `reduction='sum'`, which ties the learning-rate range to the batch size; several trainers compute a `mean` inline instead. Don't mix them silently: say which one a loss uses and what that means for the learning rate.

## 6. Trainers

- **One subclass of `Trainer` per family,** with a type-hinted class attribute (`model: GAN`) so editors know the model's methods.
- **A `_metrics` template dict** (one key per loss term, plus `total_loss`, counts, `time`), deep-copied into `metrics["train" | "val" | "test"]` at the start of each pass.
- **`train`, `val`, `test` share one shape:** deepcopy the template, start a timer, `model.train()` or `model.eval()`, loop over the loader with tqdm writing to the original terminal stream, accumulate, set `average_loss = total_loss / len(dataset)`, store the dict, return it. `@torch.enable_grad` on `train`, `@torch.no_grad` on `val`/`test`.
- **A sanity pass before training.** `main` defines a nested `Stage` enum with an `EVAL` member, and `main.py` calls `trainer.train(stage=trainer.Stage.EVAL)`, a pass with no update and no epoch increment, before the first epoch. (The older branches used `train(initial=True)` for the same thing.) The epoch counter increments only on updating passes.
- **Family-specific procedure lives in the trainer:** EMA weights (DDPM), the critic ratio `n_critic` (GAN), dequantization (NICE), push (ProtoPNet), each with its hyperparameter read from `run.*`.
- **Plots are trainer methods returning a figure** (`predict_batch`, `sample_digits`); the logger calls them under `log.diagnose`.

## 7. `main.py` and logging

`main.py` is the run, top to bottom: Logger, then Trainer from the config sections, the sanity pass plus `val`, `logger.save` for epoch 0, `trainer.run(logger)` for the training epochs, then a final `train`, `val`, the one `test`, and a last save. `Logger` reads the **top-level** `log` section; it writes `cfg.yml` (the resolved config), `stdout.txt`, `metrics.json` every epoch, checkpoints every `log.checkpoint.every`, and wandb logs flattened to `<split>.<metric>`.

## 8. Style

- **2-space indentation, no hard wrapping** (global CLAUDE.md); match a file that uses something else.
- `match`/`case` for dispatch, keyword-argument construction from config dicts, type hints on tensors (`x: Tensor`).
- **No frameworks:** none of the seven codebases uses Lightning, Hydra, `accelerate`, or OmegaConf. Training loops are explicit and readable.
- New Python environments use `uv` (ME.md); the older branches' READMEs still show conda.

## Gotchas: counterexamples in the branches, not patterns to copy

- **The VAE hardcodes `x_recon.reshape(-1, 1, 28, 28)`** in `forward` while `sample` correctly uses `self.input_shape`; on any non-MNIST shape it breaks. Shapes come from the config.
- **The GAN trainer computes its losses inline and never calls `self.loss`**, while the config's `loss.name: "adversarial"` maps to `MSE` in `init_loss`. The config claims a loss the code doesn't use. Losses belong in `src/loss/`, and the configured loss must be the one that runs.
- **The GAN's `val` and `test` both loop over `self.train_dl`** (`src/trainer/gan.py:98`, `:139` on that branch), a copy-paste slip, so its "test" numbers are training numbers. Each pass must use its own loader.
- **YAML parses `1e-3` (no decimal point) as a string.** Consumers cast with `float(...)` (`init_optimizer` does, for some keys); write `1.0e-3` in new configs, and cast at the consumer for any new numeric key.
