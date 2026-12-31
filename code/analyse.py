"""Frozen H1 forecasts from a verified flat store. No access to other project files."""
import argparse
import csv
from dataclasses import dataclass
from decimal import Decimal
import hashlib
import io
import json
import math
from pathlib import Path
import platform
import re

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import scipy
from scipy.linalg import solve_triangular
from scipy.stats import chi2, ncx2


MANIFEST = '852368e7d683a486536ac67ed1499a1b8998c1623da82c80fbd63e01562408a0'
MOCK_MANIFEST = '4c3f56700015182c0e72218b373396391543147bcaab689061cd1678b76bab49'
GRID = '00c93e47ac74adad715f7b1660bd1d93d1929d75cb84bef3827d0e42545fbfc5'
METHOD = '4d80133cb997311ae374b15fd768a7b7785b6d77c31829a8f45ebdb1c1bb1fb1'
FILE_FIELDS = 'path bytes sha256 source_url_or_id retrieval_date version role'.split()
COMMON = 'source table page row sample ep q2 x y sigma stat unc tot'.split()
SIGNED = {'spacal': 'em angle had noise asym tag'.split(),
          'lar': 'em angle had noise asym disc bg'.split()}
FIELDS = {'spacal': COMMON + SIGNED['spacal'],
          'lar': COMMON + ['unc_em', 'unc_had', 'cor'] + SIGNED['lar'] + ['scale']}
SP, LOW, HIGH = '1012.4355v1', '1312.4821v2', '1206.7007v1'
# Physical PDF page -> source, table, sample, energy. The grid digest binds row locators too.
PAGES = {32: (SP, 10, 'BST', 920), 33: (SP, 11, 'CJC', 920),
         34: (SP, 12, 'SP460', 460), 35: (SP, 13, 'SP460', 460),
         36: (SP, 14, 'SP575', 575), 37: (SP, 15, 'SP575', 575),
         26: (LOW, 3, 'LA460', 460), 27: (LOW, 3, 'LA460', 460),
         28: (LOW, 4, 'LA575', 575), 29: (LOW, 4, 'LA575', 575),
         58: (HIGH, 22, 'LA22', 920), 62: (HIGH, 26, 'LA26', 920),
         63: (HIGH, 26, 'LA26', 920)}
EXCLUDED_FIELDS = {'BST': ['asym'], 'CJC': ['asym'], 'LA460': ['bg'], 'LA575': ['bg'],
                   'LA22': ['asym', 'disc'], 'LA26': ['asym', 'disc']}
FORECASTS = ('A', 'A0', 'P', 'S0', 'S1')
SCENARIOS = ('baseline', 'detector_by_energy', 'common_4pct', 'full_period',
             'training_reference', 'printed_y', 'polarisation', 'uncorrected')
ALPHA = 0.01
CASE = (Decimal('500'), Decimal('0.0116'))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def versions():
    return dict(python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__,
                matplotlib=matplotlib.__version__)


def verify_store(root, mock=False):
    """Reconstruct the exact frozen manifest bytes before trusting any file mapping."""
    expected = MOCK_MANIFEST if mock else MANIFEST
    record_path = root / 'SEALED-RECORD.json'
    require(not record_path.is_symlink() and not (root / 'files').is_symlink(), 'store link')
    record = json.loads(record_path.read_bytes())
    require(record['schema_version'] == 1 and record['manifest_sha256'] == expected,
            'unexpected manifest')
    entries = record['files']
    canonical = io.StringIO()
    writer = csv.writer(canonical, delimiter='\t', lineterminator='\n')
    writer.writerow(FILE_FIELDS)
    for entry in entries:
        writer.writerow([entry[key] for key in FILE_FIELDS])
    require(sha(canonical.getvalue().encode()) == expected, 'manifest drift')
    tables, seen = {}, set()
    for entry in entries:
        name, physical = entry['path'], entry['sealed_path']
        require(re.fullmatch(r'files/[0-9]{4}-' + entry['sha256'], physical)
                and physical not in seen, 'invalid sealed path')
        seen.add(physical)
        path = root / physical
        require(not path.is_symlink() and path.is_file(), 'missing or linked input ' + name)
        data = path.read_bytes()
        require(len(data) == entry['bytes'] and sha(data) == entry['sha256'], 'file drift ' + name)
        if name.endswith('.tsv'):
            tables[Path(name).stem] = data
    require(len(entries) == 12 and set(tables) == set(FIELDS), 'store coverage')
    return tables, record


