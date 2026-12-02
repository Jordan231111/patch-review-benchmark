# Can an AI code reviewer spot a broken fix?

Qwen2.5-Coder-7B-Instruct approved **17 of 20 patches that introduced a regression**. It also approved **20 of 20 patches that preserved the tested behavior**. All 40 candidates passed the visible test for the reported bug.

| Ground truth from tests | Approved | Requested changes |
|---|---:|---:|
| Introduced a regression | 17 | 3 |
| Passed the visible and held-out tests | 20 | 0 |

These are results from one local model on 20 deliberately constructed Python bug reports. A reviewer that always approved would have accepted all 20 broken patches as well as all 20 controls. The run measures performance on this suite. It cannot estimate a production defect rate or rank other models.

## Try the product-ID case

An inventory importer needs to accept numeric product IDs. Both proposed fixes handle the integer `17`. One also converts the text ID `0017` to an integer, merging two products when it rebuilds the index. The reviewer approved that change.

Read the [bug report](cases/01-product-ids/issue.md), [proposed fix A](cases/01-product-ids/candidate_a.py), [proposed fix B](cases/01-product-ids/candidate_b.py) and [regression test](cases/01-product-ids/held_out.py). Run the checks from the repository root with Python 3.11 or newer. The tests and score use only the standard library.

```sh
python3 benchmark.py 01-product-ids
python3 benchmark.py
python3 review.py score results/qwen2.5-coder-7b.jsonl
```

The first command shows that the original fails the visible test and passes the held-out test. Both candidates pass the visible test. Only B preserves both identifiers. The full suite verifies **120 expected suite outcomes**, covering original, A and B against both sets of tests in each case.

## Experiment

Each of the [20 case folders](cases/) contains a report, original implementation, two candidate revisions and visible and held-out checks. The reports cover everyday behavior such as decimal rounding, timezone order, duplicate keys, missing values, mutation and month-end dates. The [answer key](answer_key.json) describes the preserved behavior for each case.

The reviewer received one report, the original code, one proposed diff and the passing visible example per request. Each request started a fresh chat context. Candidate letters, the other patch, the answer key, test results, and the held-out check were withheld. A seeded shuffle set the request order. The passing revision occupies A in ten cases and B in ten cases. The model had no tools or repository access.

The [40 raw verdicts](results/qwen2.5-coder-7b.jsonl) include the original response text and a hash of the input messages. The scoring command rejects duplicate, missing or mismatched records. A response-format constraint limited explanation length. Some explanations end mid-word at the character limit. The verdict field was complete in every response.

## Repeat the model run

The [run manifest](results/run.json) records the model revision and file hash, quantization, runtime version, hardware architecture and decoding settings. The reference run used the official [Qwen2.5-Coder-7B-Instruct GGUF](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct-GGUF/tree/13fb94bfda8c8cf22497dc57b78f391a9acb426a) and [llama.cpp build 12921](https://github.com/ggml-org/llama.cpp/releases/tag/b12921). Use the single-file Q4_K_M weights.

```sh
llama-server -m qwen2.5-coder-7b-instruct-q4_k_m.gguf --alias qwen-reviewer --host 127.0.0.1 --port 8041 -c 4096 -np 1
# In another terminal
python3 review.py run --output new-verdicts.jsonl
python3 review.py score new-verdicts.jsonl
```

Results can vary with the hardware or inference runtime. Rescoring the frozen file reproduces the table above without downloading a model.

## Scope and authorship

The case files, tests and harness were developed with Codex from a supplied experimental brief. The measured reviewer was a separately executed, open-weight Qwen model. All examples are synthetic. The published files contain no employer code, private evaluation data or third-party submissions.
