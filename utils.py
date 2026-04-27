import os

# --- Old Project 1 Utilities ---
def clean_line(line: str) -> str:
    return " ".join(line.split())

def to_int_safe(x: str) -> int | None:
    try:
        return int(x)
    except (ValueError, TypeError):
        return None

def top_k(items: list, k: int) -> list:
    return items[:k]

def freq_count(items: list) -> dict:
    counts = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1
    return counts

def read_first_n_lines(path: str, n: int) -> list[str]:
    cleaned_lines = []
    try:
        with open(path, 'r', encoding='utf-8') as file:
            for _ in range(n):
                line = file.readline()
                if not line: break
                cleaned_lines.append(clean_line(line))
    except FileNotFoundError:
        pass
    return cleaned_lines

# --- NEW Project 3 Utilities ---
def save_plot(plt_obj, filepath: str):
    """
    Ensures the target directory exists and safely saves the matplotlib plot.
    """
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    plt_obj.savefig(filepath, bbox_inches='tight')
    plt_obj.close()
    print(f"Plot safely saved to: {filepath}")

def calculate_percent(part: int, total: int) -> str:
    """
    Calculates the percentage of a part relative to a total and returns a formatted string.
    """
    if total == 0:
        return "0.00%"
    return f"{(part / total) * 100:.2f}%"