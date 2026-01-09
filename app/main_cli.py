from app.agents.intent_router_llm import route_intent_llm
from app.agents.confidence_gate import gate, resolve_from_clarification

def main():
    print("Intent Router Demo (LLM) — Modules 2–3\n")
    text = input("User question: ").strip()

    res = route_intent_llm(text)
    g = gate(res)

    print("\n--- Module 2 Output ---")
    print(f"intent={res.intent.value}  confidence={res.confidence:.2f}")
    print(f"rationale={res.rationale}")

    print("\n--- Module 3 Decision ---")
    if g.status == "resolved":
        print("✅ Confidence sufficient. Continue (downstream out of scope).")
        return

    print("❓ Need clarification:")
    q = g.clarification
    for i, opt in enumerate(q.options, 1):
        print(f"{i}. {opt}")

    choice = input("Pick 1/2/3: ").strip()
    try:
        answer = q.options[int(choice) - 1]
    except Exception:
        print("Invalid choice.")
        return

    final = resolve_from_clarification(answer, q)
    print("\n--- Resolved Intent ---")
    print(f"intent={final.intent.value}  confidence={final.confidence:.2f}")
    print(f"rationale={final.rationale}")

if __name__ == "__main__":
    main()