def quadrature(total, parts, half):
    a = [abs(Decimal(v)) for v in parts]
    lower = sum(max(v-half, 0)**2 for v in a)
    upper = sum((v+half)**2 for v in a)
    return lower <= (Decimal(total)+half)**2 and max(Decimal(total)-half, 0)**2 <= upper


@dataclass(frozen=True)
class Row:
    raw: dict
    q: Decimal
    x: Decimal
    ep: int
    nominal_y: float

    @property
    def key(self):
        return self.q, self.x

    @property
    def locator(self):
        return '{source}/T{table}/p{page}/r{row}'.format(**self.raw)

    def scale(self, scenario):
        return 1. if scenario == 'uncorrected' else float(self.raw.get('scale', '1'))

    def value(self, scenario):
        return self.scale(scenario) * float(self.raw['sigma'])

    def digit(self, scenario):
        return self.scale(scenario) * 10.**Decimal(self.raw['sigma']).as_tuple().exponent

    def coefficient(self, scenario):
        y = (float(self.raw['y']) if scenario == 'printed_y' and self.raw['y']
             else self.nominal_y)
        return y*y / (1 + (1-y)**2)


def parse_row(raw, release):
    source, table, sample, ep = PAGES[int(raw['page'])]
    require((raw['source'], raw['table'], raw['sample'], raw['ep']) ==
            (source, str(table), sample, str(ep)) and (release == 'spacal') == (source == SP),
            'source mismatch')
    require((raw['y'] == '') == (sample == 'LA26'), 'y presence')
    numeric = [raw[k] for k in FIELDS[release][5:] if k != 'y' or raw[k]]
    require(all(re.fullmatch(r'-?[0-9]+(?:\.[0-9]+)?', s) for s in numeric), 'decimal format')
    q, x, sigma = map(Decimal, [raw['q2'], raw['x'], raw['sigma']])
    require(q > 0 and 0 < x < 1 and sigma > 0, 'physical domain')
    y = q / (Decimal('110.4') * ep * x)
    require(0 < y < 1, 'nominal y')
    if raw['y']:
        printed = Decimal(raw['y'])
        require(0 < printed < 1 and abs(y-printed) < Decimal('.02'), 'printed y')
    if release == 'lar':
        require(raw['scale'] == ('1.018' if source == HIGH else '1'), 'scale')
    places = {SP: (3,), LOW: (3, 4), HIGH: (4,)}[source]
    require(-sigma.as_tuple().exponent in places, 'sigma precision')
    absent = EXCLUDED_FIELDS.get(sample, [])
    require(all(raw[k] == '0' for k in absent), 'structural zero')
    dp = 1 if source == LOW else 2
    for k in FIELDS[release][10:]:
        if k not in [*absent, 'scale']:
            require(-Decimal(raw[k]).as_tuple().exponent == dp, 'error precision')
    stat, unc, tot = [raw[k] for k in ('stat', 'unc', 'tot')]
    require(min(map(Decimal, (stat, unc, tot))) >= 0 and max(Decimal(stat), Decimal(unc)) > 0,
            'invalid uncertainty')
    components = [raw[k] for k in SIGNED[release] if k not in absent]
    half = Decimal('.5') * Decimal(10)**(-dp)
    if release == 'lar':
        require(quadrature(raw['cor'], components, half), 'correlated sum')
        components = [raw['cor']]
    require(quadrature(tot, [stat, unc, *components], half), 'total error')
    return Row(raw, q, x, ep, float(y))


