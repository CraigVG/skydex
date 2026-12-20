"""Replay the dated comparison offline with Python 3.10+ (no orbit fit).

Source: GET https://data.minorplanetcenter.net/api/ with JSON bodies.
query-identifier {"ids": [object names]}, get-orb {"desig": name},
get-obs {"desigs": [name], "output_format": ["OBS80"]}, and wamo
["trkSub station", ...] per proposal. mpc.json keeps the fields used here.
Live records can change. Only submitted rows belong in astrometry.csv.
"""
import csv
import datetime as dt
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def observation(row):
    """UTC date with fractional day, then RA and Dec in degrees."""
    h, m, s = map(float, row[32:44].split())
    d, arcmin, arcsec = map(float, row[45:56].split())
    return (row[15:32].strip(), 15 * (h + m/60 + s/3600),
            (-1 if row[44] == '-' else 1) * (d + arcmin/60 + arcsec/3600))


def utc(row):
    date = dt.datetime.strptime(row[15:25], '%Y %m %d').replace(tzinfo=dt.timezone.utc)
    return date + dt.timedelta(days=float(row[25:32]))


def verify():
    data = json.loads((HERE / 'mpc.json').read_text())
    objects = data['objects']
    with (HERE / 'catalog.csv').open() as f:
        catalog = list(csv.DictReader(f))
    with (HERE / 'astrometry.csv').open() as f:
        astrometry = list(csv.DictReader(f))
    assert len(catalog) == len(data['proposals']) == len({r['object'] for r in catalog})
    assert all(o['number'] is None and o['obs80'] for o in objects.values())
    index = {}
    for name, record in objects.items():
        for line in record['obs80']:
            assert len(line) == 80 and line[5:12] == record['packed']
            key = (line[15:56], line[77:])
            assert key not in index
            index[key] = name

    positions = {}
    for r in astrometry:
        key = (r['site'], r['time_utc'])
        ra, dec = float(r['ra_deg']), float(r['dec_deg'])
        assert 0 <= ra < 360 and -90 <= dec <= 90
        full = (*key, round(ra, 9), round(dec, 9))
        assert full not in positions
        positions[full] = r['object'], r['tracklet']

    today = Counter()
    assert len(index) == sum(len(r['obs80']) for r in objects.values())
    for r in catalog:
        label = r['object']
        proposal = data['proposals'][label]
        sent = dt.datetime.fromisoformat(proposal['sent_utc'].replace('Z', '+00:00'))
        assert r['receipt_utc'].startswith(sent.strftime('%Y-%m-%dT%H:%M:%SZ'))
        name = r['mpc_designation']
        counts = Counter()
        extra = []
        for key, tr in proposal['tracklets'].items():
            tag, site = key.split()
            lines = tr['obs80']
            assert lines and len(lines) == len(set(lines))
            for line in lines:
                assert len(line) == 80 and line[77:] == site
                match = index.get((line[15:56], site))
                assert match == tr['designation'], key
                if match:
                    assert name == match and line in objects[name]['obs80']
                    assert tr['status'] in ('P', 'p')
                else:
                    assert tr['status'] == 'I'
                if tr['submitted']:
                    time, ra, dec = observation(line)
                    assert positions.pop((site, time, round(ra, 9), round(dec, 9))) == (label, tag)
            if tr['submitted']:
                counts['tracks'] += 1
                counts['positions'] += len(lines)
                if tr['designation']:
                    counts['included'] += 1
                    counts['matched'] += len(lines)
            else:
                assert tr['designation']
                extra.append(tag)
        assert counts['positions'] == int(r['positions'])
        assert counts['tracks'] == int(r['submitted_tracklets'])
        assert counts['included'] == int(r['matched_tracklets'])
        assert bool(counts['included']) == bool(name)
        if sent.date().isoformat() == '2026-12-20':
            today.update(counts)
            times = [utc(line) for t in proposal['tracklets'].values() if t['submitted']
                     for line in t['obs80']]
            print('  20 Dec submission:', sent.isoformat(), 'span (yr)',
                  round((max(times)-min(times)).total_seconds()/(365.25*86400), 2))
        q = float(r['a_au']) * (1 - float(r['e']))
        print(f"{label:9}  q={q:.4f} au   {counts['positions']:2} positions   "
              f"{counts['included']}/{counts['tracks']} tracklets in {name or 'a designation'}")
        if name:
            print(f"  {objects[name]['orbit_class']}, {counts['matched']} submitted positions "
                  f"of {len(objects[name]['obs80'])} on record. Other tracks checked: {', '.join(extra)}")
        if label == 'P22rP03':
            later = min(map(utc, proposal['tracklets']['CF93RR2 G96']['obs80']))
            print(f'  G96 {later.isoformat()}, {(later-sent).total_seconds()/3600:.1f} h after submission')
    assert not positions
    print(f"{len(catalog)} proposals, {len(astrometry)} positions")
    print(f"20 Dec: {today['tracks']} tracklets, {today['positions']} positions, "
          f"{today['matched']} positions in a designation")
    return data


if __name__ == '__main__':
    verify()
