import { render, screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';
import { AppShell } from '@crm-platform/design-system';

describe('platformAdmin shell', () => {
  it('shows its identity and Phase Zero status', () => {
    render(<AppShell name="platformAdmin" />);
    expect(screen.getByRole('heading', { name: 'platformAdmin' })).toBeTruthy();
    expect(screen.getByText('Application initialized')).toBeTruthy();
  });
});
