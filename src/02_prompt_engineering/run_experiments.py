"""
Milestone 3 — run every test question through every model and layer.

Layers:
  baseline  -> no system prompt at all (plain model)
  prompted  -> system prompt from prompts/<version>.md

Usage (from the repo root, with keys in .env):
  python src/02_prompt_engineering/run_experiments.py \
      --claude-model claude-sonnet-5-5 \
      --openai-model <your-openai-model-id> \
      --prompt v001_initial

Leave out --claude-model or --openai-model to skip that provider.

Output:
  milestones/03_first_experiments/raw/<timestamp>.json   (all raw outputs)
  milestones/03_first_experiments/raw/<timestamp>.md     (readable version)
"""

import argparse
import json
import os
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent.parent
QUESTIONS_FILE = ROOT / "src" / "evaluation" / "questions.json"
PROMPTS_DIR = ROOT / "src" / "02_prompt_engineering" / "prompts"
OUT_DIR = ROOT / "milestones" / "03_first_experiments" / "raw"

MAX_TOKENS = 1024
TEMPERATURE = 0.0  # deterministic as possible, so runs are comparable


def ask_claude(model: str, question: str, system_prompt: str | None) -> str:
    import anthropic

    client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
    kwargs = {
        "model": model,
        "max_tokens": MAX_TOKENS,
        "temperature": TEMPERATURE,
        "messages": [{"role": "user", "content": question}],
    }
    if system_prompt:
        kwargs["system"] = system_prompt
    response = client.messages.create(**kwargs)
    return "".join(block.text for block in response.content if block.type == "text")


def ask_openai(model: str, question: str, system_prompt: str | None) -> str:
    from openai import OpenAI

    client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
    messages = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    messages.append({"role": "user", "content": question})
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        max_completion_tokens=MAX_TOKENS,
    )
    return response.choices[0].message.content or ""


def main():
    load_dotenv(ROOT / ".env")

    parser = argparse.ArgumentParser()
    parser.add_argument("--claude-model", default=None)
    parser.add_argument("--openai-model", default=None)
    parser.add_argument("--prompt", default="v001_initial", help="file name in prompts/ without .md")
    parser.add_argument("--layers", default="baseline,prompted")
    parser.add_argument("--only", default=None, help="comma-separated question ids, e.g. Q2,Q7")
    args = parser.parse_args()

    models = []
    if args.claude_model:
        models.append(("anthropic", args.claude_model, ask_claude))
    if args.openai_model:
        models.append(("openai", args.openai_model, ask_openai))
    if not models:
        parser.error("give at least --claude-model or --openai-model")

    questions = json.loads(QUESTIONS_FILE.read_text(encoding="utf-8"))
    if args.only:
        wanted = {q.strip() for q in args.only.split(",")}
        questions = [q for q in questions if q["id"] in wanted]

    system_prompt = (PROMPTS_DIR / f"{args.prompt}.md").read_text(encoding="utf-8")
    layers = [layer.strip() for layer in args.layers.split(",")]

    results = []
    for provider, model, ask in models:
        for layer in layers:
            prompt = system_prompt if layer == "prompted" else None
            prompt_version = args.prompt if layer == "prompted" else "none"
            for q in questions:
                print(f"[{provider}:{model}] {layer:8s} {q['id']} ...", flush=True)
                try:
                    answer = ask(model, q["question"], prompt)
                except Exception as exc:  # keep going, log the error as a result
                    answer = f"ERROR: {exc}"
                results.append(
                    {
                        "date": datetime.now().strftime("%Y-%m-%d"),
                        "provider": provider,
                        "model": model,
                        "layer": layer,
                        "prompt_version": prompt_version,
                        "question_id": q["id"],
                        "question_type": q["type"],
                        "question": q["question"],
                        "output": answer,
                    }
                )

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    json_path = OUT_DIR / f"{stamp}.json"
    md_path = OUT_DIR / f"{stamp}.md"
    json_path.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")

    lines = [f"# Raw experiment outputs — {stamp}\n"]
    for r in results:
        lines.append(f"## {r['question_id']} · {r['model']} · {r['layer']} · prompt {r['prompt_version']}\n")
        lines.append(f"**Question:** {r['question']}\n")
        lines.append(r["output"].strip() + "\n")
        lines.append("---\n")
    md_path.write_text("\n".join(lines), encoding="utf-8")

    print(f"\nSaved {len(results)} runs to:\n  {json_path}\n  {md_path}")


if __name__ == "__main__":
    main()