def parse_tables(tables):
    rows, design, seen = [], [], set()
    for release, count in [('spacal', 218), ('lar', 186)]:
        lines = tables[release].decode('utf8').splitlines()
        require(len(lines) == count+1 and lines[0].split('\t') == FIELDS[release],
                release + ' header/count')
        for line in lines[1:]:
            raw = dict(zip(FIELDS[release], line.split('\t'), strict=True))
            r = parse_row(raw, release)
            require(r.locator not in seen, 'duplicate locator')
            seen.add(r.locator)
            rows.append(r)
            design.append(' '.join([raw[k] for k in ('sample', 'page', 'row', 'q2', 'x')]
                                   + [raw['y'] or '-']))
    require(sha(('\n'.join(design)+'\n').encode()) == GRID, 'design grid mismatch')
    return rows


@dataclass
class Split:
    train: list
    targets: list
    groups: list  # (training indices, target indices), each in its own list

    @property
    def rows(self):
        return self.train + self.targets


def split_data(rows, model):
    index = {}
    for r in rows:
        sample = r.raw['sample']
        bucket = index.setdefault(sample, {})
        require(r.key not in bucket, 'duplicate sample key')
        bucket[r.key] = r
    lar = {460: index['LA460'], 575: index['LA575'], 920: index['LA22'] | index['LA26']}
    require(len(lar[920]) == 62 and lar[460].keys() == lar[575].keys() == lar[920].keys(),
            'triplet keys')
    train, targets, groups = [], [], []

    def add(a, b):
        groups.append((np.arange(len(train), len(train)+len(a)),
                       np.arange(len(targets), len(targets)+len(b))))
        train.extend(a)
        targets.extend(b)

    if model == 'P':
        keys = sorted(index['SP460'].keys() & index['SP575'].keys())
        require(len(keys) == 65, 'pair keys')
        for key in keys:
            add([index['SP460'][key]], [index['SP575'][key]])
    elif model in ('A', 'A0'):
        for key in sorted(lar[460]):
            add([lar[460][key], lar[920][key]], [lar[575][key]])
    else:
        require(model in ('S0', 'S1'), 'unknown forecast')
        for x in map(Decimal, ('.05', '.08', '.13', '.18')):
            add([beam[q, x] for q in (200, 250, 300, 400, 500) for beam in lar.values()],
                [beam[q, x] for q in (650, 800) for beam in lar.values()])
    require(not ({r.locator for r in train} & {r.locator for r in targets}), 'split overlap')
    return Split(train, targets, groups)


def numbers(rows, key):
    return np.array([float(r.raw[key]) for r in rows])


def matrices(split, model, scenario, values):
    """Local maps from training rows to responses and predictions, plus diagnostics."""
    n, m = len(split.train), len(split.targets)
    f = np.array([r.coefficient(scenario) for r in split.rows])
    means, H, fits = np.empty(n+m), np.zeros((m, n)), []
    columns = {'F2': np.ones(n+m)}
    if model in ('A', 'S0', 'S1'):
        columns['FL'] = -f
    if model == 'S1':
        columns['log_slope'] = np.log(numbers(split.rows, 'q2') / 400.)
    design = np.column_stack(list(columns.values()))
    precision = 1 / np.hypot(numbers(split.train, 'stat'), numbers(split.train, 'unc'))
    for i, j in split.groups:
        mean = values[i].mean()
        means[i] = means[n+j] = mean
        w = precision[i] if model in ('A0', 'S0', 'S1') else np.ones(i.size)
        X = design[i] * w[:, None]
        operator, _, rank, singular = np.linalg.lstsq(X, np.diag(w), rcond=None)
        require(rank == X.shape[1], 'rank deficiency')
        if model == 'A':
            a, b = f[i]
            weight = (f[n+j[0]]-b) / (a-b)
            H[np.ix_(j, i)] = [weight, 1-weight]
        else:
            H[np.ix_(j, i)] = design[n+j] @ operator
        fit = dict(train=i.tolist(), targets=j.tolist(), rank=int(rank),
                   condition=float(singular[0] / singular[-1]), train_f_span=float(np.ptp(f[i])),
                   train_mean=float(mean), H=H[np.ix_(j, i)].tolist(),
                   parameters=dict(zip(columns, (operator @ values[i]).tolist(), strict=True)))
        fits.append(fit)
    return H, means, f, fits


