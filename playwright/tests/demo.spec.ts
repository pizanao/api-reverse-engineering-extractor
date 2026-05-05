import {expect, test} from '@playwright/test';

test('api extractor demo', async ({page, request}) => {
    await page.goto('/');
    await expect(page.getByText('Demo API Portal')).toBeVisible();
    const token = await request.post('/auth/token', {data: {client_id: 'demo-client', client_secret: 'demo-secret'}});
    expect(token.ok()).toBeTruthy();
    const t = await token.json();
    const data = await request.get('/api/v1/workforce?page=1&page_size=10', {headers: {Authorization: `Bearer ${t.access_token}`}});
    expect(data.ok()).toBeTruthy();
    expect((await data.json()).data.length).toBe(10);
});
