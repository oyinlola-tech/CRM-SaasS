import { render, screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';
import { AppShell } from '@crm-platform/design-system';

describe('desktop shell', () => {
  it('shows its identity and Phase Zero status', () => {
    render(<AppShell name="desktop" />);
    expect(screen.getByRole('heading', { name: 'desktop' })).toBeTruthy();
    expect(screen.getByText('Application initialized')).toBeTruthy();
  });
});
