# Deciding arbitrary finite additions on a moving sandpile front

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions. [Physics Commons PC-90336](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90336).

[13-page proof](proof.pdf) · [Source](submission/proof.md) · [Test output](check_output.txt) · [Research log](log.md) · [Selected technical record](trace/actions.jsonl)

**Partial solution.** For Lupercio's six-site moving-front table and arbitrary independent switches of three-row bands, the paper gives a pointwise stabilization decision for every finite nonnegative addition. It also decides existence of a periodic upper solution in any specified period direction for arbitrary periodic backgrounds. A negative answer to the latter test does not imply explosion of the original plane input. The general planar decision remains open.

## Run the planar decision procedure

For the original table the row pairs at y modulo 3 equal to 0, 1, 2 respectively are (3,3), (2,3), (3,0), in even/odd column order. Use Python 3.12.3 from this directory:

```sh
python3 -I -B submission/front.py < submission/example.json
```

[Input](submission/example.json): one JSON object with `additions` a list of [x,y,grains] integer triples, grains nonnegative, and optionally `queries` a list of [x,y] coordinates. Duplicate additions are summed. Output for this example:

```json
{"pointwise": true, "counts_zero_stack": [2, 1, 1, 0, 1]}
```

The Boolean applies to **all** bit stacks in the paper, so no stack need be provided. Queried counts apply only to the original zero-bit stack. A false result means every site fires infinitely often; then no counts are returned. The program does not simulate the empty gaps between distant sources.

## Independent checks

There is no official checking program. Run with assertions enabled:

```sh
python3 -I -B submission/simulate.py
python3 -I -B submission/cylinder.py
```

The first uses just the standard library. It makes legal firings in finite boxes with sinks for 236 inputs on three stacks and compares the results to the decision and the proven cap. The second uses SymPy 1.14.0 and checks the symbol cancellations and local inequalities in §§7–12, including a wrong-phase control. It does **not** build the large general window automaton. The proof is independent of these finite diagnostics.

Rebuild the paper with Pandoc and TeX Live (New TX):

```sh
pandoc submission/proof.md -o proof.pdf -H style.tex -V geometry:margin=20mm -V papersize:a4 -V fontsize=11pt -V colorlinks=true -V fontfamily:newtxtext
```

OpenAI Codex (gpt-6.3-astra xhigh) for literature comparison, research, proofs, implementation, checks and writing. The two listed contributors supplied supervision and computing resources equally. Text/data CC BY 4.0, code Apache-2.0. External works retain their own licenses.
