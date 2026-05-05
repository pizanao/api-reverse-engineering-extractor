import requests
import time

from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from app.code_agent import CodeAgent
from app.config import Settings
from app.io import ensure_dir, dump_json, dump_csv
from app.models import ApiRecord, TokenResponse


def session_factory():
    s = requests.Session()
    s.headers.update({'User-Agent': 'MindriftPortfolioExtractor/0.1', 'Accept': 'application/json'})
    retry = Retry(total=4, backoff_factor=.5, status_forcelist=[429, 500, 502, 503, 504],
                  allowed_methods=['GET', 'POST'], raise_on_status=False)
    adapter = HTTPAdapter(max_retries=retry, pool_connections=8, pool_maxsize=8)
    s.mount('http://', adapter)
    s.mount('https://', adapter)
    return s


def proxies(settings):
    return {'http': settings.proxy_url, 'https': settings.proxy_url} if settings.proxy_url else None


class ApiExtractor:
    def __init__(self, settings: Settings):
        self.settings = settings
        self.session = session_factory()
        self.agent = CodeAgent()
        self.token = None

    def get_token(self):
        if self.token:
            return self.token
        r = self.session.post(f'{self.settings.api_base_url}/auth/token',
                              json={'client_id': self.settings.client_id, 'client_secret': self.settings.client_secret},
                              timeout=self.settings.timeout_seconds, proxies=proxies(self.settings))
        r.raise_for_status()
        self.token = TokenResponse.model_validate(r.json()).access_token
        return self.token

    def fetch(self, page: int):
        r = self.session.get(f'{self.settings.api_base_url}/api/v1/workforce',
                             headers={'Authorization': f'Bearer {self.get_token()}'},
                             params={'page': page, 'page_size': self.settings.page_size},
                             timeout=self.settings.timeout_seconds, proxies=proxies(self.settings))
        if r.status_code == 429:
            time.sleep(float(r.headers.get('Retry-After', '1')))
            r = self.session.get(r.url, headers={'Authorization': f'Bearer {self.get_token()}'})
        r.raise_for_status()
        return r.json()

    def extract(self):
        rows = []
        for page in range(1, self.settings.max_pages + 1):
            payload = self.fetch(page)
            for raw in payload.get('data', []):
                rows.append(ApiRecord.model_validate(self.agent.normalize(raw)))
            if not payload.get('has_next'):
                break
        return rows


def run(settings: Settings):
    out = ensure_dir(settings.output_dir)
    rows = ApiExtractor(settings).extract()
    dump_json(out / 'api_records.json', rows)
    dump_csv(out / 'api_records.csv', rows)
    return out / 'api_records.json', out / 'api_records.csv', len(rows)
