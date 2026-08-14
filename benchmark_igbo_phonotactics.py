from datasets import load_dataset
import re
from collections import Counter

DATASET_NAME = "Khaycee/adaption-igbo-biblical-texts"

# Selected biblical/foreign lexical families observed in this dataset.
# These are counted descriptively; the script does NOT assume that every variant is an error.
LEXICAL_FAMILIES = {
    "Jesus": ["Jisọs", "Jizọs", "Jisus"],
    "Christ": ["Kraịst", "Kraist", "Kristi"],
    "Moses": ["Mosis", "Mozis"],
    "Abraham": ["Ebraham", "Abraham"],
    "Israel": ["Izrel", "Israel"],
    "Jerusalem": ["Jerusalem", "Jeruselem"],
}

# Candidate foreign/biblical forms with adjacent consonant letters.
# We treat these as candidate orthographic consonant sequences, not automatically
# as phonological consonant clusters.
CANDIDATE_FORMS = [
    "Kraịst", "Kraist", "Kristi", "Ebraham", "Abraham",
    "Izrel", "Melkizedek", "Betlehem", "Trofimọs", "Gọlgọta"
]

def normalize_spaces(text):
    return re.sub(r"\s+", " ", str(text)).strip()

def count_whole_word(text, form):
    # Unicode-aware boundary approximation: don't count the form inside a larger word.
    pattern = rf"(?<!\w){re.escape(form)}(?!\w)"
    return len(re.findall(pattern, normalize_spaces(text), flags=re.IGNORECASE))

def corpus_count(texts, form):
    return sum(count_whole_word(t, form) for t in texts)

def rows_containing(texts, form):
    pattern = re.compile(rf"(?<!\w){re.escape(form)}(?!\w)", flags=re.IGNORECASE)
    return [i for i, t in enumerate(texts) if pattern.search(normalize_spaces(t))]

def pct(n, d):
    return 0.0 if d == 0 else 100.0 * n / d

print("=" * 72)
print("IGBO BIBLICAL TEXT ADAPTATION BENCHMARK")
print("=" * 72)

print("\nLoading dataset from Hugging Face...")
ds = load_dataset(DATASET_NAME, split="train")

raw_texts = [str(x or "") for x in ds["text"]]
adapted_texts = [str(x or "") for x in ds["enhanced_completion"]]

print(f"Dataset: {DATASET_NAME}")
print(f"Rows: {len(ds)}")
print("Raw field: text")
print("Adapted field: enhanced_completion")

print("\n" + "=" * 72)
print("PART A — LEXICAL VARIANT BENCHMARK")
print("=" * 72)
print("Interpretation rule: a newly observed spelling is counted as an")
print("adaptation-induced VARIANT, not automatically as a linguistic error.\n")

summary = []

for family, forms in LEXICAL_FAMILIES.items():
    raw_counts = {f: corpus_count(raw_texts, f) for f in forms}
    adapted_counts = {f: corpus_count(adapted_texts, f) for f in forms}

    raw_total = sum(raw_counts.values())
    adapted_total = sum(adapted_counts.values())

    dominant_form, dominant_count = max(adapted_counts.items(), key=lambda x: x[1])
    consistency = pct(dominant_count, adapted_total)

    new_variant_count = sum(
        adapted_counts[f]
        for f in forms
        if raw_counts[f] == 0 and adapted_counts[f] > 0
    )
    induced_rate = pct(new_variant_count, adapted_total)

    print(f"\n{family}")
    print("-" * len(family))
    print("Raw counts:")
    for form in forms:
        print(f"  {form:<15} {raw_counts[form]:>5}")
    print("Adapted counts:")
    for form in forms:
        print(f"  {form:<15} {adapted_counts[form]:>5}")
    print(f"Dominant adapted form: {dominant_form}")
    print(f"Dominant-form consistency: {consistency:.2f}%")
    print(f"Adaptation-induced variant rate: {induced_rate:.2f}%")

    summary.append(
        (family, raw_total, adapted_total, dominant_form, consistency, induced_rate)
    )

print("\n" + "=" * 72)
print("PART B — CANDIDATE CONSONANT-SEQUENCE FORMS")
print("=" * 72)
print("These are candidate ORTHOGRAPHIC consonant sequences in biblical/foreign")
print("lexical material. Adjacent consonant letters are not automatically treated")
print("as phonological consonant clusters.\n")

for form in CANDIDATE_FORMS:
    r = corpus_count(raw_texts, form)
    a = corpus_count(adapted_texts, form)
    print(f"{form:<15} raw={r:<5} adapted={a:<5} change={a-r:+d}")

print("\n" + "=" * 72)
print("PART C — EXAMPLE ROWS FOR SCREENSHOT / ERROR ANALYSIS")
print("=" * 72)

shown = 0
for family, forms in LEXICAL_FAMILIES.items():
    # Prefer a form introduced only after adaptation.
    introduced = [
        f for f in forms
        if corpus_count(raw_texts, f) == 0 and corpus_count(adapted_texts, f) > 0
    ]
    if not introduced:
        continue

    form = introduced[0]
    ids = rows_containing(adapted_texts, form)
    if not ids:
        continue

    i = ids[0]
    print(f"\nExample row {i} — {family}: {form}")
    print(f"RAW:     {normalize_spaces(raw_texts[i])[:350]}")
    print(f"ADAPTED: {normalize_spaces(adapted_texts[i])[:350]}")
    shown += 1
    if shown >= 6:
        break

print("\n" + "=" * 72)
print("SUMMARY")
print("=" * 72)
print(f"{'Family':<12} {'Raw N':>8} {'Adapted N':>10} {'Dominant':>14} {'Consistency':>14} {'New-var rate':>14}")
for family, raw_total, adapted_total, dominant, consistency, induced in summary:
    print(
        f"{family:<12} {raw_total:>8} {adapted_total:>10} "
        f"{dominant:>14} {consistency:>13.2f}% {induced:>13.2f}%"
    )

print("\nBenchmark complete.")
print("Take screenshots of:")
print("  1) the header showing the dataset and 5000 rows,")
print("  2) Part A results,")
print("  3) Part B candidate consonant-sequence results,")
print("  4) the final SUMMARY table.")
