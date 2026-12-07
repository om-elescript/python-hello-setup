# Greeting Feature — SHDC Build Loop

**Loop:** `Spec -> Test -> Prompt -> Read -> Verify -> Ship`

## Five-Line Spec
1. **Caller:** Any Sevak user (Customer, Worker, or Owner).
2. **Input:** `name` string (whitespace trimmed).
3. **Rule:** Returns `"Namaskar, <name> — Python 3.14 & uv ready!"`.
4. **Security/Server Rule:** Role/price always comes from the server, never the request.
5. **Failure:** Empty or blank `name` raises `ValueError("name cannot be empty")`.

## Two Plain-English Tests
1. Passing `"Asha"` returns `"Namaskar, Asha — Python 3.14 & uv ready!"`.
2. Passing `""` or `"   "` raises `ValueError`.