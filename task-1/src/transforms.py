"""Pure transform functions over a list of dicts.

Tasks (see chapter Task 3):
  Build at least these four pure, composable transforms. Each MUST:
    - take a list of dicts and return a NEW list (never mutate the input)
    - be free of I/O (no file reads, no prints)
    - be testable with hand-rolled data (see tests/test_transforms.py)

Each function must return a new list of new dicts, not mutate the input
rows in place. The chapter (Functional Composition) shows the canonical
pattern; the auto-grader checks that you used it inside the function
bodies, not just in prose.
"""


def remove_invalid(rows: list[dict]) -> list[dict]:
    """Remove rows with empty product_name OR negative price."""
    return [
        {**row}  
        for row in rows
        if row.get("product_name", "").strip()
        and float(row.get("price", 0)) >= 0
    ]


def clean_fields(rows: list[dict]) -> list[dict]:
    """Clean string fields."""
    return [
        {
            **row,
            "product_name": row.get("product_name", "").strip().title(),
            "customer_email": row.get("customer_email", "").strip().lower(),
            "category": row.get("category", "").strip() or "Unknown",
        }
        for row in rows
    ]


def calculate_revenue(rows: list[dict], vat_rate: float = 0.21) -> list[dict]:
    """Add revenue and vat fields."""
    return [
        {
            **row,
            "revenue": round(float(row.get("price", 0)) * int(row.get("quantity", 0)), 2),
            "vat": round(float(row.get("price", 0)) * int(row.get("quantity", 0)) * vat_rate, 2),
        }
        for row in rows
    ]


def filter_zero_quantity(rows: list[dict]) -> list[dict]:
    """Remove rows where quantity is 0."""
    return [
        {**row}  
        for row in rows
        if int(row.get("quantity", 0)) != 0
    ]