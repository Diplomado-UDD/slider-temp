"""
Proxy server: expone /api/logprobs → llama OpenAI y devuelve probabilidades del siguiente token.
"""

from __future__ import annotations

import os
import math

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from openai import AsyncOpenAI

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise RuntimeError("OPENAI_API_KEY not set in .env")

client = AsyncOpenAI(api_key=OPENAI_API_KEY)
app = FastAPI(title="Token Probability Explorer")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["POST"],
    allow_headers=["*"],
)


class Request(BaseModel):
    prompt: str = Field(..., min_length=1)
    temperature: float = Field(1.0, ge=0.0, le=2.0)
    top_k: int = Field(10, ge=1, le=20)


class TokenProb(BaseModel):
    token: str
    probability: float
    logprob: float


class Response(BaseModel):
    prompt: str
    top_tokens: list[TokenProb]


@app.post("/api/logprobs", response_model=Response)
async def get_logprobs(req: Request) -> Response:
    try:
        completion = await client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": req.prompt}],
            max_tokens=1,
            temperature=req.temperature,
            logprobs=True,
            top_logprobs=req.top_k,
        )
    except Exception as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc

    choice = completion.choices[0]
    if not choice.logprobs or not choice.logprobs.content:
        raise HTTPException(status_code=502, detail="No logprobs returned")

    top = choice.logprobs.content[0].top_logprobs
    tokens = [
        TokenProb(
            token=t.token,
            probability=math.exp(t.logprob),
            logprob=t.logprob,
        )
        for t in sorted(top, key=lambda x: x.logprob, reverse=True)
    ]

    return Response(prompt=req.prompt, top_tokens=tokens)


# Serve frontend
app.mount("/", StaticFiles(directory=".", html=True), name="static")


@app.get("/")
async def root() -> FileResponse:
    return FileResponse("index.html")
