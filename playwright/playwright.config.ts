import {defineConfig, devices} from '@playwright/test';

export default defineConfig({
    testDir: './tests',
    timeout: 60000,
    use: {baseURL: 'http://127.0.0.1:8000', video: 'on', viewport: {width: 1280, height: 900}},
    webServer: {
        command: 'cd .. && python -m app.cli serve-demo --host 127.0.0.1 --port 8000',
        url: 'http://127.0.0.1:8000/',
        reuseExistingServer: true,
        timeout: 30000
    },
    projects: [{name: 'chromium', use: {...devices['Desktop Chrome']}}]
});
