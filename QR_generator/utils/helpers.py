def generate_receipt(items, total):
    lines = ["🧾 Receipt", "-" * 20]
    for name, price in items:
        lines.append(f"{name}: €{price:.2f}")
    lines.append("-" * 20)
    lines.append(f"Total: €{total:.2f}")
    return "\n".join(lines)
