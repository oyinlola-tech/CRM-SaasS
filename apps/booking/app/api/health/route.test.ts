import { describe, expect, it } from 'vitest';
import { GET } from './route';

describe('booking health route', () => {
  it('returns a non-sensitive ready response', async () => {
    const response = GET();
    expect(response.status).toBe(200);
    await expect(response.json()).resolves.toEqual({ service: 'booking', status: 'ready' });
  });
});
