#!/usr/bin/env python3
"""Checks tools/quests.py against the mod jars. Usage: tools/check_quests.py MODS_DIR [vanilla jar...]"""
import glob, io, json, re, sys, zipfile
sys.dont_write_bytecode = True
import quests as Q

if len(sys.argv) < 2:
    sys.exit(__doc__)
have = {k: set() for k in ('item', 'kill', 'structure', 'biome', 'adv', 'dim')}
have['dim'] |= {'minecraft:overworld', 'minecraft:the_nether', 'minecraft:the_end'}
KINDS = (('structure', r'worldgen/structure'), ('biome', r'worldgen/biome'), ('adv', r'advancements?'), ('dim', r'dimension'))

def walk(z):
    for n in z.namelist():
        if n.endswith('.jar'):
            walk(zipfile.ZipFile(io.BytesIO(z.read(n))))
            continue
        if re.match(r'assets/[^/]+/lang/en_us\.json$', n):
            for k in json.loads(z.read(n).decode('utf-8-sig'), strict=False):
                p = k.split('.')
                if len(p) == 3 and p[0] in ('item', 'block'):
                    have['item'].add(p[1] + ':' + p[2])
                if len(p) == 3 and p[0] == 'entity':
                    have['kill'].add(p[1] + ':' + p[2])
        for kind, rx in KINDS:
            m = re.match(r'data/([^/]+)/' + rx + r'/(.+)\.json$', n)
            if m:
                have[kind].add(m[1] + ':' + m[2])

for jar in glob.glob(sys.argv[1] + '/*.jar') + sys.argv[2:]:
    walk(zipfile.ZipFile(jar))

errors, quests, seeds = [], {}, []
for group, ck, title, icon, rewards, block in Q.CHAPTERS:
    seeds.append('chapter:' + ck)
    for item in [icon] + [r.split()[0] for r in rewards]:
        if item not in have['item']:
            errors.append('%s: unknown icon/reward %s' % (ck, item))
    parsed = list(Q.parse(block))
    pos = Q.layout(parsed)
    if len(set(pos.values())) != len(parsed):
        errors.append(ck + ': overlapping or unplaced quests')
    for q in parsed:
        if q['key'] in quests:
            errors.append('duplicate key ' + q['key'])
        quests[q['key']] = q
        seeds += [p + q['key'] for p in ('quest:', 'task:', 'reward:')] + ['reward:%s:1' % q['key']]
        if q['kind'] != 'check' and q['target'] not in have[q['kind']]:
            errors.append('%s: unknown %s %s' % (q['key'], q['kind'], q['target']))
for key, (title, pages) in Q.BOOKS.items():
    seeds.append('reward:%s:book' % key)
    if key not in quests:
        errors.append('book on unknown quest ' + key)
    if len(title) > 32:
        errors.append(key + ': book title over 32 characters')
    errors += ['%s: book page too long or not ASCII: %.30s' % (key, p) for p in pages if len(p) > 200 or not p.isascii()]
seeds += ['group:' + g for g in {c[0] for c in Q.CHAPTERS}]
if len({Q.hid(s) for s in seeds}) != len(seeds):
    errors.append('duplicate ids')

def cyclic(key, path):
    if key in path:
        return True
    return any(cyclic(p, path | {key}) for p in quests.get(key, {}).get('parents', []))

for key, q in quests.items():
    errors += ['%s: missing dependency %s' % (key, p) for p in q['parents'] if p not in quests]
    if cyclic(key, frozenset()):
        errors.append(key + ': dependency cycle')
# a reward must not hand out the goal of a quest the player has not already passed
def ancestors(key):
    out = {key}
    for p in quests.get(key, {}).get('parents', []):
        out |= ancestors(p)
    return out

goals = {}
for q in quests.values():
    if q['kind'] == 'item':
        goals.setdefault(q['target'], set()).add(q['key'])
if not errors:
    for c in Q.CHAPTERS:
        for n, q in enumerate(Q.parse(c[5])):
            item = c[4][n % len(c[4])].split()[0]
            early = goals.get(item, set()) - ancestors(q['key'])
            if early:
                errors.append('%s: reward %s skips %s' % (q['key'], item, ', '.join(sorted(early))))

print('\n'.join(errors) or 'OK: %d quests' % len(quests))
sys.exit(bool(errors))
