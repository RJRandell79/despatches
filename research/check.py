"""Check the historical registers and refresh the Markdown index on request."""
import argparse
import csv
import json
import re
from pathlib import Path
from collections import defaultdict

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--write-index', action='store_true')
args = parser.parse_args()


def require(condition, context):
    if not condition:
        raise ValueError(context)


def read(name):
    rows = json.loads((root / 'data' / (name + '.json')).read_text(encoding='utf-8'))
    result = {row['id']: row for row in rows}
    require(len(result) == len(rows), 'duplicate ID in ' + name)
    return result


sources = read('sources')
people = read('commanders')
forms = read('formations')
posts = read('appointments')
duties = read('responsibilities')
claims = read('historical-claims')
returns = read('unit-returns')
uncertainties = (root / 'uncertainty-register.md').read_text(encoding='utf-8')
bibliography = (root / 'bibliography.md').read_text(encoding='utf-8')
for sid in sources:
    require('**' + sid + '**' in bibliography, sid)
for register in (people, forms, posts, duties, claims, returns):
    for key, row in register.items():
        require(row['evidence'], key)
        for item in row['evidence'] + row.get('identityEvidence', []):
            require(item['sourceId'] in sources and item['locator'].strip(), key)
        require(set(row.get('sourceIds', [])) <= sources.keys(), key)
        if 'uncertaintyId' in row:
            require('| ' + row['uncertaintyId'] + ' |' in uncertainties, key)
# Keep observations with overlapping identities apart from modern points.
with (root / 'data' / 'field-evidence.csv').open(encoding='utf-8', newline='') as file:
    field = list(csv.DictReader(file))
field_ids = {row['id'] for row in field}
require(field and len(field_ids) == len(field), 'missing or duplicate field records')
for row in field:
    require(None not in row and all(v and v.strip() for v in row.values()), row)
    require(row['sourceId'] in sources, row)
    require('| ' + row['uncertaintyId'] + ' |' in uncertainties, row)


phase_lines = (root / 'phase-2-battlefield-reconstruction.md').read_text(encoding='utf8').splitlines()


edition_lines = (root / 'geography' / 'pressat-russian.md').read_text(encoding='utf8').splitlines()


def geographic_rows(name, pattern):
    with (root / 'data' / name).open(encoding='utf-8', newline='') as stream:
        rows = list(csv.DictReader(stream))
    register = {row['id']: row for row in rows}
    require(rows and len(rows) == len(register), 'empty or duplicate IDs in ' + name)
    for key, row in register.items():
        require(None not in row and None not in row.values() and re.fullmatch(pattern, key), row)
        if 'noteLine' in row:
            note = row.get('noteSource', row['sourceId'])
            lengths = {'SRC-NOTE-002': 306, 'SRC-NOTE-003': 433, 'SRC-NOTE-004': 252,
                       'SRC-NOTE-005': len(phase_lines), 'SRC-NOTE-006': len(edition_lines)}
            require(note in sources and 1 <= int(row['noteLine']) <= lengths.get(note, 0), row)
    return register


archive = geographic_rows('archive-reports.csv', r'AR[0-9]{2,}')
catalogue_ids = set()
archive_files = set()
for row in archive.values():
    number = row['catalogueNo']
    require(number.isdigit() and number not in catalogue_ids, row)
    catalogue_ids.add(number)
    require(row['sourceId'] in sources and row['author'] and row['scope'], row)
    require(1945 <= int(row['reportYear']) <= 2025, row)
    require(not row['workYear'] or int(row['workYear']) <= int(row['reportYear']), row)
    for item in row['fileNos'].split('|'):
        require(item.isdigit() and item not in archive_files, row)
        archive_files.add(item)
print(f'Checked {len(archive)} report entries and {len(archive_files)} archive file numbers.')

sections = geographic_rows('raevsky-sections.csv', r'S[0-9]{2}')
require(set(sections) == {f'S{i:02}' for i in range(1, 10)}, 'Raevsky cross sections')
for row in sections.values():
    require(row['sourceId'] in sources and row['locator'] and row['element'] and row['location'], row)
    require(0 < float(row['depthM']) < float(row['widthM']) < 10, row)

places = geographic_rows('gazetteer.csv', r'G[0-9]{2,}[a-z]?')
for row in places.values():
    require(row['name'].strip() and row['classification'].strip(), row)
    require(not row['wikidata'] or re.fullmatch(r'Q[1-9][0-9]*', row['wikidata']), row)
    lon, lat = row['longitude'], row['latitude']
    require(bool(lon) == bool(lat), row)
    if lon:
        require(row['status'] == 'note only' and 35 < float(lon) < 37 and 55 < float(lat) < 56, row)
    else:
        require(row['status'] == 'unlocated', row)