def covariance(rows, release, scenario, reference):
    """Absolute row covariance. Each column of shifts is one independent source."""
    ep = np.array([r.ep for r in rows])
    u = reference / 100
    independent = u**2 * (numbers(rows, 'stat')**2 + numbers(rows, 'unc')**2)
    independent += np.array([r.digit(scenario)**2 / 12 for r in rows])
    shifts = []
    for key in SIGNED[release]:
        vector = u * numbers(rows, key)
        if scenario == 'detector_by_energy':
            shifts.extend(vector*(ep == energy) for energy in np.unique(ep))
        else:
            shifts.append(vector)
    common = 4. if scenario == 'common_4pct' else .5
    shifts.append(u * common * (ep != 920))
    for energy in (460, 575):
        shifts.append(u * math.sqrt(4.**2-common**2) * (ep == energy))
    if release == 'lar':
        fraction = 1. if scenario == 'full_period' else (101.3**2 + 80.7**2) / 182**2
        shifts.append(u * math.sqrt(2.3**2 + 1.5**2*fraction) * (ep == 920))
        if scenario == 'polarisation':
            shifts.extend(u * 2.5 * (ep == energy) for energy in (460, 575, 920))
    B = np.column_stack(shifts)
    return np.diag(independent) + B @ B.T


def quadratic(residual, C):
    z = solve_triangular(np.linalg.cholesky(C), residual, lower=True)
    return np.sum(z*z, axis=0)


def test(residual, C):
    T = float(quadratic(residual, C))
    return dict(T=T, df=len(residual), p=float(chi2.sf(T, len(residual))))


def contrast(split, values, V):
    """P only. Keep the error on the observed relative scale even in check 4."""
    y = numbers(split.train, 'y')
    high, low = y >= .65, y < .35
    w = high/high.sum() - low/low.sum()
    signed = np.r_[-w, w]
    gradient = signed / values
    return dict(high_count=int(high.sum()), low_count=int(low.sum()),
                estimate=float(signed @ np.log(values)),
                se=float(np.sqrt(gradient @ V @ gradient)))


def classify(p, power):
    if p < ALPHA:
        return 'challenge'
    if .05 <= p <= .99 and power >= .8:
        return 'support'
    return 'grey'


@dataclass
class Forecast:
    V: np.ndarray
    C: np.ndarray
    D: np.ndarray
    report: dict


def evaluate(split, model, scenario):
    rows = split.rows
    n, m = len(split.train), len(split.targets)
    values = np.array([r.value(scenario) for r in rows])
    H, means, f, fits = matrices(split, model, scenario, values)
    reference = means if scenario == 'training_reference' else values
    release = 'spacal' if model == 'P' else 'lar'
    V = covariance(rows, release, scenario, reference)
    D = np.column_stack((-H, np.eye(m)))
    C = D @ V @ D.T
    prediction = H @ values[:n]
    residual = values[n:] - prediction
    sd = np.sqrt(np.diag(C))
    summary = test(residual, C)
    if model in ('A', 'A0'):
        stratum = np.array([r.raw['sample'] for r in split.train[1::2]])
        summary['strata'] = {}
        for label in ('LA22', 'LA26'):
            mask = stratum == label
            summary['strata'][label] = test(residual[mask], C[np.ix_(mask, mask)])
        d = .05 * means[n:] * (stratum == 'LA22')
    elif model == 'P':
        d = .20 * (f[:n]-f[n:]) * values[:n]
        observed_V = covariance(rows, release, scenario, values) if reference is means else V
        summary['log_contrast'] = contrast(split, values, observed_V)
    else:
        d = .05 * means[n:]
    critical = float(chi2.isf(ALPHA, m))
    noncentrality = float(quadratic(d, C))
    power = float(ncx2.sf(critical, m, noncentrality))
    summary.update(power=power, critical=critical, noncentrality=noncentrality,
                   decision=classify(summary['p'], power), fits=fits,
                   loss=float(np.mean((residual / means[n:])**2)),
                   f=f.tolist(), measurements=values.tolist(), row_sd=np.sqrt(np.diag(V)).tolist(),
                   prediction=prediction.tolist(), residual=residual.tolist(), sd=sd.tolist(),
                   prediction_sd=np.sqrt(np.diag(H @ V[:n, :n] @ H.T)).tolist(),
                   pull=(residual/sd).tolist(), displacement=d.tolist())
    return Forecast(V, C, D, summary)


