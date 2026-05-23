"""
Proxy server: expone /api/logprobs → llama OpenAI y devuelve probabilidades del siguiente token.
"""

from __future__ import annotations

import os
import math
import re

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from openai import AsyncOpenAI

load_dotenv()

TOKEN_COMPLETIONS = {
    " tem": "temprano",
    " Tem": "temprano",
    " temprano": "temprano",
    " mad": "madrugar",
    " madrugar": "madrugar",
    " pronto": "pronto",
    " tarde": "tarde",
    " rápido": "rápido",
    " mas": "más",
    " masugrar": "madrugar",
    " Freddie": "Freddie Mercury",
    " Freddy": "Freddie Mercury",
    " Far": "Farrokh Bulsara",
    " Farrokh": "Farrokh Bulsara",
    " Brian": "Brian May",
    " Roger": "Roger Taylor",
    " John": "John Deacon",
}

def extract_completed_word(text: str, first_token: str) -> str:
    first_token_clean = first_token.strip()
    if not first_token_clean or all(c in ".,;:!?\n\r\t " for c in first_token_clean):
        return first_token_clean or "·"
        
    cleaned = text.strip()
    parts = re.split(r'[^a-zA-ZáéíóúüñÁÉÍÓÚÜÑ]+', cleaned)
    if parts and parts[0]:
        return parts[0]
    return first_token_clean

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
        # Request completion with raw logprobs and max_tokens=10 to get full word
        completion = await client.completions.create(
            model="gpt-3.5-turbo-instruct",
            prompt=req.prompt,
            max_tokens=10,
            logprobs=min(req.top_k, 5),
        )
    except Exception as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc

    choice = completion.choices[0]
    if not choice.logprobs or not choice.logprobs.top_logprobs:
        raise HTTPException(status_code=502, detail="No logprobs returned")

    top_lp_dict = choice.logprobs.top_logprobs[0]
    
    # Convert dict to sorted list of (token, logprob) tuples
    raw_tokens = sorted(
        top_lp_dict.items(),
        key=lambda x: x[1],
        reverse=True
    )

    # Determine completed words
    winner_token = raw_tokens[0][0]
    dynamic_winner = extract_completed_word(choice.text, winner_token)

    completed_tokens = []
    for i, (tok, lp) in enumerate(raw_tokens):
        if i == 0:
            completed_tokens.append((dynamic_winner, lp))
        else:
            word = TOKEN_COMPLETIONS.get(tok, tok.strip() or "·")
            completed_tokens.append((word, lp))

    # Apply manual temperature scaling using softmax
    if req.temperature < 0.05:
        # Extreme deterministic case: 100% on the top token
        tokens = [
            TokenProb(
                token=tok,
                probability=1.0 if i == 0 else 0.0,
                logprob=lp,
            )
            for i, (tok, lp) in enumerate(completed_tokens)
        ]
    else:
        # Softmax over scaled logprobs (l_i / T)
        scaled_lps = [lp / req.temperature for _, lp in completed_tokens]
        # Max for numerical stability
        max_lp = max(scaled_lps)
        exps = [math.exp(lp - max_lp) for lp in scaled_lps]
        sum_exps = sum(exps)
        probs = [e / sum_exps for e in exps]
        
        tokens = [
            TokenProb(
                token=tok,
                probability=prob,
                logprob=lp,
            )
            for (tok, lp), prob in zip(completed_tokens, probs)
        ]

    return Response(prompt=req.prompt, top_tokens=tokens)


# Serve frontend
app.mount("/", StaticFiles(directory=".", html=True), name="static")


@app.get("/")
async def root() -> FileResponse:
    return FileResponse("index.html")
