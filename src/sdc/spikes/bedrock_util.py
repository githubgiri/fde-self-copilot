"""Small Bedrock Converse helper shared by the Sprint 1 spikes.

Uses the SageMaker execution role (no keys). Every call is logged with real token counts,
because tokens are where cost starts (Day 2 / Day 4).
"""
from __future__ import annotations

import os
import time

import boto3
from botocore.config import Config

REGION = os.environ.get("AWS_REGION", "us-east-1")

# Prices: USD per 1M tokens, on-demand, us-east-1. Source: AWS Price List API
# (get_products, ServiceCode=AmazonBedrock / AmazonBedrockFoundationModels), pulled 2026-12-31.
# Re-check in the AWS Pricing Calculator before quoting to the client.
PRICES = {
    "amazon.nova-micro-v1:0": {"in": 0.035, "out": 0.14, "region": "in-region"},
    "amazon.nova-lite-v1:0": {"in": 0.06, "out": 0.24, "region": "in-region"},
    "amazon.nova-pro-v1:0": {"in": 0.80, "out": 3.20, "region": "in-region"},
    "us.anthropic.claude-haiku-4-5-20251001-v1:0": {"in": 1.10, "out": 5.50, "region": "US cross-region profile"},
    "us.anthropic.claude-sonnet-4-5-20250929-v1:0": {"in": 3.30, "out": 16.50, "region": "US cross-region profile"},
}

_client = None


def brt():
    global _client
    if _client is None:
        _client = boto3.client(
            "bedrock-runtime",
            region_name=REGION,
            config=Config(retries={"max_attempts": 4, "mode": "adaptive"}, read_timeout=120),
        )
    return _client


def usd(model_id: str, tokens_in: int, tokens_out: int) -> float:
    p = PRICES[model_id]
    return (tokens_in * p["in"] + tokens_out * p["out"]) / 1_000_000


def converse(model_id, messages, system=None, tools=None, max_tokens=400, log=None, step=""):
    kwargs = {
        "modelId": model_id,
        "messages": messages,
        "inferenceConfig": {"maxTokens": max_tokens, "temperature": 0},
    }
    if system:
        kwargs["system"] = [{"text": system}]
    if tools:
        kwargs["toolConfig"] = {"tools": tools}
    start = time.time()
    r = brt().converse(**kwargs)
    u = r["usage"]
    if log is not None:
        log.append({
            "step": step,
            "model": model_id,
            "in": u["inputTokens"],
            "out": u["outputTokens"],
            "seconds": round(time.time() - start, 2),
            "usd": usd(model_id, u["inputTokens"], u["outputTokens"]),
        })
    return r


def text_of(r) -> str:
    return "".join(b.get("text", "") for b in r["output"]["message"]["content"]).strip()


def user(text: str):
    return [{"role": "user", "content": [{"text": text}]}]