maps = geographic_rows('map-catalogue.csv', r'M[0-9]{2,}')
for row in maps.values():
    require(row['title'].strip() and row['dating'].strip() and row['caution'].strip(), row)
    if row['noteSource'] == 'SRC-NOTE-005':
        require(row['accessUrl'] and row['accessUrl'] in phase_lines[int(row['noteLine'])-1], row)
    if row['noteSource'] == 'SRC-NOTE-006':
        line = edition_lines[int(row['noteLine'])-1]
        require(line.startswith('| ' + row['id'] + ' |'), row)
        require(row['sourceId'] == 'SRC-MAP-FR-001' and row['accessUrl'] == sources[row['sourceId']]['url'], row)
    if row['accessUrl']:
        require(row['accessUrl'].startswith(('https://', 'http://')), row)
    else:
        require(row['noteSource'] == 'SRC-NOTE-003' and row['sourceId'] in sources, row)
    require(row['review'] in {'measured', 'catalogue', 'study', 'lead', 'excerpt'}, row)
    require(row['sourceId'] in sources or (not row['sourceId'] and row['review'] == 'lead'), row)
require(maps['M03']['review'] == 'measured' and maps['M03']['sourceId'] == 'SRC-MAP-RU-004', 'M03')

picks = geographic_rows('toll-picks.csv', r'P[0-9]{2,}')
for row in picks.values():
    require(row['role'] in {'fit', 'check', 'moved', 'target', 'symbol'}, row)
    require(row['description'].strip() and 0 <= int(row['x']) < 3840 and 0 <= int(row['y']) < 3754, row)
    ref = row['reference']
    if row['role'] == 'symbol':
        require(not ref, row)
    else:
        require(ref in places and places[ref]['longitude'], row)
    if row['role'] in {'fit', 'check'}:
        require(places[ref]['classification'] not in {'moved', 'work site', 'restored site', 'group only'}, row)
used = [row['reference'] for row in picks.values() if row['role'] in {'fit', 'check'}]
require(len(used) == len(set(used)), 'repeated fit or check landmark')
require(sum(row['role'] == 'fit' for row in picks.values()) >= 4, 'too few Toll fit points')
require(sum(row['role'] == 'check' for row in picks.values()) >= 3, 'too few withheld points')
print(f'Checked {len(places)} gazetteer entries, {len(maps)} maps and {len(picks)} Toll measurements.')


locations = json.loads((root / 'data' / 'locations.geojson').read_text(encoding='utf-8'))
require(locations['type'] == 'FeatureCollection', 'locations')
points = locations['features']
require(points and len({p['id'] for p in points}) == len(points), 'missing or duplicate points')
for point in points:
    props = point['properties']
    require(point['type'] == 'Feature' and point['geometry']['type'] == 'Point', point)
    require(props['status'] == 'modern-reference-only', point)
    lon, lat = point['geometry']['coordinates']
    # Broad bounds for the battlefield catch latitude/longitude transpositions.
    require(35 < lon < 36 and 55 < lat < 56, point)
    require(props['relatedRecord'] is None or props['relatedRecord'] in field_ids, point)
    require(props['evidence'] and all(item['sourceId'] in sources and item['locator'].strip()
                                      for item in props['evidence']), point)
print(f'Checked {len(field)} field records and {len(points)} modern reference points.')

for key, unit in forms.items():
    seen = set()
    parent = key
    while parent:
        require(parent in forms and parent not in seen, key)
        seen.add(parent)
        parent = forms[parent]['parentId']

# The source subtotal is a check on its component rows, never another component.
totals = defaultdict(int)
seen_units = set()
for key, row in returns.items():
    parent = row['formationId']
    require(parent in forms and row['contingent'].strip(), key)
    identity = parent, row['contingent'], row['unit']
    require(identity not in seen_units, key)
    seen_units.add(identity)
    if 'unitId' in row:
        child = row['unitId']
        while child and child != parent:
            child = forms[child]['parentId']
        require(child == parent, key)
    measure, number = row['measure'], row['count']
    require(measure in {'battalions', 'companies', 'squadrons', 'sotnyas', 'guns'}, key)
    require((number is None and measure == 'squadrons') or
            (type(number) is int and number > 0), key)
    if 'battalionNumbers' in row:
        require(measure == 'battalions' and len(set(row['battalionNumbers'])) == number, key)
    if 'regimentalGuns' in row:
        require(measure == 'battalions' and row['regimentalGuns'] > 0, key)
    while parent:
        if number is not None:
            totals[parent, measure] += number
        totals[parent, 'guns'] += row.get('regimentalGuns', 0)
        parent = forms[parent]['parentId']

# SRC-OOB-FR-002, SRC-OOB-FR-001 and SRC-OOB-RU-001, see armies/organisation.md.
for formation, guns in {
        'GA-01': 26, 'GA-02': 26, 'GA-03': 28, 'GA-04': 22, 'GA-05': 30,
        'GA-10': 14, 'GA-11': 14, 'GA-25': 16, 'GA-13': 22, 'GA-14': 22,
        'GA-I': 156, 'GA-III': 75, 'GA-V': 50, 'GA-VIII': 30,
        'R-V': 66, 'R-04': 36, 'R-17': 36, 'R-07': 36, 'R-24': 36}.items():
    require(totals[formation, 'guns'] == guns, formation + ' guns')
