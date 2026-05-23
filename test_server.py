import asyncio
import math
from server import get_logprobs, Request

async def test_winner():
    print("Testing prompt completion...")
    res = await get_logprobs(Request(
        prompt="No por mucho madrugar amanece más",
        temperature=1.0,
        top_k=5
    ))
    top_token = res.top_tokens[0].token.strip().lower()
    print(f"Winner token returned by server at T=1.0: {repr(res.top_tokens[0].token)}")
    assert "temprano" in top_token or "tem" in top_token, f"Expected 'temprano' or 'tem', got {repr(res.top_tokens[0].token)}"
    
    # Test temperature effect on probability distribution
    res_low = await get_logprobs(Request(
        prompt="No por mucho madrugar amanece más",
        temperature=0.1,
        top_k=5
    ))
    
    res_high = await get_logprobs(Request(
        prompt="No por mucho madrugar amanece más",
        temperature=2.0,
        top_k=5
    ))
    
    p_low = res_low.top_tokens[0].probability
    p_mid = res.top_tokens[0].probability
    p_high = res_high.top_tokens[0].probability
    
    print(f"Probabilities of winner token: T=0.1 -> {p_low:.4f}, T=1.0 -> {p_mid:.4f}, T=2.0 -> {p_high:.4f}")
    
    # Assert that probability increases as temperature decreases
    assert p_low >= p_mid, f"Low temperature probability {p_low:.4f} should be >= mid {p_mid:.4f}"
    assert p_high < p_mid - 0.05, f"High temperature probability {p_high:.4f} should be significantly lower than mid {p_mid:.4f}"
    
    print("All tests passed successfully!")

async def test_queen_prompt():
    print("Testing Queen prompt completion...")
    res = await get_logprobs(Request(
        prompt="El cantante de Queen se llama",
        temperature=0.1,
        top_k=5
    ))
    top_token = res.top_tokens[0].token.strip().lower()
    print(f"Winner token returned by server for Queen prompt at T=0.1: {repr(res.top_tokens[0].token)}")
    assert "freddie" in top_token or "mercury" in top_token, f"Expected Freddie Mercury, got {repr(res.top_tokens[0].token)}"
    print("Queen prompt test passed successfully!")

if __name__ == "__main__":
    asyncio.run(test_winner())
    asyncio.run(test_queen_prompt())
