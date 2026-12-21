"""Export predictions in BIRD's official evaluation format.

Substitutes the typed bindings into each SQL template exactly the way the
driver does, so the exported literal SQL can be fed to BIRD's
evaluation/evaluation_ex.py without modification.
"""
import json
import re
from pathlib import Path

folder = Path(__file__).resolve().parent
separator = '\t----- bird -----\t'

def sql_string_literal(value):
    return "'" + value.replace('\\', '\\\\').replace("'", "''") + "'"

def pg_string_literal(value):
    escaped = value.replace('\\', '\\\\').replace("'", "''")
    return "E'" + escaped + "'" if '\\' in escaped else "'" + escaped + "'"

def render(engine, template, bindings):
    if engine == 'sqlite':
        def replace(match):
            name = match.group(1)
            value = bindings[name]
            return str(value) if isinstance(value, int) else sql_string_literal(value)
        return re.sub(r':([A-Za-z_]\w*)', replace, template)
    def replace(match):
        name = match.group(1)
        value = bindings[name]
        if isinstance(value, int):
            return str(value)
        return sql_string_literal(value) if engine == 'mysql' else pg_string_literal(value)
    return re.sub(r'%\((\w+)\)s', replace, template.replace('%%', '%'))

for engine in ('sqlite', 'mysql', 'postgresql'):
    records = {}
    with (folder / 'predictions' / f'{engine}.jsonl').open() as stream:
        for line in stream:
            row = json.loads(line)
            template = row['sql_template']
            sql = render(engine, template, row['bindings']) if template else ' '
            records[str(row['question_id'])] = sql + separator + row['db_id']
    assert len(records) == 500
    target = folder / 'predictions_official' / f'predict_mini_dev_{engine}.json'
    target.parent.mkdir(exist_ok=True)
    target.write_text(json.dumps(records, indent=1, ensure_ascii=False) + '\n')
    print(engine, 'exported', len(records))
