import { render, screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';
import { AppShell } from '@crm-platform/design-system';

describe('dashboard shell', () => {
  it('shows its identity and Phase Zero status', () => {
    render(<AppShell name="dashboard" />);
    expect(screen.getByRole('heading', { name: 'dashboard' })).toBeTruthy();
    expect(screen.getByText('Application initialized')).toBeTruthy();
  });
});
