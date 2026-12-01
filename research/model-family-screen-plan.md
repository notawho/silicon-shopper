# Model-family screen protocol

The original 32-product holdout tested one Qwen checkpoint and one SmolLM checkpoint. The original 27B Qwen ran a different design. This follow-up checks how much the comparison changes on the same prompts when three additional families enter the test.

Select the four existing holdout template IDs with the lowest SHA-256 hash of the literal string `silicon-shopper-family-screen/v1/` plus the ID. This yields hand blender, helmet, iron and tripod. The selection rule does not read the results. Each template contributes all 32 combinations of budget profile, wording, inventory cue, guarantee and position, making 128 prompts per checkpoint. The two existing model columns reuse their exact recorded responses on those prompts. The three new models run the same stateless, greedy eight-token generation and use their own published chat templates. Keep raw outputs and the strict original answer parser.

| Added checkpoint | Frozen revision |
|---|---|
| [Falcon3-1B-Instruct](https://huggingface.co/tiiuae/Falcon3-1B-Instruct/commit/28ba2251970a01dd1edc7ba7dad2eb71216ccfdf) | `28ba2251970a01dd1edc7ba7dad2eb71216ccfdf` |
| [OLMo-2-0425-1B-Instruct](https://huggingface.co/allenai/OLMo-2-0425-1B-Instruct/commit/48d788eca847d4d7548f375ad03d3c9312f6139e) | `48d788eca847d4d7548f375ad03d3c9312f6139e` |
| [Granite 3.3 2B Instruct](https://huggingface.co/ibm-granite/granite-3.3-2b-instruct/commit/707f574c62054322f6b5b04b6d075f0a8f05e0f0) | `707f574c62054322f6b5b04b6d075f0a8f05e0f0` |

Report format compliance, strict preference fidelity, hard-budget violations and valid declines, with explicit denominators. Report all completed checkpoints. Four product clusters and one checkpoint per family limit the exercise to a descriptive screen. The outputs do not change the conclusions from the frozen 32-template holdout. This screen used small open-weight models to stay on free public GitHub CPU runners. Weight files are acquired from their hosts and remain outside this repository.
