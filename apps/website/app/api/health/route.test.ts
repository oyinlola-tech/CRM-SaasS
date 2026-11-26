import { describe, expect, it } from 'vitest';
import { GET } from './route';

describe('website health route', () => {
  it('returns a non-sensitive ready response', async () => {
    const response = GET();
    expect(response.status).toBe(200);
    await expect(response.json()).resolves.toEqual({ service: 'website', status: 'ready' });
  });
});
