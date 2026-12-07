# Machine learning

DocGen uses two local models served by Ollama. Nothing is sent to an external API.

| Model | Job | Origin |
|---|---|---|
| `tinyllama-po` | Extract `issuing_company_name`, `technology`, `trainer_name` from PO text | TinyLlama-1.1B, QLoRA fine-tuned |
| `llama3.2:3b` | Refine the free-text contribution line on internship certificates | Off the shelf, prompted |

## Why fine-tune a 1.1B model

Client POs have no standard layout, and names appear next to distractors (vendor, trainer, institution). Regex fails on those, a large model is too heavy for the target laptops, and a hosted API would break the offline requirement. A small model fine-tuned on the exact task fits in about 1.1 GB and returns JSON in a fraction of the time.

## Training setup (as documented by the team)

| Item | Value |
|---|---|
| Base | TinyLlama-1.1B |
| Method | QLoRA, LoRA r=32, alpha=64 |
| Framework | Axolotl on Google Colab (Unsloth was tried first and failed) |
| Optimiser | `adamw_bnb_8bit`, lr 3e-4, cosine schedule |
| Batch | micro-batch 4, gradient accumulation 4 |
| Precision | fp16 |
| Epochs | 8 |
| Data | 300 to 400 synthetic POs generated with Faker over three layout renderers, with distractor vendor and trainer names; 90/10 split |
| Training loss | 0.65 at the start, about 0.00002 at the end |
| Export | merged, converted to GGUF q8_0 (about 1.1 GB) |
| Serving | Ollama with Alpaca template, baked system prompt, temperature 0 |

## Honest limitations

- A final loss near zero on synthetic data means the model fits the generator's templates. It says nothing about real-world accuracy, and no held-out accuracy figure is published here because none was measured on real POs.
- The training scripts, logs and weights are **not in this repository**. They live in the training notebook environment, so this page documents configuration only.
- The application never trusts the model: regex runs first, and every field is reviewed by a person.

Next step on the roadmap: a held-out set of real, anonymised POs and field-level exact-match accuracy.
