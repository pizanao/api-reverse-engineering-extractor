from app.models import ApiRecord


def test_api_record():
    r = ApiRecord(external_id='EMP-1', name='Ana', department='HR', hours_balance=1, risk_score=.2,
                  updated_at='2026-05-04T12:00:00')
    assert r.risk_score == .2
