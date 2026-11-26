import { render, screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';
import { AppShell } from './index';

describe('AppShell', () => {
  it('announces initialization state accessibly', () => {
    render(<AppShell name="Test app" />);
    expect(screen.getByRole('heading', { name: 'Test app' })).toBeTruthy();
  });
});