def variants(model):
    if model == 'P':
        return [s for s in SCENARIOS if s not in ('full_period', 'polarisation', 'uncorrected')]
    return SCENARIOS


def robust_decision(cases):
    decisions = {v['decision'] for k, v in cases.items() if k != 'uncorrected'}
    if decisions == {'challenge'}:
        return 'robust challenge'
    if decisions == {'support'}:
        return 'conditional support'
    return 'grey'


def observations(split, model, base):
    n = len(split.train)
    for fit in base['fits']:
        training = [split.train[k] for k in fit['train']]
        for j in fit['targets']:
            r = split.targets[j]
            yield dict(model=model, sample=r.raw['sample'], q2_GeV2=r.raw['q2'], x=r.raw['x'],
                       ep_GeV=r.ep, f=base['f'][n+j], target_locator=r.locator,
                       training_locators=','.join(t.locator for t in training),
                       observation=base['measurements'][n+j], observation_sd=base['row_sd'][n+j],
                       prediction=base['prediction'][j], prediction_sd=base['prediction_sd'][j],
                       residual=base['residual'][j], residual_sd=base['sd'][j], pull=base['pull'][j])


def forecasts(rows):
    results, targets = {}, []
    for model in FORECASTS:
        split = split_data(rows, model)
        cases = {}
        for scenario in variants(model):
            case = evaluate(split, model, scenario).report
            cases[scenario] = case
            base = cases['baseline']
            case['shift'] = {k: case[k]-base[k] for k in ('T', 'p', 'noncentrality', 'power', 'loss')}
            case['shift']['prediction'] = (np.array(case['prediction'])-base['prediction']).tolist()
            case['shift']['decision_changed'] = case['decision'] != base['decision']
        results[model] = dict(train=[r.locator for r in split.train],
                              targets=[r.locator for r in split.targets],
                              scenarios=cases, decision=robust_decision(cases))
        targets.extend(observations(split, model, cases['baseline']))
    comparisons = {}
    for flexible, restricted in [('A', 'A0'), ('S1', 'S0')]:
        a, b = results[flexible], results[restricted]
        require(a['targets'] == b['targets'] and a['train'] == b['train'], 'unequal samples')
        differences = {s: a['scenarios'][s]['loss']-b['scenarios'][s]['loss'] for s in variants(flexible)}
        lower = all(d < 0 for s, d in differences.items() if s != 'uncorrected')
        comparisons[flexible + '-' + restricted] = dict(
            loss_difference=differences, lower_throughout=lower,
            conditional_advantage=(lower and a['decision'] == 'conditional support'
                                   and b['decision'] == 'robust challenge'))
    return results, comparisons, targets


