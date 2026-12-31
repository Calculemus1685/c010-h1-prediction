"""Offline transcript of individual H1 measurements. See SCHEMA.md."""
import argparse
import csv
import hashlib
import json
import re
import subprocess
from collections import Counter, defaultdict
from decimal import Decimal as D
from pathlib import Path

from pypdf import PdfReader

SP = '1012.4355v1'
LOW = '1312.4821v2'
HIGH = '1206.7007v1'
# Physical one-based PDF page, table, sample, energy and number of data lines.
PAGES = {
    SP: [(32, 10, 'BST', 920, 26), (33, 11, 'CJC', 920, 29),
         (34, 12, 'SP460', 460, 40), (35, 13, 'SP460', 460, 32),
         (36, 14, 'SP575', 575, 50), (37, 15, 'SP575', 575, 41)],
    LOW: [(26, 3, 'LA460', 460, 54), (27, 3, 'LA460', 460, 44),
          (28, 4, 'LA575', 575, 53), (29, 4, 'LA575', 575, 65)],
    HIGH: [(58, 22, 'LA22', 920, 61), (62, 26, 'LA26', 920, 62),
           (63, 26, 'LA26', 920, 76)],
}
COMMON = 'source table page row sample ep q2 x y sigma stat unc tot'.split()
SP_FIELDS = COMMON + 'em angle had noise asym tag'.split()
LA_FIELDS = COMMON + 'unc_em unc_had cor em angle had noise asym disc bg scale'.split()
# Companion grids for coverage checks only.
CHECKS = {
    '0904.0929v2': (52, [38, 39, 43, 36, 7]),
    '0904.3513v2': (22, [50, 30]),
    '0904.1092v2': (22, [36, 18] * 3),
    '1404.6376v1': (22, [43, 36, 45, 40, 41, 35, 43, 34, 43, 36, 46, 38]),
}
ROW = re.compile(r'^\s*\d+(?:\.\d+)? +\d+\.\d+')
ZERO = D(0)


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def pdf_paths(root):
    """Accept an unflattened source tree or the dispatcher's authorised open store."""
    record = root / 'SEALED-RECORD.json'
    if record.exists():
        records = json.loads(record.read_text())['files']
        files = {r['path']: (root / r['sealed_path'], r['sha256']) for r in records}
    else:
        files = {f'sources/{p.name}': (p, None) for p in (root / 'sources').glob('*.pdf')}
    result = {}
    for key, (p, digest) in files.items():
        if digest:
            require(hashlib.sha256(p.read_bytes()).hexdigest() == digest, key)
        if key.startswith('sources/') and key.endswith('.pdf'):
            name = Path(key).stem
            require('arXiv:' + name in layout(p, 1), key + ' identifier')
            result[name] = p
    return result


def layout(path, page):
    return subprocess.check_output(['pdftotext', '-layout', '-f', str(page),
                                    '-l', str(page), str(path), '-']).decode('utf8')


def compact(s):
    return ''.join(s.split())


def verify_header(name, table, header):
    if name == SP:
        x = ('Q2xyσrδstatδuncδtotγE′γθeγhadγnoise' + ('γasym' if table >= 12 else '')
             + 'γacctageGeV2' + '%' * (8 + (table >= 12)))
    else:
        x = ('+' * (5 + (name == LOW)) + 'Q2x' + ('y' if table != 26 else '')
             + 'σ̃NCδtotδstatδuncEδunchδuncδcorEδcorθδcorhδcorNδcor'
             + ('SδcorDδcor' if name == LOW else 'Bδcor')
             + '(GeV2)' + '(%)' * (11 + (name == LOW)))
    require(compact(header) == x, f'unexpected header {name} {table}')


def tokens(line):
    a = line.replace('−', '-').split()
    if a[2] in ('×', '·'):
        require(re.fullmatch(r'10-\d+', a[3]), 'unexpected exponent')
        a[1:4] = [format(D(a[1] + 'e' + a[3][2:]), 'f')]
    return a


