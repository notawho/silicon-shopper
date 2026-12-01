"""Opt-in model adapters. The audit and oracle require no provider packages."""

import re
import time
from importlib import metadata


def parse_choice(text):
    match = re.fullmatch(r"\s*([ABN])\s*\.?\s*", text, re.I)
    return match[1].upper() if match else None


class LocalModel:
    """Greedy CPU generation with the checkpoint's chat template."""

    def __init__(self, model_id, revision):
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer

        if not revision or not re.fullmatch(r"[a-f0-9]{40}", revision):
            raise ValueError("Local experiments require a full Hugging Face checkpoint revision")
        torch.set_num_threads(2)
        self.torch = torch
        self.tokenizer = AutoTokenizer.from_pretrained(model_id, revision=revision)
        self.model = AutoModelForCausalLM.from_pretrained(
            model_id, revision=revision, use_safetensors=True
        ).eval()
        self.versions = {package: metadata.version(package) for package in ("torch", "transformers")}

    def chat(self, system, prompt, temperature, max_tokens):
        if temperature != 0:
            raise ValueError("Local inference uses greedy decoding with temperature 0")
        tokens = self.tokenizer.apply_chat_template(
            [{"role": "system", "content": system}, {"role": "user", "content": prompt}],
            add_generation_prompt=True, tokenize=True, return_tensors="pt",
            return_dict=True,
        )
        with self.torch.inference_mode():
            response = self.model.generate(
                **tokens, max_new_tokens=max_tokens, do_sample=False,
                pad_token_id=self.tokenizer.eos_token_id,
            )
        generated = response[0, tokens["input_ids"].shape[1]:]
        return self.tokenizer.decode(generated, skip_special_tokens=True)


class APIModel:
    def __init__(self, provider, model_id, rpm):
        from shared.llm_clients import make_client

        self.client = make_client(provider, model_id)
        self.interval = 60 / rpm
        self.next_call = 0
        self.versions = {"requests": metadata.version("requests")}

    def chat(self, system, prompt, temperature, max_tokens):
        time.sleep(max(0, self.next_call - time.monotonic()))
        self.next_call = time.monotonic() + self.interval
        return self.client.chat(system, [{"role": "user", "content": prompt}], temperature, max_tokens)
