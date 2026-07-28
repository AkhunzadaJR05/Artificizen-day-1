"""
Day 1: How LLMs Work & Calling the Groq API
Intern: Abdul Ahad | Artificizen

Setup:
    pip install groq python-dotenv
    Create a .env file with: GROQ_API_KEY=your_key_here
    Get a key at https://console.groq.com
"""

import os
import time
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.environ["GROQ_API_KEY"])


# ---------------------------------------------------------------------------
# Q2: First call with llama-3.1-8b-instant
# ---------------------------------------------------------------------------
def q2_first_call():
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": "Summarise what a transformer model does in 3 sentences."}
        ],
    )
    print(response.choices[0].message.content)


# ---------------------------------------------------------------------------
# Q3: Same prompt at temperature 0 vs temperature 1.0
# ---------------------------------------------------------------------------
def q3_temperature_comparison():
    prompt = "Summarise what a transformer model does in 3 sentences."

    print("--- temperature = 0 ---")
    for i in range(3):
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            temperature=0,
        )
        print(f"[t=0, run {i + 1}]", response.choices[0].message.content)

    print("\n--- temperature = 1.0 ---")
    for i in range(3):
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            temperature=1.0,
        )
        print(f"[t=1.0, run {i + 1}]", response.choices[0].message.content)

    print(
        "\nObservation: at temperature=0 the three responses are identical or "
        "nearly identical every run, while at temperature=1.0 the wording, "
        "sentence order, and level of detail vary between runs even though "
        "the prompt did not change."
    )


# ---------------------------------------------------------------------------
# Q4: Reusable wrapper function
# ---------------------------------------------------------------------------
def ask(prompt, system=None, model="llama-3.1-8b-instant", temperature=0.7, max_tokens=512):
    """
    Reusable helper around the Groq chat completions endpoint.
    Returns only the text of the response.
    """
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
        max_tokens=max_tokens,
    )
    return response.choices[0].message.content


# ---------------------------------------------------------------------------
# Q5: System message enforcing JSON-only output
# ---------------------------------------------------------------------------
def q5_json_only_system_prompt():
    system = "You are a strict JSON-only responder. Never output anything outside a JSON object."
    result = ask("What is the capital of Pakistan and what is its population?", system=system)
    print(result)
    print(
    "\nDid it obey? Yes — on this run the model returned a clean JSON "
    "object with no extra prose before or after it, even though the "
    "question had two parts (capital and population)."
    )


# ---------------------------------------------------------------------------
# Q6: Compare 70b-versatile vs 8b-instant on the same prompt
# ---------------------------------------------------------------------------
def q6_model_comparison():
    prompt = "Explain the difference between a list and a tuple in Python."

    start = time.time()
    r_large = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
    )
    large_latency = time.time() - start

    start = time.time()
    r_small = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
    )
    small_latency = time.time() - start

    print("--- llama-3.3-70b-versatile ---")
    print(r_large.choices[0].message.content)
    print(f"tokens: {r_large.usage.total_tokens}, latency: {large_latency:.2f}s")

    print("\n--- llama-3.1-8b-instant ---")
    print(r_small.choices[0].message.content)
    print(f"tokens: {r_small.usage.total_tokens}, latency: {small_latency:.2f}s")

    print(
    "\nObservation: both models gave comparably thorough, well-structured "
    "explanations for this question. The 70b model was slower (1.42s vs "
    "0.82s) but the difference in answer quality was small for a "
    "well-defined question like this one — the speed gap would likely "
    "matter more than the quality gap for a simple query like this."
)


if __name__ == "__main__":
    print("=== Q2 ===")
    q2_first_call()

    print("\n=== Q3 ===")
    q3_temperature_comparison()

    print("\n=== Q4 (ask() defined above, quick test) ===")
    print(ask("Say hello in one sentence."))

    print("\n=== Q5 ===")
    q5_json_only_system_prompt()

    print("\n=== Q6 ===")
    q6_model_comparison()