def rss(target, parts, half):
    """Can rounded quadrature and the rounded total have a common value?"""
    a = [abs(D(v)) for v in parts]
    lo = sum(max(v-half, ZERO)**2 for v in a)
    hi = sum((v+half)**2 for v in a)
    return lo <= (D(target)+half)**2 and max(ZERO, D(target)-half)**2 <= hi


def parse(a, name, table, energy):
    if table == 26:
        a.insert(2, '')  # y absent in this table
    q, x, y, sigma, *errs = a
    require(all(re.fullmatch(r'-?\d+(?:\.\d+)?', v) for v in a if v), 'number format')
    require(D(q) > 0 and 0 < D(x) < 1 and D(sigma) > 0, 'physical domain')
    if y:
        require(0 < D(y) < 1 and abs(D(y) - D(q)/(D('110.4')*energy*D(x))) < D('.02'),
                'gross kinematic inconsistency')
    dp = 1 if name == LOW else 2
    require(all(len(c.partition('.')[2]) == dp for c in errs), 'error precision')
    half = D('.5') * D(10)**(-dp)
    if name == SP:
        require(len(errs) == 8 + (energy != 920), 'SpaCal width')
        stat, unc, tot, em, angle, had, noise, *asym, tag = errs
        require(rss(tot, [stat, unc, *errs[3:]], half), 'SpaCal total')
        tail = [em, angle, had, noise, *(asym or ['0']), tag]
    else:
        require(len(errs) == 11 + (name == LOW), 'LAr width')
        tot, stat, unc, ue, uh, cor, em, angle, had, noise, *extra = errs
        require(rss(tot, [stat, unc, cor], half) and rss(cor, errs[6:], half), 'LAr totals')
        # 1205.2448v3, erratum p. 1. 1312.4821v2, sections 2.3 and 5.1.
        tail = [ue, uh, cor, em, angle, had, noise]
        tail += [*extra, '0', '1'] if name == LOW else ['0', '0', *extra, '1.018']
    require(min(map(D, (stat, unc, tot))) >= 0, 'negative uncertainty')
    return [q, x, y, sigma, stat, unc, tot, *tail]


def extract(inputs):
    out = {'spacal': [], 'lar': []}
    for name, specs in PAGES.items():
        path = inputs[name]
        reader = PdfReader(path)
        for page, table, sample, energy, count in specs:
            body, sep, _ = layout(path, page).partition(f'Table {table}:')
            require(sep, 'caption')
            lines = [line for line in body.splitlines() if ROW.match(line)]
            require(len(lines) == count, f'{name} page {page} length')
            verify_header(name, table, body[:body.index(lines[0])])
            require(compact(body[body.index(lines[0]):]) == compact(''.join(lines)), 'skipped text')
            # Independent PDF parser, including every sign, exponent and trailing zero.
            raw = reader.pages[page-1].extract_text().split('Table ')[0]
            require(compact(raw).endswith(compact(''.join(lines))), f'parser disagreement {page}')
            for row, line in enumerate(lines, 1):
                prefix = [name, table, page, row, sample, energy]
                out['spacal' if name == SP else 'lar'].append(
                    prefix + parse(tokens(line), name, table, energy))
    return out


def key(r):
    return D(r[6]), D(r[7])


