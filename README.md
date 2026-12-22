# Who Decides the Answer?
### Diagnosing Decision Dependence in Language Models

[Read the paper (PDF)](paper.pdf) · [Reproduce the main comparisons](replay/) · [LaTeX source](latex/)

**An answer can stay correct while the information it follows changes. An edit can also produce the intended answer even when the model would give that answer for every tested alternative.** We study both errors in Qwen3-4B, Qwen3-8B and Gemma-3-4B-it.

## How the test works

At a fixed Transformer block, we pair the residual state at the response position with the key–value cache of earlier tokens from another question. When the two inputs support different answers, we can test which one the model follows. After a successful edit, we hold the edited state fixed and reverse the cache target. We call this second check *swap-back*.

![A four-by-four grid shows choices following rows before an edit and columns afterwards. The original diagonal stays correct. Reversing the cache target separates tracking from a fixed choice.](latex/figures/cross.png)

In this example, trains 7 and 1 leave from gate 617 on Monday (A) and gate 929 on Friday (B). The four original answers remain correct. All eight pairings in which the two inputs disagree reverse their choices.

## What we observed

| Setting | Observation | Why it matters |
| --- | --- | --- |
| Qwen3-4B · Rail | In **238 of 272** layouts with all four original answers correct before and after editing, every conflict switched from state to cache. | Stable accuracy can hide a change in dependence. |
| Gemma-3-4B-it · Storage | **512 of 561** states with at least one target hit made the same change across all four caches. | A single hit is compatible with a fixed response. |
| Qwen3-4B · Rail | In **41 of 238** strict switches, the cache-aligned score contrast declined. The state-aligned contrast fell further. | Winning depends on relative advantage. |
| Qwen3-8B · Rail | Reading only letter scores at the newline suggested **1,232** additional successful pairs. All recorded output sequences stayed identical. | The readout position can change the conclusion. |

On fresh Qwen3-8B tables, we also tested whether a target reversal predicts success on two new targets better than an equally costly repeated observation. The balanced accuracy difference was **+4.53 percentage points** on Rail (95% interval 2.58 to 6.60) and **−0.71** on Storage (−6.23 to 4.72). The paper separates this prediction task from the local diagnostic and examines numerical generation on 16 adapted TAT-QA tables.

## Reproduce the score analyses

From the repository root, with Python 3.10 or later in a virtual environment, run

```bash
python -m pip install -r replay/requirements.txt
python replay/reproduce.py
```

A successful run ends with `All replay checks passed.` The script uses saved candidate scores and table-level counts. No GPU, model weights or network access are needed after installing NumPy. The [data guide](replay/README.md) lists the covered comparisons and the limits of the replay. Full model inference and token-level generation traces are outside this release.

## Build the paper

The [source directory](latex/README.md) contains the manuscript, bibliography, four vector figures and their plotting script. This repository contains an anonymous research preprint.