for i, squadrons in enumerate((27, 24, 32, 32), start=1):
    corps = f'R-C{i}'
    require(totals[corps, 'squadrons'] == squadrons and totals[corps, 'guns'] == 12, corps)
require(totals['R-C1', 'sotnyas'] == 1 and totals['R-IR2', 'sotnyas'] == 40, 'sotnyas')
for division in ('R-04', 'R-12', 'R-24', 'R-G1', 'R-G2'):
    require(totals[division, 'battalions'] == 12, division)
require(totals['R-GD', 'battalions'] == 18, 'Guard infantry')

profiles = set()
for key, person in people.items():
    if 'profile' not in person:
        continue
    path = root / 'commanders' / person['profile']
    require(path.is_file() and path not in profiles, key)
    profiles.add(path)
    body = path.read_text(encoding='utf-8')
    require(f'[{key}](../index.md)' in body, key)
    alternatives = person.get('birthYearClaims', [])
    if alternatives:
        distinct = {item['year'] for item in alternatives}
        require(len(distinct) >= 2 and person['birthYear'] in distinct, key)
        for item in alternatives:
            require(item['sourceId'] in person['sourceIds'] and item['locator'].strip(), key)
            require(item['year'] < person['deathYear'], key)
    years = f"({person['birthYear']}–{person['deathYear']})"
    require(years in body.splitlines()[0], key)
    refs = set(re.findall(r'\bSRC-[A-Z0-9-]+', body))
    require(refs and refs <= set(person['sourceIds']), f'{key} profile sources {refs - set(person["sourceIds"])}')
    for uid in re.findall(r'\bU[0-9]{3}\b', body):
        require('| ' + uid + ' |' in uncertainties, uid)
    for pid in re.findall(r'\bPER-[0-9]{4}\b', body):
        require(pid in people, pid)
    for aid in re.findall(r'\bAPT-[0-9]{4}\b', body):
        require(aid in posts, aid)

by_person = defaultdict(list)
for key, post in posts.items():
    person = people[post['commanderId']]
    unit = forms[post['formationId']]
    require(person['side'] == unit['side'], key)
    if 'predecessorAppointmentId' in post:
        previous = posts[post['predecessorAppointmentId']]
        require(previous['formationId'] == post['formationId'], key)
        require(previous['commanderId'] != post['commanderId'], key)
        require(previous['appointmentType'] != 'appointment-only', key)
        seen = {key}
        while True:
            require(previous['id'] not in seen, key)
            seen.add(previous['id'])
            if 'predecessorAppointmentId' not in previous:
                break
            previous = posts[previous['predecessorAppointmentId']]
    by_person[person['id']].append(post)
require(by_person.keys() == people.keys(), 'unlinked person')
for key, duty in duties.items():
    post = posts[duty['appointmentId']]
    require(post['appointmentType'] not in {'absent', 'nominal', 'chef', 'appointment-only'}, key)
for key, claim in claims.items():
    require(claim['subjectId'] in forms and (claim['date'] or claim.get('dateNote')), key)
    if 'components' in claim:
        require(sum(claim['components'].values()) == claim['value'], key)
    if 'subsetOf' in claim:
        require(claim['date'] == claims[claim['subsetOf']]['date'], key)
    if claim['qualifier'] == 'range':
        low, high = claim['value']
        require(low <= high, key)
districts = {k: f['reportedRosterCount'] for k, f in forms.items() if 'reportedRosterCount' in f and f['parentId'] == 'R-SMO'}
require(districts == claims['STR-025']['components'], 'Smolensk roster mismatch')

lines = ['# Individual register', '', 'See [coverage and interpretation](README.md). Names include partial identifications. A blank grade means the grade has yet to be established. A post in the register does not prove presence.', '']
for side in sorted({p['side'] for p in people.values()}):
    lines.extend(['## ' + side, '', '| ID | Name | Grade or distinction | Posts and formation IDs |', '| --- | --- | --- | --- |'])
    for p in sorted(people.values(), key=lambda p: p['name'].casefold()):
        if p['side'] != side:
            continue
        labels = [p['rank'] or ''] + p['dignities']
        links = [f"{a['formationId']} · {a['title']} ({a['appointmentType']})" for a in by_person[p['id']]]
        name = f"[{p['name']}]({p['profile']})" if 'profile' in p else p['name']
        cells = [p['id'], name, ', '.join(filter(None, labels)), ' / '.join(links)]
        lines.append('| ' + ' | '.join(x.replace('|', r'\|') for x in cells) + ' |')
    lines.append('')
path = root / 'commanders' / 'index.md'
index = '\n'.join(lines)
if args.write_index:
    path.write_text(index, encoding='utf-8')
require(path.read_text(encoding='utf-8') == index, 'Refresh index with --write-index')
print(f'Checked {len(people)} people, {len(forms)} formations, {len(returns)} unit entries, {len(posts)} posts, {len(duties)} duties, {len(claims)} strength records and {len(sources)} sources.')
