from app.code_agent import CodeAgent


def test_normalize_aliases():
    a = CodeAgent()
    d = a.normalize({'employee_name': 'Ana', 'dept': 'HR', 'balance': 1, 'risk': .2, 'updated': '2026-05-04T12:00:00',
                     'external_id': 'EMP-1'})
    assert d['name'] == 'Ana' and d['department'] == 'HR'
