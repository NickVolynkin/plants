# Plants

A personal plant collection, mostly succulents and cacti: one page per
plant, with its identification, photos, observations and potting mix.

**Website: https://nickvolynkin.github.io/plants/**

The pages are exported from a private repository and built with
[Sphinx](https://www.sphinx-doc.org/) and the [Furo](https://github.com/pradyunsg/furo)
theme. Every push to `main` publishes the site on GitHub Pages
(`.github/workflows/pages.yml`).

To build it locally:

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
make livehtml    # http://127.0.0.1:9000
```
