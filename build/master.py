"""Parse data/master.md into plain dicts and lists.

Layout of the file:
  ## section             top-level key
  ### id                 one role, project or open question; one skill group
  - key: value           field; an empty value means "not recorded"
  #### label             starts the bullets of a role or project (label is for readers)
  - bullet text          followed by indented "- tags:", "- impact:", ... lines
  > note                 remark for readers; ignored here, allowed anywhere
  \\<                   a literal "<" (plain "<x>" would vanish when rendered)
  | table |              education and languages, one row per entry

Anything that does not fit raises an error with its line number, and so does a
duplicate heading or field, so an edit can never silently drop a record.
"""
import re

PATH = 'data/master.md'
SECTIONS = ('contact', 'profile', 'experience', 'projects', 'education', 'skills',
            'languages', 'certifications', 'open_questions')
RECORDS = ('experience', 'projects', 'open_questions')
TABLES = ('education', 'languages')
LISTS = ('tags', 'tech', 'title_variants')          # comma-separated on one line
INTS = ('years_experience', 'years_frontend')
BULLET_FIELDS = ('group', 'tags', 'impact', 'verify', 'needs_metric', 'sample')


def _value(key, raw):
    if key in LISTS:
        return [x.strip() for x in raw.split(',') if x.strip()]
    if raw == '':
        return None
    if key in INTS:
        return int(raw)
    if key == 'verify':
        if raw not in ('true', 'false'):
            raise ValueError(f"verify must be true or false, not {raw!r}")
        return raw == 'true'
    return raw


def _put(target, key, value):
    if key in target:
        raise ValueError(f"duplicate {key!r}")
    target[key] = value


def _field(text):
    m = re.fullmatch(r'([a-z_]+):(?: +(.*))?', text)
    if not m:
        raise ValueError(f"expected 'key: value', got {text[:60]!r}")
    return m[1], (m[2] or '').strip()


def parse(text):
    data = {}
    section = None      # current ## key
    target = None       # dict or list that top-level list items go into
    nested = None       # dict (bullet) or list (field with sub-items) for indented items
    in_bullets = False
    header = None       # table columns
    ids = set()

    def heading(level, title):
        nonlocal section, target, nested, in_bullets, header
        nested = None
        if level == 1:
            return
        if level == 2:
            if title not in SECTIONS:
                raise ValueError(f"unknown section {title!r}")
            section, header, in_bullets = title, None, False
            is_list = title in RECORDS + TABLES + ('certifications',)
            _put(data, title, [] if is_list else {})
            target = None if title in RECORDS + TABLES + ('skills',) else data[title]
        elif level == 3 and section in RECORDS:
            if title in ids:
                raise ValueError(f"duplicate id {title!r}")
            ids.add(title)
            target, in_bullets = {'id': title}, False
            data[section].append(target)
        elif level == 3 and section == 'skills':
            target = []
            _put(data['skills'], title, target)
        elif level == 3 and section == 'profile' and title in ('slants', 'themes'):
            target = [] if title == 'themes' else None
            _put(data['profile'], title, {} if title == 'slants' else target)
        elif level == 4 and section == 'profile' and 'slants' in data['profile']:
            target = {}
            _put(data['profile']['slants'], title, target)
        elif level == 4 and section in ('experience', 'projects') and target is not None:
            target.setdefault('bullets', [])
            in_bullets = True
        else:
            raise ValueError(f"heading {title!r} is not allowed here")

    def item(indent, body):
        nonlocal nested
        if indent:
            if indent != 2 or nested is None:
                raise ValueError("indented item has no parent")
            if isinstance(nested, list):
                nested.append(body)
                return
            key, raw = _field(body)
            if key not in BULLET_FIELDS:
                raise ValueError(f"unknown bullet field {key!r}")
            _put(nested, key, _value(key, raw))
        elif target is None:
            raise ValueError("list item outside any entry")
        elif in_bullets:
            if body.split(':')[0] in BULLET_FIELDS:
                raise ValueError(f"bullet field {body[:40]!r} must be indented by two spaces")
            nested = {'text': body}
            target['bullets'].append(nested)
        elif isinstance(target, list):
            nested = None
            target.append(body)
        else:
            key, raw = _field(body)
            if key in ('emphasize', 'lead_evidence'):
                nested = []
                _put(target, key, nested)
            else:
                nested = None
                _put(target, key, _value(key, raw))

    def row(line):
        nonlocal header
        if section not in TABLES:
            raise ValueError("table is not allowed here")
        cells = [c.strip() for c in line.strip('|').split('|')]
        if header is None:
            header = cells
        elif all(re.fullmatch(r':?-+:?', c) for c in cells):
            return
        elif len(cells) != len(header):
            raise ValueError(f"{len(cells)} cells, expected {len(header)}")
        else:
            data[section].append(dict(zip(header, cells)))

    for n, line in enumerate(text.splitlines(), 1):
        s = line.strip()
        try:
            if not s or s.startswith('>'):
                continue
            if m := re.fullmatch(r'(#{1,4}) (.+)', line):
                heading(len(m[1]), m[2].strip())
            elif m := re.fullmatch(r'( *)- (.+)', line):
                item(len(m[1]), m[2].strip().replace('\\<', '<'))
            elif s.startswith('|'):
                row(s)
            else:
                raise ValueError(f"unrecognised line {s[:60]!r}")
        except ValueError as e:
            raise ValueError(f"line {n}: {e}") from None
    missing = [s for s in SECTIONS if s not in data]
    if missing:
        raise ValueError(f"missing sections: {', '.join(missing)}")
    return data


def load(path=PATH):
    with open(path, encoding='utf-8') as f:
        return parse(f.read())
