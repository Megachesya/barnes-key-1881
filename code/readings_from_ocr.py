"""Turns the OCR snippets into a table of street numbers and a summary by magazine.

Input : ../data/ocr_snippets.csv (full-text search results of the Internet Archive, 23-24 December 2026)
Output: ../data/readings_ocr.csv, ../data/summary_by_magazine.csv
Standard library only:  python3 readings_from_ocr.py
The search engine does not return every issue, so all counts are lower limits.
"""
import collections
import csv
import re

TITLE = {"chiltons-iron-age": "Iron Age", "site-selection": "Manufacturers' Record", "factory": "Electrical Review",
         "industry-week": "Iron Trade Review (title inferred)", "new-outlook": "Christian Union",
         "american-machinist": "American Machinist", "scientific-american": "Scientific American",
         "gleanings-in-bee-culture": "Gleanings in Bee Culture", "arthurs-home-magazine": "Arthur's Home Magazine",
         "inland-architect-and-news-record": "Inland Architect", "american-bee-journal": "American Bee Journal",
         "youths-companion": "Youth's Companion", "scribners-magazine": "Scribner's Magazine",
         "ballous-monthly-magazine": "Ballou's Monthly Magazine", "american-agriculturist": "American Agriculturist",
         "sunday-school-times": "Sunday School Times", "zions-herald": "Zion's Herald",
         "industrial-management-1916": "Engineering Magazine (title inferred)", "new-mcclures-magazine": "McClure's Magazine",
         "united-service-a-quarterly-review-of-military-and-naval": "United Service"}
READING = re.compile(r"(\d[\d,]{0,5})\s*[,.]?\s*(?:N\w{0,4}\.?\s*)?(M[ae]i[nu]|Ruby)\b")


def distance(a, b):
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        q = [i]
        for j, y in enumerate(b, 1):
            q.append(min(p[j] + 1, q[-1] + 1, p[j - 1] + (x != y)))
        p = q
    return p[-1]


rows = []
for r in csv.DictReader(open("../data/ocr_snippets.csv", encoding="utf-8")):
    slug = re.sub(r"_\d{4}.*", "", r["ia_identifier"][4:]).split("_")[0]
    title = TITLE.get(slug, slug.replace("-", " ").title())
    m = READING.search(r["ocr_text"])
    rows.append([title, r["issue_date"], m.group(1).replace(",", ""), "Ruby St." if m.group(2) == "Ruby" else "Main St.",
                 r["ia_identifier"], r["ocr_text"]])

# A number counts as established for a magazine if it was read in at least two issues, or on a page image.
seen = collections.defaultdict(set)
for t, d, n, s, i, _ in rows:
    seen[t, n].add(d)  # by date: a few issues are in the archive twice
image = {(r["magazine"], r["street_number"]) for r in csv.DictReader(open("../data/advertisements_read_on_page_images.csv", encoding="utf-8"))}
base = {k for k, v in seen.items() if (len(v) >= 2 or k in image) }


def settle(t, n):
    """Map an OCR variant (190, 199, 999, 1,995 ...) to the established number of the same magazine, if it is close."""
    known = sorted((b for a, b in base if a == t), key=lambda b: (distance(n, b), -len(seen[t, b])))
    if not known:
        return n, "single OCR reading"
    if n == known[0]:
        # an established but rarer number one or two digits away from a much more frequent one is an OCR variant too
        for b in known[1:]:
            close = distance(n, b) == 1 or (len(n) < len(b) and (b.endswith(n) or b.startswith(n)))
            if (t, n) not in image and close and len(seen[t, b]) >= 2 * len(seen[t, n]):
                return b, "OCR variant"
        return n, "as read"
    return (known[0], "OCR variant") if distance(n, known[0]) <= 2 and len(known[0]) >= 3 else (n, "single OCR reading")


out = []
for t, d, n, s, i, x in rows:
    v, how = settle(t, n)
    out.append([t, d, n, v, s, how, i, f"https://archive.org/details/{i}", x])
out.sort(key=lambda r: (r[0], r[1]))
with open("../data/readings_ocr.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow("magazine issue_date number_as_read number_settled street how_settled ia_identifier url ocr_text".split())
    w.writerows(out)

group = collections.defaultdict(set)
for t, d, n, v, s, how, i, *_ in out:
    group[t, v].add((d, i, s))
table = []
for (t, v), g in group.items():
    if len({x[0] for x in g}) < 2 and (t, v) not in image:
        continue
    ds = sorted(x[0] for x in g)
    table.append([t, v, " / ".join(sorted({x[2] for x in g})), len(set(ds)), ds[0], ds[-1]])
table.sort(key=lambda r: (r[4], r[0]))
with open("../data/summary_by_magazine.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow("magazine street_number street issues_found_at_least first_found last_found".split())
    w.writerows(table)
print(f"{len(rows)} readings from {len({(r[0], r[1]) for r in rows})} issues")
for r in table:
    print("{:36s} {:>5s} {:22s} {:3d} issues  {} - {}".format(*r))
