# Day 2 · Core AI, SLMs and vLLM

**By the end of the day:** your app answers questions through React → Express → agent, you know which model should answer which request, and you can prove it with numbers from your own project.

| File | What it is |
| --- | --- |
| [Day02_Core_AI_SLMs_vLLM.pdf](Day02_Core_AI_SLMs_vLLM.pdf) | The 42-slide deck, from basics to advanced use cases |
| [day2_concepts.ipynb](https://colab.research.google.com/github/ParthShuklaa/pwc-ai-pilot-sessions/blob/main/day-02-core-ai-slms-vllm/day2_concepts.ipynb) | Concept demos in Colab, no setup or keys needed: [open in Colab](https://colab.research.google.com/github/ParthShuklaa/pwc-ai-pilot-sessions/blob/main/day-02-core-ai-slms-vllm/day2_concepts.ipynb) |
| [glossary.md](glossary.md) | 31 terms you'll hear today, each with where it appears in your repo |
| [troubleshooting.md](troubleshooting.md) | Fixes for the 12 most common lab problems |

## What you'll master and what you'll understand

**Master (hands-on, checked by the evening evaluation):** count tokens and pick a temperature · search by meaning with embeddings · compare SLM and LLM on your own data · tune the router threshold and justify it · call any model from Python and Node by base URL · read a chain's step trace.

**Understand (concepts for decisions):** attention · pre-training, SFT, RLHF/DPO · LoRA, distillation, quantization · PagedAttention and batching · advanced serving patterns.

## Topics and slides

| Section | Slides | Demo |
| --- | --- | --- |
| Kick-off: architecture, the 4 endpoints, glossary | 1–6 | |
| Core AI: tokens, embeddings, sampling, context window | 7–15 | Demos 1 and 1b |
| Model training: stages, LoRA, distillation, quantization, RAG vs prompt vs fine-tune | 16–21 | Exercise |
| SLMs and the router | 22–28 | Demos 3 and 4 |
| Serving with vLLM, the MERN bridge | 29–33 | Demo 2 |
| Chains, industry use cases, basic to advanced | 34–39 | Demo 5 |
| Troubleshooting, lab, wrap-up | 40–42 | Lab |

## Demos (run from `agent-service/` in your own repo)

| Demo | Command |
| --- | --- |
| 1 Sampling and tokens | `python -m app.sampling "Summarise our leave policy in one line"` |
| 1b Embeddings | `python ../demos/day2/demo6_embeddings.py` · Node: `cd ../api && npm run bridge:embeddings` |
| 2 vLLM serving | `python ../demos/day2/demo2_vllm_load.py` · Node: `cd ../api && npm run bridge:vllm` (needs a running model) |
| 3 SLM vs GPT-4o | `python -m app.compare` |
| 4 Router | `python ../demos/day2/demo4_router.py` |
| 5 LCEL chain | `python ../demos/day2/demo5_chain.py "Can I carry forward unused leave?"` |

Everything runs in mock mode first (no keys; simulated latency and cost). Set `MODE=live` in `.env` when the endpoints are ready.

## Lab and submission

Follow `docs/DAY2_LAB.md` in your repo. By 5:00 pm:

```bash
python tools/check_progress.py --day 2
git add -A && git commit -m "Day 2: comparison, threshold, decision note"
git tag day2-submit && git push && git push --tags
```

Your Day 2 evidence: `reports/day2_comparison.csv`, `reports/day2_summary.json`, `docs/decision_note.md` and your threshold in `projects/<id>/project.yaml`.
