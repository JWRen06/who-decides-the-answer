# Manuscript source

[Read the preprint](../paper.pdf) · [Repository overview](../README.md) · [Score replay](../replay/)

## Build

Run the following command from this directory with [Tectonic](https://tectonic-typesetting.github.io/) installed.

```bash
tectonic main.tex
```

The build produces `main.pdf`. Copy it to the repository root as `paper.pdf` to refresh the public copy. The first build may download TeX packages. The included PDF was built with Tectonic 0.17.0. The anonymous preprint uses the ICML preprint notice without a contact block.

## Source map

| File | Contents |
| --- | --- |
| `main.tex` | Abstract, introduction, diagnostic protocol and two evaluation errors |
| `competition.tex` | Score competition and autoregressive generation |
| `ending.tex` | Related work, discussion and impact statement |
| `supplement.tex` | Appendix entry point for `protocol.tex`, `evaluation.tex` and `additional.tex` |
| `references.bib` | Bibliography |
| `figures/` | Four vector figures, a PNG preview and the plotting script |

The files `icml2027.sty`, `icml2027.bst` and `fancyhdr.sty` come from the [ICML 2027 author kit](https://media.icml.cc/Conferences/ICML2027/styles/icml2027.zip).

## Optional figure regeneration

The build uses the included PDFs. To regenerate them, install Matplotlib and run the first command below. The second command uses Poppler to refresh the README preview.

```bash
python figures/draw.py
pdftoppm -singlefile -scale-to 1480 -png figures/cross.pdf figures/cross
```