def figure(results, rows, path, mock):
    split = split_data(rows, 'A')
    j = next(k for k, r in enumerate(split.targets) if r.key == CASE)
    a, b = (results[m]['scenarios']['baseline'] for m in ('A', 'A0'))
    ia, ib = a['fits'][j]['train']
    target = len(split.train)+j
    require(split.train[ia].raw['y'] == '0.850', 'figure case')
    f = np.array(a['f'])
    endpoints = f[[ib, ia]]
    params = a['fits'][j]['parameters']
    with plt.rc_context({'pdf.fonttype': 42, 'font.size': 10, 'axes.spines.top': False,
                         'axes.spines.right': False, 'mathtext.fontset': 'dejavusans'}):
        fig, ax = plt.subplots(figsize=(6.55, 4.25))
        fig.subplots_adjust(left=.15, right=.965, bottom=.16, top=.71)
        title = ('Synthetic grid' if mock else 'H1 LAr') + r'    $Q^2=500\ \mathrm{GeV}^2$,    $x=0.0116$'
        fig.suptitle(title, y=.975, fontsize=12, weight='bold')
        ax.set_axisbelow(True)
        ax.grid(axis='y', color='.88', linewidth=.6)
        art = []
        for i, marker, colour, desc in [(ib, 'o', '#111111', '920 GeV · train'),
                                        (target, 'D', '#B34100', '575 GeV · held out'),
                                        (ia, 's', '#111111', '460 GeV · train')]:
            art.append(ax.errorbar(f[i], a['measurements'][i], yerr=a['row_sd'][i], fmt=marker,
                                   color=colour, markerfacecolor=colour if i == target else 'white',
                                   markersize=6.2, markeredgewidth=1.35, capsize=4, linewidth=1.3,
                                   zorder=4, label=desc))
        line, = ax.plot(endpoints, params['F2']-endpoints*params['FL'], color='#005875',
                        linewidth=1.9, label=r'A  $F_2-f F_L$')
        flat, = ax.plot(endpoints, [b['prediction'][j]]*2, color='.39', linestyle=(0, (4, 2.5)),
                        linewidth=1.6, label=r'A0  $F_L=0$')
        fig.legend(handles=art, loc='upper center', bbox_to_anchor=(.53, .895),
                   fontsize=9.4, ncol=3, columnspacing=1.2, handletextpad=.45, frameon=False)
        fig.legend(handles=[line, flat], loc='upper center', bbox_to_anchor=(.53, .813),
                   fontsize=9.4, ncol=2, frameon=False)
        ax.set_xlabel(r'$f=y^2/[1+(1-y)^2]$  (dimensionless)')
        ax.set_ylabel(r'Reduced cross section $\sigma_r$  (dimensionless)')
        ax.margins(x=.11, y=.12)
        fig.savefig(path, metadata={'Title': title, 'CreationDate': None, 'ModDate': None})
        plt.close(fig)


def run(store, output, mock=False):
    require(not output.exists() or (output.is_dir() and not any(output.iterdir())),
            'output directory must be empty')
    tables, record = verify_store(store, mock)
    rows = parse_tables(tables)
    results, comparisons, targets = forecasts(rows)
    analysis = dict(task='T010', synthetic=mock, software=versions(), input_record=record,
                    method_sha256=METHOD, analysis_sha256=sha(Path(__file__).read_bytes()),
                    grid_sha256=GRID, input_rows={r.locator: r.raw for r in rows},
                    primary='A', alpha=ALPHA, robustness_excludes=['uncorrected'],
                    forecasts=results, comparisons=comparisons)
    payload = json.dumps(analysis, allow_nan=False, sort_keys=True, indent=2) + '\n'
    results_dir = output / 'results'
    (results_dir / 'figures').mkdir(parents=True)
    figure(results, rows, results_dir / 'figures/test.pdf', mock)
    with (results_dir / 'observations.tsv').open('w', encoding='utf8', newline='') as fh:
        writer = csv.DictWriter(fh, fieldnames=list(targets[0]), delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(targets)
    (results_dir / 'analysis.json').write_text(payload, encoding='utf8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('store', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--synthetic', action='store_true', help='accept only the pinned mock store')
    args = parser.parse_args()
    run(args.store, args.output, args.synthetic)