def check_coverage(inputs, out):
    groups = defaultdict(set)
    for rows in out.values():
        for r in rows:
            require(key(r) not in groups[r[4]], 'duplicate in sample')
            groups[r[4]].add(key(r))
    sp = groups['SP460'] & groups['SP575']
    require(len(sp) == 65 and not (sp & (groups['BST'] | groups['CJC'])), 'SpaCal pair grid')
    lar = groups['LA460'] & groups['LA575']
    a, b = lar & groups['LA22'], lar & groups['LA26']
    require(len(lar) == 93 and len(a) == 15 and len(b) == 47 and not a & b, 'LAr grid')
    require(not (sp & (groups['LA22'] | groups['LA26'])), 'LAr and SpaCal overlap')
    # Screen individual nominal grids only. Omit combined and derivative products.
    for name, (start, lengths) in CHECKS.items():
        pages = []
        for j, n in enumerate(lengths, start):
            p = layout(inputs[name], j)
            if name == '0904.3513v2' and j == 23:
                p = p.split('Table 7:')[0]  # 820 GeV Table 8 follows on this same page
            coords = [tuple(map(D, tokens(l)[:2])) for l in p.splitlines() if ROW.match(l)]
            require(len(coords) == n, f'comparison page {name} {j} row count {len(coords)}')
            pages.append(set(coords))
        if name in ('0904.1092v2', '1404.6376v1'):
            width = len(pages)//3
            high, mid, low = [set.union(*pages[i:i+width]) for i in range(0, len(pages), width)]
            require(not (high & mid & low), 'ZEUS triple')
        else:
            high = set.union(*pages)
        require(not sp & high, 'unexpected shared grid')
        print(name, '920 GeV grid points', len(high), 'LAr pair overlap', len(lar & high))
    out['lar'] = [r for r in out['lar'] if key(r) in (a | b)]
    require(len(out['lar']) == 186, 'triplet cardinality')


def inventory(rows):
    by_key = defaultdict(dict)
    for row in rows:
        by_key[key(row)][row[4]] = row[8]
    print('nominal keys', len(by_key), Counter(tuple(g) for g in by_key.values()))
    print('920 replicates', [k for k,g in by_key.items() if 'BST' in g and 'CJC' in g])
    by_x = defaultdict(list)
    for (q, x), group in by_key.items():
        if 'LA460' in group or ('SP460' in group and 'SP575' in group):
            by_x[x].append(q)
        if 'LA22' in group:
            require(D(group['LA460']) == D(group['LA575'])*D('1.25')
                    == 2*D(group['LA22']), 'LAr energy ratio')
        if 'SP460' in group and 'SP575' in group:
            require(D(group['SP460']) == D(group['SP575'])*D('1.25'), 'SpaCal energy ratio')
    print('repeated x with reduced beams', {x:q for x,q in by_x.items() if len(q)>1})
    for s in ('SP460', 'LA22', 'LA26'):
        print(s, 'y460', Counter(g.get('SP460') or g['LA460'] for g in by_key.values()
                                 if s in g and (s != 'SP460' or 'SP575' in g)))
    for sample in sorted({r[4] for r in rows}):
        rr = [r for r in rows if r[4] == sample]
        dif = [abs(D(r[8]) - D(r[6]) / (D('110.4')*r[5]*D(r[7]))) for r in rr if r[8]]
        print(sample, 'max y discrepancy', max(dif, default=None), 'sigma decimal places',
              sorted({len(r[9].split('.')[1]) for r in rr}))


def write(out, destination, design):
    destination.mkdir(parents=True, exist_ok=True)
    metadata = []
    for stem, rows in out.items():
        inventory(rows)
        fields = SP_FIELDS if stem == 'spacal' else LA_FIELDS
        with (destination / (stem + '.tsv')).open('w', encoding='utf8', newline='') as fh:
            writer = csv.writer(fh, delimiter='\t', lineterminator='\n')
            writer.writerow(fields)
            for r in rows:
                require(len(r) == len(fields), 'width')
                writer.writerow(r)
                metadata.append(' '.join(map(str, [r[4], r[2], r[3], r[6], r[7], r[8] or '-'])))
        print(stem, len(rows), dict(Counter(r[4] for r in rows)))
    if design:
        design.write_text('sample page row q2 x y\n' + '\n'.join(metadata) + '\n', encoding='utf8')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--design', type=Path, help='optional separate design coordinates')
    args = parser.parse_args()
    inputs = pdf_paths(args.input)
    require('1.8%' in layout(inputs['1205.2448v3'], 2), 'erratum')
    require('1.018' in layout(inputs[LOW], 8), 'correction')
    out = extract(inputs)
    check_coverage(inputs, out)
    write(out, args.output, args.design)


if __name__ == '__main__':
    main()
