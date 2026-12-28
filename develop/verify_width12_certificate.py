#!/usr/bin/env python3
"""Regenerate width-12 whole-vector translation and independently replay it."""
from pathlib import Path
import csv
import hashlib
import json
import os
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PIN = {
    "grid_omega.cpp": "bbc03df4d9dd2af29f071a3a047b321b021ce95e",
    "check_omega.cpp": "0f630a84418498bd56406dd9949b47b7e1d1a4b8",
}
EXPECTED = {
    "start": "310d5a9cd8bd62675e9d03d92ac185b44564f29ca93abefa897f7b33850fda33",
    "end": "379d302800ca2dad15c363abf539a1fea13af6875c7f1e28c83d6b17c3c4a584",
}
def git_blob(path):
    data = path.read_bytes()
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()

def file_sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as f:
        while data := f.read(1024 * 1024):
            digest.update(data)
    return digest.hexdigest()

def verify_residue_caps():
    def F(m, n):
        return max(((m+1)//2)*((2*n+2)//3)+(m//2)*(n//3),
                   ((n+1)//2)*((2*m+2)//3)+(n//2)*(m//3))
    def g(w):
        return w - 2*(w//3)
    def widths(length, residue):
        seams = [0] + [j for j in range(1, length) if j % 12 == residue] + [length]
        return [b-a for a, b in zip(seams, seams[1:])]
    count = 0
    for A in range(2, 202, 2):
        for B in range(1, 202, 2):
            f = F(A, B)
            E = [sum(F(w, B) for w in widths(A, r))-f for r in range(12)]
            O = [sum(F(A, w) for w in widths(B, r))-f for r in range(12)]
            assert sum(E[::2]) <= 2*(2-A%3), (A, B, E)
            if A >= 12:
                assert sum(E[::2]) == 2*(2-A%3)
            assert O == [0]*12
            if A >= 12 and B >= 11:
                assert sum(E) == 6*g(B)-8-4*(A%3)
            count += 1
    print("PASS mixed-parity residue caps", count)

def verify_odd_parity_caps():
    def F(m, n):
        return max(((m+1)//2)*((2*n+2)//3)+(m//2)*(n//3),
                   ((n+1)//2)*((2*m+2)//3)+(n//2)*(m//3))
    def g(w):
        return w - 2*(w//3)
    from collections import Counter
    from itertools import pairwise
    layouts = {}
    for n in range(13, 252, 2):
        parts, seams = [], []
        for r in range(12):
            c = [0] + [i for i in range(1, n) if i % 12 == r] + [n]
            parts.append([b-a for a, b in pairwise(c)])
            seams.extend(c[1:-1])
        assert sorted(seams) == list(range(1, n))
        counts = Counter(w for part in parts for w in part)
        assert counts == {**{w:2 for w in range(1, 12)}, 12:n-11}
        layouts[n] = parts
    count = 0
    for A, pa in layouts.items():
        for B, pb in layouts.items():
            h = max(g(A), g(B))
            f = F(A, B)
            ea = sum(sum(F(w, B) for w in part)-f for part in pa)
            eb = sum(sum(F(A, w) for w in part)-f for part in pb)
            assert ea == 2*A-8+6*g(B)-6*h
            assert eb == 2*B-8+6*g(A)-6*h
            assert ea+eb == 2*(A+B)-16-6*abs(g(A)-g(B))
            count += 1
    print("PASS odd-parity residue caps", count)

def main():
    with tempfile.TemporaryDirectory(prefix="width12-") as tmp:
        work = Path(tmp)
        for name, expected in PIN.items():
            source = ROOT / "develop" / name
            assert git_blob(source) == expected, (name, git_blob(source))
            subprocess.run([os.environ.get("CXX", "c++"), "-O3", "-std=c++17",
                            "-Wall", "-Wextra", str(source), "-o",
                            str(work / name.removesuffix(".cpp"))], check=True)
        prefix = work / "w12"
        csv_path = work / "w12.csv"
        with csv_path.open("w") as out:
            subprocess.run([str(work / "grid_omega"), "12", "17", str(prefix)],
                           stdout=out, check=True)
        meta = json.loads(prefix.with_suffix(".json").read_text())
        assert meta == {"width":12,"start":15,"period":2,
                        "doubled_increment":24,"states":7073108}, meta
        with csv_path.open() as f:
            rows = list(csv.DictReader(f))
        assert len(rows) == 17
        for row in rows:
            n = int(row["length"])
            target = 6*n + 2*(n%2)
            assert int(row["omega"]) == int(row["conjectured"]) == target
        for end, digest in EXPECTED.items():
            path = work / f"w12-{end}.tsv"
            assert file_sha256(path) == digest, end
        subprocess.run([str(work / "check_omega"), "12", "15", "2", "24",
                        str(prefix)], check=True)
        print("PASS width12 exact full-vector certificate and independent reconstruction")

if __name__ == "__main__":
    verify_residue_caps()
    verify_odd_parity_caps()
    main()
