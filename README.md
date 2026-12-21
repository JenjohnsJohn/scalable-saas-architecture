# scalable-saas-architecture

Share a worker queue fairly across tenant backlogs.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

A single FIFO queue lets a busy tenant occupy every early slot. Preserve order within each tenant and switch workers gradually to round-robin dispatch. Call `schedule({"A":[1,2],"B":[3]})` from app.py to serve B before the second A job.

## Limitations

Finite in-memory batches and equal job weights. Runtime fairness depends on execution cost.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
