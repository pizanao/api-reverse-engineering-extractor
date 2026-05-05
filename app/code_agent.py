from dataclasses import dataclass
from typing import Any


@dataclass
class DriftReport:
    missing_fields: list[str]
    extra_fields: list[str]
    suggested_mapping: dict[str, str]


class CodeAgent:
    expected = {'id', 'name', 'department', 'hours_balance', 'risk_score', 'updated_at'}
    aliases = {'external_id': 'id', 'employee_name': 'name', 'dept': 'department', 'balance': 'hours_balance',
               'risk': 'risk_score', 'updated': 'updated_at'}

    def inspect(self, payload: dict[str, Any]) -> DriftReport:
        keys = set(payload)
        missing = sorted(self.expected - keys)
        extra = sorted(keys - self.expected)
        return DriftReport(missing, extra, {k: v for k, v in self.aliases.items() if k in extra and v in missing})

    def normalize(self, payload: dict[str, Any]) -> dict[str, Any]:
        d = dict(payload)
        for src, dst in self.aliases.items():
            if src in d and dst not in d:
                d[dst] = d.pop(src)
        if 'id' in d:
            d['external_id'] = d.pop('id')
        return d
