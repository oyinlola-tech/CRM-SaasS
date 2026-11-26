import { render, screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';
import { AppShell } from '@crm-platform/design-system';

describe('developerPortal shell', () => {
  it('shows its identity and Phase Zero status', () => {
    render(<AppShell name="developerPortal" />);
    expect(screen.getByRole('heading', { name: 'developerPortal' })).toBeTruthy();
    expect(screen.getByText('Application initialized')).toBeTruthy();
  });
});
