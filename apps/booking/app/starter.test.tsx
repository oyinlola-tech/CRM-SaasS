import { render, screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';
import BookingHome from './page';

describe('public booking shell', () => {
  it('does not present a live booking action', () => {
    render(<BookingHome />);
    expect(
      screen.getByRole('heading', { name: 'Public booking surface initialized' }),
    ).toBeTruthy();
    expect(screen.queryByRole('button')).toBeNull();
  });
});
