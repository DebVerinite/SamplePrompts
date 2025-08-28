import os, sys, yaml, glob

ROOTS = ["prompt-repository/categories", "categories"]  # support either layout
REQUIRED_TOP_LEVEL = {
    "id": str, "name": str, "category": str, "description": str,
    "version": str, "status": str, "prompt_text": str
}
ALLOWED_STATUS = {"draft", "in-review", "production-ready"}

def iter_prompt_files():
    for base in ROOTS:
        if not os.path.isdir(base):
            continue
        for path in glob.glob(os.path.join(base, "**", "*.y*ml"), recursive=True):
            yield path

def fail(msg):
    print(f"::error::{msg}")
    sys.exit(1)

errors = 0
count = 0

for path in iter_prompt_files():
    count += 1
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f) or {}
    except Exception as e:
        print(f"::error file={path}::YAML parse error: {e}")
        errors += 1
        continue

    for k, t in REQUIRED_TOP_LEVEL.items():
        if k not in data:
            print(f"::error file={path}::Missing required field: {k}")
            errors += 1
        elif not isinstance(data[k], t):
            print(f"::error file={path}::Field {k} must be {t.__name__}")
            errors += 1

    if "status" in data and data["status"] not in ALLOWED_STATUS:
        print(f"::error file={path}::status must be one of {sorted(ALLOWED_STATUS)}")
        errors += 1

    # lightweight guard: examples present if production-ready
    if data.get("status") == "production-ready" and not data.get("examples"):
        print(f"::error file={path}::production-ready prompts must include examples")
        errors += 1

if count == 0:
    print("::warning::No prompt files found under categories/. Is the template added?")
if errors:
    fail(f"Validation failed with {errors} error(s).")
else:
    print(f"Validated {count} prompt file(s) successfully.")
